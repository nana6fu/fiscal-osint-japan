"""自動更新の結果を ntfy でスマホに知らせる。宛先は GitHub Secrets の NTFY_TOPIC。空なら何もしない。
通知が送れなくても、更新そのものは失敗にしない。"""
import collections, datetime, json, os, pathlib, subprocess, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "auto"))

def message(old, new, status, stop, names):
    today = "{0.year}年{0.month}月{0.day}日".format(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))))
    tot = lambda d: (sum(v[0] for v in d["months"].values()), sum(v[1] for v in d["months"].values()))
    held = [x[4:] for x in stop.splitlines() if x.startswith("### ")]
    if status != "success" and not held: return "FOJ 更新が止まりました", "サイトは前回のままです。Claudeにこの通知を見せてください。", "high"
    (n0, a0), (n1, a1) = tot(old), tot(new); c = collections.Counter()
    for k in set(old["months"]) | set(new["months"]):
        c[k.split(":")[0]] += new["months"].get(k, [0])[0] - old["months"].get(k, [0])[0]
    B = [f"2026年度の契約 {n1:,}件（{n1-n0:+,}件）" if n1 != n0 else f"新しい契約はありません（{n1:,}件のまま）", f"合計 {a1/1e8:,.0f}億円"]
    B += [f"・{names.get(s, s)} {d:+,}件" for s, d in c.most_common(6) if d]
    try:   # 新しく公表された契約の、金額の大きいもの
        K = json.loads((ROOT / "data/auto/kizuki.js").read_text(encoding="utf-8").split("window.FOJ_KZ=")[1].rstrip().rstrip(";"))
        if n1 > n0 and K["day"] == str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()): B += ["新しい大きな契約："] + [f"・{r['c'][:18]} {(r['a'] or 0)/1e8:,.1f}億円「{r['t'][:24]}」" for r in K["new"]["rows"][:3]]
    except Exception: pass
    late = [names.get(s, s) for s, d in new["sources"].items() if d != today and names.get(s, s) not in held]
    if late: B.append("つながらず前回のまま：" + "、".join(late) + "（次回また見に行きます）")
    if held: B.append("確認が必要：" + "、".join(held) + "（前回のまま。Claudeに見せてください）")
    return ("FOJ 一部が止まりました", "\n".join(B), "high") if held else ("FOJ 自動更新 完了", "\n".join(B), "default")

if __name__ == "__main__":
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic: print("宛先が未登録なので、通知しない"); sys.exit(0)
    try:
        try:
            import update; names = {k: v["name"] for k, v in update.SRC.items()}
        except Exception: names = {}
        old = json.loads(subprocess.check_output(["git", "show", os.environ["GITHUB_SHA"] + ":data/auto/state.json"], cwd=ROOT))
        new = json.loads((ROOT / "data/auto/state.json").read_text()); s = ROOT / "auto/stop.txt"
        t, b, p = message(old, new, os.environ.get("JOB_STATUS", ""), s.read_text() if s.exists() else "", names)
        body = dict(topic=topic, title=t, message=b, priority={"high": 4, "default": 3}[p], click="https://nana6fu.github.io/fiscal-osint-japan/?y=2026")
        urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/", json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=20)
        print("通知した")
    except Exception as e: print("通知を送れなかった:", type(e).__name__)
