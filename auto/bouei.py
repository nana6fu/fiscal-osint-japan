"""地方防衛局の「公共調達の適正化」公表ファイル（公共工事／物品・役務 × 競争／随意）を読む。
何年何月分・どの様式かはファイル名から決め、中身の見出しと合うことを確かめる。推測で埋めない。"""
import html, io, re, unicodedata, urllib.parse
import openpyxl, pdfplumber
import seibi
from seibi import N, J, H, dec, anchors, day, money, rate, lines, split_name, PREF, CORP
B = "https://www.mod.go.jp/rdb/"
FORM = {"kk": "競争入札・公共工事", "kz": "随意契約・公共工事", "bk": "競争入札・物品役務", "bz": "随意契約・物品役務"}
r8 = lambda y: 2018 + int(y); y20 = lambda y: 2000 + int(y)
kz = lambda s: "z" if re.search("z|zuikei|negotiated", s) else "k"
# (ページ, ファイル名の型, 型から (年, 月, 様式) を作る)
SRC = {
  "mhkd": ("北海道防衛局", "hokkaido/keiyaku/keiyakujyoho_kouhyou/index.html", r"/r\d\d/(\d\d)_(\d\d)_0\d(kk|kz|bek|bez)(?:_\d)?\.xlsx$", lambda m: (r8(m[1]), int(m[2]), m[3].replace("e", ""))),
  "mthk": ("東北防衛局", "tohoku/contract/result/keiyaku/index_46.html", r"/(\d\d)-(\d+)-([1-4])\w*\.pdf$", lambda m: (y20(m[1]), int(m[2]), ["kk", "kz", "bk", "bz"][int(m[3]) - 1])),
  "mnkt": ("北関東防衛局", "n-kanto/nyusatsu-keiyaku/nyusatukekkasonota/nyusatukekkasonota.html", r"/([nz])-([kb])-(0[89]|1\d)(\d\d)\.pdf$", lambda m: (r8(m[3]), int(m[4]), m[2] + ("k" if m[1] == "n" else "z"))),
  "mskt": ("南関東防衛局", "s-kanto/contract/information/index.html", r"/0[1-4]_(\d\d)(\d\d)(kyousou|zuikei)_(kouji|ekimu)\.xlsx$", lambda m: (r8(m[1]), int(m[2]), ("k" if m[4] == "kouji" else "b") + ("k" if m[3] == "kyousou" else "z"))),
  "mkkc": ("近畿中部防衛局", "kinchu/contract/information/", r"/(construction|purchase-service)_(competitive|negotiated)_(\d{4})(\d\d)\.xlsx$", lambda m: (int(m[3]), int(m[4]), ("k" if m[1] == "construction" else "b") + ("k" if m[2] == "competitive" else "z"))),
  "mtok": ("東海防衛支局", "tokai/contract/constraction/information/", r"/([a-z]+)(\d{4})(\d\d)\.pdf$", lambda m: (int(m[2]), int(m[3]), "?" + ("z" if "zui" in m[1] else "k"))),
  "mcgs": ("中国四国防衛局", "chushi/contract/result/keiyakujyoukyou-main.html", r"/keiyaku-([kb])([kz])(\d\d)(\d\d)\.pdf$", lambda m: (y20(m[3]), int(m[4]), m[1] + m[2])),
  "mkys": ("九州防衛局", "kyushu/contract/announcement/index.html", r"/(k?)(\d\d)(\d\d)(kouzi|buppin)(ny\w*|zuikei)\.pdf$", lambda m: (r8(m[2]), int(m[3]), ("k" if m[4] == "kouzi" else "b") + ("z" if m[5] == "zuikei" else "k"))),
  "mokn": ("沖縄防衛局", "okinawa/contract/information/", r"/pdf/(\d{4})/\w+/\d([kz])([kb])(\d+)\.pdf$", None),
}
WHAT = "公表している契約の一覧（公共工事と、物品・役務）"
def conf(k, late=""):
    n, p = SRC[k][:2]
    return dict(name="防衛省 " + n, page=B + p, src=f"防衛省 {n} 契約に係る情報の公表", top=15, bouei=True, extra="", what=WHAT, nonum="契約名か備考に「単価契約」などとあり、書かれている金額が総額とは限らない",
        scope="戦闘機や艦船などの装備品は防衛装備庁が契約していて、「防衛装備庁」の項目に分けて載せている。陸・海・空の自衛隊の部隊が結んだ契約も入れていない。契約したあとで変わった金額も反映していない。月は公表資料の「何月分」で数えていて、契約日の月と違うことがある。",
        jv="法人番号でまとめた。共同で受けた契約や、法人番号のない相手は、名前ごとに1つとして数え、参加した会社には分けていない。", late=late)

def parse(blob, fname, form, stop):
    """→ (行のリスト, 該当なしだったか)。"""
    out = []; marks = 0; c = None; pdf = fname.lower().endswith(".pdf"); none = False; f0 = None
    def table(rows):
        nonlocal c, none, f0
        for ln, r in rows:
            if not pdf and c is not None: r = r[:c["n"]]   # 表の外に残っている古いメモ書きは読まない
            h = [H(x) for x in r]; al = "".join(h)
            if any(x.startswith("予定価格") for x in h) and any(x.startswith("契約金額") for x in h):
                f = lambda *k: next((i for i, x in enumerate(h) if any(q in x for q in k)), None)
                kind = "z" if "根拠条文" in al else "k" if "一般競争" in al else None; what = "k" if "公共工事の名称" in al else "b" if "物品役務等の名称" in al else None
                if not kind or not what: raise ValueError(f"{fname}: 見出しが変わった")
                f0 = what + kind
                if (form[0] not in ("?", what) or form[1] != kind) and not seibi.PAST: raise ValueError(f"{fname}: 様式が、ファイル名（{form}）と中身（{f0}）で合わない")
                c = dict(name=f("名称、場所", "公共工事の名称", "物品役務等の名称"), date=f("締結した日"), party=f("相手方"), hojin=f("法人番号"), plan=f("予定価格"), amt=f("契約金額"), rate=f("落札率"), note=next((i for i, x in enumerate(h) if x.startswith("備考")), None), n=len(r) if pdf else max(i for i, x in enumerate(h) if x) + 1)
                miss = [k for k in ("name", "date", "party", "plan", "amt", "rate") if c[k] is None]
                if miss: raise ValueError(f"{fname}: 見出しが変わった（{'・'.join(miss)}）")
                continue
            if "該当なし" in al or "該当無し" in al or "該当する契約はありません" in al or "該当事項なし" in al: none = True; continue
            if c is None or not any(h): continue
            if pdf and len(r) != c["n"]: raise ValueError(f"{fname}: 列の数が変わった（{c['n']}→{len(r)}）")
            g = lambda k: r[c[k]] if c[k] is not None and c[k] < len(r) else None
            if not H(g("name")) and not H(g("party")) and not H(g("date")) and not H(g("hojin")): continue   # 表の外に残っている計算の跡
            if not H(g("name")) or not H(g("party")) or not H(g("date")):
                if money(g("amt")) is not None: stop(f"{fname} {ln}: 金額があるのに、契約名・相手方・日付のどれかがない")
                continue
            if f0[0] == "k": nm, ty = split_name(g("name"))
            else: nm, ty = re.sub(r"\s*一式$", "", J(g("name"))), ""
            w = f"{fname}「{nm[:25]}」"; L = lines(g("party")); k = next((i for i in range(1, len(L)) if PREF.search(L[i])), len(L)); pt = J("".join(L[:k]))
            flat = re.sub(r"\s", "", nm); fp = re.sub(r"\s", "", pt)
            if len(fp) > len(flat) + 3 and fp.startswith(flat): pt = fp[len(flat):]
            if re.search("(JV|共同企業体|共同体)$", pt):   # 共同体の名前の前に付いた契約名を外す
                pt = re.sub(r"^.*(?:工事|業務|設計|調査|\))\s+(?=\S)|^.*技術協力業務対象工事\s*(?=\S)", "", pt)
            else:
                pt = re.sub(r"((?:株式会社|\(株\)|\(有\)))\s*[^\s()]*(?:支店|支社|本社|営業所|事務所|事業所|支所|本店)(?:\s.*)?$", r"\1", pt) if re.match(r"[^\s(].*(?:株式会社|\(株\)|\(有\))", pt) else re.sub(r"\s+\S*(?:支店|支社|本社|営業所|事業所|本店)$", "", pt)
                pt = re.sub(r"^(\((?:株|有)\)\S+)\s+\S*事務所$", r"\1", pt)
                pt = re.sub(r"(財産区)\S*支所.*$", r"\1", pt)
            hj = re.sub(r"\D", "", N(g("hojin")))
            nt = J(g("note"))
            if len(hj) % 13: nt = (nt + f" 公表資料の法人番号の桁が合わないため空欄にした（{hj}）").strip(); hj = ""
            if "情報公開法" in pt: pt = "（相手は公表資料で非公開）"
            elif not hj and not CORP.search(pt) and not re.search("財産区|町内会|(市|町|村|県|区)$", pt): pt = "（会社かどうか確認できないため省略）"
            a, p, rt, d = money(g("amt")), money(g("plan")), rate(g("rate")), day(g("date"))
            if rt is not None and rt > 1.5: rt /= 100   # Excelに「94.5」のように書いてある局
            m = re.match(r"((?:令和|R)\d+[年.]\d+[月.]\d+日?)(?:令和|R)\d", H(g("date")))   # 1行に日付が2つ以上あるときは最初の日付
            if m: d = day(m[1]); nt = (nt + " 契約日は複数あり、最初の日付を載せた").strip()
            unit = bool(re.search("単価契約|単価契", nm + nt)); raw = J(g("amt"))
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", d): 
                if not seibi.PAST: stop(f"{w}: 契約日が読めない（{d}）"); continue
                nt = (nt + f" 契約日が公表資料の書き誤りで読めない（{d}）").strip(); d = "日付は不明"
            if a is None and not unit and not raw: stop(f"{w}: 契約金額が空欄"); continue
            if a is not None and p is not None:
                if a > p * 1.0001: stop(f"{w}: 契約金額が予定価格より大きい（{p:,.0f}／{a:,.0f}）")
                if rt is not None and p and abs(a / p - rt) > 0.0011: stop(f"{w}: 落札率と金額が合わない（{p:,.0f}／{a:,.0f}／{rt:.4f}）")
            out.append(dict(kind="競争入札" if f0[1] == "k" else "随意契約", works=f0[0] == "k", koji=f0[0] == "k", name=nm, date=d, party=pt, hojin=hj, plan=p, amount=None if unit else a,
                            raw=(f"単価契約 {raw}" if unit else "" if a is not None else raw), rate=rt, note=nt, row=len(out) + 1, ty=ty))
    if pdf:
        with pdfplumber.open(io.BytesIO(blob)) as d:
            for i, pg in enumerate(d.pages, 1):
                t = N(pg.extract_text()); marks += len(re.findall(r"(?<![\d.])\d{1,3}(?:\.\d+)?%", t))
                if re.search("該当なし|該当無し|該当.{0,8}ありません", t): none = True
                for tb in pg.extract_tables(): table((f"{i}ページ", x) for x in tb)
        nr = sum(r["rate"] is not None for r in out)
        if abs(marks - nr) > (2 if seibi.PAST else 0): stop(f"{fname}: 文字から数えた落札率の数（{marks}）と、表の行数（{nr}）が合わない")
    else:
        for ws in openpyxl.load_workbook(io.BytesIO(blob), data_only=True):
            if ws.sheet_state != "visible": continue
            c = None; hid = {k for k, v in ws.row_dimensions.items() if v.hidden}   # 役所が隠した行は読まない
            table((f"{ws.title} {i}行目", x) for i, x in enumerate(ws.iter_rows(max_row=min(ws.max_row, 3000), max_col=17, values_only=True), 1) if i not in hid)
    if c is None and not none: raise ValueError(f"{fname}: 見出しが見つからない")
    return out, f0 or form

def links(s, get, first):
    """(URL, 保存する名前) の一覧。"""
    page = B + SRC[s][1]; o = []
    for u, t in anchors(dec(get(page)), page):
        m = re.search(SRC[s][2], u)
        if not m: continue
        if s == "mokn":   # 沖縄はファイル名の月が不規則なので、リンクの文字から月を読む
            q = re.search(r"令和(\d+)年度(\d+)月期", H(t))
            if not q: continue
            mo = int(q[2]); y = r8(q[1]) + (0 if mo >= 4 else 1); f = m[3] + m[2]
        else: y, mo, f = SRC[s][3](m)
        if (y, mo) < first: continue
        if f[0] == "?": f = ("b" if "buppin" in u else "k" if "koji" in u else "?") + f[1]
        o.append((u, f"{y}{mo:02d}_{FORM.get(f, 'その他' + f[1])}{'_熊本' if s == 'mkys' and m[1] else ''}.{u.rsplit('.', 1)[-1].lower()}"))
    return list(dict.fromkeys(o))
def load(blob, s, name, stop):
    """保存した名前から様式と月を決めて読む。"""
    f = next((k for k, v in FORM.items() if v in name), "?" + name.split("その他")[-1][:1]); rows, _ = parse(blob, name, f, stop)
    for r in rows: r.update(src=s, y=int(name[:4]), m=int(name[4:6]))
    return rows
