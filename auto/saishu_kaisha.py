"""再就職の公表（非公開の foj-council の raw/saishu/*_siryou3-1.xlsx）を、再就職先の名前ごとにまとめ、data/saishu_kaisha.js を作る。会社ごとの画面で使う。
国の契約を受けた会社・団体と、名前がまったく同じ再就職先だけを入れる（契約のない再就職先の人の氏名は配らない）。個人の事務所や自営業は入れない。
会社が増えるので、契約データを更新するたびに作り直す。
原本がないとき（公開側の自動更新）は、前回の結果に、新しく契約の一覧に出てきた会社の分だけを datasets/reemployment.csv（氏名なし）から足す。その分の氏名は空で、手元で動かすと入る。
使い方: python3 auto/saishu_kaisha.py"""
import collections, csv, datetime, json, re, unicodedata, openpyxl
from saishu import RAW, ROOT, YEARS, rows, s, n as N
def key(x):
    x = re.sub(r"\s+", "", unicodedata.normalize("NFKC", s(x))).lower().replace("髙", "高").replace("﨑", "崎")
    for s1, s2 in (("(株)", "株式会社"), ("(有)", "有限会社"), ("(一財)", "一般財団法人"), ("(一社)", "一般社団法人"), ("(公財)", "公益財団法人"), ("(公社)", "公益社団法人")): x = x.replace(s1, s2)   # index.html の KN と同じにする
    return re.sub(r"[‐‑–—―ー−]", "-", x)
ORG = r"株式会社|有限会社|合同会社|法人|機構|協会|組合|財団|公社|銀行|金庫|大学"
def day(v):
    if isinstance(v, (int, float)): v = datetime.datetime(1899, 12, 30) + datetime.timedelta(days=int(v))
    assert hasattr(v, "strftime"), v
    return v.strftime("%Y-%m-%d")
def contractors():
    out = set()
    for p in (ROOT / "data/auto").glob("search_fy*.js"):
        t = p.read_text(encoding="utf-8"); i = t.index("]={") + 2; out |= {key(c[0]) for c in json.loads(t[i:].rstrip().rstrip(";"))["co"] if not c[2]}
    assert len(out) > 1000, "契約の会社の一覧が読めない"
    return out
def people(L):
    """同じ人の届出をまとめる。氏名と離職日が同じ、または氏名・元の役職・年齢が同じときだけ同じ人とみなす（迷うものは別の人のまま）。
    戻り値: 届出の番号 → その人の届出の並び"""
    G = collections.defaultdict(list)
    for r in L: G[r["n"]].append(r)
    out = {}; split = 0
    for v in G.values():
        P = []
        for r in v:
            hit = [p for p in P if any((r["left"] and r["left"] == q["left"]) or (N(r["post"]) == N(q["post"]) and r["age"] == q["age"]) for q in p)]
            P = [p for p in P if p not in hit] + [sum(hit, []) + [r]]
        split += len(P) > 1
        for p in P:
            p.sort(key=lambda r: r["day"], reverse=True)
            for r in p: out[r["no"]] = p
    return out, split
def write(D, PS):
    (ROOT / "data/saishu_kaisha.js").write_text("// 内閣人事局の公表資料から auto/saishu_kaisha.py が作成。手で直さない\nwindow.FOJ_OB=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\nwindow.FOJ_PS=" + json.dumps(PS, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
def without_raw(CO):
    m = re.search(r"FOJ_OB=(.*?);\nwindow\.FOJ_PS=(.*);\n", (ROOT / "data/saishu_kaisha.js").read_text(encoding="utf-8"), re.S); D, PS = json.loads(m[1]), json.loads(m[2]); new = collections.defaultdict(list)
    with open(ROOT / "datasets/reemployment.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            q = key(r["再就職先"])
            if "載せていません" in q or q in D or q not in CO or not re.search(ORG, q): continue
            new[q].append([r["再就職日"], r["離職した時の官職"], r["再就職先での地位"], "", f'{r["公表の年度"]} {r["公表の番号"]}番'])
    for v in new.values(): v.sort(reverse=True)
    D.update(new); write(D, PS); print("原本なし。前回のまま", len(D) - len(new), "社、新しい会社", len(new), "社", list(new)[:5])
def main():
    CO = contractors(); other = 0
    if not RAW.exists(): return without_raw(CO)
    D = collections.defaultdict(list); n = skip = 0; ALL = []; OB = []
    for y, k, u in YEARS:
        for r in rows(y, "siryou3-1"):
            if not re.fullmatch(r"\d+", s(r[0])): continue
            n += 1; q = key(r[11]); person = re.sub(r"[\s・･]+", "", s(r[1])); f = lambda x: re.sub(r"\s+", " ", s(x)).strip()
            kojin = not re.search(ORG, q) and bool(re.search("自営|事務所|開業", q)) or person in q or len(s(r[1]).split()[0]) > 1 and s(r[1]).split()[0] in q and "事務所" in q
            e = dict(n=person, day=day(r[10]), left=s(r[9]), age=s(r[2]), post=f(r[3]), to="自営業・個人の事務所" if kojin else f(r[11]), title="" if kojin else f(r[13]), no=f"令和{k}年度 {int(s(r[0]))}番"); ALL.append(e)
            if not re.search(ORG, q) or re.search("事務所$", q): skip += 1; continue
            if q not in CO: other += 1; continue
            a, b = f(r[3]), f(r[13])
            for w in {person, *s(r[1]).split()}: assert len(w) < 2 or w not in a + b or len(w) < 3, (y, r[0], a, b)   # 氏名が役職の欄に混ざっていない
            D[q].append([day(r[10]), a, b, f(r[1]), e["no"]]); OB.append((D[q][-1], e))
    PP, split = people(ALL); ids = {}; PS = []
    for row, e in OB:
        p = PP[e["no"]]; places = len({key(x["to"]) for x in p})
        if places < 2: continue
        if id(p) not in ids: ids[id(p)] = len(PS); PS.append([[x["day"], x["to"], x["title"], x["no"]] for x in p])
        row += [places, ids[id(p)]]
    for v in D.values(): v.sort(reverse=True)
    write(D, PS)
    print("公表", n, "入れなかった（自営業・個人の事務所など）", skip, "契約のない再就職先", other, "入れた", sum(map(len, D.values())), "再就職先", len(D), "2か所以上の人", len(PS), "同じ氏名で別の人とした組", split)
if __name__ == "__main__": main()
