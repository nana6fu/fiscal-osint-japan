"""2025年度だけ：いま役所のサイトから取り直せない2つの局（中国・北海道）の入札結果を、2026年春に集めた手元の資料（mlit_*_dl/*_r7_all_full.json）から足し、
search_fy2025.js・top_fy2025.js・contracts_fy2025.csv・auto2025.js を作る。1回だけ使う。
使い方: FOJ_FY=2025 FOJ_WORK=<集めた資料の置き場> FOJ_NEW=<今回集めた役所> python3 auto/legacy2025.py
手元の資料の契約金額は税抜き。ほかの局の7,500件あまりで、1.1倍すると公表資料の契約金額（税込み）と合うことを確かめた。"""
import datetime, json, os, re, unicodedata, sys
import update as U
from legacy2024 import tasu
P = U.ROOT; NF = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s or "")).strip()
U.SRC["cgr"] = dict(U.SRC["thr"], name="国土交通省 中国地方整備局", page="https://www.cgr.mlit.go.jp/", src="国土交通省 中国地方整備局 入札結果")
for k, n, u in (("hkd", "北海道開発局", "https://www.hkd.mlit.go.jp/"),): U.SRC[k] = dict(U.SRC["thr"], name="国土交通省 " + n, page=u, src=f"国土交通省 {n} 入札結果")
FACT = "<strong>元の資料</strong>：この局の分は、2026年春に集めた「入札結果」の一覧から作った。ほかの局の「契約の公表」の一覧とは資料が違う。金額は税抜きで書かれているため、1.1倍して税込みにそろえた。"
for k in ("cgr", "hkd"): U.SRC[k].update(fact=FACT, extra="", nonum="総額の書かれていない")
U.SRC["atla"].update(fact="<strong>役所がまとめた実績との比較</strong>：防衛装備庁が別に公表している「中央調達における令和7年度調達実績」は6,660件・4兆7,887億円。このサイトの集計のほうが52件・約596億円少ない。1件ずつの公表に出ていない契約があるとみられるが、差の内訳は公表資料からは分からない。")
U.SRC["fukko"].update(fact="<strong>福島国際研究教育機構（F-REI）の敷地整備</strong>：都市再生機構との103.54億円の随意契約が、この年度の合計の半分あまりを占める。公表資料には、公募したところ、ほかに参加の意思を示した者がいなかったことが、理由として書かれている。")
U.SRC["mhon"].update(fact="<strong>入れていない契約</strong>：公表資料の契約日が令和7年度の外になっている、または空欄の3件は、書きまちがいとみられるが確かめられないため、入れていない。")
# デジタル庁：令和7年度は年度別のページに12か月分ある（2026年12月30日に取り込み）。4〜12月分だけの以前の集計（343件・1,599億円）と一致することを確かめた
GSS = "ガバメントソリューションサービス"
U.SRC["daj"].update(page="https://www.digital.go.jp/procurement/proper-public-procurement/2025", nonum="契約金額の欄が「法定金額」や外国の通貨になっている")
order = list(U.ORDER); order.insert(order.index("skr"), "cgr"); U.SRC = {k: U.SRC[k] for k in order}
def legacy(k, d):
    L = json.load(open(P / f"mlit_{d}_dl/{d}_r7_all_full.json"))["all_cases"]; out = []
    for i, r in enumerate(L):
        y, m = map(int, r["contract_date"].split("-")[:2]); zu = "随意契約" in r["method"] or "プロポーザル" in r["method"]
        out.append(dict(src=k, y=y, m=m, kind="随意契約" if zu else "競争入札", works=r["kind"] == "工事", name=NF(r["project"]), date=r["contract_date"], party=NF(r["company"]), hojin="", plan=round(r["predicted_excl"] * 1.1) if r["predicted_excl"] else None,
                        amount=round(r["contract_amount_excl"] * 1.1), raw="", rate=r["rate_pct"] / 100 if r["rate_pct"] else None, note="", row=i + 1))
    return out
def main():
    now = datetime.datetime.now(U.JST); st = json.loads(U.STATE.read_text()); R = []; new = f"{now:%Y年%-m月%-d日}"
    for s in U.SRC:
        if s in ("cgr", "hkd"): R += legacy(s, {"cgr": "chugoku", "hkd": "hokkaido"}[s]); continue
        f = {f"{s}/{p.name}": p.read_bytes() for p in (U.RAW / s).glob("*") if p.suffix in (".xlsx", ".xls", ".pdf")}
        if f: R += U.load(f)
    # 手元の資料には、同じ年度の外の契約が混ざっていないか
    R = tasu([r for r in R if U.fy(r["y"], r["m"]) == 2025], "mlit_kanto_dl/kanto_r7_all_full.json", "2026年3月の工事など"); U.problems.clear()
    for r in R:
        if re.match(r"Sky\s*株式\s*(/\s*)?大阪府", r["party"], re.I): r["party"] = re.sub(r"^Sky\s*株式\s*(/\s*)?大阪府", "Sky株式会社 / 大阪府", r["party"], flags=re.I)   # 公表資料の書き落とし
        if r["src"] == "daj" and r["party"] == "個人": r["party"] = "個人（名前は書かれていない）"
    g = [r for r in R if r["src"] == "daj" and GSS in r["name"] and r["amount"] is not None]; d = [r for r in R if r["src"] == "daj"]
    U.SRC["daj"]["fact"] = f"<strong>各省庁のパソコンやネットワークをまとめる仕組み（GSS）</strong>：契約名に「{GSS}」とあるものが{len(g)}件、{U.oku(sum(r['amount'] for r in g))}億円で、合計の{sum(r['amount'] for r in g)/sum(r['amount'] or 0 for r in d)*100:.0f}%を占める。"
    was = dict(re.findall(r'"id":"(\w+)","name":"[^"]+","checked":"([^"]*)"', (P / "data/auto/contracts_fy2025.js").read_text(encoding="utf-8")))   # 今回集め直していない役所は、前の確認日のまま
    ck = {**st["sources"], **{k: new for k in U.SRC}}; ck.update({k: v for k, v in was.items() if k not in os.environ.get("FOJ_NEW", "").split(",")})
    js, csvs, ent = U.build(R, now, [], ck)
    print("問題", U.problems); W = U.W
    d = json.loads(js[js.index("{"):js.rindex("}") + 1]); L = d["years"]["2025"]   # 終わった年度なので closed の印をつけ、出典の名前を 2026年度の分とぶつからないようにする
    for m in L: m["closed"] = 1
    e = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    s = re.sub(r'("src(?:_key)?":"\w+?_auto)"', r'\g<1>25"', e(L))
    (W / "contracts_fy2025.js").write_text('/* 終わった年度のデータ（auto/legacy2025.py で作成。自動更新の対象外） */\n(function(A){A.years["2025"]=' + s + ";\nvar s=" + e({k + "25": v for k, v in d["sources"].items()}) + ";for(var k in s)A.sources[k]=s[k];})(window.FOJ_AUTO=window.FOJ_AUTO||{years:{},sources:{},log:[]});\n", encoding="utf-8")
    for k, x in ent.items(): (W / k).write_text(x, encoding="utf-8")
    for y, t in csvs.items(): (W / f"contracts_fy{y}.csv").write_text(t, encoding="utf-8")
    print(len(R), "件", U.oku(sum(r["amount"] or 0 for r in R)))
if __name__ == "__main__": main()
