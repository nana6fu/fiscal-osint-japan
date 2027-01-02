"""契約データの自動更新（毎週）。
公表ページを見に行く → ExcelかPDFを保存 → 1契約1行に整理 → 検算 → サイト用データを書き出す。
検算に引っかかった省庁・局は、前回のままにして、理由を auto/stop.txt に残す。ほかの省庁・局は更新する。
文章は決まった型だけで、解釈は書かない。数字を推測で補わない。
"""
import collections, csv, datetime, html, io, json, os, pathlib, re, sys, time, unicodedata, urllib.parse, urllib.request, warnings
import openpyxl, pdfplumber
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import seibi, bouei, honsho, kakusho
warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data/auto/raw"; STATE = ROOT / "data/auto/state.json"; JS = ROOT / "data/auto/contracts.js"
STOP = ROOT / "auto/stop.txt"
FIRST = (2026, 4)          # この月より前は集めない
ONLY = int(os.environ.get("FOJ_FY") or 0)   # 終わった年度を1回だけ集めるとき（例: FOJ_FY=2025）。ふだんは使わない
if ONLY:
    W = pathlib.Path(os.environ["FOJ_WORK"]); seibi.PAST = True; RAW = W / "raw"; STATE = W / "state.json"; JS = W / f"contracts_fy{ONLY}.js"; STOP = W / "stop.txt"; FIRST = (ONLY, 4)
JST = datetime.timezone(datetime.timedelta(hours=9))
SRC = {
  "daj": dict(name="デジタル庁", page="https://www.digital.go.jp/procurement/proper-public-procurement", top=15,
              link=r'href="([^"]+procurement_proper_public_procurement[^"]*\.xlsx)"', forms={"競争入札", "随意契約"},
              src="デジタル庁 公共調達適正化情報公表", nonum="契約金額の欄が「法定金額」「従量課金」などになっている", extra=""),
  "mof": dict(name="財務省", page="https://www.mof.go.jp/application-contact/procurement/approach/tekiseika/index.htm", top=12,
              link=r'href="([^"]*tekiseika20\d{4}-[1-4]\.xlsx?)"', forms={"競争入札", "随意契約", "競争入札・工事", "随意契約・工事"},
              src="財務省 公共調達の適正化に係る情報の公表", nonum="契約金額の欄に単価や料金だけが書かれている",
              extra="備考に予定の総額があるが、同じ総額が何行にも重ねて書かれているものがあるため、足していない。"),
  "ktr": dict(name="国土交通省 関東地方整備局", page="https://www.ktr.mlit.go.jp/nyuusatu/nyuusatu00002242.html", top=15,
              forms={"競争入札・業務", "随意契約・業務", "競争入札・工事", "随意契約・工事"},
              src="国土交通省 関東地方整備局 契約に係る情報の公表（工事・コンサル）", nonum="契約名に「単価契約」とあり、総額ではなく単価が書かれている", extra="",
              what="毎月公表している工事と、設計・測量・調査などの業務の契約一覧", scope="物品の購入や清掃などの役務は別の資料で公表されていて、ここには入れていない。ほかの局の分は、局ごとに分けて載せている。中国地方整備局と沖縄総合事務局の分は、まだ集計していない。契約したあとで変わった金額も別に公表されていて、反映していない。",
              fact="<strong>随意契約の理由</strong>：この一覧には書かれておらず、「随意契約結果及び契約の内容公表」という別の資料を見るように案内されている。",
              jv="法人番号でまとめた。共同体は法人番号がないため、公表資料の名前のまま1つとして数え、参加した会社には分けていない。"),
}
_k = SRC.pop("ktr"); SRC.update(seibi.SRC); SRC["ktr"] = _k
SRC = {k: SRC[k] for k in ("daj", "mof", "hkd", "thr", "ktr", "hrr", "cbr", "kkr", "skr", "qsr")}
SRC.update({k: bouei.conf(k) for k in ("mhkd", "mthk", "mnkt", "mskt", "mkkc", "mtok", "mcgs", "mkys", "mokn")})   # 画面に並べる順
SRC = {**{k: SRC[k] for k in ("daj", "mof")}, **{k: honsho.conf(k) for k in honsho.SRC}, **{k: v for k, v in SRC.items() if k not in ("daj", "mof")}}
SRC.update({k: kakusho.conf(k) for k in kakusho.SRC})
ORDER = ["cao", "kunai", "clb", "jftc", "npa", "cfa", "daj", "fukko", "soumu", "moj", "mofa", "mof", "mext", "mhlw", "maff", "meti", "mhon", "hkd", "thr", "ktr", "hrr", "cbr", "kkr", "skr", "qsr", "env", "naik", "atla", "mhkd", "mthk", "mnkt", "mskt", "mkkc", "mtok", "mcgs", "mkys", "mokn", "court"]   # 画面に並べる順（国の組織の並び順）
assert set(ORDER) == set(SRC); SRC = {k: SRC[k] for k in ORDER}
UA = {"User-Agent": "Mozilla/5.0 (compatible; FiscalOSINTJapan/1.0; +https://github.com/nana6fu/fiscal-osint-japan)"}
problems = []
SOFT = re.compile("落札率と金額が合わない|契約金額が予定価格より大きい|法人番号が13桁ではない|契約日がおかしい|契約日が読めない|契約が0件|そろっていない|2回載っている|いつもある一覧がない")
soft = []
def stop(msg): (soft if ONLY and SOFT.search(msg) else problems).append(msg)   # 終わった年度では、元の資料の書き誤りは印をつけて通す
N = lambda s: unicodedata.normalize("NFKC", str(s if s is not None else "")).strip()
one = lambda s: re.sub(r"\s+", " ", N(s))

LM = {}   # 役所のサーバーが返した、ファイルの更新日時
def get(url):
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@()~")
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as q: b = q.read(); LM[url] = q.headers.get("Last-Modified") or ""
            return b
        except Exception as e: err = e; time.sleep(8 * (i + 1))
    raise RuntimeError(f"{url} を取得できない: {err}")

def money(v):
    if isinstance(v, (int, float)): return float(v)
    m = re.fullmatch(r"[\\¥]?(\d+(?:\.\d+)?)円?", N(v).replace(",", "").replace(" ", ""))
    return float(m[1]) if m else None

def parse(blob, s, fname):
    """Excel 1つ → (年, 月, 様式, 行のリスト)"""
    wb = openpyxl.load_workbook(io.BytesIO(blob), data_only=True); vis = [w for w in wb if w.sheet_state == "visible"]
    if len(vis) != 1: raise ValueError(f"{fname}: シートが{len(vis)}枚ある")
    ws = vis[0]; rows = list(ws.iter_rows(min_row=1, max_row=min(ws.max_row, 5000), values_only=True))
    h = next((i for i, r in enumerate(rows[:15]) if any("契約金額" in N(c) for c in r)), None)
    if h is None: raise ValueError(f"{fname}: 見出しの行が見つからない")
    head = [N(c).replace("\n", "").replace(" ", "") for c in rows[h]]
    def col(*ks, need=True):
        i = next((i for i, c in enumerate(head) if any(k in c for k in ks)), None)
        if i is None and need: raise ValueError(f"{fname}: 「{ks[0]}」の列がない")
        return i
    c = dict(name=col("名称及び数量", "公共工事の名称"), date=col("締結した日"), party=col("相手方"), hojin=col("法人番号"),
             how=col("一般競争入札・", "随意契約による"), plan=col("予定価格"), amt=col("契約金額"), rate=col("落札率"), note=col("備考", need=False))
    kind = "随意契約" if "随意契約による" in head[c["how"]] else "競争入札"; works = "公共工事" in head[c["name"]]
    if s == "daj":
        m = re.search(r"令和(\d+|元)年\s*(\d+)月分", " ".join(N(x) for r in rows[:h] for x in r if x is not None))
        if not m: raise ValueError(f"{fname}: 何月分か読めない")
        ym = (2018 + (1 if m[1] == "元" else int(m[1])), int(m[2]))
    else:
        m = re.search(r"tekiseika(\d{4})(\d\d)-", fname); ym = (int(m[1]), int(m[2]))
    out = []
    for ln, r in enumerate(rows[h+1:], h + 2):
        g = lambda k: r[c[k]] if c[k] is not None and c[k] < len(r) else None
        if not one(g("party")) or not one(g("name")):
            if money(g("amt")) is not None: stop(f"{fname} {ln}行目: 金額があるのに、契約名か相手方がない")
            continue
        d = g("date")
        if isinstance(d, (int, float)): d = datetime.datetime(1899, 12, 30) + datetime.timedelta(days=d)
        d = d.strftime("%Y-%m-%d") if hasattr(d, "strftime") else one(d)
        rt = g("rate"); rt = float(rt) if isinstance(rt, (int, float)) else (float(one(rt)[:-1]) / 100 if re.fullmatch(r"[\d.]+%", one(rt)) else None)
        a = money(g("amt"))
        out.append(dict(src=s, y=ym[0], m=ym[1], kind=kind, works=works, name=one(g("name")), date=d, party=" / ".join(x.strip() for x in N(g("party")).split("\n") if x.strip()),
            hojin=re.sub(r"\D", "", N(g("hojin"))), plan=money(g("plan")), amount=a, raw="" if a is not None else one(g("amt")), rate=rt, note=one(g("note")), row=ln))
    return ym[0], ym[1], kind + ("・工事" if works else ""), out

fy = lambda y, m: y if m >= 4 else y - 1

KTR = ["公共工事の名称", "場所", "期間", "種別", "部局名称", "契約担当官等の氏名", "部局所在地", "契約締結日", "契約の相手方の商号又は名称", "契約の相手方の住所", "法人番号"]
def parse_ktr(blob, fname):
    """関東地方整備局のPDF 1つ。fname は「YYYYMM_様式.pdf」か「YYYYMM_工事|業務」。文字から数えた件数と表の行数が合うことも確かめる。"""
    m = re.match(r"(\d{4})(\d\d)_(?:.*・)?(工事|業務)", fname); y, mo, works = int(m[1]), int(m[2]), m[3] == "工事"
    f1 = lambda s: N(s).replace("\n", ""); out = []; kinds = set(); marks = 0
    with pdfplumber.open(io.BytesIO(blob)) as d:
        for p in d.pages:
            marks += len(re.findall(r"20\d\d/\d{1,2}/\d{1,2}", N(p.extract_text()))); kind = None
            for t in p.extract_tables():
                for r in t:
                    r = [f1(c) for c in r]
                    if len(r) != 17: raise ValueError(f"{fname}: 列の数が17ではない（{len(r)}）")
                    if "契約金額" in r:
                        if r[:11] != KTR: raise ValueError(f"{fname}: 見出しが変わった")
                        kind = "競争入札" if r[11].startswith("一般競争入札") and r[13:17] == ["予定価格", "契約金額", "落札率", "備考"] else "随意契約" if r[11].startswith("随意契約による") and r[12:15] == ["予定価格", "契約金額", "落札率"] and r[16] == "備考" else None
                        if not kind: raise ValueError(f"{fname}: 見出しが変わった")
                        kinds.add(kind); continue
                    if not kind: raise ValueError(f"{fname}: 見出しのないページがある")
                    if not r[0] and not r[7] and not r[8]: continue   # 様式の空の行
                    plan, amt, rate = r[13:16] if kind == "競争入札" else r[12:15]; w = f"{fname}「{r[0][:25]}」"
                    if not r[0] or not r[8]: stop(f"{w}: 契約名か相手方がない")
                    if works != ("工事" in r[3]): stop(f"{w}: 工事と業務の区分が合わない（{r[3]}）")
                    dm = re.fullmatch(r"(\d{4})/(\d{1,2})/(\d{1,2})", r[7])
                    if not dm or (int(dm[1]), int(dm[2])) != (y, mo): stop(f"{w}: 契約日が{y}年{mo}月ではない（{r[7]}）")
                    a, pl = money(amt), money(plan); rt = float(rate[:-1]) / 100 if re.fullmatch(r"[\d.]+%", rate) else None
                    if a is None or pl is None or rt is None: stop(f"{w}: 予定価格・契約金額・落札率のどれかが読めない（{plan}／{amt}／{rate}）")
                    elif a > pl or abs(a / pl - rt) > 0.0002: stop(f"{w}: 予定価格・契約金額・落札率が合わない（{plan}／{amt}／{rate}）")
                    unit = "単価契約" in r[0]
                    out.append(dict(src="ktr", y=y, m=mo, kind=kind, works=works, name=r[0], date=f"{y}-{mo:02d}-{int(dm[3]):02d}" if dm else r[7], party=r[8], hojin=re.sub(r"\D", "", r[10]),
                        plan=pl, amount=None if unit else a, raw=f"単価 {amt}円" if unit else "", rate=rt, note=r[16], row=len(out) + 1))
    if len(kinds) != 1: raise ValueError(f"{fname}: 競争入札か随意契約か読めない")
    if marks != len(out): stop(f"{fname}: 文字から数えた件数（{marks}）と、表の行数（{len(out)}）が合わない")
    return y, mo, kinds.pop() + ("・工事" if works else "・業務"), out

def links_ktr(page):
    t = re.search(r"令和\s*(\d+)年度\s*工事・コンサル", N(re.sub(r"<title>.*?</title>", "", page, flags=re.S)))
    if not t: raise ValueError("関東地方整備局: 何年度のページか読めない")
    Y = 2018 + int(t[1]); o = []
    for u, k, m in re.findall(r'href="([^"]+\.pdf)"[^>]*>\s*(工事|コンサル)\((\d+)月\)', N(page)):
        o.append((u, f"{Y if int(m) >= 4 else Y + 1}{int(m):02d}_{'工事' if k == '工事' else '業務'}"))
    return o
def fetch(s, S):
    """1つの省庁・局の公表ページに今あるファイルを、決まった名前で返す（差し替えられたら上書き）。"""
    seen = {}; urls = {}; now = datetime.datetime.now(JST)
    if S.get("seibi"):
        FYS = [ONLY] if ONLY else [fy(now.year, now.month)] + ([fy(now.year, now.month) - 1] if 4 <= now.month <= 7 and fy(now.year, now.month) > FIRST[0] else [])
        L = []
        for Y in FYS:
            try: L += [x for x in seibi.links(s, get, Y, FIRST) if x not in L]
            except RuntimeError:
                if len(FYS) == 1: raise   # 年度の変わり目は、新しい年度のページがまだ無いことがある
        for u, hint in L:
            b = get(u); time.sleep(.6); base = u.split("/")[-1]; k = f"{s}/" + seibi.slot(s, seibi.parse(b, s, base, hint, stop), hint, base, stop)
            if k in seen and seen[k] != b: stop(f"{k}: 同じ月・同じ区分のファイルが2つある（{urls[k]} と {u}）")
            seen[k] = b; urls[k] = u
        forms = S.get("need")
    elif S.get("bouei"):
        for u, n in bouei.links(s, get, FIRST):
            b = get(u); time.sleep(.6); k = f"{s}/{n}"; bouei.load(b, s, n, stop)
            if k in seen and seen[k] != b: stop(f"{k}: 同じ月・同じ様式のファイルが2つある（{urls[k]} と {u}）")
            seen[k] = b; urls[k] = u
        forms = None
    elif S.get("kakusho"):
        Y = ONLY or fy(now.year, now.month)
        for y in ([Y] if ONLY else [Y] + ([Y - 1] if 4 <= now.month <= 7 and Y > FIRST[0] else [])):
            try: L = kakusho.links(s, get, FIRST, y)
            except RuntimeError:
                if y == Y and 4 <= now.month <= 8 and Y > FIRST[0]: continue   # 新しい年度のページがまだ無い
                raise
            for u, n in L: seen[f"{s}/{n}"] = get(u); time.sleep(.6); kakusho.load(seen[f"{s}/{n}"], s, n, stop)
        if ONLY:
            for k, b in seen.items(): (RAW / s).mkdir(parents=True, exist_ok=True); (RAW / k).write_bytes(b)
        forms = None
    elif S.get("honsho"):
        for u, n in honsho.links(s, get, FIRST, now):
            try: b = get(u)
            except RuntimeError:
                if n.split(".")[0].endswith(("kouji_bid", "kouji_zuikei")): continue   # 公共工事は、契約がないとファイルも出ないことがある
                raise
            time.sleep(.6); seen[f"{s}/{n}"] = b
            if not b and "kouji_zuikei" in n: continue
            if ONLY: (RAW / s).mkdir(parents=True, exist_ok=True); (RAW / s / n).write_bytes(b)
            honsho.load(b, s, n, stop)
        forms = None
    else:
        page = get(S["page"]).decode("utf-8", "replace")
        links = links_ktr(page) if s == "ktr" else [(x, "") for x in dict.fromkeys(html.unescape(x) for x in re.findall(S["link"], page))]
        for l, hint in links:
            u = urllib.parse.urljoin(S["page"], l); base = u.split("/")[-1]
            m = re.search(r"tekiseika(\d{4})(\d\d)-", base)
            if m and (int(m[1]), int(m[2])) < FIRST: continue
            b = get(u); time.sleep(1)
            y, mo, form, _ = parse_ktr(b, hint) if s == "ktr" else parse(b, s, base)
            if (y, mo) < FIRST: continue
            key = f"{s}/{y}{mo:02d}_{form}.{'pdf' if s == 'ktr' else 'xlsx'}"
            if key in seen and seen[key] != b: stop(f"{key}: 同じ月・同じ様式のファイルが2つある（{urls[key]} と {u}）")
            seen[key] = b; urls[key] = u
        forms = S["forms"] if s == "ktr" else None
    if forms:   # 新しい月が一部の区分しか出ていないときは、そろうまで待つ
        last = max((k.split("/")[1][:6] for k in seen), default=""); part = [k for k in seen if k.startswith(f"{s}/{last}_")]
        if part and forms - {k.split("_", 1)[1].rsplit(".", 1)[0] for k in part} and not list((RAW / s).glob(f"{last}_*")):
            for k in part: del seen[k]; print("そろうまで待つ", k)
    if not seen: stop(f"{S['name']}: 公表ページにファイルが1つも見つからない（ページの作りが変わった可能性）")
    return seen

def load(files):
    R = []
    for key, b in sorted(kakusho.pick(files).items()):
        s, n = key.split("/")
        if not b and "kouji_zuikei" in n: continue   # 契約がなく、空のファイルが置かれている
        if SRC[s].get("seibi"): rows = seibi.parse(b, s, n, "工事" if "・工事" in n else "業務" if "・業務" in n else "", stop)
        elif SRC[s].get("kakusho"): rows = kakusho.load(b, s, n, stop)
        elif SRC[s].get("honsho"): rows = honsho.load(b, s, n, stop)
        elif SRC[s].get("bouei"): rows = bouei.load(b, s, n, stop)
        else: rows = (parse_ktr(b, n) if s == "ktr" else parse(b, s, f"tekiseika{n[:6]}-x" if s == "mof" else key))[3]
        for r in rows: r["file"] = key
        R += rows
    if ONLY:
        R = [r for r in R if fy(r["y"], r["m"]) == ONLY]
        for r in R:
            a, p, t = r["amount"], r["plan"], r["rate"]
            if a and p and t and abs(a / p - t) > 0.005: r["rate"] = None; r["note"] = (r["note"] + f" 公表資料の落札率{t*100:.1f}%は、金額と予定価格の割合に合わない").strip()
            if len(r["hojin"]) % 13: r["hojin"] = ""
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]): r["date"] = "日付は不明"
    return honsho.dedupe(R) if R and R[0]["src"] == "mhlw" else kakusho.dedupe(R) if R and R[0]["src"] in ("mext", "mhon") else R

def verify(R, files, old, only):
    today = datetime.datetime.now(JST).date()
    for s, S in SRC.items():
        if s != only: continue
        last = max(((r["y"], r["m"]) for r in R), default=FIRST)
        if not ONLY and s != "clb" and (today.year * 12 + today.month) - (last[0] * 12 + last[1]) > 5: stop(f"{S['name']}: {last[0]}年{last[1]}月分より後が半年近く出ていない（年度が変わって、公表ページの場所が変わった可能性）")
        if S.get("seibi"): seibi.verify(s, [k.split("/")[1] for k in files], R, stop); continue
        if S.get("bouei"): continue
        if S.get("kakusho"): kakusho.verify(s, [k.split("/")[1] for k in files], R, FIRST, stop); continue
        if S.get("honsho"): honsho.verify(s, [k.split("/")[1] for k in files], R, FIRST, stop); continue
        ms = sorted({(int(k.split("/")[1][:4]), int(k.split("/")[1][4:6])) for k in files if k.startswith(s + "/")})
        if not ms: continue
        exp = []; y, m = FIRST
        while (y, m) <= ms[-1]: exp.append((y, m)); y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        for x in exp:
            have = {k.split("_")[1].rsplit(".", 1)[0] for k in files if k.startswith(f"{s}/{x[0]}{x[1]:02d}_")}
            if have != S["forms"]: stop(f"{S['name']} {x[0]}年{x[1]}月分: 様式がそろっていない（{'・'.join(sorted(S['forms'] - have)) or '余分あり'}）")
            if not any(r["src"] == s and (r["y"], r["m"]) == x for r in R): stop(f"{S['name']} {x[0]}年{x[1]}月分: 契約が0件")
    for r in R:
        w = f"{SRC[r['src']]['name']} {r['y']}年{r['m']}月分 {r['row']}行目「{r['name'][:25]}」"
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]) or not (f"{fy(r['y'], r['m'])-1}-04-01" <= r["date"] <= str(today)): stop(f"{w}: 契約日がおかしい（{r['date']}）")
        if r["amount"] is not None:
            if (r["amount"] < 0 and "金額を減らす変更" not in r["note"]) or r["amount"] > (5e11 if only == "atla" else 2e11 if SRC[only].get("bouei") or SRC[only].get("honsho") or SRC[only].get("kakusho") else 5e10): stop(f"{w}: 契約金額が大きすぎるか、マイナス（{r['amount']:,.0f}円）")
            if r["plan"] and r["amount"] > r["plan"] * 1.001 and "公表資料のとおり" not in r["note"]: stop(f"{w}: 契約金額が予定価格より大きい")
            if r["plan"] and r["rate"] and abs(r["amount"] / r["plan"] - r["rate"]) > 0.005 and not SRC[only].get("seibi") and not SRC[only].get("kakusho") and "分担" not in r["note"]: stop(f"{w}: 落札率と金額が合わない")
        elif not r["raw"]: stop(f"{w}: 契約金額が空欄")
    # 前回より減っていないか（公表後の訂正はあり得るので、小さな変化は通して記録する）
    log = []
    for k, (n0, a0) in old.get("months", {}).items():
        s, ym = k.split(":")
        if s != only: continue
        X = [r for r in R if r["src"] == s and f"{r['y']}{r['m']:02d}" == ym]; n1 = len(X); a1 = round(sum(r["amount"] or 0 for r in X))
        if n1 < n0 * 0.8 or a1 < a0 * 0.7 or a1 > a0 * 1.5 + 1e9: stop(f"{SRC[s]['name']} {ym}: 公表済みの月の数字が大きく変わった（{n0}件→{n1}件、{a0/1e8:.2f}億→{a1/1e8:.2f}億円）")
        elif (n1, a1) != (n0, a0): log.append(f"{SRC[s]['name']}の{int(ym[:4])}年{int(ym[4:])}月分が、公表元の差し替えで変わった（{n0}件・{a0/1e8:,.2f}億円→{n1}件・{a1/1e8:,.2f}億円）")
    return log

CORP = re.compile(r"株式会社|有限会社|合同会社|法人|Inc|Limited|Corporation|組合")
def names(p):
    v = [x for x in p.split(" / ") if CORP.search(x) and not re.match(r"^(東京都|北海道|大阪府|京都府|.{2,3}県)", x)]
    return [x.strip().replace("<", "＜") for x in v] or [p.split(" / ")[0].strip().replace("<", "＜")]
def nobranch(s):
    """「五洋建設(株) 札幌支店」→「五洋建設(株)」。法人番号でまとめた会社の表示名から、支店の名前を外す"""
    B = r"[^\s・]*(?:支店|支社|営業所)$"
    return re.sub(r"^(.+(?:株式会社|\(株\)|\(有\)|有限会社))\s*" + B, r"\1", re.sub(r"^((?:株式会社|\(株\)|\(有\)|有限会社)[^\s]+)\s+" + B, r"\1", s)).strip()
oku = lambda v: f"{v/1e8:,.2f}"
def short(s): return re.sub(r"\s*一式$", "", re.sub(r"\s*\(賃貸借期間.*$", "", s)).replace('"', "”").replace("<", "＜")

def kakko(s):
    """「」で囲む契約名の中に「」があるとき、内側を『』にする（外務省の契約名は「…」業務委嘱、の形）"""
    return s.replace("「", "『").replace("」", "』")

def okno(h):
    """法人番号の検査数字が合うか（合わなければ、公表資料の書き誤り）"""
    return bool(re.fullmatch(r"\d{13}", h)) and int(h[0]) == 9 - sum(int(c) * (1 if i % 2 == 0 else 2) for i, c in enumerate(reversed(h[1:]))) % 9
SAME = {"9010601021385": "6010601062093"}   # NTTデータ：2023年7月の分社の前の番号（いまはNTTデータグループの番号）が書かれているもの
def nk(p):
    s = nobranch(names(p)[0]); s = re.sub(r"((?:株式会社|\(株\)|\(有\)|有限会社))\s*\S*(?:本部|事業部|支部)$", r"\1", s); s = re.sub(r"^((?:株式会社|\(株\))\S+)\s+\S*(?:本部|事業部|支部)$", r"\1", s)
    for a, b in (("(株)", "株式会社"), ("(有)", "有限会社"), ("(同)", "合同会社"), ("(一財)", "一般財団法人"), ("(一社)", "一般社団法人"), ("(公財)", "公益財団法人"), ("(公社)", "公益社団法人"), ("・", ""), ("髙", "高"), ("﨑", "崎")): s = s.replace(a, b)
    return re.sub(r"\s", "", s)
def resolve(R):
    """会社ごとにまとめるための番号 h2 を決める。番号のない行は、同じ名前の会社が1つだけで、同じ役所にも出てくるかいくつもの役所に出てくるときだけ、その会社の番号でまとめる"""
    at = collections.defaultdict(lambda: collections.defaultdict(set)); num = collections.Counter(); rep = collections.Counter()
    for r in R:
        h = r["hojin"]; r["h2"] = "" if r["jv"] or (len(h) == 13 and not okno(h)) else h
        if h in SAME and "データ" in r["party"] and "グループ" not in r["party"]: r["h2"] = SAME[h]
        if len(r["h2"]) == 13: at[nk(r["party"])][r["h2"]].add(r["src"]); num[nk(r["party"]), r["h2"]] += 1
    for r in R:
        if r["h2"] or r["jv"] or r["party"].startswith(("（", "個人（")): continue
        k = nk(r["party"]); c = at.get(k, {}); top = sorted(c, key=lambda h: -num[k, h])
        if top and (len(top) == 1 or (num[k, top[0]] >= 5 and sum(num[k, h] for h in top[1:]) <= 2)):   # ほかの番号が1〜2行だけのときは、多いほうを採る
            h, s = top[0], c[top[0]]
            if r["src"] in s or len(s) >= 3 or (len(s) == 2 and num[k, h] >= 10): r["h2"] = h; rep["まとめた"] += 1
    print("番号のない行のうち、同じ会社にまとめたもの", rep["まとめた"], "番号の書き誤り", sum(len(r["hojin"]) == 13 and not okno(r["hojin"]) for r in R))
def build(R, now, log, checked):
    cnt = collections.defaultdict(collections.Counter)
    JV = re.compile(r"共同企業体|共同体|JV|\(共\)")   # 共同体に代表1社の法人番号だけが書かれていても、その会社1社の契約として扱わない
    for r in R:
        r["jv"] = r["jv0"] if "jv0" in r else r["src"] not in ("daj", "mof") and bool(JV.search(r["party"]))
    resolve(R)
    for r in R:
        if r["jv"]: continue
        if len(r["h2"]) == 13: cnt[r["h2"]][re.sub(r"(?<=[^\x00-\x7f])\s+(?=[^\x00-\x7f])", "", nobranch(names(r["party"])[0]))] += 1
    best = {h: c.most_common(1)[0][0] for h, c in cnt.items()}
    def label(r):
        h, n = r["h2"], names(r["party"])
        if r["jv"]: return r["party"].replace("<", "＜")
        if "koji" in r: return best[h] if len(h) == 13 else r["party"]
        if len(h) == 13: return best[h]
        if len(h) >= 26 and len(h) % 13 == 0:
            ids = [h[i:i+13] for i in range(0, len(h), 13)]; return "・".join(best.get(i, n[j] if j < len(n) else i) for j, i in enumerate(ids)) + "（共同）"
        return n[0]
    years = {}; sources = {}
    for Y in sorted({fy(r["y"], r["m"]) for r in R}):
        L = []
        for s, S in SRC.items():
            X = [r for r in R if r["src"] == s and fy(r["y"], r["m"]) == Y]
            if not X: continue
            key = f"{s}_auto"; sources[key] = dict(label="📄 " + S["src"], url=S["page"])
            ms = sorted({(r["y"], r["m"]) for r in X}); full = len(ms) == 12
            if ONLY and s in ("clb", "fukko"): full = True; ms = sorted({(Y, 4), (Y + 1, 3), *ms})   # 1年分の一覧だが、契約のない月がある
            span = f"{ms[0][0]}年{ms[0][1]}月分" if len(ms) == 1 else (f"{ms[0][0]}年{ms[0][1]}〜{ms[-1][1]}月分" if ms[0][0] == ms[-1][0] else f"{ms[0][0]}年{ms[0][1]}月〜{ms[-1][0]}年{ms[-1][1]}月分")
            A = [r for r in X if r["amount"] is not None]; T = sum(r["amount"] for r in A); no = len(X) - len(A)
            K = {k: [r for r in X if r["kind"] == k] for k in ("競争入札", "随意契約")}; KS = {k: sum(r["amount"] or 0 for r in v) for k, v in K.items()}
            if abs(sum(KS.values()) - T) > 1: stop(f"{S['name']}: 方式別の合計が総額と合わない")
            works = sum(r["works"] for r in X); a1 = sum(r["date"] == f"{Y}-04-01" for r in X)
            G = collections.defaultdict(list)
            for r in A:
                if not r["party"].startswith(("（", "個人（")): G[r["party"] if r["jv"] else r["h2"] or nk(r["party"])].append(r)   # 相手が分からない契約は、会社の表に入れない
            big = sorted(A, key=lambda r: -r["amount"])[:5]
            npub = sum(r["amount"] is None and not r["raw"].startswith("単価契約") for r in X) if S.get("bouei") else 0
            F = [f"<strong>令和{Y-2018}年度（{span}）：{len(X):,}件</strong>。" + (f"うち金額の分かる{len(A):,}件の合計は" if no else "合計は") + f"<strong>{oku(T)}億円</strong>。" + ("1年分がそろった数字。" if full else "まだ年度の途中の数字。") + ("、".join(([f"{S['nonum']}契約{no-npub}件"] if no - npub else []) + ([f"金額が公表されていない契約{npub}件"] if npub else [])) + f"は、合計に入れていない。{S['extra']}" if no else "") + ("" if full else S.get("late", "")),
                 "<strong>契約の方法</strong>：" + "、".join(f"{k}{len(v):,}件（" + (f"金額の分かる{sum(r['amount'] is not None for r in v):,}件で" if any(r["amount"] is None for r in v) else "") + f"{oku(KS[k])}億円）" for k, v in K.items()) + "。" + (f"全体の内訳は、工事が{works:,}件、設計・測量・調査などの業務が{len(X)-works:,}件。" if s == "ktr" or S.get("seibi") else f"全体の内訳は、公共工事の一覧に載っているものが{works:,}件（設計・測量・調査などの業務を含む）、物品・役務の一覧に載っているものが{len(X)-works:,}件。" if S.get("bouei") else f"全体のうち公共工事は{works:,}件。" if works else ""),
                 f"<strong>4月1日付の契約が{a1:,}件</strong>。" + ("年度の初日に集まっている。" if a1 >= len(X) * 0.25 else "") + "月ごとの金額には大きな差がある。",
                 "<strong>金額の大きい契約</strong>：" + "、".join(f"{label(r)}「{kakko(short(r['name']))}」{oku(r['amount'])}億円（{r['kind']}）" for r in big) + "。"]
            if S.get("fact"): F.insert(2, S["fact"])
            if S.get("bouei"):
                E = [r for r in X if re.search("賃貸借契約|不動産売買契約", r["name"]) and not r["koji"] and r["kind"] == "随意契約"]; EA = [r for r in E if r["amount"] is not None]; hid = sum(r["party"] == "（相手は公表資料で非公開）" for r in X)
                if E: F.insert(2, f"<strong>土地や建物を借りる・買う契約</strong>：{len(E):,}件" + (f"。金額の分かる{len(EA):,}件で{oku(sum(r['amount'] for r in EA))}億円" if EA else "。金額はどれも公表されていない") + "。基地・演習場・宿舎・募集案内所などの契約で、上の随意契約に含まれる。")
                if hid: F.insert(3, f"<strong>相手が伏せられている契約</strong>：{hid:,}件。公表資料に「情報公開法に基づき記載しない」と書かれている。下の受注先の表には入れていない。")
            H = []
            for _, v in sorted(G.items(), key=lambda t: -sum(r["amount"] for r in t[1]))[:S["top"]]:
                v.sort(key=lambda r: -r["amount"]); k = sum(r["kind"] == "競争入札" for r in v)
                H.append(dict(name=label(v[0]), region=f"{len(v)}件（競争{k}・随意{len(v)-k}）", gyomu="・".join(f"{short(r['name'])}（{oku(r['amount'])}億円）" for r in v[:2]) + ("ほか" if len(v) > 2 else ""), amount_oku=round(sum(r["amount"] for r in v)/1e8, 2)))
            M = []
            for y, m in ms:
                Z = [r for r in X if (r["y"], r["m"]) == (y, m)]
                M.append(dict(label=f"{y}年{m}月", n=len(Z), oku=round(sum(r["amount"] or 0 for r in Z)/1e8, 2), comp=round(sum(r["amount"] or 0 for r in Z if r["kind"] == "競争入札")/1e8, 2), zuii=round(sum(r["amount"] or 0 for r in Z if r["kind"] == "随意契約")/1e8, 2)))
            L.append(dict(id=s, name=S["name"], checked=checked.get(s, ""), alert=False, tag=span + ("" if full else "・途中経過"), total=[round(T/1e8, 2), f"金額の分かる契約の合計（{'1年分' if full else str(ms[0][1])+'〜'+str(ms[-1][1])+'月公表分' if len(ms)>1 else str(ms[0][1])+'月公表分'}）"],
                note=f"{S['name']}が{S.get('what', '毎月公表している契約の一覧')}（{span}）を、このサイトで1件ずつ集計した。金額は公表資料の「{S.get('col', '契約金額')}」のとおりで、複数年の契約では、全期間の額が書かれていることがある。この期間に支払った額ではない。金額は四捨五入しているので、内訳を足しても合計とわずかに違うことがある。随意契約は競争入札によらない契約で、それだけで問題があることを意味しない。" + S.get("scope", "") + ("" if full else "年度の途中なので、ほかの年度の合計とは比べられない。"),
                primary_facts=[dict(text=t, src=key) for t in F], houjin=H,
                houjin_note=f"金額の大きい{len(H)}社・団体だけを表示。出典：{S['name']}の公表資料（{span}）。" + S.get("jv", "法人番号でまとめ、番号のない契約は同じ名前の会社に合わせた。共同で受けた契約は法人別に分けず「共同」とした。"), months=M,
                accounts=[dict(name=k, amount_oku=round(KS[k]/1e8, 2), alert=False, note=f"{span}。{len(v):,}件。うち合計に入れたのは{sum(r['amount'] is not None for r in v):,}件。", contract=k, src_key=key, src_url=S["page"]) for k, v in K.items()]))
        years[str(Y)] = L
    js = "/* 自動更新で作られるファイル。手で直さない。 */\nwindow.FOJ_AUTO=" + json.dumps(dict(checked=now.strftime("%Y年%-m月%-d日"), log=log[-12:], sources=sources, years=years), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n"
    csvs = {}
    for Y in years:
        f = io.StringIO(); w = csv.writer(f, lineterminator="\n")
        w.writerow(["省庁", "公表月分", "区分", "公共工事", "契約名", "契約日", "相手方", "法人番号", "予定価格_円", "契約金額_円", "契約金額_数字以外の記載", "落札率", "備考", "出典ページ", "元の行"])
        for r in R:
            if str(fy(r["y"], r["m"])) == Y: w.writerow([SRC[r["src"]]["name"], f"{r['y']}-{r['m']:02d}", r["kind"], "○" if r["works"] else "", r["name"], r["date"], label(r), " ".join(re.findall(".{13}", r["hojin"])), r["plan"] or "", "" if r["amount"] is None else r["amount"], r["raw"], r["rate"] if r["rate"] is not None else "", r["note"], SRC[r["src"]]["page"], r["row"]])
        csvs[Y] = "\ufeff" + f.getvalue()
    return js, csvs, entry(R, years, label, now)

def entry(R, years, label, now):
    """入口のページ（index.html）用。top.js＝最初の画面の数字、search_fyYYYY.js＝検索用の全契約"""
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = {}; top = {}
    for Y, L in years.items():
        X = [r for r in R if str(fy(r["y"], r["m"])) == Y]; ids = [m["id"] for m in L]; cos = {}; rows = []
        for r in X:
            hid = r["party"].startswith(("（", "個人（")); key = r["party"][:2] if hid else r["party"] if r["jv"] else r["h2"] or nk(r["party"])
            if key not in cos: cos[key] = [len(cos), ("（個人。名前は載せていません）" if r["party"].startswith("個人") else "（相手は公表資料に書かれていない）") if hid else label(r), key if re.fullmatch(r"\d{13}", key) else "", 1 if r["jv"] or len(r["h2"]) > 13 else 0]
            rows.append([ids.index(r["src"]), cos[key][0], r["name"], r["date"], None if r["amount"] is None else round(r["amount"]), 1 if r["kind"] == "随意契約" else 0, 1 if r["works"] else 0, round(r["rate"] * 100, 1) if r["rate"] else None, r["raw"], f"{r['y']}-{r['m']:02d}"])
        rows.sort(key=lambda x: -(x[4] or 0))
        offs = [dict(id=m["id"], name=m["name"], oku=m["total"][0], n=sum(x["n"] for x in m["months"]), page=SRC[m["id"]]["page"], last=m["months"][-1]["label"], first=m["months"][0]["label"], nm=len(m["months"]), checked=m["checked"]) for m in L]
        out[f"search_fy{Y}.js"] = f"window.FOJ_S=window.FOJ_S||{{}};FOJ_S[{Y}]=" + dump(dict(co=[c[1:] for c in cos.values()], r=rows)) + ";\n"
        ym = sorted({(r["y"], r["m"]) for r in X}); A = [r for r in X if r["amount"] is not None]; finds = []
        if A:
            b = max(A, key=lambda r: r["amount"]); finds.append(dict(t="いちばん金額の大きい契約", oku=round(b["amount"]/1e8, 2), d=f"{SRC[b['src']]['name']}「{kakko(short(b['name']))}」（{b['kind']}）", q=short(b["name"])))
        E = [r for r in A if r["src"] == "mokn" and re.search("土地.*賃貸借契約", r["name"])]
        if E: finds.append(dict(t="沖縄の基地などの土地を借りる契約", oku=round(sum(r["amount"] for r in E)/1e8, 2), d=f"沖縄防衛局が公表した「土地」の賃貸借契約のうち、金額の分かる{len(E):,}件の合計", q="賃貸借契約 沖縄防衛局 土地"))
        a1 = sum(r["date"] == f"{Y}-04-01" for r in X)
        if a1: finds.append(dict(t="4月1日の1日だけで結ばれた契約", n=a1, d=f"全{len(X):,}件の{a1/len(X)*100:.0f}%。年度の初日に契約を結ぶものが多い", q=f"{Y}-04-01"))
        top[Y] = dict(n=len(X), oku=round(sum(r["amount"] for r in A)/1e8, 2), nn=len(X) - len(A), span=[f"{ym[0][0]}年{ym[0][1]}月", f"{ym[-1][0]}年{ym[-1][1]}月"], co=sum(1 for k, c in cos.items() if not c[1].startswith("（") and not c[3]), offices=offs, finds=finds)
        if sum(x["n"] for x in offs) != len(X) or len(rows) != len(X) or abs(sum(x["oku"] for x in offs) - top[Y]["oku"]) > 0.2: stop(f"入口用のデータの件数か合計が合わない（{Y}年度）")
    for Y in top: out[f"top_fy{Y}.js"] = "/* 自動更新で作られるファイル。手で直さない。 */\nwindow.FOJ_TOP=window.FOJ_TOP||{years:{}};FOJ_TOP.years[" + Y + "]=" + dump(dict(top[Y], checked=now.strftime("%Y年%-m月%-d日"))) + ";\n"
    return out

def main():
    now = datetime.datetime.now(JST); STOP.unlink(missing_ok=True); off = "--offline" in sys.argv; today = now.strftime("%Y年%-m月%-d日")
    old = json.loads(STATE.read_text()) if STATE.exists() else {}; checked = old.get("sources", {}); log = old.get("log", []); R = []; held = []; save = {}
    for s, S in SRC.items():
        if os.environ.get("FOJ_SRC") and s not in os.environ["FOJ_SRC"].split(","): off_s = True
        else: off_s = off
        man = kakusho.MANUAL.get(s); off_s = off_s or bool(man)
        before = {f"{s}/{p.name}": p.read_bytes() for p in (RAW / s).glob("*") if p.suffix in (".xlsx", ".xls", ".pdf")}; problems.clear(); rows = lg = None; new = {}
        try:
            new = {} if off_s else fetch(s, S)
            files = {**before, **new}
            if files and not problems: rows = load(files); lg = verify(rows, files, old, s)
        except Exception as e: stop(f"{S['name']}: {type(e).__name__}: {e}")
        if ONLY and new: save.update(new)
        if problems:   # この省庁・局だけ前回のままにする
            q = re.match(r"(\d+)年(\d+)月(\d+)日", checked.get(s, "")); days = (now.date() - datetime.date(*map(int, q.groups()))).days if q else 99
            if not ONLY and days < 10 and all("を取得できない" in p for p in problems): print(S["name"], "のサイトに一時的につながらない。前回のまま（次の回に取り直す）")   # 10日続いたら知らせる
            else: held.append((S["name"], list(problems)))
            problems.clear(); rows = load(before) if before else []; problems.clear()
        else:
            log = log + [f"{now:%Y-%m-%d} {x}" for x in lg or []]
            if man: checked[s] = man
            elif not off: checked[s] = today
            save.update({k: b for k, b in new.items() if before.get(k) != b})
        R += rows or []; print(S["name"], len(rows or []), "件", "前回のまま" if held and held[-1][0] == S["name"] else "")
    problems.clear(); js, csvs, ent = build(R, now, log, checked)
    if problems or not R: held.append(("全体", list(problems) or ["契約が0件"]))
    if held:
        STOP.write_text("\n".join(f"### {n}\n" + "\n".join("- " + p for p in ps[:12]) for n, ps in held) + "\n"); print("止めたもの\n" + STOP.read_text())
        if held[-1][0] == "全体": sys.exit(1)
    for k, b in save.items(): p = RAW / k; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b); print("保存", k)
    JS.write_text(js, encoding="utf-8")
    for k, x in ent.items(): ((W if ONLY else ROOT / "data/auto") / k).write_text(x, encoding="utf-8")
    for Y, t in csvs.items(): ((W if ONLY else ROOT / "datasets") / f"contracts_fy{Y}.csv").write_text(t, encoding="utf-8")
    mon = collections.defaultdict(lambda: [0, 0])
    for r in R: v = mon[f"{r['src']}:{r['y']}{r['m']:02d}"]; v[0] += 1; v[1] += r["amount"] or 0
    if ONLY: (W / "soft.txt").write_text("\n".join(soft), encoding="utf-8")
    STATE.write_text(json.dumps(dict(checked=now.isoformat(timespec="seconds"), sources=checked, months={k: [a, round(b)] for k, (a, b) in sorted(mon.items())}, log=log[-50:]), ensure_ascii=False, indent=1) + "\n")
    if not ONLY and LM:   # 資料のファイルごとの更新日時を控える（公表日を知る手がかり。同じファイルの日時が変わったら書き足す）
        p = ROOT / "data/auto/file_dates.json"; D = json.loads(p.read_text()) if p.exists() else {}
        for u, t in LM.items():
            if t and re.search(r"\.(xlsx?|pdf|csv|zip)($|\?)", u, re.I) and (not D.get(u) or D[u][-1][0] != t): D.setdefault(u, []).append([t, now.strftime("%Y-%m-%d")])
        p.write_text(json.dumps(D, ensure_ascii=False, indent=0, sort_keys=True) + "\n")
    print("完了", len(R), "件", oku(sum(r["amount"] or 0 for r in R)), "億円")
if __name__ == "__main__": main()
