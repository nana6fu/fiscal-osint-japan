"""記事のデータ（CSV）を作り、記事の最後にリンクを入れる。articles/ が変わると .github/workflows/kiji.yml が動かす。
・記事の表1つ＝CSV1つ。横棒グラフ（SVG）も1つのCSVにする。文字は記事に書いたまま。金額だけの列には、円に直した数字の列を足す
・契約の一覧（keiyaku.csv）：記事の中に <!-- foj-data: {"y":[2025],"office":"正規表現","party":"正規表現","name":"正規表現"} --> と書くか、財団・社団のページ（dantai/法人番号.html）へリンクしていると、
  datasets/contracts_fy*.csv から抜き出す。1度作ったら、条件が変わるまで作り直さない（記事の時点の数字を残すため）
使い方: python3 auto/kiji_csv.py          作る
        python3 auto/kiji_csv.py --check  作り直しても変わらないか、数字が記事とそろうかだけ確かめる"""
import csv, datetime, html, io, json, pathlib, re, sys, unicodedata
from html.parser import HTMLParser
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT / "datasets/kiji"; URL = "https://nana6fu.github.io/fiscal-osint-japan/"
SKIP = {"index.html", "_template.html", "about.html"}; B, Z = "<!-- KIJI-CSV:BEGIN（auto/kiji_csv.py が書く。手で直さない） -->", "<!-- KIJI-CSV:END -->"
VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "col"}
sq = lambda s: re.sub(r"\s+", " ", s).strip()
class P(HTMLParser):
    """見出し・表・横棒グラフを、出てくる順に集める"""
    def __init__(s): super().__init__(convert_charrefs=True); s.out = []; s.h = ""; s.t = None; s.cell = None; s.head = None; s.svg = None; s.tx = None; s.p = None; s.last = None; s.deep = 0
    def handle_starttag(s, tag, at):
        a = dict(at)
        if tag in ("script", "style"): s.deep += 1
        elif tag in ("h1", "h2", "h3", "h4") and s.t is None: s.head = ""; s.lv = tag
        elif tag == "table": 
            if s.t is not None: raise ValueError("表の中に表がある")
            s.t = []; s.span = {}
        elif tag == "tr" and s.t is not None: s.end(); s.t.append([])
        elif tag in ("td", "th") and s.t is not None:
            s.end(); 
            if not s.t: s.t.append([])
            s.cell = dict(x="", th=tag == "th", l=[], c=int(a.get("colspan") or 1), r=int(a.get("rowspan") or 1))
        elif tag == "svg": s.svg = dict(n=a.get("aria-label", ""), t=[])
        elif tag == "text" and s.svg is not None: s.tx = dict(x="", y=float(a.get("y") or 0), e=a.get("text-anchor") == "end", px=float(a.get("x") or 0))
        elif tag == "p" and s.t is None: s.p = dict(x="", l=[])
        elif tag == "br": s.data(" ")
        elif tag == "a" and str(a.get("href", "")).startswith("http"):
            for b in (s.cell, s.p):
                if b is not None: b["l"].append(a["href"]); break
    def end(s):
        if s.cell is not None: s.t[-1].append(s.cell); s.cell = None
    def handle_endtag(s, tag):
        if tag in ("script", "style"): s.deep = max(0, s.deep - 1)
        elif s.head is not None and tag == s.lv:
            s.h = sq(s.head); s.head = None
        elif tag in ("td", "th", "tr") and s.t is not None: s.end()
        elif tag == "table" and s.t is not None:
            s.end(); s.last = dict(kind="表", h=s.h, rows=grid(s.t), note="", nl=[]); s.out.append(s.last); s.t = None
        elif tag == "text" and s.tx is not None: s.svg["t"].append(s.tx); s.tx = None
        elif tag == "svg" and s.svg is not None:
            g = {}; [g.setdefault(round(t["y"] / 3), []).append(t) for t in s.svg["t"]]
            ts = sorted(s.svg["t"], key=lambda t: t["y"]); R = []
            for l in [t for t in ts if t["e"]]:
                v = [t for t in ts if not t["e"] and abs(t["y"] - l["y"]) <= 2 and t["px"] > l["px"]]
                if len(v) == 1 and re.search(r"\d", v[0]["x"]): R.append([sq(l["x"]), sq(v[0]["x"])])
            if len(R) >= 3: s.last = dict(kind="グラフ", h=s.h, rows=[[dict(x=x, th=not i, l=[]) for x in r] for i, r in enumerate([["項目", "値"]] + R)], note="", nl=[]); s.out.append(s.last)
            s.svg = None
        elif tag == "p" and s.p is not None:
            if s.last is not None and s.last["note"] == "" and re.search("出典|Source", s.p["x"]): s.last["note"] = sq(s.p["x"]); s.last["nl"] = s.p["l"]
            s.last = None if s.last is not None and sq(s.p["x"]) else s.last; s.p = None
    def data(s, d): s.handle_data(d)
    def handle_data(s, d):
        if s.deep: return
        if s.head is not None: s.head += d
        if s.cell is not None: s.cell["x"] += d
        elif s.tx is not None: s.tx["x"] += d
        elif s.p is not None and s.svg is None: s.p["x"] += d
def grid(T):
    """結合したセルを、同じ値で埋めた表に直す"""
    G = []; keep = {}
    for r in T:
        if not r: continue
        row = []; it = iter(r); c = 0; cur = next(it, None)
        while cur is not None or c in keep:
            if c in keep:
                n, x = keep[c]; row.append(x); keep.pop(c)
                if n > 1: keep[c] = (n - 1, x)
                # この行で使い終わった分は、次の行に回す
                c += 1; continue
            x = dict(x=sq(cur["x"]), th=cur["th"], l=cur["l"])
            for k in range(cur["c"]):
                row.append(x)
                if cur["r"] > 1: keep[c + k] = (cur["r"] - 1, x)
            step = cur["c"]; new = cur["r"] > 1; cur = next(it, None)
            c += step
        G.append(row)
    return G
def yen(s):
    """「9,724億円」「34億4,914万円」「1兆9,144億円」だけの文字を円に。「約」が付くもの、「台半ば」などの幅のあるものは直さない"""
    s = unicodedata.normalize("NFKC", s).replace(" ", ""); m = re.fullmatch(r"([−-])?¥?(?:([\d,.]+)兆)?(?:([\d,.]+)億)?(?:([\d,.]+)万)?(?:([\d,]+))?円?", s)
    if not m or not any(m.groups()[1:4]) or not re.search("[円¥]", s): return None
    v = sum(float(x.replace(",", "")) * k for x, k in zip(m.groups()[1:], (1e12, 1e8, 1e4, 1)) if x); return -round(v) if m[1] else round(v)
def text(rows): f = io.StringIO(); csv.writer(f, lineterminator="\n").writerows(rows); return "\ufeff" + f.getvalue()
def table(b, page, en):
    G = b["rows"]; w = max(map(len, G)); n = 0
    while n < len(G) and all(c["th"] for c in G[n]): n += 1
    n = min(n, len(G) - 1) if len(G) > 1 else 0
    H = [" / ".join(dict.fromkeys(G[i][c]["x"] for i in range(n) if c < len(G[i]) and G[i][c]["x"])) or f"{'col' if en else '列'}{c+1}" for c in range(w)]
    D = [[c["x"] for c in r] + [""] * (w - len(r)) for r in G[n:]]; Y = [[yen(r[c]) for r in D] for c in range(w)]; use = [c for c in range(w) if not en and sum(v is not None for v in Y[c]) * 2 >= len(D) and D]
    links = [" ".join(dict.fromkeys(u for c in r for u in c["l"])) for r in G[n:]]; nl = " ".join(dict.fromkeys(b["nl"]))
    T = lambda j, e: e if en else j
    head = H + [f"{H[c]}（円に直した数字）" for c in use] + ([T("行の中の出典", "links_in_row")] if any(links) else []) + ([T("表の出典", "table_source")] if nl else []) + [T("記事", "article")]
    return [head] + [r + ["" if Y[c][i] is None else Y[c][i] for c in use] + ([links[i]] if any(links) else []) + ([nl] if nl else []) + [page] for i, r in enumerate(D)]
def contracts(spec):
    out = []
    for y in spec.get("y") or sorted(int(p.stem[-4:]) for p in (ROOT / "datasets").glob("contracts_fy*.csv")):
        with open(ROOT / f"datasets/contracts_fy{y}.csv", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                if spec.get("hojin") and r["法人番号"] not in spec["hojin"]: continue
                if all(not spec.get(k) or re.search(spec[k], unicodedata.normalize("NFKC", r[c])) for k, c in (("office", "省庁"), ("party", "相手方"), ("name", "契約名"), ("kind", "区分"))): out.append({"年度": y, **r})
    return out
def build(p, old):
    t = p.read_text(encoding="utf-8"); en = p.parent.name == "en"; slug = p.stem; d = OUT / (slug + ("-en" if en else "")); page = URL + p.relative_to(ROOT).as_posix()
    t0 = re.sub(re.escape(B) + ".*?" + re.escape(Z) + r"\n?", "", t, flags=re.S); q = P(); q.feed(t0); files = {}; L = []; pre = "../../" if en else "../"
    for b in q.out:
        if len(b["rows"]) < 2: continue
        i = len(files) + 1; name = f"{i:02d}.csv"; R = table(b, page, en); files[name] = text(R); title = b["h"] or ("Table" if en else "表")
        L.append((name, f"{title}" + ("" if b["kind"] == "表" else " (chart)" if en else "（グラフ）"), len(R) - 1))
    # 契約の一覧は日本語版に1つ。英語版からも同じものへリンクする
    m = re.search(r"<!-- foj-data:\s*(\{.*?\})\s*-->", t0, re.S); spec = json.loads(m[1]) if m else None
    if not spec and not en and (h := sorted(set(re.findall(r"dantai/(\d{13})\.html", t0)))): spec = {"hojin": h}
    key = json.dumps(spec, ensure_ascii=False, sort_keys=True) if spec else ""; o = old.get(d.name, {}); extra = None
    if spec and not en:
        f = d / "keiyaku.csv"
        if o.get("spec") == key and f.exists(): files["keiyaku.csv"] = f.read_text(encoding="utf-8"); n = o["n"]; day = o["day"]
        else:
            C = contracts(spec); n = len(C); day = f"{datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))):%Y-%m-%d}"
            if not C: raise ValueError(f"{slug}: 条件に合う契約がない {key}")
            files["keiyaku.csv"] = text([list(C[0])] + [list(c.values()) for c in C])
        extra = dict(spec=key, n=n, day=day); L.append(("keiyaku.csv", f"この記事に関わる契約の一覧（{day}時点のデータから）", n))
    if en and (OUT / slug / "keiyaku.csv").exists() and (j := NEW.get(slug, {})).get("n"): L.append((f"../{slug}/keiyaku.csv", f"Contracts behind this article (in Japanese, as of {j['day']})", j["n"]))
    if not L: return t0, {}, None, d
    # 同じ見出しの表が2つ以上あるときは番号を付ける
    c = {}; [c.__setitem__(x[1], c.get(x[1], 0) + 1) for x in L]; k = {}; LL = []
    for f, x, n in L:
        if c[x] > 1: k[x] = k.get(x, 0) + 1; x += f" [{k[x]}]" if en else f"（{k[x]}つ目）"
        LL.append((f, x, n))
    li = "".join(f'<li><a href="{(pre + "datasets/kiji/" + (f[3:] if f.startswith("../") else d.name + "/" + f))}" download>{html.escape(x)}</a>{f" ({n} rows)" if en else f"（{n}行）"}</li>' for f, x, n in LL)
    s = "Data in this article (CSV)" if en else "この記事のデータ（CSV）"; note = "Every table in this article as CSV. Free to reuse (CC0 1.0). Opens in Excel." if en else "記事の表と、もとになった契約の一覧です。Excelで開けます。自由に使えます（CC0 1.0）。"
    if not en and not extra: note = note.replace("と、もとになった契約の一覧", "")
    box = f'{B}\n<details id="data-csv" style="margin:28px 0;padding:14px 18px;border:1px solid #30435f;border-radius:6px;background:#0d1729;color:#ddd;font-size:15px;line-height:1.8"><summary style="cursor:pointer;font-weight:700;color:#7dd3fc">{s}：{len(LL)}{" files" if en else "個"}</summary><p style="margin:8px 0;font-size:14px;color:#bbb">{note}</p><ul style="margin:0;padding-left:1.3em">{li}</ul></details>\n{Z}\n'.replace("：", ": " if en else "：")
    for a in ('<div class="author-note"', '<div class="share-box"', "</article>", "<footer"):
        if (i := t0.rfind(a)) >= 0: break
    else: raise ValueError(f"{slug}: リンクを入れる場所がない")
    return t0[:i] + box + t0[i:], files, dict(title=sq(re.sub("<[^>]+>", "", html.unescape(re.search(r"<title>(.*?)</title>", t0, re.S)[1]))), page=page, L=LL, **(extra or {})), d
NEW = {}
def main():
    chk = "--check" in sys.argv; mf = OUT / "manifest.json"; old = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}; dif = []; bad = []
    for p in sorted((ROOT / "articles").glob("*.html")) + sorted((ROOT / "articles/en").glob("*.html")):
        if p.name in SKIP: continue
        try: t, files, m, d = build(p, old)
        except Exception as e: bad.append(f"{p.name}: {e}"); NEW.update({k: v for k, v in old.items() if k == p.stem + ("-en" if p.parent.name == "en" else "")}); continue
        if not m: print("表も契約もない", p.name); continue
        NEW[d.name] = m; put = [(p, t)] + [(d / k, v) for k, v in files.items()]
        gone = [f for f in d.glob("*.csv") if f.name not in files] if d.exists() else []
        for f, x in put:
            if not f.exists() or f.read_text(encoding="utf-8") != x:
                dif.append(str(f.relative_to(ROOT)))
                if not chk: f.parent.mkdir(parents=True, exist_ok=True); f.write_text(x, encoding="utf-8")
        for f in gone:
            dif.append("消す " + str(f.relative_to(ROOT)))
            if not chk: f.unlink()
    if not chk:
        mf.parent.mkdir(parents=True, exist_ok=True); mf.write_text(json.dumps({k: {**v, "L": [list(x) for x in v["L"]]} for k, v in NEW.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
        r = ["# 記事ごとのデータ（CSV）", "", "記事を公開すると自動で作られます（[auto/kiji_csv.py](../../auto/kiji_csv.py)）。CC0 1.0。", "",
             "- `01.csv` から順に、記事の表とグラフです。文字は記事に書いたままで、「円に直した数字」の列だけ計算で足しています。",
             "- `keiyaku.csv` は、記事に関わる役所・会社の契約の一覧です。1件ごとに、役所の公表ページのURLが付いています。記事の時点のデータで、あとから増えた契約は入りません。",
             "- 表のもとの資料は、「行の中の出典」「表の出典」の列か、記事を見てください。", ""]
        for k, v in NEW.items(): r += [f"## [{v['title']}]({v['page']})", ""] + [f"- [{x}]({k + '/' + f if not f.startswith('../') else f[3:]}) — {n}行" for f, x, n in v["L"]] + [""]
        (OUT / "README.md").write_text("\n".join(r), encoding="utf-8")
    print("記事", len(NEW), "CSV", sum(1 for v in NEW.values() for x in v["L"] if not x[0].startswith("../")), "変わったもの", len(dif), dif[:5]); print("\n".join("だめ " + b for b in bad)); sys.exit(1 if bad or (chk and dif) else 0)
if __name__ == "__main__": main()
