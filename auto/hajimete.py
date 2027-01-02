"""契約を「初めて見つけた日」を記録する（自動更新の最後に動く）。
  data/auto/first_seen_keys.txt  これまでに見た契約の印（1行＝1契約）
  data/auto/first_seen.json      役所ごとの、前に確かめた日
  datasets/first_seen.csv        記録を始めた後に見つけた契約。1行＝1契約。過去の行は書き直さない
公表された日は「その前に確かめた日」より後で「初めて見つけた日」までのあいだ。初めて集めた役所の分は、いつ公表されたか分からないので一覧に入れない。"""
import csv, datetime, hashlib, json, pathlib, re, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEYS = ROOT / "data/auto/first_seen_keys.txt"; META = ROOT / "data/auto/first_seen.json"; OUT = ROOT / "datasets/first_seen.csv"
FROM = 2026   # 自動で集めている年度だけ
HEAD = ["初めて見つけた日", "その前に確かめた日", "種類", "省庁", "公表月分", "契約日", "契約名", "相手方", "法人番号", "契約金額_円", "契約日から見つけるまでの日数"]
h = lambda *a: hashlib.sha256("\t".join(a).encode()).hexdigest()[:14]

def iso(s):
    m = re.fullmatch(r"(\d+)年(\d+)月(\d+)日", s or ""); return f"{int(m[1])}-{int(m[2]):02d}-{int(m[3]):02d}" if m else ""

def days(a, b):
    try: n = (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
    except ValueError: return ""
    return n if n >= 0 else ""

def main(root=ROOT):
    rows = []; checked = {}
    for p in sorted((ROOT / "datasets").glob("contracts_fy*.csv")):
        y = p.stem[-4:]
        if int(y) < FROM: continue
        with open(p, encoding="utf-8-sig") as f: rows += list(csv.DictReader(f))
        t = (ROOT / f"data/auto/top_fy{y}.js").read_text(encoding="utf-8"); t = t[t.index(f"years[{y}]=") + len(f"years[{y}]="):].strip().rstrip(";")
        for o in json.loads(t)["offices"]: checked[o["name"]] = max(checked.get(o["name"], ""), iso(o["checked"]))
    if not rows: raise SystemExit("契約が0件")
    old = {tuple(x.split(" ")) for x in KEYS.read_text().split("\n") if x} if KEYS.exists() else set()
    strict = {a for a, _ in old}; was = collections.Counter(b for _, b in old); cur = collections.Counter(); nth = collections.Counter(); L = []
    for r in rows:
        who = r["法人番号"] or r["相手方"]; b = h(r["省庁"], r["契約名"], r["契約日"]); k = (r["省庁"], r["契約名"], r["契約日"], who, r["契約金額_円"], r["契約金額_数字以外の記載"])
        nth[k] += 1; L.append((h(*k, str(nth[k])), b, r)); cur[b] += 1
    meta = json.loads(META.read_text()) if META.exists() else {}; prev = meta.get("checked", {}); new = []
    for a, b, r in L:
        if a in strict or r["省庁"] not in prev: continue
        day = checked.get(r["省庁"]) or ""
        new.append([day, prev[r["省庁"]], "内容が変わった契約" if was[b] and cur[b] <= was[b] else "新しい契約", r["省庁"], r["公表月分"], r["契約日"], r["契約名"], r["相手方"], r["法人番号"], r["契約金額_円"], days(r["契約日"], day)])
    first = not OUT.exists()
    with open(OUT, "a", encoding="utf-8-sig" if first else "utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if first: w.writerow(HEAD)
        w.writerows(new)
    KEYS.write_text("\n".join(sorted({f"{a} {b}" for a, b, _ in L} | {" ".join(x) for x in old})) + "\n")
    META.write_text(json.dumps(dict(start=meta.get("start") or max(checked.values()), checked={**prev, **checked}), ensure_ascii=False, indent=1) + "\n")
    print("初めて見つけた契約", sum(x[2] == "新しい契約" for x in new), "件／内容が変わった契約", sum(x[2] != "新しい契約" for x in new), "件")
if __name__ == "__main__": main()
