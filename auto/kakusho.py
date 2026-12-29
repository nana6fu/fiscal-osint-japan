"""防衛装備庁（中央調達）・防衛省本省・環境省・文科省・警察庁・内閣府・こども家庭庁・最高裁判所・法務省・復興庁・宮内庁・内閣法制局・国交省本省の「公共調達の適正化」公表ファイルを読む。
列は見出しの言葉で探す。何月分かは、防衛装備庁と防衛省本省と最高裁はファイル名から、ほかは契約日で決める。推測で埋めない。"""
import csv, html, io, re, urllib.parse, warnings
import openpyxl, pdfplumber, xlrd
import bouei
from honsho import N, J, O, money, day, party, many, person
from honsho import rate as rate0
warnings.filterwarnings("ignore")
SRC = {
  "naik": ("防衛省 本省", "https://www.mod.go.jp/j/budget/chotatsu/naikyoku/keiyaku/index.html"),
  "atla": ("防衛省 防衛装備庁", "https://www.mod.go.jp/atla/souhon/supply/jisseki/rakusatu/index.html"),
  "cao": ("内閣府", "https://www.cao.go.jp/chotatsu/kohyo/kohyo.html"),
  "npa": ("警察庁", "https://www.npa.go.jp/news/procurement/npa/chotatsu_kouhyo.html"),
  "cfa": ("こども家庭庁", "https://www.cfa.go.jp/procurement/proper-public-procurement/"),
  "mext": ("文部科学省", "https://www.mext.go.jp/b_menu/choutatsu/1354367_00002.html"),
  "env": ("環境省", "https://www.env.go.jp/kanbo/chotatsu/tekisei/index.html"),
  "court": ("裁判所", "https://www.courts.go.jp/about/tyotatu/kozi_kohyo/koukyouchoutatsu_kouhyou/index.html"),
  "kunai": ("宮内庁", "https://www.kunaicho.go.jp/kunaicho/yosanshikko/tekiseika/tekiseika.html"),
  "clb": ("内閣法制局", "https://www.clb.go.jp/news/procurement/disclosure/"),
  "fukko": ("復興庁", "https://www.reconstruction.go.jp/topics/post_39.html"),
  "moj": ("法務省", "https://www.moj.go.jp/kaikei/bunsho/kaikei03_00194.html"),
  "jftc": ("公正取引委員会", "https://www.jftc.go.jp/soshiki/tyoutatsu/tekiseika.html"),   # 外務省と同じく、人が保存する。1年分がたまっていく一覧が2つ
  "mofa": ("外務省", "https://www.mofa.go.jp/mofaj/annai/shocho/chotatsu/index.html"),   # 自動の取得を断っているサイトなので、人がブラウザで保存したファイルを data/auto/raw/mofa に置く
  "mhon": ("国土交通省 本省", "https://www.mlit.go.jp/page/kanbo05_hy_000673.html"),
}
MLIT = {"kaikei": "page/kanbo05_hy_000833.html", "sogo": "sogoseisaku/sosei_tk_000015.html", "kokudo": "kokudoseisaku/kokudoseisaku_tk1_000059.html", "tochi": "totikensangyo/totikensangyo_tk1_000012.html", "toshi": "appli/toshi_fr1_000019.html", "mizu": "mizukokudo/river/mizukokudo03_fr_000010.html",
        "mizsei": "mizukokudo/mizsei/mizukokudo_mizsei_tk1_000052.html", "road": "road/road_fr4_000037.html", "house": "jutakukentiku/house/jutakukentiku_house_tk1_000010.html", "jidosha": "jidosha/jidosha_fr1_000062.html", "kowan": "kowan/kowan_fr1_000082.html", "koku": "koku/koku_tk1_000033.html"}   # 国交省の本省は、局ごとに別のページで、1年分を1つのファイルにまとめて公表している
BYMONTH = {"naik", "atla", "court", "moj", "mofa"}
MANUAL = {"mofa": "2026年12月28日", "jftc": "2026年12月29日"}   # 自動では取りに行かない役所と、ファイルを受け取った日。新しい月を足したら、ここと下の SC の日付も直す
_COM = "国の行為を秘密にする必要がある契約や、金額の小さい契約は、もともと公表の対象になっていない。契約したあとで変わった金額は、別に載っているものを除き反映していない。"
SC = {
  "cao": "内閣府と内閣官房の本府・本庁の分（内閣衛星情報センター、日本学術会議、食品安全委員会などを含む）。沖縄総合事務局の分は入っていない。月は契約日で分けた。",
  "npa": "警察庁の本庁の分。管区警察局、科学警察研究所、皇宮警察本部や、都道府県警察の分は入っていない。予定価格はほとんど公表されていない。月は契約日で分けた。",
  "cfa": "こども家庭庁の一般会計と、子ども・子育て支援特別会計の分。月は契約日で分けた。",
  "mext": "文部科学省の本省、文化庁、スポーツ庁、国立教育政策研究所、日本学士院などの物品・役務の分。公共工事と、その調査や設計は別に公表されていて、ここには入れていない。大学や研究所などの法人が結んだ契約も入っていない。四半期の一覧と、競争・随意の一覧の両方に同じ契約が載っているときは、1件として1回だけ足した。月は契約日で分けた。",
  "env": "環境省の本省と、地方環境事務所（「関東環境局」のように、環境局という名前になったものを含む）、国立水俣病総合研究センターなどの分。福島の除染や中間貯蔵の工事・業務も含む。単価契約でも、総額にあたる金額が書かれているものは合計に入れた。月は契約日で分けた。",
  "kunai": "宮内庁の分（皇居・御所・御用邸・陵墓・正倉院などの工事や管理を含む）。1つの契約を2社以上が受けたものは、共同で受けた契約として扱った。月は契約日で分けた。",
  "clb": "内閣法制局の分。契約の数が少ない小さな役所で、公表されているのは物品・役務だけ。月は契約日で分けた。",
  "fukko": "復興庁が直接結んだ物品・役務の契約の分。補助金と、復興の予算のうちほかの省庁が使った分は入っていない。予定価格は公表されていない。月は契約日で分けた。",
  "moj": "法務省の本省と、全国の法務局、検察庁、刑務所・少年院、保護観察所、出入国在留管理局、公安調査庁などの分。同じページにある「公益法人に対する支出」の一覧は、この一覧と同じ契約の抜き出しなので、足していない。ほかの省庁と共同で調達した契約は、法務省の分として書かれている金額だけを入れた。電話・水道・ガスなどの長期継続契約で、契約日も金額も書かれていないものは入れていない。",
  "jftc": "公正取引委員会が公表している物品・役務などの契約の一覧から集計した。公共工事の一覧は入っていない。契約日が2026年10月15日までのもの。競争入札の一覧には、予定価格と落札率が書かれていない。公募で何社とも結んだ契約（会議室、タクシー）は、会社ごとに1件と数えた。金額の分からない契約のうち7件は、備考に「調達予定総額」（合わせて9,827万円）が書かれているが、契約した金額ではないため合計に入れていない。清掃の2件の金額は、公表資料に「4官署合計」とあり、公正取引委員会だけの額は分からない。書かれた額のまま合計に入れた。公正取引委員会のサイトは自動での取得ができないため、2026年12月29日に人が保存したファイルで集計していて、毎週の自動更新の対象ではない。",
  "mofa": "外務省の本省が結んだ分。大使館や総領事館などの在外公館が結んだ契約は、別の一覧で公表されていて、ここには入れていない。無償資金協力などの援助で、相手の国が結ぶ契約も入っていない。単価契約でも、金額の欄に10万円以上の額が書かれているものは、その額を合計に入れた（総額なのか見込みの額なのか、公表資料に説明はない）。公共工事の一覧は、手に入ったファイルがある月だけを集計した。外務省のサイトは自動での取得ができないため、2026年12月28日に人が保存したファイルで集計していて、毎週の自動更新の対象ではない。",
  "mhon": "国土交通省の本省の分（大臣官房会計課、総合政策局、国土政策局、不動産・建設経済局、都市局、水管理・国土保全局、道路局、住宅局、物流・自動車局、港湾局、航空局）。官庁営繕部、北海道局、国土地理院、国土技術政策総合研究所、地方運輸局、東京航空局と大阪航空局（航空局の地方の役所）、観光庁、気象庁、海上保安庁の分は入っていない。契約名・契約日・相手・金額がすべて同じ行が2つあるときは、重なりとみて1件として1回だけ足した。一覧を新しくする時期は局ごとに違うので、最近の月は、まだ載っていない局がある。月は契約日で分けた。",
  "naik": "防衛省の大臣官房会計課と整備計画局が結んだ分。装備品は防衛装備庁、基地の工事などは地方防衛局の項目に分けて載せている。陸・海・空の自衛隊の部隊が結んだ契約は入れていない。",
  "atla": "防衛装備庁がまとめて買う「中央調達」の分。戦闘機、艦船、ミサイル、燃料、システムなど。アメリカ政府から買う契約（有償軍事援助。相手は「米空軍省」など）も含む。予定価格がほとんど公表されていないため、落札率も分からないものが多い。履行が終わってから公表される「特定取組契約」と、部隊が自分で買う「地方調達」、防衛装備庁の本部が自分で使うための契約は入れていない。",
  "court": "最高裁判所がまとめて公表している、全国の裁判所（最高裁・高裁・地裁・家裁・簡裁）の分。公表資料に法人番号がないため、会社は名前でまとめた。工事の「設計変更」は、増えた分の金額が1件として載っていて、合計にも入れている。",
}
SC = {k: v + _COM for k, v in SC.items()}
def conf(k):
    n, p = SRC[k]
    return dict(name=n, page=p, src=f"{n} 公共調達の適正化に係る情報の公表", top=15, kakusho=True, extra="", what="公表している契約の一覧", scope=SC.get(k, ""),
        nonum="契約名か備考に「単価契約」などとあり、書かれている金額が総額とは限らない" if k == "naik" else "契約金額の欄に単価だけが書かれている、または総額が書かれていない", jv="法人番号でまとめ、番号のない相手は名前でまとめた。共同体（コンソーシアムなど）は、公表資料の名前のまま1つとして数え、参加した会社には分けていない。")
def grids(blob, fname):
    e = fname.rsplit(".", 1)[1]
    if e == "csv":
        t = None
        for enc in ("utf-8-sig", "cp932"):
            try: t = blob.decode(enc); break
            except UnicodeDecodeError: pass
        if t is None: raise ValueError(f"{fname}: 文字コードが読めない")
        yield [(i, r) for i, r in enumerate(csv.reader(io.StringIO(t)), 1)], "", False
    elif e == "pdf":
        rows = []
        with pdfplumber.open(io.BytesIO(blob)) as d:
            for i, p in enumerate(d.pages, 1):
                for t in p.extract_tables(): rows += [(i, r) for r in t]
        yield rows, "", True
    elif blob[:4] == b"\xd0\xcf\x11\xe0":   # 古い形式のExcel
        for w in xlrd.open_workbook(file_contents=blob).sheets():
            if w.visibility: continue
            yield [(i + 1, [str(int(x)) if isinstance(x, float) and x == int(x) and x >= 1e12 else x for x in w.row_values(i)]) for i in range(w.nrows)], w.name, False
    else:
        for w in openpyxl.load_workbook(io.BytesIO(blob), data_only=True):
            if w.sheet_state != "visible": continue
            yield [(i, r) for i, r in enumerate(w.iter_rows(max_row=min(w.max_row, 4000), max_col=20, values_only=True), 1) if not w.row_dimensions[i].hidden], w.title, False
def rate(v):
    if isinstance(v, str):
        m = re.fullmatch(r"\d+(?:\.\d+)?", J(v))
        if m: v = float(m[0])
    return rate0(v)
def tail(p):
    """会社名の後ろに残った住所や役職を外す"""
    p = re.sub(r"((?:株式会社|\(株\)|有限会社|合同会社|法人\S*))\s+(?:東京都|北海道|(?:京都|大阪)府|[一-龥]{2,3}県)\S*\d.*$", r"\1", p)
    p = re.sub(r"\s+(?:ディレクター\s+)?[ァ-ヶー一-龥]*(?:王国|共和国|中華民国|大韓民国|合衆国)(?:\s|[^\s会法機]{1,20}[市州]).*$|\s*\(代表者\).*$", "", p)
    return re.sub(r"\s+Chief Exec.*$", "", p).strip()
FOREIGN = r"(?i)hotel|service|\bS\.?A\b|\bN\.?V\b|\bB\.?V\b|\bSE\b|LLP|L\.L\.C|LLC|\bInc|Ltd|Limited|group|monitoring|institut|ministry|data|universit|resort|associat|organi[sz]|cent(?:er|re)|press|bank|company|corp|agency|garden|council|society|foundation|\bPT\b|GmbH|\bAB\b|\bsystems?\b"
def court_party(v):
    """最高裁のPDF：会社名のあとの行から住所が始まる。住所らしい行の手前までをつなぐ"""
    L = [x.strip() for x in N(v).split("\n") if x.strip()]
    k = next((i for i in range(1, len(L)) if re.match(r"〒|北海道|東京都|(?:京都|大阪)府|[一-龥]{2,3}県|[一-龥ぁ-んァ-ヶ]{1,6}[市区郡町村]", L[i])), len(L))
    return re.sub(r"\s+", " ", "".join(L[:k])).strip()
ORG = r"会社|法人|組合|機構|協会|大学|学校|公社|財団|\([株有同学医福宗独]\)|\((?:一財|一社|公財|公社|協組)\)|省$|庁$|局$|[都道府県市区町村]$|共同|コンソーシアム|グループ|会$|(?i:Inc|Ltd|LLC|L\.L\.C|GmbH|Limited|Company|Corporation|B\.V|S\.A)"
NM = r"[一-龥々ぁ-んァ-ヶ]{1,4}"
def hide(p, h):
    """相手が個人のとき、名前を外す。屋号や事務所の名前があれば、それだけを残す。戻り値は (表示する名前, 外した名前の並び)"""
    q = re.sub(r"^(.*?事務所)\s*(?:弁護士|税理士|司法書士|公認会計士|代表)\s*(\S.*)$", r"\1", p)
    if q != p: return q, p[len(q):].split()
    m = re.match(r"(\S.{2,}?)\s*こと\s*(\S[\S\s]*)$", p)
    if m and not h and not re.search(ORG, p): return re.sub(r"(?:所長|代表).*$", "", m[1]).strip(), [J(m[2])]
    q = re.sub(r"(教育委員会|実行委員会)\s*(?:教育長|委員長|実行委員長).*$", r"\1", re.sub(r"(法律事務所)\s*\S*弁護士$", r"\1", re.sub(r"\s*(?:代表取締役|代表理事|代表社員|理事長).*$", "", p) if len(re.sub(r"\s*(?:代表取締役|代表理事|代表社員|理事長).*$", "", p)) > 3 else p))
    if q != p: return q, []
    if h or re.search(ORG, p): return p, []
    IND = "個人（名前は載せていません）"
    if re.search("個人情報|特定個人", p): return IND, []
    m = re.match(rf"(弁護士|公認会計士|税理士|司法書士|通訳者?|翻訳者?)\s*({NM}\s*{NM})$", p)
    if m: return f"個人（{m[1]}。名前は載せていません）", m[2].split()
    if re.search(r"雅号|及び", p) and not re.search("研究所|センター", p): return IND, re.findall(r"[一-龥々]{2,6}", p)
    m = re.match(rf"(.*(?:研究所|センター|病院)).*(?:長|員|官|師|授)\s*({NM}\s{NM})$", p)
    if m: return f"個人（{m[1]}の職員。名前は載せていません）", m[2].split()
    m = re.match(r"(\S{3,}?)\s*代表\s*(\S+)$", p)
    if m: return m[1], [m[2]]
    m = re.match(rf"(\S*[ァ-ヶー]{{2,}}\S*|\S*(?:駐車場|造園|商店|工房|工務店|農園))\s+({NM}\s{NM})$", p)
    if m: return m[1], m[2].split()
    if re.fullmatch(r"[一-龥々]{1,3}\s[一-龥々ぁ-んァ-ヶ]{1,4}", p): return IND, p.split()
    return p, []
MARU = {0x2780 + i: 0x2460 + i for i in range(10)}   # 書体の違う丸数字（➀）を、ふつうの丸数字（①）にそろえる
NOAMT = {"-", "―", "－", "ー", "‐", "—"}
def load(blob, s, fname, stop):
    out = []; seen = none = False; bad = 0; over = []
    if s == "naik":
        m = re.search(r"_(kouji|buppin)_([kz])\.", fname); rows, _ = bouei.parse(blob, fname, m[1][0] + m[2], stop)
        for x in rows:
            x["party"], hid = hide(tail(x["party"]), x["hojin"]) if not x["party"].startswith("（") else (x["party"], [])
            for z in hid: x["name"] = x["name"].replace(z, "○○") if len(z) > 1 else x["name"]
            x.update(src=s, y=int(fname[:4]), m=int(fname[4:6]))
        return rows
    for rows, title, pdf in grids(blob, fname):
        c = last = None
        for ln, r in rows:
            r = [x.translate(MARU) if isinstance(x, str) else x for x in r]
            H = [J(x) for x in r]; al = "".join(H)
            if any(x.startswith("契約金額") for x in H) and any("相手方" in x for x in H):
                f = lambda *k: next((i for i, x in enumerate(H) if any(y in x for y in k)), None)
                pi = f("相手方の商号", "相手方の名称", "相手方")
                c = dict(name=f("物品役務等の名称", "公共工事の名称", "公共工事務等の名称", "公共工事等の名称"), date=f("締結した日", "契約締結日"), party=pi, addr=f("相手方の住所"), hojin=next((i for i, x in enumerate(H) if x.endswith("法人番号")), None),
                         plan=f("予定価格"), amt=next(i for i, x in enumerate(H) if x.startswith("契約金額")), rate=f("落札率"), note=next((i for i, x in enumerate(H) if x.startswith("備考")), None), how=f("一般競争入札・", "指名競争の別", "根拠条文", "会計法令"))
                miss = [k for k in ("name", "date", "party", "how") if c[k] is None]
                if miss: raise ValueError(f"{fname}: 列が見つからない（{'・'.join(miss)}）")
                zf = bool(re.search(r"zui|_z\.|zuikei", fname)); hz = "随意契約" in H[c["how"]] or (s == "cfa" and zf and any("再就職の役員の数" in x for x in H))   # こども家庭庁の随意契約の一覧に、競争入札の見出しが使われていることがある
                c["kind"] = "随意契約" if (zf if s == "npa" else hz) else "競争入札"; c["works"] = "kouji" in fname if s == "kunai" else "公共工事" in H[c["name"]]   # 警察庁は、競争の一覧にも随意契約の見出しが使われている
                if s not in ("npa", "court", "mhon") and zf != hz: raise ValueError(f"{fname}: 競争か随意かが、ファイル名と見出しで合わない")
                seen = True; continue
            if re.search("該当(?:なし|無し|する契約はありません)", al): none = True
            if c is None or not any(H): continue
            g = lambda k: r[c[k]] if c[k] is not None and c[k] < len(r) else None
            if re.match(r"※|\(注\)", J(g("date"))): continue
            nm = O(J(g("name")) if pdf else g("name")); a = g("amt"); d = day(g("date")); w = f"{fname} {title} {ln}{'ページ' if pdf else '行目'}「{nm[:20]}」"
            if s == "kunai" and not nm and not J(d) and money(a) is None and J(g("party")) and out and out[-1]["row"] >= ln - 6 and out[-1]["file0"] == title:   # 1つの契約を何社かで受けたときの、2社目から
                o = out[-1]; o.update(party=(o["party"] + "、" + tail(party(g("party"), pdf)[0]))[:160], hojin="", jv0=True); continue
            if s == "jftc" and not nm and not J(d) and J(g("party")) and last:   # 公募で何社とも結んだ契約は、契約名などの欄が1つにまとめてある。会社ごとに1件とする
                r = [last[i] if i in (c["name"], c["date"], c["how"], c["plan"], c["amt"], c["note"]) and not J(x) else x for i, x in enumerate(r)]; nm = O(g("name")); a = g("amt"); d = day(g("date")); w = f"{fname} {title} {ln}行目「{nm[:20]}」"
            if s == "jftc" and nm: last = r
            if s == "mofa" and not nm and not J(d) and not J(g("party")) and not money(a): continue   # 計算式だけが残った空の行
            if not J(d) and money(a) is None: continue   # 見出しの2段目、注、工期などの続きの行
            if not nm: stop(f"{w}: 契約名がない"); continue
            if s in ("moj", "clb") and J(d) in NOAMT and money(a) is None: continue   # 電話・水道など、契約日も金額も書かれていない長期継続契約
            blank = not J(g("party"))   # 防衛装備庁の一部の契約は、相手方の欄が空けてある
            if blank and s != "atla": stop(f"{w}: 相手方がない"); continue
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", d): stop(f"{w}: 契約日が読めない（{d}）"); continue
            hz = re.sub(r"\D", "", N(g("hojin")))
            if c["addr"] is not None and c["addr"] != c["party"]: p, h = O(J(g("party")) if pdf else g("party")), ""
            elif s == "court": p, h = court_party(g("party")), ""
            else: p, h = party(g("party"), pdf)
            L1 = [x.strip() for x in N(g("party")).split("\n") if x.strip()]
            if not pdf and len(L1) > 1 and not re.search("[ぁ-んァ-ヶ一-龥]", L1[0]): p = L1[0]   # 海外の相手は、1行目が名前、2行目からが住所
            p = tail(p); q = J(p)[len(J(nm)):] if len(J(nm)) > 8 and J(p).startswith(J(nm)) else ""
            if re.search("体$", q) and len(q) > 7: p = q   # 「契約の名前＋共同提案体の名前」と書かれているとき
            mul = many(g("party"), {hz[i:i+13] for i in range(0, len(hz), 13)} if hz and len(hz) % 13 == 0 else set())
            if mul: p, h, hz = mul[:160], "", ""
            if blank: p, h, hz, mul = "（相手方は公表資料で空欄）", "", "", ""
            h = h or (hz if len(hz) == 13 else ""); note = O(g("note")); note = "" if note in NOAMT else note
            am = money(a); pl = money(g("plan")); rt = rate(g("rate")); raw = ""
            if rt is not None and (rt > 1.5 or rt == 0): rt = None
            if am is not None and pl and rt and abs(am / pl - rt) > (0.0101 if s == "court" else 0.006): bad += "単価" not in nm + note; note = (note + f" 公表資料の落札率{rt*100:.1f}%は、金額と予定価格の割合に合わない").strip(); rt = None
            if re.search("共同体|共同企業体", p): p = re.sub(r"(?<=[一-龥])\s+(?=[一-龥])", "", p)   # 「佐 藤」のように、名前の途中に入った空白
            if am is not None and am < 100000 and re.search("単価", nm + note): raw = f"単価 {O(a)}円"; am = None
            if am is None and not raw: raw = O(a) or "記載なし"; raw = "公表資料に記載なし" if raw in NOAMT else raw
            if am is not None and pl and am > pl * 1.001: over.append(w); note = (note + " 契約金額が予定価格より大きい（公表資料のとおり）").strip()
            if s in BYMONTH: y, mo = int(fname[:4]), int(fname[4:6])
            else:
                y, mo = int(d[:4]), int(d[5:7]); Y = 2018 + int(re.match(r"r(\d+)_", fname)[1])
                if (y, mo) < (Y, 4): y, mo = Y, 4   # 前の年度に結んだ契約の変更など
                if (y, mo) > (Y + 1, 3): stop(f"{w}: 契約日が年度に入らない（{d}）"); continue
            jv = bool(mul) or bool(re.search("コンソーシアム|共同体|共同企業体|共同事業体|[共協]同(?:提案|事業)体|JV", p))
            if jv and s == "mhon": h = ""
            if am is not None and am < 0 and s == "mhon" and "変更" in nm: note = (note + " 金額を減らす変更").strip()
            hid = []
            if person(p, h): hid = p.split() + [J(p)]; p = "個人（名前は載せていません）"
            elif not blank and not mul: p, hid = hide(p, h)
            if not h and not hid and re.fullmatch(r"[A-Za-zÀ-ÿ .,'-]+", p) and not re.search(FOREIGN, p): hid = p.split(); p = "海外の相手（個人とみられるため、名前は載せていません）"
            for x in hid + [J("".join(hid))]:
                if len(x) > 1: nm = nm.replace(f"({x})", "").replace(x, "○○")
            if p.startswith("個人（"): jv = False
            out.append(dict(src=s, y=y, m=mo, kind=c["kind"], works=c["works"], name=nm, date=d, party=p, hojin=h, plan=pl, amount=am, raw=raw, rate=rt, note=note, row=ln, jv0=jv, file0=title))
    if len(over) > max(3, len(out) * 0.02): stop(f"{fname}: 契約金額が予定価格より大きい行が{len(over)}件ある（{over[0]}）")
    if bad > max(3, len(out) * 0.03): stop(f"{fname}: 落札率と金額の合わない行が{bad}件ある（列の読みちがいの可能性）")
    if not seen and not none: raise ValueError(f"{fname}: 契約金額の見出しが見つからない")
    return out
def _txt(b):
    for e in ("utf-8", "cp932", "euc-jp"):
        try: return re.sub(r"<!--.*?-->", "", b.decode(e), flags=re.S)
        except UnicodeDecodeError: pass
    raise ValueError("ページの文字コードが読めない")
def anchors(t, page): return [(urllib.parse.urljoin(page, html.unescape(m[1])), J(html.unescape(re.sub(r"<[^>]+>", "", m[2])))) for m in re.finditer(r"<a\s[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", t, re.S | re.I)]
def links(s, get, FIRST, Y):
    """(URL, 保存する名前) の一覧。Y は年度"""
    if s == "mhon":
        k = Y - 2018; out = []
        for b, p in MLIT.items():
            p = "https://www.mlit.go.jp/" + p; f = set(); yr = 0
            for m in re.finditer(r"<a\s[^>]*?href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>|(?:令和|平成)(?:\s|&nbsp;|\u3000)*(?:元|[\d０-９]+)\s*年度", re.sub(r"<(?!a\s|/a)[^>]+>", "", _txt(get(p))), re.S):   # 年度は、リンクの文字か、その前に書かれた文字で決める
                h = re.search(r"(令和|平成)(元|\d+)年度", J(html.unescape(re.sub(r"<[^>]+>", "", m[2] if m[1] else m[0]))))
                if h: yr = (2018 if h[1] == "令和" else 1988) + (1 if h[2] == "元" else int(h[2]))
                if m[1] and yr == Y and re.search(r"\.xls[xm]?$", m[1]): f.add(urllib.parse.urljoin(p, html.unescape(m[1])))
            if len(f) != 1: raise ValueError(f"国土交通省 本省 {b}: 令和{k}年度のファイルが{len(f)}個ある")
            out.append((f.pop(), f"r{k}_{b}.xlsx"))
        return out
    n, page = SRC[s]; A = anchors(_txt(get(page)), page); k = Y - 2018; out = []
    ym = lambda mo: f"{Y if mo >= 4 else Y + 1}{mo:02d}"
    if s == "naik":
        for u, t in A:
            m = re.search(rf"/fy{Y}/(\d\d)_(kouji|buppin)_([kz])\.xlsx$", u)
            if m: out.append((u, f"{ym(int(m[1]))}_{m[2]}_{m[3]}.xlsx"))
    elif s == "atla":
        for u, t in A:
            m = re.search(rf"/kohyo_r{k:02d}/{k:02d}_(kyoso|zuikei)-(\d\d)\.xlsx$", u)   # 「特定取組契約（履行完了後）」は前の年度の契約が多いので読まない
            if m: out.append((u, f"{ym(int(m[2]))}_{m[1]}.xlsx"))
    elif s == "court":
        for u, t in A:
            m = re.match(r"令和(\d+)年(\d+)月契約分(の追加)?", t)
            if m and u.endswith(".pdf") and 2018 + int(m[1]) - (int(m[2]) < 4) == Y: out.append((u, f"{ym(int(m[2]))}_all{'_tsuika' if m[3] else ''}.pdf"))
    elif s == "moj":   # 1つ目の表（全部の契約）だけを読む。2つ目の「公益法人に対する支出」の表は、同じ契約の抜き出し
        t = _txt(get(page)); z = [m.start() for m in re.finditer(r">\s*公益法人に対する支出状況の公表", t)]
        if len(z) != 1: raise ValueError("法務省: 2つの表の区切りが見つからない")
        for m in re.finditer(r"<tr.*?</tr>", t[:z[0]], re.S):
            c = re.findall(r"<t[dh].*?</t[dh]>", m[0], re.S); h = re.match(r"令和(\d+)年(\d+)月分", J(re.sub(r"<[^>]+>", "", c[0]))) if c else None
            if not h or 2018 + int(h[1]) - (int(h[2]) < 4) != Y: continue
            if len(c) != 5: raise ValueError(f"法務省: 表の列の数が変わった（{h[0]}）")
            for x, f in zip(c[1:], ("kouji_k", "kouji_z", "buppin_k", "buppin_z")):
                a = re.search(r'href="([^"]+\.xlsx)"', x)
                if a: out.append((urllib.parse.urljoin(page, a[1]), f"{ym(int(h[2]))}_{f}.xlsx"))
                elif not re.search("該当なし|－|-", J(re.sub(r"<[^>]+>", "", x))): raise ValueError(f"法務省: {h[0]}の欄が読めない")
    elif s in ("kunai", "clb", "fukko"):
        for u, t in A:
            m = re.search({"kunai": rf"/(kyoso|zuikei)-(koji|buppin)-r{k:02d}\.xlsx$", "clb": rf"/clb\d+ac{k:02d}_(kyousou|zuikei)()\.xlsx$", "fukko": rf"/R{k:02d}_koukyoutyoutatsu_(ippan|zuii)()\.xlsx$"}[s], u)
            if m: out.append((u, f"r{k}_{'zui' if m[1][0] == 'z' else 'kyoso'}{'_kouji' if m[2] == 'koji' else ''}.xlsx"))
    elif s == "cao":
        for u, t in A:
            m = re.search(rf"/{k}nendo/[\w-]+_kohyo_(kyoso|zuikei)\.pdf$", u)
            if m: out.append((u, f"r{k}_{m[1]}.pdf"))
    elif s == "npa":
        for u, t in A:
            if u.endswith(".xlsx") and t.startswith(f"令和{k}年度"): out.append((u, f"r{k}_{u.rsplit('/', 1)[-1]}"))
    else:
        if s in ("cfa", "env"):
            sub = [u for u, t in A if t in (f"令和{k}年度", f"令和{k}年度契約")]
            if not sub: raise RuntimeError(f"{n}: 令和{k}年度のページが見つからない")
            page = sub[0]
        t = _txt(get(page)); t = re.sub(r"<(?!a\s|/a)[^>]+>", " ", t, flags=re.S); fy = kai = q = None; kai = "ippan"; kd = None; kj = ""
        pat = r"<a\s[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>|令和\s*[\d０-９]+\s*年度|第\s*[1-4１-４]\s*四半期|特別会計|(?:競争入札|随意契約)に係る情報の公表[(（][^)）]*[)）]"
        for m in re.finditer(pat, t, re.S):
            x = J(re.sub(r"<[^>]+>", "", m[2] if m[1] else m[0]))
            if s == "cfa" and re.search("(?:競争入札|随意契約)に係る情報", x): kj = "_kouji" if "公共工事" in x else ""; kd = "kyoso" if "競争入札" in x else "zui"
            if m[1]:
                u = urllib.parse.urljoin(page, html.unescape(m[1]))
                if "競争入札" in x: kd = "kyoso"
                elif "企画競争" in x: kd = "zui_kikaku"
                elif "競争性のない" in x: kd = "zui_nashi"
                elif "随意契約" in x: kd = "zui"
                if not u.endswith(".xlsx") or not kd: continue
                if s == "cfa": out.append((u, f"r{k}_{kai}_{kd}{kj}.xlsx"))
                elif s == "env": out.append((u, f"r{k}_{kd}_{'kouji' if '公共工事' in x else 'buppin'}.xlsx"))
                elif fy == k: out.append((u, f"r{k}_{'q' + q if q else 'all'}_{kd}.xlsx"))
            elif re.match(r"令和\d+年度", x): fy = int(re.search(r"\d+", x)[0]); q = None
            elif "四半期" in x: q = re.search(r"\d", x)[0]
            elif x == "特別会計": kai = "tokkai"
    names = [n for _, n in out]
    if len(set(names)) != len(names): raise ValueError(f"{n}: 同じ区分のファイルが2つある（{'・'.join(sorted(x for x in set(names) if names.count(x) > 1))}）")
    return out
def pick(files):
    """文科省は年度が終わると四半期ごとの一覧が1年分の一覧に変わる。両方あるときは1年分だけを使う。
    警察庁は、新しい一覧（07kyousou）に古い一覧（07_buppin_kyousou）の中身が全部入っているので、両方あるときは新しいほうだけを使う"""
    old = lambda k: re.match(r"npa/(r\d+_\d\d)_buppin_(kyousou|zuikei)\.", k)
    files = {k: v for k, v in files.items() if not (old(k) and f"npa/{old(k)[1]}{old(k)[2]}.xlsx" in files)}
    full = {re.match(r"(.*/r\d+)_all_", k)[1] for k in files if re.match(r".*/r\d+_all_", k)}
    return {k: v for k, v in files.items() if not (re.match(r"mext/r\d+_q\d_", k) and re.match(r"(.*/r\d+)_", k)[1] in full)}
def verify(s, names, R, FIRST, stop):
    n = SRC[s][0]
    if s in BYMONTH:
        ms = sorted({x[:6] for x in names}); y, m = FIRST
        while ms and f"{y}{m:02d}" <= ms[-1]:
            f = [x for x in names if x.startswith(f"{y}{m:02d}_")]
            if not f or (s == "atla" and len(f) < 2) or (s in ("moj", "mofa") and not {f"{y}{m:02d}_buppin_k.xlsx", f"{y}{m:02d}_buppin_z.xlsx"} <= set(f)): stop(f"{n} {y}年{m}月分: 一覧がそろっていない")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    else:
        for k in {re.match(r"r\d+", x)[0] for x in names}:
            f = [x for x in names if x.startswith(k + "_")]; need = {"env": 4, "cfa": 4, "mext": 3, "npa": 2, "cao": 2, "kunai": 4, "clb": 2, "fukko": 2, "jftc": 2, "mhon": len(MLIT)}[s]
            if len(f) < need or (s != "mhon" and not any("zui" in x for x in f)): stop(f"{n}: いつもある一覧がない（{'・'.join(sorted(f))}）")
def dedupe(R):
    """文科省：四半期の一覧どうしや、競争と随意の一覧の両方に、同じ契約が載っていることがある。別のファイルか、離れた行にある同じ契約は1件にする（すぐ隣の行は、別々の契約とみなす）"""
    out = []; ix = {}
    for r in R:
        k = (J(r["name"]), r["date"], r["hojin"] or J(r["party"]), r["amount"], r["raw"]); o = ix.get(k)
        if o and (r["src"] == "mhon" or o["file"] != r["file"] or abs(o["row"] - r["row"]) > 5):
            x = "公表資料の2か所に載っている" + ("（競争入札と随意契約の両方）" if o["kind"] != r["kind"] else ""); o["note"] = "。".join(y for y in (o["note"], x, r["note"] if r["note"] not in o["note"] else "") if y); continue
        ix.setdefault(k, r); out.append(r)
    return out
