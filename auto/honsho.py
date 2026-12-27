"""厚労・総務・農水・経産（本省）の「公共調達の適正化」公表ファイル（ExcelかPDF）を読む。
列は見出しの言葉で探す。何年何月分かは、総務・農水はページの「令和○年○月分」、経産はシートの名前、厚労は契約日で決める。推測で埋めない。"""
import datetime, io, re, unicodedata, urllib.parse, html, warnings
import openpyxl, pdfplumber
warnings.filterwarnings("ignore")
N = lambda s: unicodedata.normalize("NFKC", str(s if s is not None else "")).replace("\u3000", " ").strip()
J = lambda s: re.sub(r"\s+", "", N(s))
O = lambda s: re.sub(r"\s+", " ", N(s))
SRC = {
  "mhlw": ("厚生労働省", "https://www.mhlw.go.jp/sinsei/chotatu/zuii/26honsyo.html"),
  "soumu": ("総務省", "https://www.soumu.go.jp/menu_sinsei/cyoutatsu/koukyouchoutatsu.html"),
  "maff": ("農林水産省", "https://www.maff.go.jp/j/supply/kouhyo/keiyaku/ippan/index.html"),
  "meti": ("経済産業省", "https://www.meti.go.jp/information_2/publicoffer/R_00_bid_news_list.html"),
}
SC = {"mhlw": "本省の分（一般会計と、年金・労働保険の特別会計など）。地方の労働局や検疫所などの分は別に公表されていて、ここには入れていない。複数の会計でお金を出し合う契約で、同じ名前・相手・金額のものが2つの一覧に載っているときは、1件として1回だけ足した。月は契約日で分けた。",
      "soumu": "大臣官房会計課が公表した本省の分。地方の総合通信局の分や、統計局などの分は別に公表されていて、ここには入れていない。",
      "maff": "一般会計で本省が公表した分（林野庁・水産庁などを含む）。食料安定供給特別会計、国有林野、地方農政局などの分は別に公表されていて、ここには入れていない。",
      "meti": "本省の物品役務・委託・公共工事の一覧の分。資源エネルギー庁などほかの部局の契約は、この一覧に載っているものだけを入れた。予定価格と落札率は、この一覧では公表されていない。"}
def conf(k):
    n, p = SRC[k]
    return dict(name=n, page=p, src=f"{n} 公共調達の適正化に係る情報の公表", top=15, honsho=True, extra="", what="公表している契約の一覧", scope=SC[k],
        nonum="契約金額の欄に単価だけが書かれている、または総額が書かれていない", jv="法人番号でまとめた。共同体（コンソーシアムなど）は、公表資料の名前のまま1つとして数え、参加した会社には分けていない。")
FORM = {"k": "競争入札", "z": "随意契約"}
PREF = r"(?:北海道|東京都|京都府|大阪府|(?:神奈川|和歌山|鹿児島|[一-龥]{2})県)"
ADDR = re.compile(PREF + r"[^\n]{0,14}?[市区郡町村]|(?:千代田|中央|港|新宿|文京|台東|墨田|江東|品川|目黒|大田|世田谷|渋谷|中野|杉並|豊島|北|荒川|板橋|練馬|足立|葛飾|江戸川)区[^\s]{1,14}[\d一二三四五六七八九十]|(?:横浜|川崎|名古屋|大阪|京都|神戸|福岡|札幌|仙台|広島|さいたま|千葉|つくば)市|(?<=[^\s])(?:(?![道都府県])[一-龥]){2,4}市[一-龥]{1,6}[\d一二三四五六七八九十]|アメリカ合衆国")
def money(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool): return float(v)
    m = re.fullmatch(r"[\\¥]?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)円?(?:\(税込\))?", J(v)); return float(m[1].replace(",", "")) if m else None
def rate(v):
    if isinstance(v, (int, float)): return float(v) if v <= 1.5 else float(v) / 100
    m = re.fullmatch(r"([\d.]+)%", J(v)); return float(m[1]) / 100 if m else None
def day(v):
    if isinstance(v, (int, float)) and 40000 < v < 60000: v = datetime.datetime(1899, 12, 30) + datetime.timedelta(days=int(v))
    if hasattr(v, "strftime"): return v.strftime("%Y-%m-%d")
    t = J(v); m = re.match(r"(?:令和|R)(\d+|元)[年.](\d+)[月.](\d+)", t) or re.match(r"(20\d\d)[年/.-](\d+)[月/.-](\d+)", t)
    if not m: return t
    y = 1 if m[1] == "元" else int(m[1]); return f"{y if y > 2000 else 2018 + y}-{int(m[2]):02d}-{int(m[3]):02d}"
CORP = r"株式会社|有限会社|合同会社|法人|\(株\)|\(有\)|\(同\)|\(一財\)|\(一社\)|\(公財\)|\(公社\)|\(独\)|組合|機構|協会|大学"
def cut(x):
    """住所が始まる位置（会社名の部分が2文字以上あるところ）。なければ None"""
    i = 0
    while True:
        m = ADDR.search(x, i)
        if not m: return None
        if len(re.sub(r"\([^)]*\)|\s", "", x[:m.start()])) >= 2: return m.start()
        i = m.start() + 1
def party(v, pdf):
    """「会社名＋住所（＋法人番号）」から会社名だけを取り出す"""
    t = N(v); h = re.search(r"法人番号[:： ]*(\d{13})(?!\d)", t.replace("\n", " ")); t = re.sub(r"\(?法人番号[:： ]*[\d\s]*\)?", "\n", t)
    L = [re.sub(r"\s+", " ", x).strip() for x in t.split("\n") if x.strip()]
    if pdf: L = ["".join(L)]
    out = []
    for x in L:
        m = ADDR.search(x)
        if m and m.start() == 0 and out: break
        k = cut(x)
        if k: out.append(x[:k]); break
        if re.match(r"(?:代表取締役|代表理事|理事長|会長|代表者|代表社員|〒)", x) and out: break
        out.append(x)
    s = " ".join(out).strip(" ・、,"); k = cut(s); s = s[:k].strip() if k else s; s = re.sub(r"\s*(?:代表取締役|代表理事|理事長|代表社員|取締役社長|会長)\s*[^\s]{0,8}(?:\s[^\s]{1,4})?$", "", s)
    s = re.sub(r"^([A-Za-z].*?(?:Ltd\.?|INC\.?|Inc\.?|LLC|L\.L\.C\.|Pvt\.?(?! Ltd)))[\s,\d].*$", r"\1", s); s = re.sub(r"\s*駐日代表.*$", "", s)
    return (s or O(v))[:120], h[1] if h else ""
def many(v, nums):
    """相手が2つ以上書かれている契約の名前の並び。1つだけなら空"""
    L = [re.sub(r"^\d(?=[^\d\s])", "", re.sub(r"\s+", " ", x).strip()) if re.match(r"\s*\d[^\d\s]", x) else re.sub(r"\s+", " ", x).strip() for x in N(v).split("\n")]
    order = sum(bool(re.match(r"\s*\d[^\d\s年月]", x) and re.search(CORP, x)) for x in N(v).split("\n"))
    if len(nums) < 2 and order < 2: return ""
    L = [x[:cut(x) or None].strip() for x in L if re.search(CORP + "|法律事務所", x) and not x.startswith("法人番号") and not (ADDR.match(x))]
    return "・".join(dict.fromkeys(L)) if len(L) > 1 else ""
def person(p, h):
    """法人番号がなく、会社や団体の言葉もない「姓 名」だけの相手は、個人とみなす"""
    return not h and not re.search(CORP + r"|事務所|会|所|社|院|館|店|園|省|庁|局|学|研究|センター|グループ|[市区町村県]$", p) and bool(re.fullmatch(r"(?=.*[一-龥])[一-龥々ぁ-んァ-ヶ]{1,4}\s?[一-龥々ぁ-んァ-ヶー]{1,4}|[ァ-ヶー]+(?:・[ァ-ヶー]+)+", p))
def grids(blob, fname):
    """(見出し, 行番号つきの行, シート名, PDFか) を順に返す"""
    if fname.endswith(".pdf"):
        rows = []
        with pdfplumber.open(io.BytesIO(blob)) as d:
            for i, p in enumerate(d.pages):
                for t in p.extract_tables(): rows += [(i + 1, r) for r in t]
        yield rows, "", True; return
    if blob[:4] == b"\xd0\xcf\x11\xe0":   # 古い形式のExcel（.xls）
        import xlrd
        for w in xlrd.open_workbook(file_contents=blob).sheets():
            if w.visibility == 0: yield [(i + 1, w.row_values(i)[:24]) for i in range(min(w.nrows, 3000))], w.name, False
        return
    for w in openpyxl.load_workbook(io.BytesIO(blob), data_only=True):
        if w.sheet_state != "visible": continue
        yield [(i, r) for i, r in enumerate(w.iter_rows(max_row=min(w.max_row, 3000), max_col=24, values_only=True), 1) if not w.row_dimensions[i].hidden], w.title, False
def load(blob, s, fname, stop):
    out = []; seen = False; bad = 0
    for rows, title, pdf in grids(blob, fname):
        c = None; heads = 0; got = len(out); prev = []
        for ln, r in rows:
            H = [J(x) for x in r]
            if any(x.startswith("契約金額") for x in H) and not any("相手方" in x for x in H) and any("相手方" in x for x in prev): H = [a + b for a, b in zip(prev, H)]   # 見出しが2段に分かれている様式
            prev = H
            if any(x.startswith("契約金額") for x in H) and any("相手方" in x for x in H):
                f = lambda *k: next((i for i, x in enumerate(H) if any(y in x for y in k)), None)
                c = dict(name=f("の名称及び数量", "公共工事の名称"), date=f("締結した日"), party=f("相手方の商号", "相手方"), hojin=next((i for i, x in enumerate(H) if x.endswith("法人番号")), None),
                         plan=f("予定価格"), amt=next(i for i, x in enumerate(H) if x.startswith("契約金額")), rate=f("落札率"), note=next((i for i, x in enumerate(H) if x.startswith("備考")), None),
                         kind="随意契約" if any("随意契約によ" in x for x in H) else "競争入札", works=any("公共工事の名称" in x for x in H)); heads += 1; seen = True
                if None in (c["name"], c["date"], c["party"]): raise ValueError(f"{fname}: 列が見つからない")
                continue
            if c is None: continue
            g = lambda k: r[c[k]] if c[k] is not None and c[k] < len(r) else None
            nm, d, a = O(J(g("name")) if pdf else g("name")), day(g("date")), g("amt")
            if re.match(r"(?:該当(?:なし|案件なし|する契約)|以下余白|※|\(注)", J(nm)) or "公益法人の区分" in "".join(H): continue
            if J(a) == "(円)" or (not J(d) and not J(g("party")) and not re.search(r"\d", J(a))): d = a = ""
            if not J(d) and not J(a):
                if pdf and out and len(out) > got and any(H) and nm: out[-1]["name"] += J(nm)   # PDFでページをまたいだ行の続き
                continue
            w = f"{fname} {title} {ln}{'ページ' if pdf else '行目'}「{nm[:20]}」"
            if not nm and J(g("party")) and money(a) is not None: nm = "（契約名が公表資料で空欄）"
            if not nm or not J(g("party")): stop(f"{w}: 契約名か相手方がない"); continue
            p, h = party(g("party"), pdf); hz = re.sub(r"\D", "", N(g("hojin"))) if c["hojin"] is not None else ""
            mul = many(g("party"), set(re.findall(r"\d{13}", hz)) if len(hz) % 13 == 0 else {1, 2} if len(hz) > 13 else set())
            if mul: p, h, hz = mul[:160], "", ""
            h = h or (hz if len(hz) == 13 else ""); note = O(g("note")); t = J(a); pl = money(g("plan")); rt = rate(g("rate")); am = money(a); raw = ""
            m = re.search(r"変更後>?.*?([\d,]{5,})円?$", t.replace("＞", ">"))
            if am is None and m:
                am = float(m[1].replace(",", "")); note = f"変更後の金額。{note}"; q = re.search(r"変更後>?.*?([\d,]{5,})円?$", J(g("plan"))); pl = float(q[1].replace(",", "")) if q else None; rt = None
            if am is None and len(re.findall(r"\d{1,3}(?:,\d{3})+", N(a))) > 1 and not m: raw = "と".join(x + "円" for x in re.findall(r"\d{1,3}(?:,\d{3})+", N(a))) + "（分担して払う契約）"
            if am is not None and pl and rt and abs(am / pl - rt) > 0.005: bad += 1; note = (note.strip("- ") + f" 公表資料の落札率{rt*100:.1f}%は、金額と予定価格の割合に合わない").strip(); rt = None
            unit = re.search("単価", nm + note)
            if am is not None and am < 100000 and unit: raw = f"単価 {O(a)}円"; am = None
            if am is None and not raw:
                raw = O(a) or "記載なし"; raw = {"-": "公表資料に記載なし", "―": "公表資料に記載なし", "－": "公表資料に記載なし", "ー": "公表資料に記載なし"}.get(raw, raw)
                q = re.search(r"予定調達総額[:：]?\s*[\d,]+円", note); raw += f"（{q[0]}）" if q and q[0] not in raw else ""
            if am is None: rt = None if not isinstance(rt, float) else rt
            ym = re.match(r"(\d{4})(\d\d)_", fname); fyr = re.match(r"r(\d+)_", fname)
            if ym: y, mo = int(ym[1]), int(ym[2])
            elif s == "meti":
                q = re.match(r"(\d\d)月", J(title))
                if not q: raise ValueError(f"{fname}: シート「{title}」が何月分か読めない")
                mo = int(q[1]); y = 2018 + int(fyr[1]) + (mo < 4)
            else:
                Y = 2018 + int(fyr[1]); q = re.match(r"(\d{4})-(\d\d)-", d)
                if not q: stop(f"{w}: 契約日が読めない（{d}）"); continue
                y, mo = int(q[1]), int(q[2])
                if (y, mo) < (Y, 4):   # 前の年度に結んだ契約の変更。変更した月で数える
                    q = re.search(r"令和\s*(\d+)\s*年\s*(\d+)\s*月", note); y, mo = (2018 + int(q[1]), int(q[2])) if q else (Y, 4)
            jv = bool(mul) or bool(re.search("コンソーシアム|共同体|共同企業体|共同事業体|JV", p))
            if person(p, h):
                for x in p.split() + [J(p)]:
                    if len(x) > 1: nm = nm.replace(f"({x})", "").replace(x, "○○")
                p = "個人（名前は載せていません）"; jv = False
            out.append(dict(src=s, y=y, m=mo, kind=c["kind"], works=c["works"], name=nm, date=d, party=p, hojin=h, plan=pl, amount=am, raw=raw, rate=rt, note=note, row=ln, jv0=jv, acc=fname.split(".")[0]))
    if bad > max(3, len(out) * 0.03): stop(f"{fname}: 落札率と金額の合わない行が{bad}件ある（列の読みちがいの可能性）")
    if not seen: raise ValueError(f"{fname}: 契約金額の見出しが見つからない")
    return out
def dedupe(R):
    """厚労省：複数の会計でお金を出し合う同じ契約（連名契約）が、別の会計の一覧にも載っているときは1件にする"""
    out = []; ix = {}
    for r in R:
        k = (J(r["name"]), r["date"], r["hojin"] or J(r["party"]), r["kind"]); o = ix.get(k)
        if o and o["acc"] != r["acc"] and o["amount"] == r["amount"]: o["note"] = (o["note"] + "。ほかの会計の一覧にも同じ契約がある").strip("。"); continue
        ix.setdefault(k, r); out.append(r)
    return out
def links(s, get, FIRST, now):
    """(URL, 保存する名前) の一覧"""
    dec = lambda b: next(b.decode(e) for e in ("utf-8", "cp932", "euc-jp") if _ok(b, e))
    def _ok(b, e):
        try: b.decode(e); return True
        except UnicodeDecodeError: return False
    page = SRC[s][1]; Y = now.year - (now.month < 4); out = []
    if s == "mhlw":
        for y in range(max(FIRST[0], Y - 1), Y + 1):
            u = page.replace("26honsyo", f"{y-2000}honsyo")
            try: h = re.sub(r"<!--.*?-->", "", dec(get(u)), flags=re.S)
            except RuntimeError:
                if y == Y and now.month < 9: continue
                raise
            L = [urllib.parse.urljoin(u, x) for x in dict.fromkeys(re.findall(r'href="([^"]+honsyo_\w+\.(?:pdf|xlsx))"', h))]; X = {x[:-5] for x in L if x.endswith(".xlsx")}
            out += [(x, f"r{y-2018}_{x.split('honsyo_')[1]}") for x in L if not (x.endswith(".pdf") and x[:-4] in X)]
    elif s == "meti":
        for y in range(max(FIRST[0], Y - 1), Y + 1):
            if y < Y:   # 前の年度は「これまでの契約」のページから
                u = f"https://www.meti.go.jp/information_2/data/r{y-2018}contract.html"
                for x in dict.fromkeys(re.findall(r'href="([^"]+/(?:buppin|itaku|kouji)[^"/]*\.(?:xlsx?|pdf))"', dec(get(u)))):
                    k = re.search(r"(buppin|itaku|kouji)\w*?(bid|zuikei|zuii)", x)
                    if k: out.append((urllib.parse.urljoin(u, x), f"r{y-2018}_{k[1]}_{k[2]}.{x.rsplit('.', 1)[1]}"))
                continue
            for k in ("buppin_bid", "itaku_bid", "kouji_bid", "buppin_zuikei", "itaku_zuikei", "kouji_zuikei"): out.append((f"https://www.meti.go.jp/information_2/downloadfiles/{k}_r{y-2018}.xlsx", f"r{y-2018}_{k}.xlsx"))
    else:
        h = re.sub(r"<!--.*?-->", "", dec(get(page)), flags=re.S); T = re.sub(r"\s+", " ", re.sub(r"<(?!a |/a)[^>]+>", "\x01", h)); kind = "k"; cur = None; n = 0
        for m in re.finditer(r"令和\s*(\d+|元|[０-９]+)年\s*([\d０-９]+)月分|競争入札に関する|随意契約に関する|<a [^>]*href=\"([^\"]+\.(?:xlsx|pdf|xls))\"|該当なし", T):
            t = m[0]
            if "競争入札に関する" in t: kind = "k"
            elif "随意契約に関する" in t: kind = "z"
            elif m[2]: cur = (2018 + int(N(m[1])), int(N(m[2]))); n = 0
            elif cur and cur >= FIRST:
                if s == "soumu" and m[3]: out.append((urllib.parse.urljoin(page, m[3]), f"{cur[0]}{cur[1]:02d}_b{kind}.pdf"))
                if s == "maff" and (t == "該当なし" or m[3].endswith((".xlsx", ".xls"))):
                    if n < 4 and m[3]: out.append((urllib.parse.urljoin(page, m[3]), f"{cur[0]}{cur[1]:02d}_{('kk', 'kz', 'bk', 'bz')[n]}.{m[3].rsplit('.', 1)[1]}"))
                    n += 1
    return out
def verify(s, names, R, FIRST, stop):
    n = SRC[s][0]; ms = sorted({(r["y"], r["m"]) for r in R})
    need = {"mhlw": {"ippan_03", "ippan_04", "koyou_03", "koyou_04", "rousai_01", "rousai_02", "nenkin_04"}, "meti": {"buppin_bid", "itaku_bid", "buppin_zuikei", "itaku_zuikei"}}.get(s)
    if need:
        have = {x.split(".")[0].split("_", 1)[1] for x in names}
        if need - have: stop(f"{n}: いつもある一覧がない（{'・'.join(sorted(need - have))}）")
    else:
        y, m = FIRST
        while ms and (y, m) <= ms[-1]:
            f = {x.split("_")[1].split(".")[0] for x in names if x.startswith(f"{y}{m:02d}_")}
            if not {"bk", "bz"} <= f: stop(f"{n} {y}年{m}月分: 物品役務の一覧がそろっていない")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
