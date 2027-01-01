"""財団法人・社団法人だけを並べた一覧（dantai/index.html）と、金額の大きい団体の1枚ずつのページ（dantai/法人番号.html）を作る。
もとは data/auto/search_fy*.js（契約）と data/saishu_kaisha.js（再就職の公表）。公表された数字から計算できることだけを書き、良い・悪いは書かない。
再就職の氏名は、このページには書かない（氏名での検索に出ないように。氏名は公表資料と、サイトのまとめ画面にある）。
一度作った団体のページは、順位が下がっても作り続ける（リンクが切れないように）。
使い方: python3 auto/dantai.py"""
import collections, csv, datetime, hashlib, html, json, pathlib, re, unicodedata
from saishu_kaisha import key
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT / "dantai"; BASE = "https://nana6fu.github.io/fiscal-osint-japan/"; TOP = 20
SHORT = {"(一財)": "一般財団法人", "(一社)": "一般社団法人", "(公財)": "公益財団法人", "(公社)": "公益社団法人"}
KINDS = ["公益財団法人", "一般財団法人", "公益社団法人", "一般社団法人"]
KD = re.compile("|".join(KINDS)); E = lambda s: html.escape(str(s), quote=True); C = lambda n: f"{n:,}"
FIX = {"2310005007107": "公益財団法人長崎平和推進協会"}   # 公表資料の名前の欄に、住所が続けて書かれているもの
RELATED = {"3020005015278": [("../hanahaku.html", "横浜花博のお金のまとめ")]}
def yen(v): return "−" + yen(-v) if v < 0 else f"{v/1e8:,.0f}億円" if v >= 1e10 else f"{v/1e8:,.2f}".rstrip("0").rstrip(".") + "億円" if v >= 1e8 else f"{v/1e4:,.0f}万円" if v >= 1e4 else f"{v:,.0f}円"
def pct(a, b):
    v = a / b * 100
    return "99%以上" if v >= 99.5 and a < b else "1%未満" if 0 < v < 1 else f"{v:.0f}%"
def full(s):
    """公表資料の表記を「一般財団法人○○」の形にそろえる。財団・社団の名前で始まらない（終わらない）ものは None"""
    s = re.sub(r"\s", "", unicodedata.normalize("NFKC", s))
    for a, b in SHORT.items(): s = s.replace(a, b)
    m = re.fullmatch(r"(.+)(" + KD.pattern + ")", s)
    if m and not KD.match(s): s = m[2] + m[1]
    if not KD.match(s): return None
    return re.sub(r"(理事長|代表理事|(?<=[会盟協])会長(?!崎)).*$", "", s)
def load():
    Y = {}
    for p in sorted((ROOT / "data/auto").glob("search_fy*.js")):
        y = int(p.stem[-4:]); t = p.read_text(encoding="utf-8"); d = json.loads(t[t.index("]={") + 2:].rstrip().rstrip(";"))
        t = (ROOT / f"data/auto/top_fy{y}.js").read_text(encoding="utf-8"); d["top"] = json.loads(t[t.index("]={") + 2:].rstrip().rstrip(";")); Y[y] = d
    assert len(Y) >= 2, "契約データが読めない"
    return Y
def tight(s): return re.sub(r"\s*一式$|\s", "", s)
def remarks(Y):
    """備考は datasets の csv にだけある。役所・契約名・契約日・金額が同じ行の備考を使う（同じ行が2つ以上あって備考が違うときは使わない）"""
    N = collections.defaultdict(set)
    for y in Y:
        with open(ROOT / f"datasets/contracts_fy{y}.csv", encoding="utf-8-sig") as f:
            for x in csv.DictReader(f): N[y, x["省庁"], tight(x["契約名"]), x["契約日"], float(x["契約金額_円"]) if x["契約金額_円"] else None].add(re.sub(r"(?<=[^\x00-\x7f])\s+(?=[^\x00-\x7f])", "", x["備考"].strip()))
    return {k: next(iter(v)) for k, v in N.items() if len(v) == 1}
def collect(Y):
    """団体ごとに契約を集める。法人番号でまとめ、番号のない契約は、同じ名前の団体が1つだけのときにその団体に入れる"""
    ids = collections.defaultdict(set); num = {}
    for d in Y.values():
        for c in d["co"]:
            f = None if c[2] else full(c[0])
            if f and re.fullmatch(r"\d{13}", c[1]) and f not in KINDS: ids[key(f)].add(c[1])
    G = {}; joint = []; notes = remarks(Y)
    for y, d in Y.items():
        for r in d["r"]:
            c = d["co"][r[1]]; f = None if c[2] else full(c[0])
            if not f:
                if c[2] or "代表" in c[0]: joint.append(re.sub(r"\s", "", unicodedata.normalize("NFKC", c[0])))
                continue
            k = c[1] if re.fullmatch(r"\d{13}", c[1]) else None
            if not k: s = ids.get(key(f), set()); k = next(iter(s)) if len(s) == 1 else f
            g = G.setdefault(k, dict(id=k, names=collections.Counter(), R=[], keys={}))
            g["names"][f] += 1; g["keys"][y] = c[1] or c[0]
            g["R"].append(dict(y=y, of=d["top"]["offices"][r[0]]["name"], name=r[2], day=r[3], a=r[4], zui=bool(r[5]), note=notes.get((y, d["top"]["offices"][r[0]]["name"], tight(r[2]), r[3], r[4]), ""), ym=r[9]))
    for g in G.values():
        n = {x: v for x, v in g["names"].items() if x not in KINDS}
        g["name"] = FIX.get(g["id"]) or (min((x for x in n if n[x] == max(n.values())), key=len) if n else next(iter(g["names"])) + "（名前の記載なし）")
        for x in n:   # 「○○協会」と「○○協会北海道支部」があれば、短いほうを団体の名前にする
            if g["name"].startswith(x): g["name"] = x
        g["kind"] = KD.match(g["name"])[0]; g["core"] = g["name"][6:]; g["sum"] = sum(r["a"] or 0 for r in g["R"]); g["n"] = len(g["R"]); g["none"] = sum(r["a"] is None for r in g["R"])
        g["zui"] = sum(r["a"] or 0 for r in g["R"] if r["zui"]); g["nz"] = sum(r["zui"] for r in g["R"]); g["file"] = (g["id"] if g["id"].isdigit() else "n" + hashlib.sha1(g["name"].encode()).hexdigest()[:10]) + ".html"
        g["keysn"] = {key(x) for x in n}
    cores = {g["core"] for g in G.values() if len(g["core"]) > 3}
    for g in G.values(): g["jv"] = 0
    byc = collections.defaultdict(list); [byc[g["core"]].append(g) for g in G.values()]
    for p in joint:
        hit = [c for c in cores if c in p]
        for c in hit:
            if not any(c != o and c in o for o in hit) and len(byc[c]) == 1: byc[c][0]["jv"] += 1
    return sorted(G.values(), key=lambda g: (-g["sum"], -g["n"], g["name"]))
def saishu(G):
    t = (ROOT / "data/saishu_kaisha.js").read_text(encoding="utf-8"); OB = json.loads(re.search(r"FOJ_OB=(.*?);\nwindow", t, re.S)[1])
    own = collections.defaultdict(set)
    for g in G:
        for k in g["keysn"]: own[k].add(g["id"])
    for g in G:
        g["dup"] = any(len(own[k]) > 1 for k in g["keysn"]); g["ob"] = [] if g["dup"] else sorted((r for k in g["keysn"] for r in OB.get(k, [])), key=lambda r: r[0], reverse=True)
def head(title, desc, path, extra=""):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)} | Fiscal OSINT Japan</title><link rel="icon" type="image/png" href="/fiscal-osint-japan/assets/icon.png">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fiscal OSINT Japan">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}assets/og2.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@FiscalOSINT_JP">
<link rel="stylesheet" href="s.css">
</head>
<body>
<nav><div class="w">{extra}<a class="site" href="../">Fiscal OSINT <b>Japan</b></a></div></nav>
<main class="w">
'''
FOOT = '''</main>
<footer class="w"><p>公表資料から自動で作っています。誤りを見つけたら <a href="https://x.com/FiscalOSINT_JP">@FiscalOSINT_JP</a> へお知らせください。<br>Fiscal OSINT Japan ／ SN0W8ALL LLC</p></footer>
</body>
</html>
'''
ZUI = "随意契約は、会計法などで決められた場合に使える契約の方法です。多いことだけで問題があるとは言えません。"
SDF = "自衛隊員だった人の再就職は、防衛省が別に公表していて、ここには入っていません。"
def app(g, y=None):
    from urllib.parse import quote
    y = y or max(g["keys"]); return f"../#y={y}&c=" + quote(g["keys"][y], safe="")
def ymj(s): return re.sub(r"^(\d{4})-0?(\d+)(?:-0?(\d+))?$", lambda m: f"{m[1]}年{m[2]}月" + (f"{m[3]}日" if m[3] else ""), s)
def articles(g):
    out = list(RELATED.get(g["id"], []))
    if len(g["core"]) < 4: return out
    for p in sorted((ROOT / "articles").glob("*.html")):
        if p.name in ("index.html", "_template.html"): continue
        t = p.read_text(encoding="utf-8")
        if re.search(r"(?<![一-龥])" + re.escape(g["core"]) + r"(?![一-龥])", re.sub(r"(公益|一般)(財団|社団)法人", " ", re.sub(r"<[^>]+>", " ", t))): out.append(("../articles/" + p.name, html.unescape(re.split(r"\s*[|｜]\s*", re.search(r"<title>(.*?)</title><link rel="icon" type="image/png" href="/fiscal-osint-japan/assets/icon.png">", t, re.S)[1].strip())[0])))
    return out
def page(g, rank, total, Y, span):
    R = g["R"]; T = g["sum"]; ys = sorted(Y); of = collections.defaultdict(lambda: [0, 0])
    for r in R: of[r["of"]][0] += r["a"] or 0; of[r["of"]][1] += 1
    O = sorted(of.items(), key=lambda t: (-t[1][0], -t[1][1])); big = max(R, key=lambda r: r["a"] or 0)
    desc = f"{g['name']}が国の役所から受けた契約。{span}の公表分で{C(g['n'])}件、{yen(T)}。相手の役所、競争入札か随意契約か、契約の一覧を公表資料から集計。"
    h = head(f"{g['name']}が国から受けた契約", desc, "dantai/" + g["file"], '<a class="bk" href="./">← 財団・社団の一覧</a>')
    h += f'<h1><small>{g["kind"]}</small>{E(g["core"])}</h1>\n<p class="lead">{span}に国の役所が公表した契約のうち、この団体が単独で受けたもの：<strong>{C(g["n"])}件、{yen(T)}</strong>。集計した財団・社団{C(total)}団体の中で、金額は{C(rank)}番目です。<small>集めた範囲での順番。何年分かをまとめた契約は、全部の額で数えています。</small></p>\n'
    h += '<div class="tw"><table class="yr"><thead><tr><th>年度</th><th>件数</th><th>金額</th><th>競争入札</th><th>随意契約</th></tr></thead><tbody>'
    for y in ys:
        X = [r for r in R if r["y"] == y]; Z = [r for r in X if r["zui"]]; K = [r for r in X if not r["zui"]]; s = lambda L: sum(r["a"] or 0 for r in L); q = lambda L: f"{yen(s(L))}<small>{C(len(L))}件</small>" if L else "なし"
        sp = Y[y]["top"]["span"]; h += f'<tr><th>{y}年度<small>{sp[0][5:]}〜{sp[1][5:] if y + 1 != int(sp[1][:4]) else "翌" + sp[1][5:]}</small></th><td>{C(len(X))}件</td><td><b>{yen(s(X)) if X else "なし"}</b></td><td>{q(K)}</td><td>{q(Z)}</td></tr>' if X or not all(o not in {v["name"] for v in Y[y]["top"]["offices"]} for o in of) else f'<tr><th>{y}年度</th><td colspan="4">この団体と契約した役所の分は、まだ集めていない</td></tr>'
    h += "</tbody></table></div>\n<ul class=\"yo\">"
    if T: h += f"<li><b>契約の方法</b>金額の{pct(g['zui'], T) if g['zui'] else '0%'}が随意契約（{C(g['n'])}件のうち{C(g['nz'])}件）。{ZUI}</li>"
    if g["n"] > 1 and T: h += f"<li><b>いちばん大きい契約</b>{E(big['of'])}の「{E(kakko(big['name']))}」{yen(big['a'])}。この1件で合計の{pct(big['a'], T)}。</li>"
    if g["none"]: h += f"<li><b>金額のない契約</b>{C(g['none'])}件は、公表資料に合計の金額が書かれていない（単価契約など）。上の金額には入っていない。</li>"
    for y in ys:
        have = {o["name"] for o in Y[y]["top"]["offices"]}; miss = [o for o, _ in O if o not in have]
        if miss: h += f"<li><b>{y}年度に入っていない役所</b>{E('、'.join(miss))}の{y}年度分は、まだ集めていない。契約がなかったという意味ではない。</li>"
    if g["jv"]: h += f"<li><b>共同で受けた契約</b>ほかに、この団体の名前が出てくる共同の契約が{C(g['jv'])}件ある。団体ごとの分け前は公表されていないため、上の数字に入れていない。</li>"
    h += "</ul>\n"
    mx = max(O[0][1][0], 1); h += f'<h2>どの役所から受けたか<small>{len(O)}か所</small></h2>\n<ol class="of">' + "".join(f'<li><span>{E(o)}</span><u style="width:{max(v[0],0)/mx*100:.1f}%"></u><em>{yen(v[0])}<small>{C(v[1])}件</small></em></li>' for o, v in O[:12]) + "</ol>" + (f'<p class="nt">ほかに{len(O)-12}か所、合わせて{yen(sum(v[0] for _, v in O[12:]))}。</p>' if len(O) > 12 else "") + "\n"
    L = sorted(R, key=lambda r: (-(r["a"] or 0), r["day"]))[:30]
    h += f'<h2>契約の一覧<small>{"金額の大きい順に30件" if g["n"] > 30 else "全" + C(g["n"]) + "件・金額の大きい順"}</small></h2>\n<ul class="ct">' + "".join(f'<li><p>{E(r["name"])}</p><b>{yen(r["a"]) if r["a"] is not None else "金額の記載なし"}</b><small>{E(r["of"])}・{ymj(r["day"]) if re.match(r"^2\d{3}-", r["day"]) else ymj(r["ym"]) + "分"}・<i class="{"z" if r["zui"] else "k"}">{"随意契約" if r["zui"] else "競争入札"}</i>{"<br>備考：" + E(r["note"][:80]) if r["note"].strip("-ー－―") else ""}</small></li>' for r in L) + "</ul>\n"
    h += '<p class="go">' + "".join(f'<a href="{E(app(g, y))}">{y}年度の契約をすべて見る →</a>' for y in sorted(g["keys"], reverse=True)) + "</p>\n"
    h += '<h2>国家公務員だった人の再就職の公表<small>2021〜2025年度に公表された分</small></h2>\n'
    if g["dup"]: h += '<p class="nt">同じ名前の団体がほかにもあり、どちらか決められないため、載せていません。</p>'
    elif not g["ob"]: h += f'<p class="nt">この団体の名前での届出は、見つかりませんでした。管理職だった人などが離職から2年以内に出した届出が対象なので、公務員だった人がいないという意味ではありません。{SDF}</p>'
    else:
        h += f'<p>届出は{C(len(g["ob"]))}件。契約と並べていますが、<strong>再就職と契約に関係があることを示すものではありません</strong>。届出と公表は、法律で決められた手続きです。</p>\n<div class="tw"><table class="ob"><thead><tr><th>再就職した月</th><th>元の役職</th><th>この団体での地位</th></tr></thead><tbody>' + "".join(f"<tr><td>{ymj(r[0][:7])}</td><td>{E(r[1])}</td><td>{E(r[2]) or '—'}<br><small>{E(r[4])}</small></td></tr>" for r in g["ob"]) + '</tbody></table></div>\n<p class="nt">出典：<a href="https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/nendokouhyo.html">内閣人事局 国家公務員の再就職状況の公表</a>。公表資料に法人番号がないため、名前が同じものだけを結びつけました。' + SDF + '地位の下の番号は、公表資料の年度と番号です。</p>'
    A = articles(g)
    if A: h += '\n<h2>この団体が出てくる記事</h2>\n<ul class="ar">' + "".join(f'<li><a href="{E(u)}">{E(t)}</a></li>' for u, t in A) + "</ul>"
    pg = {o["name"]: o["page"] for d in Y.values() for o in d["top"]["offices"]}
    h += f'\n<h2>数字の見方</h2>\n<ul class="nt"><li>金額は契約した時の額で、実際に支払われた額や利益ではありません。何年分かをまとめた契約は、全部の額が入っていることがあります。</li><li>補助金・助成金や、国以外（都道府県・市町村・独立行政法人）との契約は入っていません。</li><li>年度によって、集めた役所の範囲が違います。2024年度は、資料がもう公表されていない役所が多く、範囲が狭くなっています。2026年度は途中の数字です。年度どうしの増減は、そのままでは比べられません。</li>' + (f"<li>法人番号：{g['id']}。番号でまとめ、番号のない契約は名前が同じものを加えました。</li>" if g["id"].isdigit() else "<li>公表資料に法人番号がないため、同じ名前の契約をまとめました。</li>") + "<li>「備考」は、公表資料に書かれている言葉のままです。「不落随契」「不調随契」は、入札をしても相手が決まらず、随意契約にしたという意味で使われる言葉です。</li><li>出典：" + "、".join(f'<a href="{E(pg[o])}">{E(o)}</a>' for o, _ in O[:12]) + ("ほか" if len(O) > 12 else "") + "の契約の公表資料。</li></ul>\n"
    return h + FOOT
def kakko(s): return s.replace("「", "『").replace("」", "』")
def index(G, Y, span, made):
    T = sum(g["sum"] for g in G); n = sum(g["n"] for g in G); Z = sum(g["zui"] for g in G); mx = G[0]["sum"]
    h = head("国の契約を受けた財団・社団の一覧", f"国の役所と契約した財団法人・社団法人{C(len(G))}団体を、金額の大きい順に並べた一覧。競争入札か随意契約か、国家公務員の再就職の公表があるかも分かります。{span}の公表資料から集計。", "dantai/", '<a class="bk" href="../">← 契約を調べる</a>')
    h += f'''<h1>国の契約を受けた財団・社団</h1>
<p class="lead">{span}に国の役所が公表した契約から、財団法人と社団法人だけを抜き出しました。<strong>{C(len(G))}団体、{C(n)}件、{yen(T)}</strong>。随意契約は、金額の{pct(Z, T)}、件数の{pct(sum(g["nz"] for g in G), n)}です。</p>
<form id="f" onsubmit="return false"><input id="q" type="search" placeholder="団体の名前" aria-label="団体の名前"><select id="k" aria-label="種類"><option value="">すべての種類</option>{"".join(f"<option>{k}</option>" for k in KINDS)}</select><select id="s" aria-label="並べかえ"><option value="a">金額の大きい順</option><option value="n">件数の多い順</option><option value="z">随意契約の金額の順</option><option value="o">再就職の公表が多い順</option></select></form>
<p class="nt">「再就職の公表」は、国家公務員だった人がその団体に再就職した届出の数です。契約と関係があることを示すものではありません。</p>
<p class="nt" id="c" aria-live="polite">{C(len(G))}団体</p>
<ol class="ls" id="l">
'''
    ya, yb = min(Y), max(Y); gap = [o["name"] for o in Y[yb]["top"]["offices"] if o["name"] not in {v["name"] for v in Y[ya]["top"]["offices"]}]
    for i, g in enumerate(G):
        u = g["file"] if g["file"] in made else app(g); p = g["zui"] / g["sum"] * 100 if g["sum"] else 0
        h += f'<li data-a="{g["sum"]:.0f}" data-n="{g["n"]}" data-z="{g["zui"]:.0f}" data-o="{len(g["ob"])}"><a href="{E(u)}"><span class="nm"><small>{g["kind"]}</small>{E(g["core"])}</span><span class="am">{yen(g["sum"]) if g["sum"] else "金額の記載なし"}{"<small> 減額の変更</small>" if g["sum"] < 0 else ""}</span><u style="width:{max(g["sum"]/mx*100, .3):.1f}%"><i style="width:{p:.0f}%"></i></u><span class="sb">{C(g["n"])}件' + (f'・随意契約 {pct(g["zui"], g["sum"]) if g["zui"] else "0%"}' if g["sum"] > 0 else "") + (f'・再就職の公表 {C(len(g["ob"]))}件' if g["ob"] else "") + "</span></a></li>\n"
    h += f'''</ol>
<button id="m" type="button" hidden>続きを見る</button>
<p class="lg"><i class="z"></i>随意契約<i class="k"></i>競争入札</p>
<p class="nt"><a href="../datasets/foundations.csv" download>この一覧をCSVでダウンロード</a></p>
<h2>この一覧の見方</h2>
<ul class="nt"><li>{ZUI}</li><li>再就職の公表の件数は、2021〜2025年度に公表された届出のうち、名前が同じ団体のもの。{SDF}</li><li>年度は、役所が公表資料に載せた月で分けています。団体は法人番号でまとめ、番号がないものは名前でまとめました。</li><li>国が公表した「金額を減らす変更」は、マイナスのまま合計に入れています。変更の前の契約が集めた範囲にないと、合計がマイナスになります。</li><li>単独で受けた契約だけを数えています。共同で受けた契約は、団体ごとの分け前が公表されていないため入れていません。</li><li>補助金・助成金は入っていません。国以外（都道府県・市町村・独立行政法人）との契約も入っていません。</li><li>2026年度は途中の数字です。{f"{ya}年度には、" + "、".join(gap) + "の分が入っていません。集めた月が一部だけの役所もあります。" if gap else ""}順位は目安として見てください。</li><li>医療法人、学校法人、社会福祉法人などは対象外です。</li><li>元のデータは <a href="../datasets/">datasets</a> から、だれでも自由に使えます。</li></ul>
<script>
(function(){{
var $=function(i){{return document.getElementById(i);}},l=$("l"),A=[].slice.call(l.children),n=50,N=function(s){{return s.normalize("NFKC").toLowerCase().replace(/[\\s・]/g,"").replace(/[‐-―ー−-]/g,"-");}};
A.forEach(function(x){{x.t=N(x.querySelector(".nm").textContent);x.k=x.querySelector(".nm small").textContent;}});
function go(){{ var q=N($("q").value).replace(/\\((一財|一社|公財|公社)\\)/g,""),k=$("k").value,s=$("s").value,c=0,z=0;
  A.slice().sort(function(a,b){{return b.dataset[s]-a.dataset[s]||b.dataset.a-a.dataset.a;}}).forEach(function(x){{ var ok=(!q||x.t.indexOf(q)>=0)&&(!k||x.k===k); if(ok){{c++;z+=+x.dataset.a;}} x.hidden=!ok||c>n; l.appendChild(x); }});
  $("c").textContent=c?c.toLocaleString()+"団体、合計"+(z/1e8).toLocaleString("ja-JP",{{maximumFractionDigits:z>=1e10?0:2}})+"億円":"見つかりませんでした。名前の一部だけで試してください"; $("m").hidden=c<=n; $("m").textContent="続きを見る（残り"+(c-n).toLocaleString()+"団体）"; }}
["q","k","s"].forEach(function(i){{$(i).addEventListener("input",function(){{n=50;go();l.classList.remove("in");void l.offsetWidth;l.classList.add("in");}});}}); $("m").onclick=function(){{n+=50;go();}}; go();
}})();
</script>
'''
    return h + FOOT
def main():
    Y = load(); G = collect(Y); saishu(G); OUT.mkdir(exist_ok=True); ys = sorted(Y); a, b = Y[ys[0]]["top"]["span"][0], Y[ys[-1]]["top"]["span"][1]; span = f"{a}〜{b}"
    assert len(G) > 500 and G[0]["sum"] > 1e10, "団体の数か金額がおかしい"
    old = {p.name for p in OUT.glob("*.html")} - {"index.html"}; made = {g["file"] for i, g in enumerate(G) if i < TOP or g["file"] in old}; files = {}
    for i, g in enumerate(G):
        if g["file"] in made: files[g["file"]] = page(g, i + 1, len(G), Y, span)
    files["index.html"] = index(G, Y, span, made); today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%d")
    S = ROOT / "sitemap.xml"; sm = S.read_text(encoding="utf-8")
    for f, t in files.items():
        p = OUT / f; u = BASE + "dantai/" + ("" if f == "index.html" else f)
        if p.exists() and p.read_text(encoding="utf-8") == t and f"<loc>{u}</loc>" in sm: continue
        p.write_text(t, encoding="utf-8"); sm = re.sub(r"\s*<url>\s*<loc>" + re.escape(u) + r"</loc>.*?</url>", "", sm, flags=re.S)
        sm = sm.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n</urlset>")
    S.write_text(sm, encoding="utf-8"); print("団体", len(G), "契約", sum(g["n"] for g in G), f"{sum(g['sum'] for g in G)/1e8:,.2f}億円", "個別のページ", len(made), "前にあって今回ないもの", old - made)
    return G
if __name__ == "__main__": main()
