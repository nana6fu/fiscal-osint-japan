"""新しい記事や機能を公開したら、ntfy でスマホに知らせる。articles/index.html と auto/oshirase.json に増えたものだけ。
宛先は GitHub Secrets の NTFY_TOPIC。使い方: python auto/shirase.py <前のコミット>"""
import html, json, os, pathlib, re, subprocess, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = "https://nana6fu.github.io/fiscal-osint-japan/"
def old(f):
    r = subprocess.run(["git", "show", f"{sys.argv[1]}:{f}"], cwd=ROOT, capture_output=True, text=True); return r.stdout if r.returncode == 0 else ""
def now(f): return (ROOT / f).read_text(encoding="utf-8")
arts = lambda t: {a: html.unescape(re.sub(r"<[^>]+>", "", b)).strip() for a, b in re.findall(r'(?s)card-title"><a href="([^"]+)">(.*?)</a>', t)}
a0, a1 = arts(old("articles/index.html")), arts(now("articles/index.html"))
n0 = {x["text"] for x in json.loads(old("auto/oshirase.json") or "[]")}
L = [("記事：" + t, SITE + "articles/" + u) for u, t in a1.items() if u not in a0] if a0 else []
L += [(x["text"], SITE + x["url"]) for x in json.loads(now("auto/oshirase.json")) if x["text"] not in n0]
topic = os.environ.get("NTFY_TOPIC", "").strip()
print(len(L), "件")
if L and topic:
    body = dict(topic=topic, title="FOJ サイトを更新しました", message="\n".join("・" + t for t, _ in L[:6]), priority=3, click=L[0][1])
    try: urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/", json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=20); print("通知した")
    except Exception as e: print("通知を送れなかった:", type(e).__name__)
