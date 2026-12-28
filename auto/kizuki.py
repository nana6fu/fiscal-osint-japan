"""「今週の気づき」を作る。更新のたびに、数字から言える変化だけを4つの表にして data/auto/kizuki.js に書く。
1 新しく公表された契約（前回のデータとの差） 2 年度の途中で、もう前の年度1年分を超えた会社 3 同じ名前の契約で、相手の会社が変わったもの 4 競争入札で応札が1者だけだったもの
解釈は書かない。合併や社名の変更で増えたように見えるものは、できるだけ外す。
使い方: python3 auto/kizuki.py [比べる前のコミット]   （ふだんは HEAD。更新して、まだ記録していないデータと比べる）"""
import collections, datetime, io, json, pathlib, re, subprocess, sys, unicodedata, warnings
warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "auto"))
A = ROOT / "data/auto"; HIST = A / "kizuki_new.json"; Y = 2026; P = Y - 1
JST = datetime.timezone(datetime.timedelta(hours=9)); TODAY = datetime.datetime.now(JST).date()
js = lambda t: json.loads(t[t.index("={", t.index(f"]")) + 1:].rstrip().rstrip(";"))
nf = lambda s: re.sub(r"\s", "", unicodedata.normalize("NFKC", s))
def cname(s):
    s = re.sub(r"株式会社|\(株\)|有限会社|\(有\)|・", "", nf(s)).replace("髙", "高").replace("﨑", "崎")
    return re.sub(r"(東京|大阪|名古屋|九州|東北|関西|北海道|横浜|中国|四国|北陸|広島|札幌|仙台)?(本店|支店|支社|営業所|本社)$", "", s)
def title(s):   # 年度や回数だけが違う契約名を、同じ名前とみなす
    return re.sub(r"\(?(令和|平成|R)[\d元]+(年度?)?\)?|20\d\d年度?|第[\d一二三四五六七八九十]+[期回次]|\(\d+\)|[「」~]|一式", "", nf(s))
GROUP = [("インテック", "TISI"), ("SBテクノロジー", "ソフトバンク")]   # 合併やグループの中の移し替え。「相手が変わった」に入れない
def same_group(a, b):
    a, b = cname(a), cname(b); n = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return n >= 3 or any(p in a and q in b or q in a and p in b for p, q in GROUP)
class Year:
    def __init__(s, y, search=None, top=None):
        d = js(search or (A / f"search_fy{y}.js").read_text(encoding="utf-8")); t = js(top or (A / f"top_fy{y}.js").read_text(encoding="utf-8"))
        s.co = d["co"]; s.of = [o["id"] for o in t["offices"]]; s.nm = {o["id"]: o["name"] for o in t["offices"]}
        s.r = [dict(o=s.of[x[0]], c=x[1], name=x[2], date=x[3], a=x[4], z=x[5], w=x[6], ym=x[9]) for x in d["r"]]
def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "HEAD"; N, O = Year(Y), Year(P); show = lambda s: re.sub(r"\s*一式$", "", s)
    ref = lambda y, r: dict(t=show(r["name"]), o=y.nm[r["o"]], d=r["date"], a=r["a"], z=r["z"], c=y.co[r["c"]][0], h=y.co[r["c"]][1] if not y.co[r["c"]][2] else "")
    # 1 新しく公表された契約。前からある役所の、件数が増えた月だけを見る
    hist = json.loads(HIST.read_text(encoding="utf-8")) if HIST.exists() else []
    try:
        g = lambda f: subprocess.check_output(["git", "show", f"{base}:data/auto/{f}"], cwd=ROOT, stderr=subprocess.DEVNULL).decode()
        B = Year(Y, g(f"search_fy{Y}.js"), g(f"top_fy{Y}.js")); cnt = lambda y: collections.Counter((r["o"], r["ym"]) for r in y.r); c0, c1 = cnt(B), cnt(N)
        k = lambda r: (r["o"], r["ym"], r["name"], r["date"], r["a"]); have = collections.Counter(map(k, B.r)); new = []
        for r in N.r:
            if r["o"] not in B.of or c1[r["o"], r["ym"]] <= c0[r["o"], r["ym"]]: continue
            if have[k(r)]: have[k(r)] -= 1
            else: new.append(ref(N, r))
        old = collections.Counter(json.dumps(r, ensure_ascii=False) for h in hist for r in h["rows"]); keep = []   # もう一度動かしても二重に数えない
        for r in new:
            q = json.dumps(r, ensure_ascii=False)
            if old[q]: old[q] -= 1
            else: keep.append(r)
        new = keep
        if new: hist.append(dict(day=str(TODAY), rows=new))
    except subprocess.CalledProcessError: print("前のデータが読めないので、新しい契約の表は前回のまま")
    hist = [h for h in hist if (TODAY - datetime.date.fromisoformat(h["day"])).days <= 35]; HIST.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    week = [h for h in hist if (TODAY - datetime.date.fromisoformat(h["day"])).days < 7] or hist[-1:]; W = [r for h in week for r in h["rows"]]
    by = collections.Counter(r["o"] for r in W)
    one = dict(days=[h["day"] for h in week], n=len(W), a=sum(r["a"] or 0 for r in W), by=by.most_common(), rows=sorted(W, key=lambda r: -(r["a"] or 0))[:10])
    # 会社を、法人番号と名前の両方でまとめる
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for y in (O, N):
        for c in y.co:
            if not c[2] and c[1] and c[0][0] != "（":
                a, b = f("n" + cname(c[0])), f(c[1])
                if a != b: par[a] = b
    hidden = lambda c: c[0].startswith(("（", "個人", "海外の相手")); ck = lambda c: f(c[1]) if c[1] else f("n" + cname(c[0]))
    # 3 同じ名前の契約で、相手が変わったもの。工事は、同じ名前でも別の区間のことが多いので入れない。共同で受けた契約も入れない
    ix = {}
    for t, y in (("o", O), ("n", N)):
        ix[t] = collections.defaultdict(list)
        for r in y.r: ix[t][r["o"], title(r["name"])].append(r)
    chg = []; moved = set()
    for k, v in ix["n"].items():
        w = ix["o"].get(k, [])
        if len(v) != 1 or len(w) != 1 or len(k[1]) < 8 or v[0]["w"] or w[0]["w"] or "工事" in k[1] or not v[0]["a"] or not w[0]["a"]: continue
        a, b = O.co[w[0]["c"]], N.co[v[0]["c"]]
        if a[2] or b[2] or hidden(a) or hidden(b) or ck(a) == ck(b): continue
        if re.search("グループ$|共同提案|コンソーシアム|・.*(株式会社|\\(株\\)).*(株式会社|\\(株\\))", nf(a[0]) + "|" + nf(b[0])) or re.search("グループ\\|", nf(a[0]) + "|"): continue
        moved.add(id(v[0]))
        if same_group(a[0], b[0]): continue
        chg.append(dict(ref(N, v[0]), c0=a[0], h0=a[1], a0=w[0]["a"], z0=w[0]["z"], d0=w[0]["date"]))
    chg.sort(key=lambda x: -x["a"])
    # 2 もう前の年度1年分を超えた会社。両方の年度に入っている役所だけ。資料の種類が違う局と、前の年度の一部の月か会計が抜けている役所は外す。社名が変わった会社と、増えた分の半分以上が3に当たる会社は外す
    both = (set(O.of) & set(N.of)) - {"ktr", "hkd", "soumu", "maff", "mnkt", "mtok"}; T = {}
    for t, y in (("o", O), ("n", N)):
        T[t] = collections.defaultdict(list)
        for r in y.r:
            c = y.co[r["c"]]
            if not c[2] and not hidden(c) and r["a"] is not None and r["o"] in both: T[t][ck(c)].append(r)
    S = lambda L: sum(r["a"] for r in L); over = []
    for k, v in T["n"].items():
        w = T["o"].get(k, []); a, b = S(w), S(v)
        if len(w) < 3 or a < 5e8 or b < a * 1.2 or b - a < 1e9: continue
        big = max(v, key=lambda r: r["a"])
        if not {cname(N.co[big["c"]][0]), cname(collections.Counter(N.co[r["c"]][0] for r in v).most_common(1)[0][0])} <= {cname(O.co[r["c"]][0]) for r in w}: continue
        if S([r for r in v if id(r) in moved]) > (b - a) / 2: continue
        m = max(v, key=lambda r: r["a"]); nm = collections.Counter(N.co[r["c"]][0] for r in v).most_common(1)[0][0]
        over.append(dict(c=nm, h=next((N.co[r["c"]][1] for r in v if N.co[r["c"]][1]), ""), a0=a, n0=len(w), a=b, n=len(v), m=ref(N, m)))
    over.sort(key=lambda x: x["a0"] - x["a"])
    # 4 応札が1者だけの競争入札。応札者の数をほぼ全部に書いている役所だけ
    single = []; off = []
    import openpyxl, update as U
    for s in ("env", "maff"):
        files = {f"{s}/{p.name}": p.read_bytes() for p in (U.RAW / s).glob("*") if p.suffix == ".xlsx"}; U.problems.clear(); R = [r for r in U.load(files) if r["kind"] == "競争入札"]; wb = {}; n = n1 = 0
        for r in R:
            if r["file"] not in wb: wb[r["file"]] = [list(w.iter_rows(values_only=True)) for w in openpyxl.load_workbook(io.BytesIO(files[r["file"]]), data_only=True)]
            for L in wb[r["file"]]:
                if r["row"] > len(L) or not any(nf(str(x)) == nf(r["name"]) for x in L[r["row"] - 1] if x is not None): continue
                col = next((j for i in range(r["row"] - 2, -1, -1) for j, x in enumerate(L[i]) if isinstance(x, str) and re.fullmatch("応札・応募者数|応札者の?数", nf(x))), None)
                m = re.fullmatch(r"(\d+)(者|社)?", nf(str(L[r["row"] - 1][col]))) if col is not None and L[r["row"] - 1][col] is not None else None
                if m:
                    n += 1
                    if int(m[1]) == 1:
                        n1 += 1; h = r["hojin"] if len(r["hojin"]) == 13 and not re.search("共同企業体|共同体|JV", nf(r["party"])) else ""
                        if r["amount"] and not r["party"].startswith(("（", "個人")): single.append(dict(t=show(r["name"]), o=U.SRC[s]["name"], d=r["date"], a=round(r["amount"]), z=0, c=U.names(r["party"])[0], h=h, rate=round(r["rate"] * 100, 1) if r["rate"] else None))
                break
        assert n1 <= n <= len(R); print(U.SRC[s]["name"], "競争入札", len(R), "応札者の数あり", n, "1者だけ", n1)
        if n >= len(R) * .9: off.append(dict(o=U.SRC[s]["name"], all=len(R), n=n, n1=n1))
        else: single = [x for x in single if x["o"] != U.SRC[s]["name"]]
    single = list({(x["o"], x["d"], x["a"], x["rate"], cname(x["c"])): x for x in single}.values())   # 金額も日付も落札率も相手も同じ行は、画面では1つにする
    single.sort(key=lambda x: -x["a"])
    out = dict(day=str(TODAY), new=one, over=dict(n=len(over), rows=over[:10]), chg=dict(n=len(chg), rows=chg[:10]), one=dict(off=off, rows=single[:10]))
    (A / "kizuki.js").write_text("/* 自動更新で作られるファイル。手で直さない。 */\nwindow.FOJ_KZ=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n", encoding="utf-8")
    print("新しい契約", one["n"], "前の年度を超えた会社", len(over), "相手が変わった契約", len(chg), "1者だけ", len(single))
    e = lambda v: f"{v/1e8:,.1f}億"
    for x in one["rows"][:4]: print(" 新", x["c"], e(x["a"]), x["t"][:40], x["o"])
    for x in over[:12]: print(" 超", x["c"], e(x["a0"]), x["n0"], "→", e(x["a"]), x["n"], x["m"]["t"][:30], e(x["m"]["a"]))
    for x in chg[:12]: print(" 変", x["t"][:40], x["o"], x["c0"], e(x["a0"]), "→", x["c"], e(x["a"]))
    for x in single[:8]: print(" 1", x["t"][:40], x["c"], e(x["a"]), x["rate"])
if __name__ == "__main__": main()
