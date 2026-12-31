"""画面に出しているデータのCSVを datasets/ に作る（契約の一覧は auto/update.py、記事のCSVは auto/kiji_csv.py が作る）。
契約データの自動更新のあとと、index.html を変えて公開したときに動く。検算に合わないときは書き出さずに止まる。
再就職のCSVには、氏名・年齢・離職日を入れない。再就職先の名前に本人の氏名が入っているものは、名前を伏せる。
使い方: python3 auto/site_csv.py"""
import collections, csv, io, json, re, sys
import dantai, saishu_kaisha as SK
from saishu import RAW, ROOT, YEARS, rows, s
from saishu_kaisha import key, day
OUT = ROOT / "datasets"; H = (ROOT / "index.html").read_text(encoding="utf-8"); URL = "https://nana6fu.github.io/fiscal-osint-japan/"
def js(name, a="{", src=None):
    """index.html の中の var 名前={…}; を読む"""
    t = src or H; i = t.index(f"var {name}={a}") + len(name) + 5; d = 0; q = False
    for j in range(i, len(t)):
        c = t[j]
        if c == '"' and t[j-1] != "\\": q = not q
        if not q: d += c in "{["; d -= c in "}]"
        if d == 0: break
    return json.loads(re.sub(r"([{,])(\d{4}):", r'\1"\2":', t[i:j+1]))
def bs():
    b = H[H.index("var FOJ_BS="):]; T, A, L, AN, LN = js("T", src=b), js("A", src=b), js("L", src=b), js("AN", "[", b), js("LN", "[", b)
    P = re.search(r'var P="([^"]+)"', b)[1]; f = lambda k: P + re.search(k + r'=P\+"([^"]+)"', b)[1]
    out = [["年度末", "公表の区分", "資産_兆円", "負債_兆円", "純資産（資産・負債差額）_兆円"] + ["資産：" + x[0] + "_兆円" for x in AN] + ["負債：" + x[0] + "_兆円" for x in LN] + ["出典"]]
    for y, (a, l, d) in sorted(T.items()):
        assert abs(a - l + d) < .15, y; p = A.get(y); q = L.get(y); assert bool(p) == bool(q) and (not p or abs(sum(p) - a) < .45 and abs(sum(q) - l) < .45), (y, "内訳")
        u = [f("SOK")] if y == "2025" else [f("PT")] + ([f("P18")] if "2008" <= y <= "2013" else [])
        out.append([y, "速報値" if y == "2025" else "確定値", a, l, -d] + (p or [""] * len(AN)) + (q or [""] * len(LN)) + [" ".join(u)])
    assert len(out) >= 24; return out
def tokkai():
    K = js("KPI") if "var KPI={" in H else {}; LB = json.loads(re.search(r'var LB=(\["特別会計 歳出総額".*?\]);', H)[1]); out = [["年度", "項目", "値", "単位", "説明", "出典の名前", "出典"]]
    for y, v in sorted(K.items()):
        for n, k in zip(LB, v):
            m = re.fullmatch(r"([\d,.]+)(兆円|会計)", k[0]); assert m or k[0] == "—", k
            out.append([y, n, m[1].replace(",", "") if m else "", m[2] if m else "", k[1], k[2], k[3]])
    assert len(out) > 20; return out
def contracts():
    D = {}
    for p in sorted(OUT.glob("contracts_fy*.csv")):
        y = int(p.stem[-4:]); D[y] = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0, 0]))
        with open(p, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                c = D[y][r["省庁"]][r["公表月分"]]; k = 2 * (r["区分"] == "随意契約"); c[k] += 1; c[k+1] += float(r["契約金額_円"] or 0)
    return D
def monthly(D):
    return [["年度", "役所", "公表月分", "契約の件数", "契約金額の合計_円", "競争入札の件数", "競争入札の金額_円", "随意契約の件数", "随意契約の金額_円"]] + \
        [[y, o, m, c[0] + c[2], round(c[1] + c[3]), c[0], round(c[1]), c[2], round(c[3])] for y in sorted(D) for o in D[y] for m, c in sorted(D[y][o].items())]
BAD = {"国土交通省 北海道開発局", "国土交通省 本省"}   # 2026年度は資料がそろわない（index.html の FOJ_NEN と同じ）
def yoy(D):
    """画面の「契約の年度のちがい」と同じ数え方"""
    out = [["比べた年度", "役所", "比べた月の数", "比べた月", "前の年度の件数", "前の年度の金額_円", "後の年度の件数", "後の年度の金額_円", "増減_%"]]; g = lambda m: (int(m[5:]) + 8) % 12
    for a, b, least in ((2024, 2025, 11), (2025, 2026, 3)):
        R = []
        for o in D[a]:
            if o not in D[b] or b == 2026 and o in BAD: continue
            A, B = ({g(m): c for m, c in D[y][o].items()} for y in (a, b)); last = max(B) if b == 2026 else 99; K = sorted(k for k in A if k in B and k < last)
            if len(K) < least: continue
            z = lambda M: (sum(M[k][0] + M[k][2] for k in K), sum(M[k][1] + M[k][3] for k in K)); x, y = z(A), z(B)
            if max(x[1], y[1]) >= 1e9: R.append([f"{a}→{b}", o, len(K), " ".join(str((k + 3) % 12 + 1) for k in K), x[0], round(x[1]), y[0], round(y[1]), round((y[1] / x[1] - 1) * 100, 1) if x[1] > 0 else ""])
        assert R; out += sorted(R, key=lambda r: -max(r[5], r[7]))
    return out
def zaidan():
    Y = dantai.load(); G = dantai.collect(Y); dantai.saishu(G); assert len(G) > 500
    out = [["順位", "種類", "団体", "法人番号", "契約の件数", "契約金額の合計_円", "金額の書かれていない契約の件数", "随意契約の件数", "随意契約の金額_円", "国家公務員の再就職の公表の件数", "このサイトのページ"]]
    for i, g in enumerate(G): out.append([i + 1, g["kind"], g["name"], g["id"] if g["id"].isdigit() else "", g["n"], round(g["sum"]), g["none"], g["nz"], round(g["zui"]), "" if g["dup"] else len(g["ob"]), URL + "dantai/" + g["file"] if (ROOT / "dantai" / g["file"]).exists() else ""])
    return out
GOV = r"(省|庁|都|道|府|県|市|区|町|村|局|所|院|会|校|署|園|館)$"
def ob():
    CO = SK.contractors()
    if not RAW.exists():   # 公開側の自動更新：前に作ったCSVの「同じ名前の相手がある」の列だけを直す
        with open(OUT / "reemployment.csv", encoding="utf-8-sig") as f: R = list(csv.reader(f))
        for r in R[1:]: r[6] = "はい" if "載せていません" not in r[4] and key(r[4]) in CO else ""
        assert len(R) > 7000; return R
    out = [["公表の年度", "公表の番号", "離職した時の官職", "再就職日", "再就職先", "再就職先での地位", "国の契約の一覧に同じ名前の相手がある", "出典"]]; hide = 0; names = []
    for y, k, u in YEARS:
        for r in rows(y, "siryou3-1"):
            if not re.fullmatch(r"\d+", s(r[0])): continue
            f = lambda x: re.sub(r"\s+", " ", s(x)).strip(); q = key(r[11]); W = [key(w) for w in s(r[1]).split()]; full = "".join(W); post, to, title = f(r[3]), f(r[11]), f(r[13])
            if full in q or (len(W[-1]) > 1 and len(W) > 1 and W[-1] in q and W[0] in q): to = "（本人の氏名が入っているため、名前は載せていません）"
            elif not re.search(SK.ORG, q):
                if re.search("自営|開業", q): to = "自営業"
                elif re.search("事務所", q) or not re.search(GOV, to): to = "個人の事務所など（名前は載せていません）"
            elif re.search("事務所$", q): to = "法人の事務所（名前は載せていません）"
            hide += to != f(r[11])
            row = [f"令和{k}年度", int(s(r[0])), post, day(r[10]), to, title, "はい" if q in CO and to == f(r[11]) else "", u]; out.append(row)
            assert full not in key("".join(map(str, row))), (y, r[0], "氏名が残っている")
    assert len(out) > 7000; print("再就職", len(out) - 1, "再就職先の名前を伏せた", hide); return out
def ob_sum():
    t = (ROOT / "data/reemployment_data.js").read_text(encoding="utf-8"); d = json.loads(t[t.index("{"):t.rindex("}")+1])["data"]; out = [["年度", "期間", "項目", "件数", "出典"]]
    L = [("total_all", "再就職の公表の総数"), ("in_office", "在職中の届出"), ("before", "再就職する前の届出"), ("total_filings", "再就職した後の届出"), ("unique_persons", "再就職した後の届出の人数"), ("places_2plus", "再就職先が2か所以上の人"), ("places_3plus", "再就職先が3か所以上の人"), ("places_4plus", "再就職先が4か所以上の人"), ("places_5plus", "再就職先が5か所以上の人")]
    for y, k, u in reversed(YEARS):
        m = d[y]["meta"]; out += [[f"令和{k}年度", m["period"], n, m[a], u] for a, n in L] + [[f"令和{k}年度", m["period"], "再就職先の区分：" + a, n, u] for a, n in m["kubun"]]
    return out
def main():
    D = contracts(); F = {"national_balance_sheet.csv": bs(), "special_accounts_total.csv": tokkai(), "contracts_monthly.csv": monthly(D), "contracts_yoy.csv": yoy(D), "foundations.csv": zaidan(), "reemployment.csv": ob(), "reemployment_summary.csv": ob_sum()}; ch = []
    for k, R in F.items():
        assert len({len(r) for r in R}) == 1, k; f = io.StringIO(); csv.writer(f, lineterminator="\n").writerows(R); t = "\ufeff" + f.getvalue(); p = OUT / k
        if not p.exists() or p.read_text(encoding="utf-8") != t: p.write_text(t, encoding="utf-8"); ch.append(k)
        print(k, len(R) - 1, "行")
    print("変わったもの", ch)
if __name__ == "__main__": sys.path.insert(0, str(ROOT / "auto")); main()
