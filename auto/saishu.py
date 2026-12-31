"""内閣人事局の「国家公務員の再就職状況の公表」（年度ごと）を読み、data/reemployment_data.js を作る。
使い方: python3 auto/saishu.py      （元のExcelは氏名が入っているので、非公開の foj-council の raw/saishu/ に置いてある。隣に foj-council があるときだけ動く）
検算に合わないときは書き出さずに止まる。"""
import collections, json, pathlib, re, unicodedata, openpyxl
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "foj-council/raw/saishu"
B = "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/"
YEARS = [("r07", 7, B + "r08/kouhyou_1002.html"), ("r06", 6, B + "r07/kouhyou_0926.html"), ("r05", 5, B + "r06/kouhyou_0924.html"),
         ("r04", 4, B + "r05/kouhyou_0331.html"), ("r03", 3, B + "index.html")]
KUBUN = ["国・地方公共団体の機関", "独立行政法人", "国立大学法人", "特殊法人", "認可法人", "公益社団・公益財団法人", "一般社団・一般財団法人",
         "学校法人・社会福祉法人・更生保護法人", "その他の非営利法人", "営利法人", "自営業", "その他"]
def s(v): return "" if v is None else str(v).strip()
def n(x): return re.sub(r"[\s・･]+", "", unicodedata.normalize("NFKC", s(x)))
def rows(y, name):
    return [list(r) for r in openpyxl.load_workbook(RAW / f"{y}_{name}.xlsx", data_only=True).worksheets[0].iter_rows(values_only=True)]
def table(y, name):
    """名前 → 数字の並び（合計行まで）"""
    out = []
    for r in rows(y, name):
        lab = next((n(c) for c in r if isinstance(c, str) and c.strip()), ""); num = [int(c) for c in r if isinstance(c, (int, float)) and not isinstance(c, bool)]
        if lab and num: out.append((lab, num))
    return out
def same(a, b):
    """同じ人とみなす条件: 氏名が同じで、官職が同じ。または、年齢・離職日が同じで、かっこの外の官職が一方に含まれる（書き方の違い）"""
    if a["n"] != b["n"]: return False
    if n(a["post"]) == n(b["post"]): return True
    f = lambda x: re.sub(r"\(.*\)$", "", n(x))
    return a["age"] == b["age"] and a["left"] == b["left"] and (f(a["post"]) in f(b["post"]) or f(b["post"]) in f(a["post"]))
def year(y, k, url):
    head = "".join(s(c) for r in rows(y, "siryou3-1")[:9] for c in r); num = "０１２３４５６７８９"
    assert f"令和{num[k]}年４月１日～令和{num[k+1]}年３月31日分" in head, (y, "期間")
    v = [r for r in rows(y, "siryou3-1") if re.fullmatch(r"\d+", s(r[0]))]
    assert [int(s(r[0])) for r in v] == list(range(1, len(v) + 1)), (y, "番号")
    t = table(y, "todokede_kubunbetsu"); order = []; total = fusho = None
    for lab, c in t:
        c = [c[0], c[1], c[2], next(x for x in c[3:] if x == c[0] + c[1] + c[2])]
        if lab == "府省等計": fusho = c; assert sum(x[1] for x in order) == c[2], (y, "府省等計")
        elif lab.startswith("特定地方警務官"): kei = c
        elif lab == "行政執行法人計": gyo = c
        elif lab == "合計": total = c
        else: order.append(("行政執行法人" if fusho else lab, c[2]))
    assert total == [a + b + c for a, b, c in zip(fusho, kei, gyo)] and sum(x[1] for x in order) == len(v) == fusho[2] + gyo[2], (y, "合計")
    lab = [a for a, c in order for _ in range(c)]
    ps = []; idx = collections.defaultdict(list)
    for r, m in zip(v, lab):
        assert all(s(r[i]) for i in (1, 3, 11, 13)), (y, r[0], "空欄")
        d = dict(n=n(r[1]), name=s(r[1]), post=re.sub(r"\s+", " ", s(r[3])), age=s(r[2]), left=s(r[9]), m=m)
        p = next((q for q in idx[d["n"]] if same(q, d)), None)
        if not p: p = dict(d, dest=[]); ps.append(p); idx[d["n"]].append(p)
        assert p["m"] == m, (y, r[0], "省庁が違う")
        p["dest"].append({"name": re.sub(r"\s+", " ", s(r[11])), "title": re.sub(r"\s+", " ", s(r[13])), "business": re.sub(r"\s+", " ", s(r[12]))})
    for p in ps: p["places"] = len({re.sub("^自営$", "自営業", n(d["name"])) for d in p["dest"]})
    f = lambda key, k: sum(1 for p in ps if key(p) >= k); nd = lambda p: len(p["dest"]); pl = lambda p: p["places"]
    kub = next(c for a, c in table(y, "saishushoku_kubunbetsu") if a == "合計")[:13]
    assert sum(kub[:12]) == kub[12] == total[3], (y, "区分")
    mins = collections.OrderedDict()
    for p in ps:
        if pl(p) >= 3: mins.setdefault({"国家公安委員会": "国家公安委員会・警察庁"}.get(p["m"], p["m"]), []).append(p)
    for a in mins: mins[a] = [{"name": p["name"], "post": p["post"], "places": p["places"], "destinations": p["dest"]} for p in sorted(mins[a], key=lambda p: (-pl(p), -nd(p)))]
    return {"meta": {"period": f"令和{k}年4月1日〜令和{k+1}年3月31日", "url": url, "total_all": total[3], "in_office": total[0], "before": total[1], "police": kei[2],
                     "total_filings": len(v), "unique_persons": len(ps), "places_2plus": f(pl, 2), "places_3plus": f(pl, 3), "places_4plus": f(pl, 4), "places_5plus": f(pl, 5), "kubun": list(zip(KUBUN, kub[:12]))}, "ministries": mins}
def main():
    D = {y: year(y, k, u) for y, k, u in YEARS}
    out = {"years": [{"key": y, "label": f"令和{k}年度" + ("（最新）" if i == 0 else "")} for i, (y, k, u) in enumerate(YEARS)], "default": YEARS[0][0],
           "source_url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/nendokouhyo.html", "source_label": "内閣人事局 国家公務員の再就職状況の公表（年度ごと）", "data": D}
    (ROOT / "data/reemployment_data.js").write_text("// 内閣人事局の公表資料から auto/saishu.py が作成。手で直さない\nvar REEMPLOYMENT_DATA = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    for y in D: m = dict(D[y]["meta"]); m.pop("url"); print(y, m, {a: len(b) for a, b in D[y]["ministries"].items()})
if __name__ == "__main__": main()
