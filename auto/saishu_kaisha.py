"""再就職の公表（data/saishu/*_siryou3-1.xlsx）を、再就職先の名前ごとにまとめ、data/saishu_kaisha.js を作る。会社ごとの画面で使う。
国の契約を受けた会社・団体と、名前がまったく同じ再就職先だけを入れる（契約のない再就職先の人の氏名は配らない）。個人の事務所や自営業は入れない。
会社が増えるので、契約データを更新するたびに作り直す。
使い方: python3 auto/saishu_kaisha.py"""
import collections, datetime, json, re, unicodedata, openpyxl
from saishu import ROOT, YEARS, rows, s
def key(x):
    x = re.sub(r"\s+", "", unicodedata.normalize("NFKC", s(x))).lower().replace("髙", "高").replace("﨑", "崎")
    return re.sub(r"[‐‑–—―ー−]", "-", x.replace("(株)", "株式会社").replace("(有)", "有限会社"))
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
def main():
    CO = contractors(); other = 0
    D = collections.defaultdict(list); n = skip = 0; seen = collections.Counter()
    for y, k, u in YEARS:
        for r in rows(y, "siryou3-1"):
            if not re.fullmatch(r"\d+", s(r[0])): continue
            n += 1; q = key(r[11]); person = re.sub(r"[\s・･]+", "", s(r[1]))
            if not re.search(ORG, q) or re.search("事務所$", q): skip += 1; continue
            if q not in CO: other += 1; continue
            f = lambda x: re.sub(r"\s+", " ", s(x)).strip(); a, b = f(r[3]), f(r[13])
            for w in {person, *s(r[1]).split()}: assert len(w) < 2 or w not in a + b or len(w) < 3, (y, r[0], a, b)   # 氏名が役職の欄に混ざっていない
            D[q].append([day(r[10]), a, b, f(r[1]), f"令和{k}年度 {int(s(r[0]))}番"])
    for v in D.values(): v.sort(reverse=True)
    (ROOT / "data/saishu_kaisha.js").write_text("// 内閣人事局の公表資料から auto/saishu_kaisha.py が作成。手で直さない\nwindow.FOJ_OB=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print("公表", n, "入れなかった（自営業・個人の事務所など）", skip, "契約のない再就職先", other, "入れた", sum(map(len, D.values())), "再就職先", len(D))
if __name__ == "__main__": main()
