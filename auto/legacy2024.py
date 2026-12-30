"""2024年度を作る。1回だけ使う。原本は、GitHub Actions で集めた分（foj-council の raw/fy2024/raw）と、保存しておいた過去資料（Release genpon。collect/place24.py で並べる）。
search_fy2024.js・top_fy2024.js・contracts_fy2024.csv・contracts_fy2024.js を作る。
使い方: FOJ_FY=2024 FOJ_WORK=<raw のある置き場> python3 auto/legacy2024.py"""
import datetime, json, re, unicodedata, openpyxl, multiprocessing as mp
import update as U
import honsho, kakusho
NF = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(s if s is not None else ""))).strip()
_m = honsho.money
def money(v):   # 変更契約で「変更前↵変更後」と2つの金額が書かれているときは、変更後（最後の行）を採る
    L = [x.strip() for x in unicodedata.normalize("NFKC", v).split("\n") if x.strip()] if isinstance(v, str) else []
    if len(L) > 1 and all(re.fullmatch(r"\d{1,3}(,\d{3})+|\d{5,}", x) for x in L): return float(L[-1].replace(",", ""))
    return _m(v)
honsho.money = kakusho.money = money
WHY = "令和6年度の資料がもう公表されていないため、入っていない役所や局がある（法務省、北陸・近畿・中国・四国・九州の地方整備局、九州防衛局など）。"
if U.ONLY == 2024: U.SRC["hkd"].update(src="国土交通省 北海道開発局 入札結果", page="https://www.hkd.mlit.go.jp/ky/jg/koujikanri/slo5pa000001g8o9.html", nonum="総額の書かれていない", fact="<strong>元の資料</strong>：この局の分は「入札結果」の一覧から作った。ほかの局の「契約の公表」の一覧とは資料が違う。金額は税抜きで書かれているため、1.1倍して税込みにそろえた。")
if U.ONLY == 2024: U.SRC["thr"].update(fact="<strong>4か月分だけ</strong>：公表ページに残っているのが2024年12月から2025年3月の分だけだったため、4〜11月の契約は入っていない。1年分の合計ではない。")
if U.ONLY == 2024: U.SRC["mhlw"].update(fact="<strong>変更契約</strong>：前の年度に結んだ契約を変更したものも、一覧に載っているとおりに1件と数えた。変更前と変更後の2つの金額が書かれているものは、変更後の金額にした。")
if U.ONLY == 2024: U.SRC["mhon"].update(fact="<strong>入れていない契約</strong>：公表資料の契約日が令和6年度の外になっている15件は、書きまちがいとみられるが確かめられないため、入れていない。")
if U.ONLY == 2024: U.SRC["kunai"].update(fact="<strong>入れていない契約</strong>：公表資料の契約日が令和6年度の外になっている2件は、書きまちがいとみられるが確かめられないため、入れていない。")
if U.ONLY == 2024: U.SRC["atla"].update(fact="<strong>役所がまとめた実績との比較</strong>：防衛装備庁が別に公表している「令和6年度中央調達における調達実績」は7,994件・5兆7,943億円。このサイトの集計のほうが158件・約277億円少ない。1件ずつの公表に出ていない契約があるとみられるが、差の内訳は公表資料からは分からない。")
if U.ONLY == 2024: U.SRC["daj"].update(page="https://www.digital.go.jp/procurement/proper-public-procurement/2024")
def hkd():
    """北海道開発局の「入札結果公表用様式」。「落札」と書かれた行だけが契約になったもの。2025年度の分で、以前の集計（3,472件）と件数も合計も一致することを確かめた"""
    out = []
    for p in sorted((U.RAW / "hkd").glob("*.xlsx")):
        rows = list(openpyxl.load_workbook(p, data_only=True).worksheets[0].iter_rows(values_only=True)); h = next(i for i, r in enumerate(rows) if any(NF(c) == "契約日" for c in r))
        H = [NF(c).replace(" ", "") for c in rows[h]]; am = [i for i, c in enumerate(rows[h + 2]) if NF(c) == "金額"]; f = lambda k: next(i for i, c in enumerate(H) if c.startswith(k)); works = "工事名" in H
        ix = dict(name=f("工事名" if works else "業務名"), date=f("契約日"), how=f("入札方式"), party=f("入札業者名"), plan=f("予定価格"), est=f("見積金額"), note=f("備考"))
        for i, r in enumerate(rows[h + 3:], h + 4):
            if NF(r[ix["note"]]) != "落札": continue
            a = r[ix["est"]] or next(r[j] for j in reversed(am) if r[j]); pl = r[ix["plan"]]; d = r[ix["date"]]; m = NF(r[ix["how"]]); zu = "随意契約" in m or "プロポーザル" in m
            out.append(dict(src="hkd", y=d.year, m=d.month, kind="随意契約" if zu else "競争入札", works=works, name=NF(r[ix["name"]]), date=f"{d:%Y-%m-%d}", party=NF(r[ix["party"]]), hojin="", plan=round(pl * 1.1) if pl else None, amount=round(a * 1.1), raw="", rate=a / pl if pl else None, note="", row=i))
    return out
def tasu(R, js, F):
    """関東地方整備局：公表の一覧（契約の公表）に載っていない契約を、2026年春に集めた「入札結果」の一覧から足す。契約名、または契約日・金額が同じものは、載っているとみなす。金額が公表の対象（工事250万円・業務100万円を超えるもの）に届かないものは足さない"""
    K = lambda s: re.sub(r"\s", "", NF(s)); mine = [r for r in R if r["src"] == "ktr"]; a = {K(r["name"]) for r in mine}; b = {(r["date"], r["amount"]) for r in mine}; out = []
    for i, r in enumerate(json.load(open(U.ROOT / js))["all_cases"]):
        y, m = map(int, r["contract_date"].split("-")[:2]); amt = round(r["contract_amount_excl"] * 1.1); works = r["kind"] == "工事"
        if U.fy(y, m) != U.ONLY or K(r["project"]) in a or (r["contract_date"], amt) in b or amt <= (2.5e6 if works else 1e6): continue
        zu = "随意契約" in r["method"] or "プロポーザル" in r["method"]
        out.append(dict(src="ktr", y=y, m=m, kind="随意契約" if zu else "競争入札", works=works, name=NF(r["project"]), date=r["contract_date"], party=NF(r["company"]), hojin="", plan=round(r["predicted_excl"] * 1.1) if r["predicted_excl"] else None, amount=amt, raw="", rate=r["rate_pct"] / 100 if r["rate_pct"] else None, note="入札結果の一覧から", row=i + 1))
    U.SRC["ktr"]["fact"] = f"<strong>足した契約</strong>：毎月の契約の一覧に載っていない{len(out)}件・{U.oku(sum(r['amount'] for r in out))}億円は、同じ局の「入札結果」の一覧から足した（{F}）。税抜きの金額を1.1倍して税込みにそろえた。"
    print("関東に足した", len(out), U.oku(sum(r["amount"] for r in out))); return R + out
def one(s):
    U.problems.clear(); U.soft.clear()
    if s == "hkd": return s, hkd(), []
    f = {f"{s}/{p.name}": p.read_bytes() for p in (U.RAW / s).glob("*") if p.suffix in (".xlsx", ".xls", ".pdf")}
    return s, (U.load(f) if f else []), list(U.problems)
def main():
    now = datetime.datetime.now(U.JST); new = f"{now:%Y年%-m月%-d日}"; R = []; P = []
    with mp.Pool(6) as p:
        for s, r, q in p.imap(one, [s for s in U.SRC if (U.RAW / s).exists()]): R += r; P += q
    R = tasu([r for r in R if U.fy(r["y"], r["m"]) == 2024], "mlit_kanto_dl/kanto_r6_all.json", "2024年5月の業務と、2025年3月の工事"); bad = [x for x in P if "契約日が年度に入らない" not in x]; print("年度の外", len(P) - len(bad), "ほかの問題", len(bad), bad[:20])
    for r in R:
        if r["src"] == "daj" and r["party"] == "個人": r["party"] = "個人（名前は書かれていない）"
        # 個人の名前が入っている相手（店の名前や県の名前だけにする）
        q = re.sub(r"\s", "", r["party"])
        if re.match("本阿.雅夫", q): r["party"] = "個人（名前は載せていません）"
        elif re.match("渡.みすや", q): r["party"] = q[:5]
        elif q.startswith("井上修造園"): r["party"] = "井上修造園"
        elif re.match("..県知事", q): r["party"] = q[:3]
        elif "代表取締役" in q: r["party"] = q.split("代表取締役")[0]
        if r["amount"] is not None and (r["amount"] < 0 or r["amount"] > 5e11): print("金額を確かめる", r["src"], r["name"][:40], r["amount"])
    U.problems.clear(); js, csvs, ent = U.build(R, now, [], {k: new for k in U.SRC}); print("問題", U.problems); W = U.W
    d = json.loads(js[js.index("{"):js.rindex("}") + 1]); L = d["years"]["2024"]
    for m in L: m["closed"] = 1
    e = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    s = re.sub(r'("src(?:_key)?":"\w+?_auto)"', r'\g<1>24"', e(L))
    (W / "contracts_fy2024.js").write_text('/* 終わった年度のデータ（auto/legacy2024.py で作成。自動更新の対象外） */\n(function(A){A.years["2024"]=' + s + ";\nvar s=" + e({k + "24": v for k, v in d["sources"].items()}) + ";for(var k in s)A.sources[k]=s[k];})(window.FOJ_AUTO=window.FOJ_AUTO||{years:{},sources:{},log:[]});\n", encoding="utf-8")
    for k, x in ent.items(): (W / k).write_text(x, encoding="utf-8")
    for y, t in csvs.items(): (W / f"contracts_fy{y}.csv").write_text(t, encoding="utf-8")
    print(len(R), "件", U.oku(sum(r["amount"] or 0 for r in R)), "役所", len(L))
if __name__ == "__main__": main()
