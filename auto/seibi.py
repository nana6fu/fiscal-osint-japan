"""地方整備局・北海道開発局の「公共調達の適正化」公表ファイル（工事・業務）を読む。
各局の表の見出しから列を決め、1契約1行にする。読めないものは推測で埋めず、理由を problems に入れる。
関東地方整備局だけは update.py の専用の読み取りを使う。"""
import datetime, html, io, re, unicodedata, urllib.parse
import openpyxl, pdfplumber
N = lambda s: unicodedata.normalize("NFKC", str(s if s is not None else "").replace("_x000D_", "")).strip()
J = lambda s: re.sub(r"\s+", " ", N(s).replace("\n", "")).strip()
H = lambda s: re.sub(r"\s", "", N(s))
WHAT = "公表している工事と、設計・測量・調査などの業務の契約一覧"
SCOPE = "物品の購入や清掃などの役務は別の資料で公表されていて、ここには入れていない。契約したあとで変わった金額も反映していない。ほかの局の分は、局ごとに分けて載せている。中国地方整備局と沖縄総合事務局の分は、まだ集計していない。"
NONUM = "契約名に「単価契約」とあり、書かれている金額が総額とは限らない"
JV1 = "法人番号でまとめた。法人番号のない共同体などは、名前ごとに1つとして数え、参加した会社には分けていない。"
JV2 = "公表資料に法人番号がないため、会社名でまとめた。共同体は、参加した会社には分けていない。"
FACT = "<strong>随意契約の理由</strong>：この一覧には書かれておらず、別の公表資料を見るように案内されている。"
def _s(name, page, jv=JV1, **k):
    return dict(name=name, page=page, src=f"{name} 公共調達の適正化に係る情報の公表（工事・業務）", top=15, nonum=NONUM, extra="", what=WHAT, scope=SCOPE, jv=jv, seibi=True, **k)
SRC = {
  "hkd": _s("国土交通省 北海道開発局", "https://www.hkd.mlit.go.jp/ky/jg/koujikanri/jtfkjs0000009dk3.html", files=22, late="部署ごとに別のファイルで公表されていて、最後の月はまだ全部の部署がそろっていないことがある。"),
  "thr": _s("国土交通省 東北地方整備局", "https://www.thr.mlit.go.jp/Bumon/B00013/k00730/nyusatu/keiyakukohyo/top_koujikonsaru.html", JV2, need={"競争入札・工事", "競争入札・業務", "随意契約・業務"}, fact=FACT),
  "hrr": _s("国土交通省 北陸地方整備局", "https://www.hrr.mlit.go.jp/keiyaku/kekka.html", files=2, col="当初契約額", tol=0.0011, late="年度の分が、競争入札と随意契約の2つのExcelにまとめて公表されていて、最後の月はまだ全部そろっていないことがある。"),
  "cbr": _s("国土交通省 中部地方整備局", "https://www.cbr.mlit.go.jp/contract/nyusatsu_result/index.htm", need={"競争入札・工事", "競争入札・業務", "随意契約・工事", "随意契約・業務"}, fact=FACT),
  "kkr": _s("国土交通省 近畿地方整備局", "https://www.kkr.mlit.go.jp/n_info/kekka/tekiseika/kensetu/index.html", JV2, need={"競争入札", "随意契約"}),
  "skr": _s("国土交通省 四国地方整備局", "https://www.skr.mlit.go.jp/send/kouhyou/index.html", need={"競争入札・工事", "競争入札・業務", "随意契約"}),
  "qsr": _s("国土交通省 九州地方整備局", "https://www.qsr.mlit.go.jp/nyusatu_joho/keiyaku/kokyochotatsu/youshiki_01.html", need={"競争入札", "随意契約"}),
}

def dec(b):
    m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
    for e in ([m[1].decode()] if m else []) + ["utf-8", "cp932", "euc-jp"]:
        try: return b.decode("cp932" if "sjis" in e.lower() or "shift" in e.lower() else e)
        except Exception: pass
    return b.decode("utf-8", "replace")
def anchors(page, base):
    page = re.sub(r"<!--.*?-->", "", page, flags=re.S)
    return [(urllib.parse.urljoin(base, html.unescape(u.strip())), J(html.unescape(re.sub(r"<[^>]+>", " ", t)))) for q, u0, t in re.findall(r'<a\s[^>]*?href\s*=\s*(?:["\']([^"\']+)["\']|([^\s"\'>]+))[^>]*>(.*?)</a>', page, re.S | re.I) for u in [q or u0]]
def links(s, get, FY, first):
    """(URL, 区分のヒント) の一覧。区分のヒントは「工事」「業務」か空。"""
    P = lambda u: anchors(dec(get(u)), u); ok = lambda y, m: (y, m) >= first; o = []
    if s == "hkd": o = [(u, "") for u, t in P(SRC[s]["page"]) if u.endswith(".pdf") and re.match("競争入札|随意契約", t)]
    elif s == "thr":
        # このページは <a> が閉じられていないので、href だけを拾う
        for h in re.findall(r'href\s*=\s*"([^"]+\.xlsx)"', re.sub(r"<!--.*?-->", "", dec(get(SRC[s]["page"])), flags=re.S), re.I):
            u = urllib.parse.quote(urllib.parse.urljoin(SRC[s]["page"], html.unescape(h)), safe=":/%")
            m = re.search(r"/(\d\d)(\d\d)_公共調達の適正化\((工事|業務)・(競争|随意契約)\)\.xlsx$", unicodedata.normalize("NFKC", urllib.parse.unquote(u)))
            if m and ok(2000 + int(m[1]), int(m[2])): o.append((u, m[3]))
    elif s == "hrr": o = [(u, "") for u, t in P(SRC[s]["page"]) if re.search(rf"/kouji_konsaru_(kyousou|zuikei){FY}\.xlsx$", u)]
    elif s == "cbr":
        for d, k in (("kouji", "工事"), ("sokuryou", "業務")):
            for u, t in P(f"https://www.cbr.mlit.go.jp/contract/nyusatsu_result/{d}/r{FY-2018:02d}.htm"):
                m = re.search(r"/(\d{4})(\d\d)_(koji|con)_(kyoso|zuii)\.pdf$", u)
                if m and ok(int(m[1]), int(m[2])): o.append((u, k))
    elif s == "kkr":
        y = [u for u, t in P(SRC[s]["page"]) if re.search(rf"令和\s*{FY-2018}\s*年度", t)]
        if y: o = [(u, "") for u, t in P(y[0]) if u.endswith(".pdf") and re.match("競争入札|随意契約", t)]
    elif s == "skr":
        for p, r in ((SRC[s]["page"], r"/k([kg])20(\d\d)(\d\d)\.pdf$"), ("https://www.skr.mlit.go.jp/send/zuikei/index.html", r"/(k)(\d\d)(\d\d)\.pdf$")):
            for u, t in P(p):
                m = re.search(r, u)
                if m and ok(2000 + int(m[2]), int(m[3])): o.append((u, "" if "zuikei" in p else "工事" if m[1] == "k" else "業務"))
    elif s == "qsr":
        for i in (1, 2):
            for u, t in P(f"https://www.qsr.mlit.go.jp/nyusatu_joho/keiyaku/kokyochotatsu/youshiki_0{i}.html"):
                m = re.match(r"R(\d+)[年月](\d+)月分", t)
                if m and u.endswith(".pdf") and ok(2018 + int(m[1]), int(m[2])): o.append((u, ""))
    return list(dict.fromkeys(o))

PAST = False   # 終わった年度を1回だけ集めるときに True。元の資料の書き誤りがある行も、分かる形にして残す
def day(v):
    if isinstance(v, (datetime.datetime, datetime.date)): return v.strftime("%Y-%m-%d")
    if isinstance(v, (int, float)): return (datetime.datetime(1899, 12, 30) + datetime.timedelta(days=int(v))).strftime("%Y-%m-%d")
    s = H(v); m = re.fullmatch(r"4[5-9]\d{3}", s)   # PDFに日付の通し番号がそのまま出ていることがある
    if m: return day(int(s))
    m = re.fullmatch(r"(20\d\d)([01]\d)([0-3]\d)", s)
    if m: return f"{m[1]}-{m[2]}-{m[3]}"
    m = re.fullmatch(r"(?:令和|R)(\d+)[年.](\d+)[月.](\d+)日?", s)
    if m: return f"{2018+int(m[1])}-{int(m[2]):02d}-{int(m[3]):02d}"
    m = re.fullmatch(r"(20\d\d)[/.-](\d+)[/.-](\d+)", s)
    return f"{m[1]}-{int(m[2]):02d}-{int(m[3]):02d}" if m else s
def money(v):
    if isinstance(v, (int, float)): return float(v)
    m = re.fullmatch(r"[\\¥]?(\d[\d,]*(?:\.\d+)?)円?", H(v)); return float(m[1].replace(",", "")) if m else None
def rate(v):
    if isinstance(v, (int, float)): return float(v)
    m = re.fullmatch(r"([\d.]+)%?", H(v)); return float(m[1]) / 100 if m else None
END = re.compile(r"(業務|工事|作業|調査|点検|検討|製造|修繕|設計|測量|監理|単価契約|委託|\))$")
PER = re.compile(r"(令和|R|20\d\d)\s*\d*[年./-].*(から|~)|^\s*~")
PREF = re.compile(r"^(東京都|北海道|京都府|大阪府|.{2,3}県|.{1,6}市.{0,4}区|.{1,6}[市郡])")
CORP = re.compile(r"\((株|有|一財|一社|公財|公社|合|同|資|名|業|特非|社|財|独|国研|特|福|学|共|農)\)|会社|法人|組合|共同|JV|機構|協会|公社|センター|・")
def lines(c): return [x.strip() for x in N(c).split("\n") if x.strip()]
def split_name(cell):
    """「名称、場所、期間、種別」が1つのマスに入っている局。期間の行より前から、契約名の終わりを探す。"""
    L = lines(cell); p = next((i for i, x in enumerate(L) if i and PER.search(x)), None); head = L[:p] if p else L
    k = [i for i in range(len(head)) if END.search("".join(head[:i+1]))]; k = [i for i in k if i < len(head) - 1 or len(head) == 1 or not p] or k
    n = k[-1] + 1 if k else max(1, len(head) - 1)
    return J("".join(head[:n])), " ".join(L[p+1:]) if p else ""
def split_party(s, cell, addr):
    if s == "kkr":
        m = re.match(r"(.+?) ?(?=(?:東京都|北海道|京都府|大阪府|[一-龥]{2,3}県)[^ ]*[市区町村郡])", J(cell)); return m[1] if m else J(cell)
    L = lines(cell)
    if addr:
        for i in range(1, len(L)):
            if PREF.search(L[i]): L = L[:i]; break
    return J("".join(L))

def parse(blob, s, fname, hint, stop):
    """ファイル1つ → 行のリスト。stop(理由) は、その局の更新を止める。"""
    out = []; marks = 0; c = None
    def table(rows, pdf):
        nonlocal c
        for ln, r in rows:
            h = [H(x) for x in r]
            if any("予定価格" in x for x in h) and any(x.startswith(("契約金額", "当初契約額")) for x in h):
                f = lambda *k: next((i for i, x in enumerate(h) if any(q in x for q in k)), None); al = "".join(h)
                kind = "随意契約" if "根拠条文" in al or "根拠文" in al else "競争入札" if "一般競争" in al else None
                c = dict(name=next((i for i, x in enumerate(h) if ("名称" in x or x == "件名") and "相手方" not in x and "契約担当官" not in x), None), date=f("締結した日", "契約締結日"), party=next((i for i, x in enumerate(h) if "相手方" in x), None),
                         hojin=f("法人番号"), plan=f("予定価格"), amt=f("契約金額", "当初契約額"), rate=f("落札率"), note=next((i for i, x in enumerate(h) if x == "備考"), None), kind=kind, n=len(r))
                if c["party"] is None: c["party"] = f("契約相手方名称")
                miss = [k for k in ("name", "date", "party", "plan", "amt", "rate", "kind") if c[k] is None]
                if miss: raise ValueError(f"{fname}: 見出しが変わった（{'・'.join(miss)}）")
                c["comb"] = "場所" in h[c["name"]]; c["addr"] = "住所" in h[c["party"]]; c["type"] = next((i for i, x in enumerate(h) if ("種別" in x or "工種業種" in x) and i != c["name"]), None)
                continue
            if not any(h): continue
            if c is None:
                if pdf: raise ValueError(f"{fname}: 見出しのない表がある")
                continue
            if pdf and len(r) != c["n"]: raise ValueError(f"{fname}: 列の数が変わった（{c['n']}→{len(r)}）")
            g = lambda k: r[c[k]] if c[k] is not None and c[k] < len(r) else None
            if not H(g("name")) or not H(g("party")):
                if money(g("amt")) is not None: stop(f"{fname} {ln}: 金額があるのに、契約名か相手方がない")
                continue
            nm, ty = split_name(g("name")) if c["comb"] else (J(g("name")), J(g("type"))); w = f"{fname}「{nm[:25]}」"
            pt = split_party(s, g("party"), c["addr"]); a, p, rt, d = money(g("amt")), money(g("plan")), rate(g("rate")), day(g("date"))
            flat = re.sub(r"\s", "", nm)
            if len(re.sub(r"\s", "", pt)) > len(flat) + 3 and re.sub(r"\s", "", pt).startswith(flat): pt = re.sub(r"^\s*", "", pt[next(i for i in range(len(pt) + 1) if len(re.sub(r"\s", "", pt[:i])) == len(flat)):])
            m = re.match(r".*(?:工事|業務|作業)\s+(\S.*(?:JV|共同企業体|共同体))$", pt); pt = m[1] if m else pt   # 共同体の名前の前に付いた業務名を外す
            hj = re.sub(r"\D", "", N(g("hojin")))
            if hj and len(hj) != 13: stop(f"{w}: 法人番号が13桁ではない（{hj}）")
            if not hj and not CORP.search(pt): pt = "（会社かどうか確認できないため省略）"
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", d): stop(f"{w}: 契約日が読めない（{d}）"); continue
            if PAST and rt is not None and a and p and rt < 0.02 < a / p / 5: rt *= 100   # 「0.998」のように割合のまま書かれているファイル
            if PAST and a is None and (p is not None or re.search("#{4,}", H(g("amt")))):   # 金額の欄が「####」になっている
                out.append(dict(src=s, y=int(d[:4]), m=int(d[5:7]), kind=c["kind"], works=hint == "工事", name=nm, date=d, party=pt, hojin=hj, plan=p, amount=None, raw="公表資料で数字がつぶれている（####）", rate=rt, note="", row=len(out) + 1)); continue
            if a is None or p is None or (rt is None and not re.fullmatch(r"#+", H(g("rate")))): stop(f"{w}: 予定価格・契約金額・落札率のどれかが読めない（{J(g('plan'))}／{J(g('amt'))}／{J(g('rate'))}）"); continue
            unit = "単価契約" in nm or "単契" in J(g("note"))
            if a > p: stop(f"{w}: 契約金額が予定価格より大きい")
            if rt is not None and abs(a / p - rt) > (0.01 if p < 1000 else SRC[s].get("tol", 0.0002)): stop(f"{w}: 落札率と金額が合わない（{p:,.0f}／{a:,.0f}／{rt:.4f}）")
            works = hint == "工事" if hint else not re.search("コンサル|測量|地質|補償", ty) if ty else nm.endswith("工事")
            out.append(dict(src=s, y=int(d[:4]), m=int(d[5:7]), kind=c["kind"], works=works, name=nm, date=d, party=pt, hojin=hj, plan=p, amount=None if unit else a, raw=f"単価契約 {a:,.0f}円" if unit else "", rate=rt,
                            note="" if "入札情報サービス" in J(g("note")) else J(g("note")), row=len(out) + 1))
    if fname.endswith(".pdf"):
        with pdfplumber.open(io.BytesIO(blob)) as d:
            for i, pg in enumerate(d.pages, 1):
                t = N(pg.extract_text()); marks += len(re.findall({"hkd": r"(?<![\d.,])\d{2,3}\.\d{3}(?![\d.,])", "skr": r"(?<![\d.,])\d{2,3}\.\d\d(?![\d.,])"}.get(s, r"\d+\.\d+%|#{4,}"), t))
                for tb in pg.extract_tables(): table(((f"{i}ページ", r) for r in tb), True)
        if marks != len(out) and not PAST: stop(f"{fname}: 文字から数えた落札率の数（{marks}）と、表の行数（{len(out)}）が合わない")
    else:
        for ws in openpyxl.load_workbook(io.BytesIO(blob), data_only=True):
            if ws.sheet_state != "visible": continue
            c = None; table(((f"{ws.title} {i}行目", r) for i, r in enumerate(ws.iter_rows(max_row=min(ws.max_row, 8000), values_only=True), 1)), False)
            if c is None: raise ValueError(f"{fname}: 見出しが見つからない（{ws.title}）")
    if not out: raise ValueError(f"{fname}: 契約が1件も読めない")
    return out

def slot(s, rows, hint, fname, stop):
    """保存する名前。月ごとの局は「YYYYMM_区分」、年度まとめの局は元の名前。"""
    if SRC[s].get("files"): return urllib.parse.unquote(fname)
    ms = {(r["y"], r["m"]) for r in rows}; ks = {r["kind"] for r in rows}
    if len(ms) != 1 or len(ks) != 1: raise ValueError(f"{fname}: 1つのファイルに複数の月か方式がある（{sorted(ms)}）")
    (y, m), k = ms.pop(), ks.pop(); two = any("・" in x and x.startswith(k) for x in SRC[s]["need"])
    return f"{y}{m:02d}_{k}{'・' + hint if two and hint else ''}.{fname.rsplit('.', 1)[-1]}"
def verify(s, keys, R, stop):
    S = SRC[s]
    if S.get("files"):
        fys = {}
        if len(keys) < S["files"]: stop(f"{S['name']}: ファイルが{S['files']}個そろっていない（{len(keys)}個）")
    else:
        ms = sorted({k[:6] for k in keys}); y, m = 2026, 4
        while ms and f"{y}{m:02d}" <= ms[-1]:
            miss = S["need"] - {k[7:].rsplit(".", 1)[0] for k in keys if k.startswith(f"{y}{m:02d}_")}
            if miss: stop(f"{S['name']} {y}年{m}月分: そろっていない（{'・'.join(sorted(miss))}）")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    seen = {}
    for r in R:
        k = (r["name"], r["date"], r["amount"], r["raw"], r["party"], r["kind"]); seen[k] = seen.get(k, 0) + 1
    d = [k for k, n in seen.items() if n > 1]
    if d: stop(f"{S['name']}: 同じ契約が2回載っている（{d[0][0][:30]} ほか{len(d)}件）")
