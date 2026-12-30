"""週1回の新着メール（Buttondown）の下書きを作る。新着がなければ何もしない。
中身：新しい記事（articles/index.html の日付）／新しく公表された大きな契約（kizuki.js の new）／サイトに増えたもの（auto/oshirase.json）
送信はしない。下書きを置くだけで、送るのは HIKO さん。鍵は GitHub Secrets の BUTTONDOWN_API_KEY。
  python auto/mail.py          下書きを表示する
  python auto/mail.py --draft  Buttondown に下書きとして置く"""
import datetime, html, json, os, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = "https://nana6fu.github.io/fiscal-osint-japan/"
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
FIRST = datetime.date(2026, 12, 30)   # 第1号を送った日。ここまでの分は送信済み
new = lambda d: d > FIRST and 1 <= (TODAY - d).days <= 7   # 前の月曜から昨日まで。送る当日に出した記事は次の週に入れる（抜けも重なりもなくす）
recent = lambda d: d > FIRST and 0 <= (TODAY - d).days < 7   # 契約は、当日の朝の自動更新の分から
txt = lambda s: re.sub(r"([\\`*_\[\]<>#|~])", r"\\\1", html.unescape(re.sub(r"<[^>]+>", "", s)).strip())
yen = lambda a: f"{a/1e8:,.1f}億円" if a else "金額の記載なし"

def articles():
    t = (ROOT / "articles/index.html").read_text(encoding="utf-8")
    for c in re.findall(r'(?s)<article class="article-card">(.*?)</article>', t):
        d = re.search(r"(20\d\d)/(\d+)/(\d+)", c); a = re.search(r'card-title"><a href="([^"]+)">(.*?)</a>', c, re.S); s = re.search(r'(?s)card-subtitle">(.*?)</p>', c)
        if d and a and new(datetime.date(*map(int, d.groups()))): yield txt(a[2]), SITE + "articles/" + a[1], txt(s[1]) if s else ""

def build():
    A = list(articles()); N = [x for x in json.loads((ROOT / "auto/oshirase.json").read_text(encoding="utf-8")) if new(datetime.date.fromisoformat(x["day"]))]
    K = json.loads((ROOT / "data/auto/kizuki.js").read_text(encoding="utf-8").split("window.FOJ_KZ=")[1].rstrip().rstrip(";"))["new"]
    fresh = K["n"] and any(recent(datetime.date.fromisoformat(d)) for d in K["days"])
    if not (A or N or fresh): return None
    B = []
    if A: B += ["## 新しい記事", ""] + [x for t, u, s in A for x in (f"**[{t}]({u})**", "", s, "")]
    if fresh:
        B += ["## 新しく公表された契約", "", f"この1週間で、{K['n']:,}件・合計{K['a']/1e8:,.1f}億円の契約が新しく公表されました。金額の大きいもの：", ""]
        B += [f"- **{yen(r['a'])}**　{txt(r['t'])}（{txt(r['o'])}／{txt(r['c'])}）" for r in K["rows"][:3]] + ["", f"[ほかの契約を見る]({SITE}?y=2026)", ""]
    if N: B += ["## サイトに増えたもの", ""] + [f"- [{txt(x['text'])}]({SITE}{x['url']})" for x in N] + [""]
    B += ["---", "", f"政府の公表資料だけを集計しています。[Fiscal OSINT Japan]({SITE})"]
    head = re.split(r"[—。、]", A[0][0])[0] if A else f"新しく公表された契約 {K['n']:,}件" if fresh else "サイトの更新"
    return f"FOJ 新着：{head}", "\n".join(B)

if __name__ == "__main__":
    m = build()
    if not m: print("新着なし。下書きは作らない"); sys.exit(0)
    if "--draft" not in sys.argv: print(m[0] + "\n\n" + m[1]); sys.exit(0)
    key = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
    if not key: print("鍵が未登録なので、下書きは作らない"); sys.exit(0)
    r = urllib.request.Request("https://api.buttondown.com/v1/emails", json.dumps({"subject": m[0], "body": m[1], "status": "draft"}).encode(), {"Authorization": "Token " + key, "Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=30) as q: print("下書きを置いた", q.status)
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if topic:
        n = dict(topic=topic, title="FOJ 新着メールの下書きができました", message=m[0] + "\nButtondownに【FOJのアカウント】で入り、Emails で中身を見て送信してください（TWIのアカウントには出ません）", priority=3)
        try: urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/", json.dumps(n).encode(), {"Content-Type": "application/json"}), timeout=20); print("通知した")
        except Exception as e: print("通知を送れなかった:", type(e).__name__)
