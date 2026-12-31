"""記事の <head> に、正しいURL（canonical）と、日本語版・英語版の相手（hreflang）の目印を入れ、sitemap.xml の更新日を直す。
.github/workflows/kiji.yml が、記事が変わったときに動かす。更新日は、その記事を最後に変えた日（gitの記録）。記録が 2026-12-28 の一括登録から始まるので、それより後の変更だけを使う。
使い方: python3 auto/seo.py [--check]"""
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; B = "https://nana6fu.github.io/fiscal-osint-japan/"; SKIP = {"_template.html"}
url = lambda p: B + p.relative_to(ROOT).as_posix().replace("index.html", "")
def tags(p, t):
    en = p.parent.name == "en"; o = ROOT / "articles" / p.name if en else ROOT / "articles/en" / p.name; want = [("canonical", None, url(p))]
    if o.exists(): j, e = (o, p) if en else (p, o); want += [("alternate", "ja", url(j)), ("alternate", "en", url(e))]
    add = []
    for rel, lang, u in want:
        have = re.findall(rf'<link rel="{rel}"' + (f' hreflang="{lang}"' if lang else "") + r' href="([^"]+)"', t)
        if not have: add.append(f'<link rel="{rel}"' + (f' hreflang="{lang}"' if lang else "") + f' href="{u}">')
        elif have != [u]: raise ValueError(f"{p.name}: {rel} {lang} が違う {have}")
    if not add: return t
    assert t.count("</head>") == 1, p
    return t.replace("</head>", "\n".join(add) + "\n</head>")
def main():
    chk = "--check" in sys.argv; S = ROOT / "sitemap.xml"; sm = sm0 = S.read_text(encoding="utf-8"); ch = []
    A = [p for d in ("articles", "articles/en") for p in sorted((ROOT / d).glob("*.html")) if p.name not in SKIP]
    today = subprocess.run(["date", "+%F"], capture_output=True, text=True, env={"TZ": "Asia/Tokyo", "PATH": "/usr/bin:/bin"}).stdout.strip()
    git = lambda p: subprocess.run(["git", "log", "-1", "--format=%cd", "--date=format-local:%Y-%m-%d", "--", str(p)], capture_output=True, text=True, cwd=ROOT, env={"TZ": "Asia/Tokyo", "PATH": "/usr/bin:/bin"}).stdout.strip()
    for p, u in [(p, url(p)) for p in A] + [(ROOT / "index.html", B), (ROOT / "datasets/README.md", B + "datasets/")]:
        d = git(p)
        if p in A:
            t = p.read_text(encoding="utf-8"); n = tags(p, t)
            if n != t:
                ch.append(p.name); d = today
                if not chk: p.write_text(n, encoding="utf-8")
        if d <= "2026-12-28": continue
        m = re.search(r"<loc>" + re.escape(u) + r"</loc>\s*<lastmod>([^<]*)</lastmod>", sm)
        if not m: sm = sm.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n</urlset>")
        elif d > m[1]: sm = sm[:m.start(1)] + d + sm[m.end(1):]
    if sm != sm0 and not chk: S.write_text(sm, encoding="utf-8")
    print("目印を足した", ch, "サイトマップ", "直した" if sm != sm0 else "そのまま", sm.count("<loc>"), "ページ")
if __name__ == "__main__": main()
