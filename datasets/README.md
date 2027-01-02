# Fiscal OSINT Japan — Open Datasets

公的資金の流れを、公開情報から検証する。

## License

All datasets in this directory are released under [CC0 1.0 Universal](LICENSE).
The data is dedicated to the public domain. You can use, modify, and redistribute
without asking permission.

Recommended (but not required) citation:

    Fiscal OSINT Japan — https://nana6fu.github.io/fiscal-osint-japan/

## ダウンロード

ファイル名を押すと、CSVが開くか、ダウンロードされます。Excelで開けます。

### サイトの画面に出しているデータ

| 画面 | CSV | 更新 |
|---|---|---|
| 契約の検索・役所別・会社のまとめ | [2026年度](contracts_fy2026.csv)、[2025年度](contracts_fy2025.csv)、[2024年度](contracts_fy2024.csv) | 2026年度は毎週月曜と木曜 |
| 国の資産と負債（2003〜2025年度末） | [national_balance_sheet.csv](national_balance_sheet.csv) | 画面と同時 |
| 特別会計の規模、国債と借入金の残高 | [special_accounts_total.csv](special_accounts_total.csv) | 画面と同時 |
| 契約を初めて見つけた日（2026年12月31日より後の分） | [first_seen.csv](first_seen.csv) | 毎週月曜と木曜 |
| 契約の年度のちがい（役所ごとの増減） | [contracts_yoy.csv](contracts_yoy.csv) | 毎週月曜と木曜 |
| 役所ごと・月ごとの契約の件数と金額 | [contracts_monthly.csv](contracts_monthly.csv) | 毎週月曜と木曜 |
| 国の契約を受けた財団・社団 | [foundations.csv](foundations.csv) | 毎週月曜と木曜 |
| 国家公務員の再就職（2021〜2025年度の公表） | [1件ずつ](reemployment.csv)、[年度ごとの件数](reemployment_summary.csv) | 国の公表に合わせて |

- **再就職のCSVに氏名は入れていません。** 年齢と離職日も入れていません。再就職先の名前に本人の氏名が入っているものや、個人の事務所は、名前を伏せました。「公表の番号」で、内閣人事局の公表資料の同じ行を確かめられます。契約の一覧に同じ名前の相手があっても、再就職と契約に関係があることを示すものではありません。
- 国の資産と負債の2004〜2007年度末は、内訳が今の財務省の資料に載っていないため、合計だけです。
- 年度のちがいは、両方の年度に公表がある月だけを足しています。年度の合計とは違うことがあります。数え方は、トップページの「契約の年度のちがい」と同じです。

### 記事のデータ

[記事ごとのCSVの一覧](kiji/README.md)

## それぞれのデータの説明

### 国の契約一覧（自動更新）

#### [contracts_fy2026.csv](contracts_fy2026.csv) — 内閣府・宮内庁・内閣法制局・公正取引委員会・警察庁・こども家庭庁・デジタル庁・復興庁・総務省・法務省・外務省（本省）・財務省・文科省・厚労省・農水省・経産省・環境省・防衛省の本省と防衛装備庁・裁判所・国土交通省の本省と地方整備局など8か所・防衛省の地方防衛局9か所の契約（令和8年度）
それぞれが毎月公表しているExcelやPDFを、1契約1行にまとめたもの。地方整備局と北海道開発局は工事と業務だけで、物品・役務は入っていません。地方防衛局は公共工事と物品・役務の両方で、公表資料で相手や金額が伏せられているものは空欄か「非公開」としています。中国地方整備局は、公表ページをプログラムで読めないため入っていません。外務省と公正取引委員会は、サイトが自動での取得を断っているため、公表ファイルを人が保存して足しています（外務省の在外公館の分は入っていません）。金融庁や自衛隊の部隊が結んだ契約なども、まだ入っていません。公表資料が出るたびに自動で増えます。集計のプログラムは [auto/update.py](../auto/update.py)、元のファイルは [data/auto/raw](../data/auto/raw) にあります。

- 単位: 円
- 契約金額が数字で書かれていない契約（単価契約など）は、金額を空欄にし、元の記載を別の列に残しています。推測で補っていません。
- 複数年の契約は、全期間の金額が書かれていることがあります。
- 「法人番号」は公表資料のままです。「相手方」の名前は、番号や会社名をもとに表記をそろえたものです。個人が相手の契約は、名前を載せていません。
- 出典: [内閣府](https://www.cao.go.jp/chotatsu/kohyo/kohyo.html)、[警察庁](https://www.npa.go.jp/news/procurement/npa/chotatsu_kouhyo.html)、[こども家庭庁](https://www.cfa.go.jp/procurement/proper-public-procurement/)、[文部科学省](https://www.mext.go.jp/b_menu/choutatsu/1354367_00002.html)、[環境省](https://www.env.go.jp/kanbo/chotatsu/tekisei/index.html)、[防衛省の本省](https://www.mod.go.jp/j/budget/chotatsu/naikyoku/keiyaku/index.html)、[防衛装備庁](https://www.mod.go.jp/atla/souhon/supply/jisseki/rakusatu/index.html)、[裁判所](https://www.courts.go.jp/about/tyotatu/kozi_kohyo/koukyouchoutatsu_kouhyou/index.html)、[厚生労働省](https://www.mhlw.go.jp/sinsei/chotatu/zuii/26honsyo.html)、[総務省](https://www.soumu.go.jp/menu_sinsei/cyoutatsu/koukyouchoutatsu.html)、[農林水産省](https://www.maff.go.jp/j/supply/kouhyo/keiyaku/ippan/index.html)、[経済産業省](https://www.meti.go.jp/information_2/publicoffer/R_00_bid_news_list.html)、[デジタル庁](https://www.digital.go.jp/procurement/proper-public-procurement)、[財務省](https://www.mof.go.jp/application-contact/procurement/approach/tekiseika/index.htm)、国土交通省 [北海道開発局](https://www.hkd.mlit.go.jp/ky/jg/koujikanri/jtfkjs0000009dk3.html)・[東北](https://www.thr.mlit.go.jp/Bumon/B00013/k00730/nyusatu/keiyakukohyo/top_koujikonsaru.html)・[関東](https://www.ktr.mlit.go.jp/nyuusatu/nyuusatu00002242.html)・[北陸](https://www.hrr.mlit.go.jp/keiyaku/kekka.html)・[中部](https://www.cbr.mlit.go.jp/contract/nyusatsu_result/index.htm)・[近畿](https://www.kkr.mlit.go.jp/n_info/kekka/tekiseika/kensetu/index.html)・[四国](https://www.skr.mlit.go.jp/send/kouhyou/index.html)・[九州](https://www.qsr.mlit.go.jp/nyusatu_joho/keiyaku/kokyochotatsu/youshiki_01.html)の各地方整備局、[防衛省の各地方防衛局](https://www.mod.go.jp/rdb/)（局ごとのページは、csvの「出典ページ」の列にあります）

#### [first_seen.csv](first_seen.csv) — 契約を、このサイトが初めて見つけた日
役所の一覧には、いつ公表したかが書かれていないことが多いため、自動更新のたびに新しく見つけた契約を書き足しています。実際に公表されたのは、「その前に確かめた日」から「初めて見つけた日」までのあいだと考えられます。記録を始める前（2026年12月31日まで）に見つけていた契約は入っていません。「内容が変わった契約」は、同じ役所・契約名・契約日で、相手や金額などの書き方が変わったものです。役所の訂正のほか、このサイトの読み取り方を直した場合も含みます。

#### [contracts_fy2025.csv](contracts_fy2025.csv) — 令和7年度の契約（2026年12月27〜28日に1回だけ集めたもの）
列は contracts_fy2026.csv と同じです（48,485件）。沖縄総合事務局は入っていません。総務省は12〜3月分だけです。中国地方整備局・北海道開発局は、2026年春に集めた「入札結果」の一覧から作りました。関東地方整備局は毎月の「契約の公表」から作り、そこに載っていない62件だけを「入札結果」から足しました（備考に「入札結果の一覧から」と書いています）。「入札結果」は元の金額が税抜きなので1.1倍して税込みにそろえ、「プロポーザル方式」は随意契約に入れています（ほかの局で、同じ契約の公表資料と照らして確かめた方法です）。作成: [auto/legacy2025.py](../auto/legacy2025.py)

#### [contracts_fy2024.csv](contracts_fy2024.csv) — 令和6年度の契約（2026年12月30日に1回だけ集めたもの）
列は contracts_fy2026.csv と同じです（33,883件、28の役所・局）。資料がもう公表されていない、または自動で集められないため、総務省・法務省・外務省・公正取引委員会・経済産業省、北陸・近畿・中国・四国・九州の地方整備局、九州防衛局の分は入っていません。東北地方整備局は12〜3月分だけです。北海道開発局は「入札結果」から作り、関東地方整備局は「入札結果」から67件を足しました。扱い方は令和7年度と同じです。契約日が年度の外になっている17件（国土交通省本省15件・宮内庁2件）は、書きまちがいとみられますが確かめられないため入れていません。作成: [auto/legacy2024.py](../auto/legacy2024.py)

### 記事ごとのデータ（自動）
記事の表・グラフと、記事に関わる契約の一覧を、記事ごとのフォルダに入れています。記事を公開すると自動で作られます。[一覧はこちら](kiji/README.md)

### Series 1: 対米資金フロー (US-bound public capital flows)

#### 1. [jbic_5year.csv](jbic_5year.csv) — JBIC受領計の5年推移
財政投融資特別会計から JBIC (国際協力銀行) への融資・出資の R5→R8 推移。

- 単位: 億円 (oku-yen / 1 oku = 100 million yen)
- 期間: 令和5年度 (FY2023) ～ 令和8年度 (FY2026)
- 出典: 財務省 財政投融資特別会計 決算・予算
- 関連記事: [80兆円対米投資の財源を、財政投融資特別会計から追跡する](../articles/80trillion.html)

> **注記（2026-10-27 照合）**: jbic_5year.csv の R5・R8 は財務省の財政投融資ページで照合済み（R5 は実績、R8 は計画値）。政府保証（R5 は 4,303 億円）は含みません。R7（当初・改定後）と R9 は 2026-12-27 に財務省の資料で照合しました。R6 は未照合です。R5・R6 は実績、R7 以降は計画値です。
> tokkai_zaitou_5year.csv の歳出総額は、財務省のページでは確認できていません（verification_status=未検証）。公開記事には使わないでください。

#### 2. [tokkai_zaitou_5year.csv](tokkai_zaitou_5year.csv) — 財政投融資特別会計 歳出総額 5年推移
財政投融資特別会計の全勘定合計の歳出総額。

- 単位: 億円 (oku-yen)
- 期間: 令和5年度 (FY2023) ～ 令和8年度 (FY2026)
- 出典: 財務省 財政投融資特別会計 決算・予算
- 関連記事: [80兆円対米投資の財源を、財政投融資特別会計から追跡する](../articles/80trillion.html)

#### 3. [companies_21.csv](companies_21.csv) — 80兆円対米投資の21社（22企業）リスト
2025年10月28日 日米共同ファクトシートで公表された投資先企業リスト。

- 単位: 10億ドル (USD billion)
- 公表日: 2025年10月28日
- 出典:
  - 日本側仮訳: https://www.mof.go.jp/policy/international_policy/convention/dialogue/251028_fact_sheet_2.pdf
  - 米国側 White House Fact Sheet: https://www.whitehouse.gov/fact-sheets/2025/10/28195/
- 関連記事: [80兆円対米投資の財源を、財政投融資特別会計から追跡する](../articles/80trillion.html)

#### [us_investment_projects.csv](us_investment_projects.csv) — 政府が発表した対米投資の7事業
見込み額と、融資契約の上限額（2026年9月末時点）。単位は億ドル。小型原発と半導体工場は最大額で、融資契約は未締結。
- 出典: 財務省 財政投融資分科会資料（2026年10月28日）
- 関連記事: [80兆円の対米投資は、いまいくらまで進んだのか](../articles/80trillion-progress.html)

#### [jbic_filp_plan.csv](jbic_filp_plan.csv) — JBIC向け財政投融資（政府保証を含む）
令和7年度当初から令和9年度計画まで。単位は億円。
- 出典: 財務省 令和9年度財政投融資計画のポイント（2026年12月25日）

#### 4. [special_account_defense_routes.csv](special_account_defense_routes.csv) — 防衛費財源 ¥1.84兆の3経路
令和5年度に外為特会・財投特会から一般会計へ繰り入れられた¥1.84兆円の3経路の内訳と根拠条文。

- 単位: 円 (yen, integer) と億円 (oku-yen)
- 対象年度: 令和5年度 (FY2023)
- 経路: ①外為特会 ¥1兆2,004億 / ②財投投資 ¥4,367億 / ③財投融資 ¥2,000億
- 出典: 財務省 防衛財源確保法案要綱、参議院常任委員会調査室レポート
- 関連記事: [防衛費財源の単発スキーム — 特会¥1.84兆を抜く特別法と、米海軍の2倍で買うトマホーク](../articles/special-account-defense.html)

#### 5. [defense_budget_yoy.csv](defense_budget_yoy.csv) — 防衛関係費の年度推移 (R4→R7)
反撃能力保有決定（2022年12月）前後の防衛関係費の急拡大。

- 単位: 億円 (oku-yen) / 円 (yen, integer)
- 期間: 令和4年度 (FY2022) ～ 令和7年度 (FY2025)
- 注: SACO関係経費・米軍再編経費のうち地元負担軽減分を含む歳出額（防衛省の総額表記）
- 出典: 防衛白書 令和5年版・令和6年版、防衛省R7予算概要
- 関連記事: [防衛費財源の単発スキーム](../articles/special-account-defense.html)

#### 6. [fms_tomahawk_price_comparison.csv](fms_tomahawk_price_comparison.csv) — トマホーク日米豪3者価格比較
FMS（対外有償軍事援助）によるトマホーク調達価格の日本・米国・オーストラリア比較。

- 単位: ドル (USD) / 円 (yen)
- 注: 日本のトマホーク本体単価は政府が非公開とした（岸田首相が2023年2月衆院予算委で「明らかにしなかった」と赤旗報道）。本CSVの単価はDSCA承認時($23.5億)と最終契約(¥2,540億)の両ベースを並列表記している。
- 出典: 米海軍省R23予算書、米DSCA議会通知、米国務省対外軍事売却承認、東京新聞、しんぶん赤旗
- 関連記事: [防衛費財源の単発スキーム](../articles/special-account-defense.html)

#### 7. [defense_funding_timeline.csv](defense_funding_timeline.csv) — 防衛費財源 意思決定タイムライン
2022年5月の日米首脳会談から2024年1月のFMS契約署名までの主要イベント12件。

- 期間: 2022-05-23 〜 2024-01-18
- 出典: 外務省、首相官邸、財務省、防衛省、衆参両院議事録
- 関連記事: [防衛費財源の単発スキーム](../articles/special-account-defense.html)

## Data Methodology

All data is collected from publicly available government documents (Japanese
Ministry of Finance, Cabinet Office, Ministry of Economy/Trade/Industry,
Ministry of Defense, Board of Audit of Japan, US White House, US DSCA,
US Navy Department) without any FOIA-style requests. Each data point is
traceable to a public URL listed in the respective CSV.

AI tools (Claude, GPT, DeepSeek, Gemini) are used for:
- Cross-checking numbers against original PDFs
- Extracting structured data from prose documents
- Verifying internal consistency (e.g., column sums)

AI-detected errors are documented in the related article update history.

## How to Cite

Academic / journalistic citation:

    Fiscal OSINT Japan. (2026). [Dataset Name]. CC0 1.0.
    Retrieved from https://nana6fu.github.io/fiscal-osint-japan/datasets/

## Contact

X: @FiscalOSINT_JP - https://x.com/FiscalOSINT_JP
