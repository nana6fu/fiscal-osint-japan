// 内閣人事局の公表資料から auto/saishu.py が作成。手で直さない
var REEMPLOYMENT_DATA = {
 "years": [
  {
   "key": "r07",
   "label": "令和7年度（最新）"
  },
  {
   "key": "r06",
   "label": "令和6年度"
  },
  {
   "key": "r05",
   "label": "令和5年度"
  },
  {
   "key": "r04",
   "label": "令和4年度"
  },
  {
   "key": "r03",
   "label": "令和3年度"
  }
 ],
 "default": "r07",
 "source_url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/nendokouhyo.html",
 "source_label": "内閣人事局 国家公務員の再就職状況の公表（年度ごと）",
 "data": {
  "r07": {
   "meta": {
    "period": "令和7年4月1日〜令和8年3月31日",
    "url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/r08/kouhyou_1002.html",
    "total_all": 1742,
    "in_office": 220,
    "before": 7,
    "police": 43,
    "total_filings": 1472,
    "unique_persons": 1197,
    "places_2plus": 147,
    "places_3plus": 40,
    "places_4plus": 12,
    "places_5plus": 6,
    "kubun": [
     [
      "国・地方公共団体の機関",
      66
     ],
     [
      "独立行政法人",
      17
     ],
     [
      "国立大学法人",
      19
     ],
     [
      "特殊法人",
      16
     ],
     [
      "認可法人",
      1
     ],
     [
      "公益社団・公益財団法人",
      123
     ],
     [
      "一般社団・一般財団法人",
      326
     ],
     [
      "学校法人・社会福祉法人・更生保護法人",
      48
     ],
     [
      "その他の非営利法人",
      206
     ],
     [
      "営利法人",
      646
     ],
     [
      "自営業",
      187
     ],
     [
      "その他",
      87
     ]
    ]
   },
   "ministries": {
    "内閣官房": [
     {
      "name": "新原　浩朗",
      "post": "内閣官房内閣審議官（内閣官房副長官補付） 命 内閣官房国際博覧会推進本部事務局長 命 内閣官房新しい資本主義実現本部事務局長代理 命 内閣官房新しい資本主義実現本部事務局私的独占禁止法特例法担当室長 命 内閣官房スタートアップ創出総括官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社松尾研究所",
        "title": "顧問（非常勤）",
        "business": "人工知能の技術開発及び事業化"
       },
       {
        "name": "株式会社ACES",
        "title": "社外取締役",
        "business": "独自AIアルゴリズムを用いたAIサービスの開発及び提供"
       },
       {
        "name": "マーサージャパン株式会社",
        "title": "シニアアドバイザー（非常勤）",
        "business": "人材・組織分野等のコンサルティング"
       }
      ]
     }
    ],
    "宮内庁": [
     {
      "name": "藤田　穣",
      "post": "宮内庁書陵部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社フジタ",
        "title": "顧問",
        "business": "建設業"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "コンサルタント業務"
       },
       {
        "name": "株式会社フジタ",
        "title": "社外取締役",
        "business": "建設業"
       },
       {
        "name": "三菱UFJ信託銀行株式会社",
        "title": "業務顧問",
        "business": "金融業"
       }
      ]
     }
    ],
    "公正取引委員会": [
     {
      "name": "片桐　一幸",
      "post": "公正取引委員会事務総局官房付",
      "places": 4,
      "destinations": [
       {
        "name": "自営",
        "title": "-",
        "business": "コンサルタント"
       },
       {
        "name": "損害保険料率算出機構",
        "title": "顧問",
        "business": "自賠責保険金・共済金請求事案に係る損害調査業務"
       },
       {
        "name": "株式会社ヴァージニア",
        "title": "顧問",
        "business": "美容クリニックの経営"
       },
       {
        "name": "株式会社クリア",
        "title": "取締役",
        "business": "エステティックサロンの運営"
       }
      ]
     }
    ],
    "国家公安委員会・警察庁": [
     {
      "name": "露木　康浩",
      "post": "警察庁長官",
      "places": 6,
      "destinations": [
       {
        "name": "東京海上日動火災保険株式会社",
        "title": "顧問",
        "business": "保険事業"
       },
       {
        "name": "サントリーホールディングス株式会社",
        "title": "顧問",
        "business": "グループ全体の経営戦略の策定・推進及びコーポレート機能"
       },
       {
        "name": "ツネイシホールディングス株式会社",
        "title": "顧問",
        "business": "グループにおける経営戦略の推進・経営管理等"
       },
       {
        "name": "株式会社露木事務所",
        "title": "代表取締役",
        "business": "コンサルティング業務"
       },
       {
        "name": "日本電気株式会社",
        "title": "顧問",
        "business": "通信機器、コンピュータ等の製造・販売等"
       },
       {
        "name": "内閣官房",
        "title": "内閣官房副長官",
        "business": "国家公務"
       }
      ]
     },
     {
      "name": "渡邊　国佳",
      "post": "警察庁刑事局長",
      "places": 4,
      "destinations": [
       {
        "name": "東海旅客鉄道株式会社",
        "title": "常勤監査役",
        "business": "旅客鉄道事業"
       },
       {
        "name": "株式会社ジェイアール東海高島屋",
        "title": "非常勤監査役",
        "business": "百貨店業・不動産賃貸業"
       },
       {
        "name": "株式会社ジェイアール東海ホテルズ",
        "title": "非常勤監査役",
        "business": "ホテル業"
       },
       {
        "name": "公益社団法人全日本トラック協会",
        "title": "顧問",
        "business": "貨物自動車運送事業に関する指導、調査等"
       }
      ]
     },
     {
      "name": "緒方　禎己",
      "post": "警視総監",
      "places": 3,
      "destinations": [
       {
        "name": "明治安田生命保険相互会社",
        "title": "顧問",
        "business": "保険事業"
       },
       {
        "name": "大成建設株式会社",
        "title": "社外監査役",
        "business": "建設業"
       },
       {
        "name": "宮内庁",
        "title": "宮内庁次長",
        "business": "国家公務"
       }
      ]
     }
    ],
    "金融庁": [
     {
      "name": "井藤　英樹",
      "post": "金融庁長官",
      "places": 4,
      "destinations": [
       {
        "name": "KPMG税理士法人",
        "title": "特別顧問",
        "business": "税務、アドバイザリー事務"
       },
       {
        "name": "岩田合同法律事務所",
        "title": "特別顧問",
        "business": "法律事務"
       },
       {
        "name": "ルミエールPF株式会社",
        "title": "代表取締役社長",
        "business": "コンサルタント業務"
       },
       {
        "name": "フューチャーアーキテクト株式会社",
        "title": "顧問",
        "business": "ITコンサルティング"
       }
      ]
     },
     {
      "name": "屋敷　利紀",
      "post": "金融庁総合政策局長",
      "places": 3,
      "destinations": [
       {
        "name": "プルーデンスコンサルティング株式会社",
        "title": "代表取締役",
        "business": "コンサルティング、研究調査業務等"
       },
       {
        "name": "PwC Japan有限責任監査法人",
        "title": "顧問",
        "business": "財務書類の監査証明等"
       },
       {
        "name": "株式会社ウィザス",
        "title": "社外取締役",
        "business": "教育サービス業"
       }
      ]
     },
     {
      "name": "有泉　秀",
      "post": "金融庁金融国際審議官",
      "places": 3,
      "destinations": [
       {
        "name": "森・濱田松本法律事務所外国法共同事業",
        "title": "客員",
        "business": "弁護士業"
       },
       {
        "name": "フォンティス・パートナーズ株式会社",
        "title": "代表取締役",
        "business": "コンサルタント業務"
       },
       {
        "name": "株式会社三菱UFJフィナンシャル・グループ",
        "title": "リスク委員会外部専門家",
        "business": "グループ会社の経営管理"
       }
      ]
     }
    ],
    "消費者庁": [
     {
      "name": "新井　ゆたか",
      "post": "消費者庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人東京理科大学",
        "title": "東京理科大学大学院経営学研究科技術経営専攻上席特任教授",
        "business": "教育・研究"
       },
       {
        "name": "合同会社松参オフィス",
        "title": "代表社員",
        "business": "調査分析・コンサルティング業務"
       },
       {
        "name": "学校法人中内学園",
        "title": "流通科学大学客員教授",
        "business": "教育・研究"
       }
      ]
     }
    ],
    "財務省": [
     {
      "name": "宮﨑　秀史",
      "post": "国税庁高松国税局調査査察部長",
      "places": 5,
      "destinations": [
       {
        "name": "合同会社On Your Side Partners",
        "title": "代表社員",
        "business": "財務・会計サービス業"
       },
       {
        "name": "宮﨑秀史税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "エムジーホールディング株式会社",
        "title": "社員",
        "business": "電機設備工事等"
       },
       {
        "name": "三笠電機株式会社",
        "title": "会計参与",
        "business": "電機設備工事等"
       },
       {
        "name": "株式会社徳島エムテック",
        "title": "会計参与",
        "business": "電機設備工事等"
       }
      ]
     },
     {
      "name": "土谷　晃浩",
      "post": "財務省国際局長",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社農林中金総合研究所",
        "title": "エグゼクティブアドバイザー",
        "business": "一般金融経済及び農林漁業等に係る調査研究"
       },
       {
        "name": "西村あさひ法律事務所",
        "title": "アドバイザー",
        "business": "弁護士業"
       },
       {
        "name": "株式会社日本政策投資銀行",
        "title": "事務嘱託（設備投資研究所）",
        "business": "金融業"
       },
       {
        "name": "The Asia Group",
        "title": "シニアアドバイザー",
        "business": "コンサルティング"
       }
      ]
     },
     {
      "name": "榎本　政彦",
      "post": "国税庁長官官房付",
      "places": 4,
      "destinations": [
       {
        "name": "日本会計コンサルティング株式会社",
        "title": "顧問",
        "business": "コンサルタント業"
       },
       {
        "name": "榎本政彦税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社ビズアップ総研",
        "title": "社外取締役",
        "business": "企業研修、映像制作等"
       },
       {
        "name": "東亞合成株式会社",
        "title": "社外取締役（監査等委員）",
        "business": "化学製品製造業"
       }
      ]
     },
     {
      "name": "沼口　秀樹",
      "post": "国税庁東京国税局荒川税務署長",
      "places": 4,
      "destinations": [
       {
        "name": "石井文雄税理士事務所",
        "title": "非常勤社員",
        "business": "税理士業"
       },
       {
        "name": "沼口秀樹税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "税理士法人日本会計グループ",
        "title": "顧問",
        "business": "税理士業"
       },
       {
        "name": "東京航空クリーニング株式会社",
        "title": "顧問",
        "business": "航空機客室内の繊維用品クリーニング事業等"
       }
      ]
     },
     {
      "name": "児玉　光載",
      "post": "財務省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社パブリック・マネジメント・コンサルティング",
        "title": "取締役",
        "business": "公会計関連業務等"
       },
       {
        "name": "株式会社愛媛銀行",
        "title": "監査役（社外監査役）",
        "business": "金融業"
       },
       {
        "name": "株式会社ジオプラン・ナムテック",
        "title": "取締役（非常勤）",
        "business": "情報処理システムの計画、設計等"
       },
       {
        "name": "株式会社パブリック・マネジメント・コンサルティング",
        "title": "代表取締役社長",
        "business": "公会計関連業務等"
       }
      ]
     },
     {
      "name": "山下　和晃",
      "post": "国税庁名古屋国税局静岡税務署国税指導官（国税庁名古屋国税局小牧税務署長）",
      "places": 3,
      "destinations": [
       {
        "name": "久保田廣昭税理士事務所",
        "title": "事務員",
        "business": "税理士業"
       },
       {
        "name": "久保田廣昭税理士事務所",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "山下和晃税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "税理士法人羅針盤",
        "title": "富士事務所社員税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "小松　和男",
      "post": "国税庁広島国税局福山税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社広島会計センター",
        "title": "従業員",
        "business": "会計業務"
       },
       {
        "name": "小松和男税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社アクセス",
        "title": "非常勤監査役",
        "business": "貨物運送等"
       },
       {
        "name": "株式会社広島会計センター",
        "title": "非常勤監査役",
        "business": "会計業務"
       }
      ]
     },
     {
      "name": "菊池　正純",
      "post": "国税庁東京国税局川崎西税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "公益社団法人川崎西法人会",
        "title": "外部監事",
        "business": "税務知識の普及と納税意識の高揚に資する各種事業等"
       },
       {
        "name": "共成電気株式会社",
        "title": "顧問",
        "business": "電気設備の設計・施工"
       },
       {
        "name": "阿部良彦税理士事務所",
        "title": "顧問",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "小嶋　理江",
      "post": "国税庁福岡国税局小倉税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社明翔会計",
        "title": "事務員",
        "business": "会計事務代行、保険契約代理店、イベント企画等"
       },
       {
        "name": "平野裕司税理士事務所",
        "title": "事務員",
        "business": "税理士業"
       },
       {
        "name": "小嶋理江税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "河之口　幹夫",
      "post": "国税庁名古屋国税局課税第二部長",
      "places": 3,
      "destinations": [
       {
        "name": "カニエ金属株式会社",
        "title": "非常勤監査役",
        "business": "廃棄物処理運搬業等"
       },
       {
        "name": "岡田金属株式会社",
        "title": "非常勤監査役",
        "business": "鉄屑・非鉄金属・鋼材の買取、リサイクル等"
       },
       {
        "name": "不二商事株式会社",
        "title": "非常勤監査役",
        "business": "鉄・非鉄スクラップの加工処理、販売等"
       }
      ]
     },
     {
      "name": "山本　茂",
      "post": "国税庁東京国税局徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "日本年金機構",
        "title": "新宿年金事務所高度専門職（徴収アドバイザー）",
        "business": "公的年金に係る運営業務等"
       },
       {
        "name": "学校法人日本大学",
        "title": "日本大学大学院経済学研究科非常勤講師",
        "business": "教育・研究"
       },
       {
        "name": "東京国税局管内納税貯蓄組合連合会",
        "title": "顧問",
        "business": "期限内納税の推進・納税道義の高揚"
       }
      ]
     },
     {
      "name": "佐々木　和彦",
      "post": "国税庁仙台国税局仙台北税務署特別国税調査官（国税庁仙台国税局いわき税務署長）",
      "places": 3,
      "destinations": [
       {
        "name": "佐々木和彦税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社富士綜合会計",
        "title": "代表取締役",
        "business": "会計業務"
       },
       {
        "name": "東北税理士協同組合",
        "title": "業務推進委員",
        "business": "組合員の広報事業、福利厚生事業、保険事業等"
       }
      ]
     },
     {
      "name": "小川　文充",
      "post": "国税庁名古屋国税局刈谷税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "自営業",
        "title": "-",
        "business": "不動産賃貸"
       },
       {
        "name": "風音サポート",
        "title": "個人事業主",
        "business": "産業カウンセラー業"
       },
       {
        "name": "小川文充税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "知野　儀行",
      "post": "国税庁関東信越国税局新潟税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "自営",
        "title": "-",
        "business": "農業"
       },
       {
        "name": "知野儀行税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社NST新潟総合テレビ",
        "title": "監査役",
        "business": "放送事業"
       }
      ]
     },
     {
      "name": "野田　真一郎",
      "post": "国税庁東京国税局保土ケ谷税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "自営業",
        "title": "-",
        "business": "執筆業"
       },
       {
        "name": "野田真一郎税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "日本生命保険相互会社",
        "title": "生命保険募集人",
        "business": "保険事業"
       }
      ]
     }
    ],
    "文部科学省": [
     {
      "name": "内藤　敏也",
      "post": "文部科学省大臣官房人事課専門官（文部科学省大臣官房付）",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人三室戸学園",
        "title": "監事",
        "business": "教育・研究"
       },
       {
        "name": "あいおいニッセイ同和損害保険株式会社",
        "title": "公務部顧問",
        "business": "保険業"
       },
       {
        "name": "国立大学法人政策研究大学院大学",
        "title": "政策的構想力研究センター特任教授",
        "business": "教育・研究"
       }
      ]
     },
     {
      "name": "佐野　壽則",
      "post": "文部科学省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "教育行政探究コモンズ合同会社",
        "title": "代表",
        "business": "教育行政に関するコンサルティング等"
       },
       {
        "name": "国立大学法人東北大学",
        "title": "グローバル戦略室特任教授（客員）",
        "business": "教育・研究"
       },
       {
        "name": "PwCコンサルティング合同会社",
        "title": "顧問",
        "business": "コンサルティング"
       }
      ]
     }
    ],
    "厚生労働省": [
     {
      "name": "小野寺　徳子",
      "post": "厚生労働省大臣官房付",
      "places": 7,
      "destinations": [
       {
        "name": "医療法人五麟会",
        "title": "顧問",
        "business": "介護・福祉事業、医療事業"
       },
       {
        "name": "株式会社LITALICO",
        "title": "顧問",
        "business": "障害者向け就労支援事業、子どもの可能性を拡げる教育事業等"
       },
       {
        "name": "ダンウェイ株式会社",
        "title": "顧問",
        "business": "障害者就労支援事業"
       },
       {
        "name": "VALT JAPAN株式会社",
        "title": "顧問",
        "business": "障害者雇用支援事業等"
       },
       {
        "name": "ぜんち共済株式会社",
        "title": "顧問",
        "business": "障害者向け保険業務"
       },
       {
        "name": "ASKUL LOGIST株式会社",
        "title": "顧問",
        "business": "物流・配送事業及び物流・配送サポート事業"
       },
       {
        "name": "NPO法人クロスジョブ",
        "title": "顧問",
        "business": "就労移行支援事業所の運営等、障害福祉サービス事業"
       }
      ]
     },
     {
      "name": "藤本　秀士",
      "post": "福岡検疫所長",
      "places": 3,
      "destinations": [
       {
        "name": "自営",
        "title": "-",
        "business": "文筆業・講師業"
       },
       {
        "name": "医療法人社団如水会",
        "title": "今村病院健康管理センター業務受託医師",
        "business": "健診・検診・人間ドック、産業保健・産業医"
       },
       {
        "name": "株式会社iCARE",
        "title": "業務委託契約による業務受託産業医",
        "business": "法人向け産業保健・健康経営ソリューションサービス"
       }
      ]
     },
     {
      "name": "中山　智紀",
      "post": "厚生労働省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "AKANE株式会社",
        "title": "顧問",
        "business": "薬局事業"
       },
       {
        "name": "CPC株式会社",
        "title": "社外取締役",
        "business": "細胞培養受託サービス等"
       },
       {
        "name": "イーソリューションズ株式会社",
        "title": "顧問",
        "business": "事業プロデュース等"
       }
      ]
     }
    ],
    "農林水産省": [
     {
      "name": "青山　豊久",
      "post": "林野庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "日本製紙株式会社",
        "title": "アドバイザー",
        "business": "紙・パルプ製造業"
       },
       {
        "name": "株式会社大林組",
        "title": "顧問",
        "business": "国内外建設工事、地域開発・都市開発・海洋開発・環境整備に関する事業"
       },
       {
        "name": "東京海上日動火災保険株式会社",
        "title": "顧問",
        "business": "損害保険業"
       }
      ]
     }
    ],
    "経済産業省": [
     {
      "name": "渡邊　昇治",
      "post": "経済産業省大臣官房付",
      "places": 5,
      "destinations": [
       {
        "name": "有限会社岩瀬牧場",
        "title": "顧問",
        "business": "農業・畜産農業及び園芸農業"
       },
       {
        "name": "株式会社朝日新聞社",
        "title": "AI委員会有識者委員",
        "business": "新聞・デジタルメディアによるコンテンツ事業等"
       },
       {
        "name": "株式会社三菱総合研究所",
        "title": "客員研究員",
        "business": "シンクタンク・コンサルティングサービス"
       },
       {
        "name": "さくらインターネット株式会社",
        "title": "エグゼクティブアドバイザー",
        "business": "クラウドコンピューティングサービス等の提供"
       },
       {
        "name": "株式会社JECC",
        "title": "エグゼクティブディレクター",
        "business": "電子計算機等の賃貸借等"
       }
      ]
     },
     {
      "name": "桑原　智隆",
      "post": "経済産業省イノベーション・環境局イノベーション創出新事業推進課長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社ソラコム",
        "title": "アドバイザー",
        "business": "情報・通信業"
       },
       {
        "name": "株式会社ザ・ファージ",
        "title": "アドバイザー",
        "business": "医療機器開発事業"
       },
       {
        "name": "SUN METARON INC.",
        "title": "アドバイザー",
        "business": "金属リサイクル事業"
       }
      ]
     },
     {
      "name": "中石　斉孝",
      "post": "経済産業省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社顧問名鑑",
        "title": "顧問委託契約者",
        "business": "中小企業等に対する事業拡大支援サービスの提供"
       },
       {
        "name": "阪急阪神不動産株式会社",
        "title": "非常勤顧問",
        "business": "大阪梅田エリアを中心とした都市開発事業、阪急阪神電鉄沿線を中心とした分譲マンション等の住宅開発事業等"
       },
       {
        "name": "一般社団法人うめきた未来イノベーション機構",
        "title": "代表理事",
        "business": "新しい製品・サービスやビジネスが生まれるエコシステムを構築し、大阪・関西におけるイノベーション創出を推進すること"
       }
      ]
     }
    ],
    "国土交通省": [
     {
      "name": "和田　信貴",
      "post": "国土交通事務次官",
      "places": 6,
      "destinations": [
       {
        "name": "TANAKEN株式会社",
        "title": "顧問",
        "business": "建設業"
       },
       {
        "name": "株式会社アインホールディングス",
        "title": "顧問",
        "business": "調剤薬局・ドラッグストア経営等"
       },
       {
        "name": "阿部興業株式会社",
        "title": "顧問",
        "business": "建具製造・設置"
       },
       {
        "name": "株式会社パブリック・マネジメント・コンサルティング",
        "title": "顧問",
        "business": "コンサルティング業"
       },
       {
        "name": "日本生命保険相互会社",
        "title": "顧問",
        "business": "生命保険業"
       },
       {
        "name": "株式会社ノジマ",
        "title": "顧問",
        "business": "デジタル家電製品の販売、付帯工事等"
       }
      ]
     },
     {
      "name": "石井　昌平",
      "post": "海上保安庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "東海旅客鉄道株式会社",
        "title": "常勤監査役",
        "business": "鉄道事業、関連事業"
       },
       {
        "name": "株式会社JR東海エージェンシー",
        "title": "非常勤監査役",
        "business": "広告代理業、関連事業"
       },
       {
        "name": "JR東海不動産株式会社",
        "title": "非常勤監査役",
        "business": "不動産業、関連事業"
       }
      ]
     },
     {
      "name": "橋本　幸",
      "post": "国土交通省北海道局長",
      "places": 3,
      "destinations": [
       {
        "name": "一般社団法人北海道開発技術センター",
        "title": "理事長",
        "business": "北海道等積雪寒冷地の諸課題に関する調査・研究等業務"
       },
       {
        "name": "株式会社北洋銀行",
        "title": "アドバイザー",
        "business": "金融業"
       },
       {
        "name": "株式会社ファイターズスポーツ&エンターテイメント",
        "title": "アドバイザー（パブリックリレーションズ）",
        "business": "ボールパーク全体のマネジメント業務、球場運営業務、プロ野球関連興行業務等"
       }
      ]
     },
     {
      "name": "秡川　直也",
      "post": "観光庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社IBJ",
        "title": "顧問",
        "business": "結婚相談所プラットフォーム事業等"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "コンサルタント業"
       },
       {
        "name": "楽天グループ株式会社",
        "title": "戦略本部政策アドバイザー",
        "business": "IT・通信・金融業等"
       }
      ]
     }
    ],
    "環境省": [
     {
      "name": "鑓水　洋",
      "post": "環境事務次官",
      "places": 5,
      "destinations": [
       {
        "name": "日本製鉄株式会社",
        "title": "非常勤顧問",
        "business": "製造業（製鉄事業）"
       },
       {
        "name": "GPSSホールディングス株式会社",
        "title": "上級顧問",
        "business": "再生可能エネルギー関連事業"
       },
       {
        "name": "株式会社タケエイ",
        "title": "顧問",
        "business": "資源リサイクル等"
       },
       {
        "name": "SOMPOインスティチュート・プラス株式会社",
        "title": "理事長",
        "business": "経済・財政・金融・社会保障政策、気候変動等に関する調査、研究"
       },
       {
        "name": "SOMPOホールディングス株式会社",
        "title": "顧問",
        "business": "損害保険、生命保険その他の保険業法の規定により子会社等とした会社の経営管理"
       }
      ]
     },
     {
      "name": "和田　篤也",
      "post": "環境事務次官",
      "places": 3,
      "destinations": [
       {
        "name": "JFEエンジニアリング株式会社",
        "title": "顧問",
        "business": "プラントエンジニアリング"
       },
       {
        "name": "月島ホールディングス株式会社",
        "title": "社外取締役",
        "business": "機械メーカー、プラントエンジニアリング"
       },
       {
        "name": "松田綜合法律事務所",
        "title": "顧問",
        "business": "企業法務や訴訟業務等の法律業務"
       }
      ]
     }
    ]
   }
  },
  "r06": {
   "meta": {
    "period": "令和6年4月1日〜令和7年3月31日",
    "url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/r07/kouhyou_0926.html",
    "total_all": 1733,
    "in_office": 270,
    "before": 3,
    "police": 38,
    "total_filings": 1422,
    "unique_persons": 1188,
    "places_2plus": 127,
    "places_3plus": 23,
    "places_4plus": 7,
    "places_5plus": 2,
    "kubun": [
     [
      "国・地方公共団体の機関",
      65
     ],
     [
      "独立行政法人",
      15
     ],
     [
      "国立大学法人",
      23
     ],
     [
      "特殊法人",
      19
     ],
     [
      "認可法人",
      3
     ],
     [
      "公益社団・公益財団法人",
      135
     ],
     [
      "一般社団・一般財団法人",
      344
     ],
     [
      "学校法人・社会福祉法人・更生保護法人",
      63
     ],
     [
      "その他の非営利法人",
      189
     ],
     [
      "営利法人",
      585
     ],
     [
      "自営業",
      185
     ],
     [
      "その他",
      107
     ]
    ]
   },
   "ministries": {
    "内閣官房": [
     {
      "name": "大矢　俊雄",
      "post": "内閣官房内閣審議官（内閣官房副長官補付） 命 海外ビジネス投資支援室長",
      "places": 3,
      "destinations": [
       {
        "name": "鹿島建設株式会社",
        "title": "顧問",
        "business": "総合建設業"
       },
       {
        "name": "株式会社ディー・エヌ・エー",
        "title": "Executive Economist",
        "business": "IT・インターネット事業"
       },
       {
        "name": "株式会社Tryfunds",
        "title": "顧問",
        "business": "海外事業投資への助言や子会社を通じた投資ファンドの運営等"
       }
      ]
     }
    ],
    "内閣府": [
     {
      "name": "田和　宏",
      "post": "内閣府事務次官",
      "places": 5,
      "destinations": [
       {
        "name": "公益社団法人経済同友会",
        "title": "政策顧問",
        "business": "経済・経営・社会問題に関する調査・研究、審議、立案、建議等"
       },
       {
        "name": "株式会社一柳アソシエイツ",
        "title": "特別顧問",
        "business": "政策規制に関するコンサルタント業務、経営人材紹介と育成等"
       },
       {
        "name": "長島・大野・常松法律事務所",
        "title": "顧問",
        "business": "弁護士業"
       },
       {
        "name": "東京フィナンシャルリサーチ株式会社",
        "title": "編集委員",
        "business": "経済・金融動向に関する分析レポートの提供"
       },
       {
        "name": "株式会社日本総合研究所",
        "title": "顧問",
        "business": "調査・コンサルティング業"
       }
      ]
     }
    ],
    "総務省": [
     {
      "name": "大村　慎一",
      "post": "総務省大臣官房地域力創造審議官",
      "places": 6,
      "destinations": [
       {
        "name": "学校法人創志学園",
        "title": "理事長補佐",
        "business": "教育・研究"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "コンサルティング業務（株式会社住宅・都市政策推進機構との業務委託契約）"
       },
       {
        "name": "富士宮通運株式会社",
        "title": "顧問",
        "business": "製造業・倉庫通運業"
       },
       {
        "name": "三井住友信託銀行株式会社",
        "title": "アドバイザー",
        "business": "金融業"
       },
       {
        "name": "株式会社地創ラボ",
        "title": "代表取締役",
        "business": "コンサルティング業務"
       },
       {
        "name": "公益財団法人住宅リフォーム・紛争処理支援センター",
        "title": "顧問",
        "business": "住宅紛争処理支援、住宅リフォーム、取得契約等に関する相談、助言等"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "コンサルティング業務（一般財団法人静岡経済研究所との業務委託契約）"
       }
      ]
     }
    ],
    "財務省": [
     {
      "name": "茶谷　栄治",
      "post": "財務事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "フォートレス・インベストメント・グループ・ジャパン合同会社",
        "title": "シニアアドバイザー",
        "business": "投資運用業務"
       },
       {
        "name": "みずほリサーチ&テクノロジーズ株式会社",
        "title": "理事長",
        "business": "調査研究"
       },
       {
        "name": "西村あさひ法律事務所・外国法共同事業",
        "title": "顧問",
        "business": "弁護士業"
       },
       {
        "name": "西村あさひ法律事務所・外国法共同事業",
        "title": "顧問（オブカウンセル）",
        "business": "弁護士業"
       },
       {
        "name": "コンソナント・インベストメント・マネジメント株式会社",
        "title": "シニアアドバイザー",
        "business": "不動産金融に関する投資運用"
       }
      ]
     },
     {
      "name": "大内　聡",
      "post": "財務省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社シーラテクノロジーズ",
        "title": "顧問",
        "business": "資産運用プラットフォームの提供、AI開発等"
       },
       {
        "name": "株式会社ジャパンM&Aインキュベーション",
        "title": "顧問",
        "business": "コンサルティング業"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "コンサルタント業務"
       },
       {
        "name": "株式会社栄農人",
        "title": "顧問",
        "business": "農業生産、加工、青果卸等"
       }
      ]
     },
     {
      "name": "佐々木　博",
      "post": "国税庁仙台国税局調査査察部長",
      "places": 3,
      "destinations": [
       {
        "name": "木幡四郎税理士事務所",
        "title": "事務員",
        "business": "税理士業"
       },
       {
        "name": "木幡四郎税理士事務所",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "税理士法人すがわら会計",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "有限会社菅原企画",
        "title": "取締役",
        "business": "コンサルタント業等"
       }
      ]
     },
     {
      "name": "小宮山　千代子",
      "post": "国税庁関東信越国税局高崎税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "堀越倫世税理士事務所",
        "title": "顧問",
        "business": "税理士業"
       },
       {
        "name": "小宮山敬光税理士事務所",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "アスター税理士法人",
        "title": "顧問",
        "business": "税理士業"
       },
       {
        "name": "アスター税理士法人",
        "title": "社員税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "中村　幸彦",
      "post": "国税庁福岡国税局課税第二部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社クレイツ",
        "title": "監査役",
        "business": "美容器機販売"
       },
       {
        "name": "学校法人九州学園",
        "title": "福岡女子短期大学監事",
        "business": "教育・研究"
       },
       {
        "name": "学校法人高木学園",
        "title": "福岡国際医療福祉大学監事",
        "business": "教育・研究"
       }
      ]
     },
     {
      "name": "西村　佳久",
      "post": "国税庁名古屋国税局調査部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社コアズ",
        "title": "監査役",
        "business": "警備業"
       },
       {
        "name": "コアズHD株式会社",
        "title": "取締役",
        "business": "自動車リース業等"
       },
       {
        "name": "株式会社赤福",
        "title": "監査役",
        "business": "菓子の製造・販売"
       }
      ]
     },
     {
      "name": "宮武　勉",
      "post": "国税庁高松国税局松山税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "宮地電機株式会社",
        "title": "監査役（非常勤）",
        "business": "電子設備機器卸販売"
       },
       {
        "name": "株式会社よんやく",
        "title": "非常勤監査役",
        "business": "医薬品卸業"
       },
       {
        "name": "香川県漁業協同組合連合会",
        "title": "顧問",
        "business": "組合員の漁獲物等の加工・販売、営漁指導等"
       }
      ]
     },
     {
      "name": "永田　寛幸",
      "post": "国税庁徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人立教学院",
        "title": "立教大学大学院経済学研究科特任教授",
        "business": "教育・研究"
       },
       {
        "name": "公益財団法人資本市場研究会",
        "title": "常務理事",
        "business": "資本市場に関する調査・研究、提言・広報、研修事業等"
       },
       {
        "name": "大森建設株式会社",
        "title": "顧問",
        "business": "建設業"
       }
      ]
     },
     {
      "name": "住澤　整",
      "post": "国税庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "長島・大野・常松法律事務所",
        "title": "顧問",
        "business": "弁護士業"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "コンサルタント業務"
       },
       {
        "name": "メディカル・マネジメント・プランニング・グループ",
        "title": "参与",
        "business": "医業経営コンサルタント"
       }
      ]
     },
     {
      "name": "梅川　和哉",
      "post": "国税庁高松国税局調査査察部長",
      "places": 3,
      "destinations": [
       {
        "name": "合同会社オフィスUK",
        "title": "代表社員",
        "business": "財務・会計サービス業"
       },
       {
        "name": "梅川和哉税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社星電",
        "title": "監査役",
        "business": "空調、衛生設備工事の施工業"
       }
      ]
     },
     {
      "name": "佐合　一信",
      "post": "国税庁名古屋国税局昭和税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "自営業",
        "title": "-",
        "business": "不動産賃貸業"
       },
       {
        "name": "槌屋ヤック株式会社",
        "title": "非常勤監査役",
        "business": "自動車用品等の製造、販売"
       },
       {
        "name": "佐合一信税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       }
      ]
     }
    ],
    "文部科学省": [
     {
      "name": "松尾　泰樹",
      "post": "文部科学省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "内閣官房",
        "title": "政策参与（非常勤）",
        "business": "国家公務"
       },
       {
        "name": "M&Company株式会社",
        "title": "顧問",
        "business": "地域産業の創出、大学研究の事業化等"
       },
       {
        "name": "国立研究開発法人理化学研究所",
        "title": "理事長特別顧問",
        "business": "科学技術に関する研究開発"
       },
       {
        "name": "株式会社EX-Fusion",
        "title": "顧問",
        "business": "レーザー核融合事業"
       }
      ]
     },
     {
      "name": "関崎　徳彦",
      "post": "文部科学省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "国立大学法人横浜国立大学",
        "title": "学長特任補佐（経営戦略本部アシスタントオフィサー）",
        "business": "教育・研究"
       },
       {
        "name": "学校法人目白学園",
        "title": "法人本部総務部付部長",
        "business": "教育・研究"
       },
       {
        "name": "一般財団法人公立学校共済組合友の会",
        "title": "顧問",
        "business": "福利厚生事業"
       }
      ]
     }
    ],
    "厚生労働省": [
     {
      "name": "大西　証史",
      "post": "厚生労働省老健局長",
      "places": 4,
      "destinations": [
       {
        "name": "医療法人社団健育会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人喬成会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人常磐会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人社団茅ヶ崎セントラルクリニック",
        "title": "理事",
        "business": "医療業"
       }
      ]
     }
    ],
    "農林水産省": [
     {
      "name": "松岡　謙二",
      "post": "農林水産省農産局園芸作物課青果物生産流通消費情報分析官（中国四国農政局次長）",
      "places": 3,
      "destinations": [
       {
        "name": "コロナ産業株式会社",
        "title": "一般社員",
        "business": "装飾用電灯セット製造販売業"
       },
       {
        "name": "脱炭素推進機構株式会社",
        "title": "契約社員（主任研究員）",
        "business": "コンサルタント業"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "マンション管理組合に対する指導及び助言等"
       }
      ]
     },
     {
      "name": "平形　雄策",
      "post": "農林水産省農産局長",
      "places": 3,
      "destinations": [
       {
        "name": "日清製粉株式会社",
        "title": "アドバイザー（非常勤）",
        "business": "業務用の小麦粉、ふすま、その他の加工品及び関連商材の製造・販売"
       },
       {
        "name": "株式会社極洋",
        "title": "顧問",
        "business": "水産品の貿易、加工、買い付け等"
       },
       {
        "name": "イーサポートリンク株式会社",
        "title": "社外監査役",
        "business": "生鮮青果物等の流通・販売・生産の支援事業"
       }
      ]
     }
    ],
    "経済産業省": [
     {
      "name": "保坂　伸",
      "post": "経済産業審議官",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社みずほ銀行",
        "title": "顧問",
        "business": "金融業"
       },
       {
        "name": "信越化学工業株式会社",
        "title": "顧問",
        "business": "化学事業"
       },
       {
        "name": "株式会社NBO総研",
        "title": "代表取締役社長",
        "business": "企業コンサルティング"
       },
       {
        "name": "三井化学株式会社",
        "title": "顧問",
        "business": "化学製品の製造、販売業等"
       }
      ]
     },
     {
      "name": "及川　洋",
      "post": "経済産業省商務情報政策局商務・サービスグループ首席国際博覧会統括調整官",
      "places": 3,
      "destinations": [
       {
        "name": "日本アルコール販売株式会社",
        "title": "秘書室部長",
        "business": "工業用アルコール及び関連製品の製造、販売、輸入"
       },
       {
        "name": "日本アルコール販売株式会社",
        "title": "執行役員（営業部部長）",
        "business": "工業用アルコール及び関連製品の製造、販売、輸入"
       },
       {
        "name": "日本合成アルコール株式会社",
        "title": "品質保証室長",
        "business": "工業用合成アルコール（エタノール）の製造、販売"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "アドバイザー、コンサルタント"
       }
      ]
     }
    ],
    "国土交通省": [
     {
      "name": "河原畑　徹",
      "post": "国土交通省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社テレビ西日本",
        "title": "監査役",
        "business": "テレビジョン放送"
       },
       {
        "name": "ラブエフエム国際放送株式会社",
        "title": "監査役",
        "business": "超短波放送事業"
       },
       {
        "name": "西日本鉄道株式会社",
        "title": "取締役監査等委員",
        "business": "鉄道業、自動車運送事業、国際物流事業ほか"
       }
      ]
     },
     {
      "name": "小野田　貴裕",
      "post": "東京航空局東京空港事務所システム運用管理官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社教育測定研究所",
        "title": "採点業務アルバイト",
        "business": "OC事業（テストの管理・運用・採点等に関するオペレーション事業）"
       },
       {
        "name": "株式会社内田洋行",
        "title": "教育総合研究所採点業務アルバイト",
        "business": "公共関連事業、オフィス関連事業、情報関連事業"
       },
       {
        "name": "一般財団法人航空保安施設信頼性センター",
        "title": "保全管理部保全管理第二課長",
        "business": "航空保安施設の保守点検、信頼性向上に関する調査研究等"
       }
      ]
     }
    ]
   }
  },
  "r05": {
   "meta": {
    "period": "令和5年4月1日〜令和6年3月31日",
    "url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/r06/kouhyou_0924.html",
    "total_all": 1742,
    "in_office": 246,
    "before": 8,
    "police": 46,
    "total_filings": 1442,
    "unique_persons": 1220,
    "places_2plus": 124,
    "places_3plus": 38,
    "places_4plus": 9,
    "places_5plus": 2,
    "kubun": [
     [
      "国・地方公共団体の機関",
      75
     ],
     [
      "独立行政法人",
      26
     ],
     [
      "国立大学法人",
      17
     ],
     [
      "特殊法人",
      14
     ],
     [
      "認可法人",
      1
     ],
     [
      "公益社団・公益財団法人",
      144
     ],
     [
      "一般社団・一般財団法人",
      323
     ],
     [
      "学校法人・社会福祉法人・更生保護法人",
      75
     ],
     [
      "その他の非営利法人",
      173
     ],
     [
      "営利法人",
      642
     ],
     [
      "自営業",
      178
     ],
     [
      "その他",
      74
     ]
    ]
   },
   "ministries": {
    "国家公安委員会・警察庁": [
     {
      "name": "池田　克史",
      "post": "警視庁副総監",
      "places": 5,
      "destinations": [
       {
        "name": "東日本電信電話株式会社",
        "title": "特別参与",
        "business": "電信電話事業"
       },
       {
        "name": "株式会社NTTデータグループ",
        "title": "顧問",
        "business": "ITサービス業"
       },
       {
        "name": "NTT都市開発株式会社",
        "title": "特別参与",
        "business": "不動産業"
       },
       {
        "name": "NTTファイナンス株式会社",
        "title": "渉外担当",
        "business": "金融業"
       },
       {
        "name": "西日本電信電話株式会社",
        "title": "特別参与",
        "business": "電信電話事業"
       }
      ]
     },
     {
      "name": "鬼塚　友章",
      "post": "警察庁長官官房付",
      "places": 4,
      "destinations": [
       {
        "name": "いであ株式会社",
        "title": "アドバイザー",
        "business": "コンサルタント"
       },
       {
        "name": "成協信用組合",
        "title": "顧問",
        "business": "金融業"
       },
       {
        "name": "HESTA日本総合警備保障株式会社",
        "title": "顧問",
        "business": "警備業"
       },
       {
        "name": "合同会社Onizuka Total Security",
        "title": "代表社員",
        "business": "コンサルティング業"
       }
      ]
     },
     {
      "name": "徳永　崇",
      "post": "警察庁長官官房付",
      "places": 3,
      "destinations": [
       {
        "name": "日信岡部二光株式会社",
        "title": "監査役",
        "business": "部品製作加工業"
       },
       {
        "name": "日信ヒューテック株式会社",
        "title": "監査役",
        "business": "一般労働者派遣業"
       },
       {
        "name": "日本信号株式会社",
        "title": "取締役（常勤監査等委員）",
        "business": "交通運輸インフラ事業等"
       }
      ]
     },
     {
      "name": "藤本　隆史",
      "post": "警察庁刑事局長",
      "places": 3,
      "destinations": [
       {
        "name": "イオンリテール株式会社",
        "title": "監査役",
        "business": "総合小売業"
       },
       {
        "name": "イオンディライト株式会社",
        "title": "監査役",
        "business": "ファシリティマネジメント事業"
       },
       {
        "name": "イオンフィナンシャルサービス株式会社",
        "title": "監査役",
        "business": "総合金融事業"
       }
      ]
     },
     {
      "name": "中村　格",
      "post": "警察庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社環境開発",
        "title": "顧問",
        "business": "都市施設保全管理業"
       },
       {
        "name": "成協信用組合",
        "title": "顧問",
        "business": "金融業"
       },
       {
        "name": "株式会社オフィス中村",
        "title": "代表取締役",
        "business": "コンサルティング業務"
       }
      ]
     },
     {
      "name": "田中　信幸",
      "post": "皇宮警察本部警務課付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社たいよう共済",
        "title": "直轄営業部付参与（非常勤）",
        "business": "制度保険及び各種損害保険の代理店業務"
       },
       {
        "name": "株式会社紀尾井共済",
        "title": "取締役総務部長",
        "business": "警察職員等に対する厚生業務等"
       },
       {
        "name": "学校法人郁文館夢学園",
        "title": "嘱託職員",
        "business": "教育・研究"
       }
      ]
     },
     {
      "name": "今林　寛幸",
      "post": "中部管区警察局長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社たいよう共済",
        "title": "参与",
        "business": "制度保険及び各種損害保険の代理店業務"
       },
       {
        "name": "公益財団法人競馬保安協会",
        "title": "関西本部長",
        "business": "競馬の公正確保のために必要な調査等"
       },
       {
        "name": "株式会社ACN",
        "title": "顧問（コンサルティング契約）",
        "business": "商社・不動産"
       }
      ]
     }
    ],
    "金融庁": [
     {
      "name": "森田　宗男",
      "post": "金融庁金融国際審議官",
      "places": 4,
      "destinations": [
       {
        "name": "HMIホテルリートマネジメント株式会社",
        "title": "社外取締役",
        "business": "資産運用業"
       },
       {
        "name": "Muzinich＆Co Limited",
        "title": "シニア・アドバイザー（非常勤）",
        "business": "資産運用業"
       },
       {
        "name": "SMBC日興証券株式会社",
        "title": "社外取締役監査等委員（非常勤）",
        "business": "証券業"
       },
       {
        "name": "株式会社ミンカブソリューションサービシーズ",
        "title": "特別顧問（非常勤）",
        "business": "資産形成支援情報メディア"
       }
      ]
     },
     {
      "name": "中島　淳一",
      "post": "金融庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "岩田合同法律事務所",
        "title": "特別顧問",
        "business": "法律業務"
       },
       {
        "name": "一般社団法人金融データ活用推進協会",
        "title": "顧問",
        "business": "金融業界横断的なネットワークの構築、人材育成等"
       },
       {
        "name": "KPMG税理士法人",
        "title": "特別顧問",
        "business": "税務、アドバイザリー業務"
       }
      ]
     }
    ],
    "デジタル庁": [
     {
      "name": "赤石　浩一",
      "post": "デジタル庁デジタル審議官",
      "places": 3,
      "destinations": [
       {
        "name": "有限会社エクセルシヤエイジェンシイ",
        "title": "取締役",
        "business": "不動産業"
       },
       {
        "name": "東京海上日動火災保険株式会社",
        "title": "顧問",
        "business": "保険業"
       },
       {
        "name": "株式会社KEN Research",
        "title": "取締役",
        "business": "調査研究業務"
       }
      ]
     }
    ],
    "総務省": [
     {
      "name": "平木　省",
      "post": "総務省自治財政局財務調査課長",
      "places": 3,
      "destinations": [
       {
        "name": "青山社中株式会社",
        "title": "取締役COO",
        "business": "政策シンクタンク"
       },
       {
        "name": "株式会社アイネクション",
        "title": "社外取締役",
        "business": "経営に対する助言等"
       },
       {
        "name": "三和商事株式会社",
        "title": "顧問",
        "business": "渉外関係業務"
       }
      ]
     }
    ],
    "法務省": [
     {
      "name": "中川　清明",
      "post": "名古屋高等検察庁検事長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社薬事法ドットコム",
        "title": "顧問",
        "business": "健康医療ビジネスに関するコンサルティング業務"
       },
       {
        "name": "公益財団法人犯罪被害救援基金",
        "title": "監事（非常勤）",
        "business": "犯罪被害者の遺児等に対する奨学金等給与事業"
       },
       {
        "name": "中部電力株式会社",
        "title": "監査役（非常勤）",
        "business": "電気事業、電気機械器具の製造・販売、熱供給事業等"
       }
      ]
     },
     {
      "name": "林　眞琴",
      "post": "検事総長",
      "places": 3,
      "destinations": [
       {
        "name": "イオン株式会社",
        "title": "社外取締役",
        "business": "小売、ディベロッパー等の事業を営むイオングループ全体の持株会社"
       },
       {
        "name": "三井物産株式会社",
        "title": "社外監査役",
        "business": "総合商社"
       },
       {
        "name": "東海旅客鉄道株式会社",
        "title": "社外監査役",
        "business": "鉄道事業"
       }
      ]
     },
     {
      "name": "田辺　泰弘",
      "post": "福岡高等検察庁検事長",
      "places": 3,
      "destinations": [
       {
        "name": "国立研究開発法人産業技術総合研究所",
        "title": "参与",
        "business": "産業の科学技術に関する研究開発等"
       },
       {
        "name": "東京富士法律事務所",
        "title": "客員弁護士",
        "business": "弁護士業"
       },
       {
        "name": "ナブテスコ株式会社",
        "title": "社外監査役",
        "business": "精密機器等の製造販売業"
       }
      ]
     }
    ],
    "外務省": [
     {
      "name": "森　健良",
      "post": "外務事務次官",
      "places": 3,
      "destinations": [
       {
        "name": "三菱商事株式会社",
        "title": "顧問",
        "business": "総合商社"
       },
       {
        "name": "東日本旅客鉄道株式会社",
        "title": "顧問",
        "business": "旅客鉄道事業"
       },
       {
        "name": "オルブライト・ストーンブリッジグループ",
        "title": "シニア・アドヴァイザー",
        "business": "コンサルティング業"
       }
      ]
     }
    ],
    "財務省": [
     {
      "name": "青木　和徳",
      "post": "国税庁東京国税局千葉南税務署長",
      "places": 4,
      "destinations": [
       {
        "name": "青木和徳税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "医療法人鳳生会",
        "title": "成田病院経理部長",
        "business": "医療業"
       },
       {
        "name": "青木和徳日本生命代理店",
        "title": "代表",
        "business": "生命保険代理店業"
       },
       {
        "name": "社会福祉法人大裕会",
        "title": "監事",
        "business": "特別養護老人ホーム経営"
       }
      ]
     },
     {
      "name": "飛永　光信",
      "post": "国税庁福岡国税局筑紫税務署長",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社ヴァーナル",
        "title": "経理部長",
        "business": "洗顔料などの卸売、小売通信販売"
       },
       {
        "name": "株式会社都市リサーチ",
        "title": "所属不動産鑑定士（非常勤）",
        "business": "不動産鑑定評価"
       },
       {
        "name": "飛永光信税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "合同会社トラスティ",
        "title": "代表社員",
        "business": "コンサルティング業"
       }
      ]
     },
     {
      "name": "田中　琢二",
      "post": "財務省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "楽天証券ホールディングス株式会社",
        "title": "社外取締役",
        "business": "子会社の経営管理及び付帯事業"
       },
       {
        "name": "学校法人同志社",
        "title": "同志社大学経済学部客員教授",
        "business": "教育・研究"
       },
       {
        "name": "株式会社伊予銀行",
        "title": "取締役監査等委員（社外）",
        "business": "金融業"
       }
      ]
     },
     {
      "name": "白川　俊介",
      "post": "財務省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "イオンフィナンシャルサービス株式会社",
        "title": "取締役会長",
        "business": "金融業"
       },
       {
        "name": "AFSコーポレーション株式会社",
        "title": "取締役",
        "business": "金融業"
       },
       {
        "name": "ACS Digital Berhad",
        "title": "取締役",
        "business": "金融サービス事業"
       }
      ]
     },
     {
      "name": "秋山　智",
      "post": "四国財務局理財部次長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社徳銀ビジネスサービス",
        "title": "監査役",
        "business": "金融関連業"
       },
       {
        "name": "株式会社徳銀キャピタル",
        "title": "監査役",
        "business": "金融関連業"
       },
       {
        "name": "株式会社徳島大正銀行",
        "title": "取締役監査等委員",
        "business": "金融業"
       }
      ]
     },
     {
      "name": "山添　勇治",
      "post": "国税庁東京国税局調査第四部長",
      "places": 3,
      "destinations": [
       {
        "name": "首都高トールサービス西東京株式会社",
        "title": "非常勤監査役",
        "business": "首都高速道路通行料金収受業務"
       },
       {
        "name": "首都高カー・サポート株式会社",
        "title": "非常勤監査役",
        "business": "高速道路事業（車両運行管理業務）"
       },
       {
        "name": "首都高パトロール株式会社",
        "title": "非常勤監査役",
        "business": "高速道路事業（巡回、特殊車両運用、取締り、管制業務）"
       }
      ]
     },
     {
      "name": "金澤　節男",
      "post": "国税庁東京国税局船橋税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人東京女子医科大学",
        "title": "経理課長",
        "business": "教育・研究"
       },
       {
        "name": "金澤節男税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社ジェイ・アイハートサービス",
        "title": "監査役",
        "business": "障がい者雇用促進事業"
       }
      ]
     },
     {
      "name": "久世　貴子",
      "post": "国税庁東京国税局江戸川南税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "税理士久世貴子事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社三幸",
        "title": "顧問",
        "business": "カレンダーの企画出版、製造、販売、印刷"
       },
       {
        "name": "JH株式会社",
        "title": "監査役",
        "business": "日本文化の普及事業"
       }
      ]
     },
     {
      "name": "中村　幸彦",
      "post": "国税庁福岡国税局課税第二部長",
      "places": 3,
      "destinations": [
       {
        "name": "島田泰教税理士事務所",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "絵制作、販売業"
       },
       {
        "name": "中村幸彦税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       }
      ]
     }
    ],
    "文部科学省": [
     {
      "name": "伯井　美徳",
      "post": "文部科学審議官",
      "places": 3,
      "destinations": [
       {
        "name": "M&Company株式会社",
        "title": "顧問",
        "business": "地域産業の創出、大学研究の事業化等"
       },
       {
        "name": "教育出版株式会社",
        "title": "教育研究所研究員",
        "business": "教科書及びデジタル教科書の出版・販売等"
       },
       {
        "name": "学校法人成城学園",
        "title": "アドバイザー",
        "business": "教育・研究"
       }
      ]
     }
    ],
    "厚生労働省": [
     {
      "name": "佐々木　健",
      "post": "厚生労働省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "医療法人博仁会",
        "title": "医師",
        "business": "医療事業"
       },
       {
        "name": "Kコンサルティング合同会社",
        "title": "代表社員",
        "business": "コンサルタント業"
       },
       {
        "name": "PHコンサルティング合同会社",
        "title": "シニアアドバイザー",
        "business": "コンサルタント業"
       },
       {
        "name": "公益財団法人日本医療機能評価機構",
        "title": "評価事業審査部長",
        "business": "医療機能の評価等に関する事業"
       }
      ]
     },
     {
      "name": "大西　証史",
      "post": "厚生労働省老健局長",
      "places": 4,
      "destinations": [
       {
        "name": "医療法人社団健育会",
        "title": "顧問",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人喬成会",
        "title": "顧問",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人社団茅ヶ崎セントラルクリニック",
        "title": "顧問",
        "business": "医療業"
       },
       {
        "name": "医療法人常磐会",
        "title": "顧問",
        "business": "医療介護事業"
       }
      ]
     },
     {
      "name": "成田　裕紀",
      "post": "厚生労働省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "自営",
        "title": "-",
        "business": "不動産賃貸"
       },
       {
        "name": "株式会社セブン-イレブン・ジャパン",
        "title": "アルバイト",
        "business": "コンビニエンスストア"
       },
       {
        "name": "公益財団法人21世紀職業財団",
        "title": "ハラスメント防止推進事業部長",
        "business": "ダイバーシティ推進事業、ハラスメントのない職場づくり支援事業"
       }
      ]
     }
    ],
    "農林水産省": [
     {
      "name": "谷口　正成",
      "post": "農林水産省農産局農産政策部企画課食糧調査官",
      "places": 3,
      "destinations": [
       {
        "name": "亀田製菓株式会社",
        "title": "アドバイザー",
        "business": "菓子の製造販売業"
       },
       {
        "name": "株式会社神明",
        "title": "執行役員成長戦略本部副本部長",
        "business": "米穀及び食品の仕入・販売、それに附帯する業務"
       },
       {
        "name": "阪神米穀株式会社",
        "title": "特別顧問",
        "business": "米穀の仕入・販売、それに附帯する業務"
       }
      ]
     }
    ],
    "経済産業省": [
     {
      "name": "多田　明弘",
      "post": "経済産業事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "公益財団法人日本バスケットボール協会",
        "title": "理事（非常勤）",
        "business": "日本国内におけるバスケットボール競技の活動の振興"
       },
       {
        "name": "日本生命保険相互会社",
        "title": "特別顧問（常勤）",
        "business": "生命保険業（保険引受、資産運用）、その他附随業務"
       },
       {
        "name": "三井住友信託銀行株式会社",
        "title": "顧問（非常勤）",
        "business": "金融業"
       },
       {
        "name": "デロイトトーマツリスクアドバイザリー合同会社",
        "title": "顧問",
        "business": "コンサルタント業"
       }
      ]
     },
     {
      "name": "渡邉　政嘉",
      "post": "経済産業省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "国立大学法人山形大学",
        "title": "山形大学特任教授（研究・産学連携推進本部）",
        "business": "教育・研究"
       },
       {
        "name": "株式会社須田製作所",
        "title": "顧問",
        "business": "電気通信・電力施設用機器材、工具類、無線システム装置類、産業用自動化機器などの製造業"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "民間企業顧問業務等コンサルタント業"
       }
      ]
     },
     {
      "name": "岸本　吉生",
      "post": "経済産業省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社金融ファクシミリ新聞社",
        "title": "顧問",
        "business": "新聞業、Web配信事業"
       },
       {
        "name": "泉吉株式会社",
        "title": "取締役",
        "business": "不動産業"
       },
       {
        "name": "合同会社岸本吉生Office",
        "title": "代表社員",
        "business": "コンサルティング"
       }
      ]
     }
    ],
    "国土交通省": [
     {
      "name": "久保田　雅晴",
      "post": "国土交通省航空局長",
      "places": 5,
      "destinations": [
       {
        "name": "株式会社シーラテクノロジーズ",
        "title": "顧問",
        "business": "金融、不動産、不動産クラウドファンディング事業"
       },
       {
        "name": "株式会社野口工務店",
        "title": "顧問",
        "business": "建設業"
       },
       {
        "name": "スプラウトグループ株式会社",
        "title": "顧問",
        "business": "コンサルタント業"
       },
       {
        "name": "帝国繊維株式会社",
        "title": "顧問",
        "business": "防災、セキュリティ業"
       },
       {
        "name": "アイディア株式会社",
        "title": "Strategic Adviser",
        "business": "船舶管制システムの開発・運用"
       }
      ]
     },
     {
      "name": "横田　正文",
      "post": "国土交通省大臣官房海外プロジェクト審議官",
      "places": 3,
      "destinations": [
       {
        "name": "東日本建設業保証株式会社",
        "title": "取締役",
        "business": "公共工事の前払金保証、契約保証、契約保証予約、中間前払金保証等"
       },
       {
        "name": "株式会社イー・エス・マネジメント",
        "title": "取締役",
        "business": "浜離宮建設プラザの総合管理運営"
       },
       {
        "name": "株式会社建設経営サービス",
        "title": "取締役",
        "business": "建設業を専門とした経営コンサルティング事業、講師派遣・調査等の各種受託事業、建設業を専門としたファクタリング事業"
       }
      ]
     },
     {
      "name": "池田　尊彦",
      "post": "国土交通省港湾局付",
      "places": 3,
      "destinations": [
       {
        "name": "一般財団法人みなと総合研究財団",
        "title": "嘱託（客員研究員）",
        "business": "港湾・空港に係る調査研究、多様な活動主体支援、広報普及など"
       },
       {
        "name": "ARIオフィス",
        "title": "-",
        "business": "港湾・空港等に関する調査研究及び執筆業務等"
       },
       {
        "name": "東亜道路工業株式会社",
        "title": "技術部長",
        "business": "各種舗装工事、アスファルト等の製造販売"
       }
      ]
     },
     {
      "name": "三輪　賢志",
      "post": "国土交通省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "アップ・ビルド",
        "title": "代表",
        "business": "経営コンサルタント"
       },
       {
        "name": "アップ･ビルド行政書士事務所",
        "title": "開業行政書士",
        "business": "行政書士業"
       },
       {
        "name": "株式会社カナエジオマチックス",
        "title": "顧問（非常勤）",
        "business": "建設コンサルタント事業等"
       }
      ]
     },
     {
      "name": "和田　浩一",
      "post": "観光庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社トイファクトリー",
        "title": "顧問",
        "business": "キャンピングカーの製造、販売等"
       },
       {
        "name": "東京海上日動火災保険株式会社",
        "title": "顧問",
        "business": "損害保険事業等"
       },
       {
        "name": "新日本空調株式会社",
        "title": "アドバイザー",
        "business": "空調設備の設置等"
       }
      ]
     }
    ],
    "環境省": [
     {
      "name": "中井　徳太郎",
      "post": "環境事務次官",
      "places": 3,
      "destinations": [
       {
        "name": "三菱商事株式会社",
        "title": "サステナビリティアドバイザリーコミッティーメンバー",
        "business": "総合商社"
       },
       {
        "name": "株式会社ジャニーズ事務所",
        "title": "社外取締役",
        "business": "アイドル・俳優・マルチタレントの育成、マネジメント、プロモーション"
       },
       {
        "name": "パーセフォニ",
        "title": "サステナビリティ・アドバイザリー・ボード・メンバー",
        "business": "コンサルティング（炭素会計）"
       }
      ]
     }
    ]
   }
  },
  "r04": {
   "meta": {
    "period": "令和4年4月1日〜令和5年3月31日",
    "url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/r05/kouhyou_0331.html",
    "total_all": 1831,
    "in_office": 254,
    "before": 18,
    "police": 39,
    "total_filings": 1520,
    "unique_persons": 1267,
    "places_2plus": 137,
    "places_3plus": 37,
    "places_4plus": 19,
    "places_5plus": 4,
    "kubun": [
     [
      "国・地方公共団体の機関",
      94
     ],
     [
      "独立行政法人",
      28
     ],
     [
      "国立大学法人",
      21
     ],
     [
      "特殊法人",
      20
     ],
     [
      "認可法人",
      3
     ],
     [
      "公益社団・公益財団法人",
      179
     ],
     [
      "一般社団・一般財団法人",
      326
     ],
     [
      "学校法人・社会福祉法人・更生保護法人",
      71
     ],
     [
      "その他の非営利法人",
      178
     ],
     [
      "営利法人",
      657
     ],
     [
      "自営業",
      184
     ],
     [
      "その他",
      70
     ]
    ]
   },
   "ministries": {
    "国家公安委員会・警察庁": [
     {
      "name": "小田部　耕治",
      "post": "警察庁生活安全局長",
      "places": 4,
      "destinations": [
       {
        "name": "九州旅客鉄道株式会社",
        "title": "取締役監査等委員",
        "business": "旅客鉄道事業"
       },
       {
        "name": "ＪＲ九州ファーストフーズ株式会社",
        "title": "監査役",
        "business": "飲食業"
       },
       {
        "name": "ＪＲ九州リゾート開発株式会社",
        "title": "監査役",
        "business": "ゴルフ場経営"
       },
       {
        "name": "株式会社ＪＲ小倉シティ",
        "title": "監査役",
        "business": "不動産業"
       }
      ]
     },
     {
      "name": "藤本　隆史",
      "post": "警察庁刑事局長",
      "places": 4,
      "destinations": [
       {
        "name": "イオン株式会社",
        "title": "顧問",
        "business": "販売業"
       },
       {
        "name": "公益財団法人全日本トラック協会",
        "title": "顧問",
        "business": "貨物自動車運送事業に関する指導、調査等"
       },
       {
        "name": "イオンクレジットサービス株式会社",
        "title": "監査役",
        "business": "金融サービス業"
       },
       {
        "name": "株式会社ダイエー",
        "title": "監査役",
        "business": "販売業"
       }
      ]
     },
     {
      "name": "松本　光弘",
      "post": "警察庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "国立研究開発法人宇宙航空研究開発機構",
        "title": "顧問",
        "business": "宇宙航空分野における研究開発"
       },
       {
        "name": "第一三共株式会社",
        "title": "社外監査役",
        "business": "医薬品の研究開発、製造、販売等"
       },
       {
        "name": "三井住友海上火災保険株式会社",
        "title": "特別顧問",
        "business": "保険事業"
       }
      ]
     },
     {
      "name": "櫻澤　健一",
      "post": "警察庁警備局長",
      "places": 3,
      "destinations": [
       {
        "name": "日本毛織株式会社",
        "title": "顧問",
        "business": "衣料繊維事業等"
       },
       {
        "name": "一般財団法人日本サイバー犯罪対策センター",
        "title": "業務執行理事",
        "business": "サイバー犯罪に対するための情報集約、分析等"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "通訳・翻訳関連業務に対する助言・提案"
       }
      ]
     },
     {
      "name": "中村　格",
      "post": "警察庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社コスモス薬品",
        "title": "顧問",
        "business": "ドラックストア事業"
       },
       {
        "name": "株式会社大倉",
        "title": "顧問",
        "business": "建設業等"
       },
       {
        "name": "日本生命保険相互会社",
        "title": "特別顧問",
        "business": "保険事業"
       }
      ]
     }
    ],
    "金融庁": [
     {
      "name": "森田　宗男",
      "post": "金融庁金融国際審議官",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社ミンカブ・ジ・インフォノイド",
        "title": "特別顧問（非常勤）",
        "business": "資産形成支援情報メディア"
       },
       {
        "name": "アセットマネジメントＯｎｅ 株式会社",
        "title": "顧問（非常勤）",
        "business": "資産運用業"
       },
       {
        "name": "株式会社ストラテジー・アドバイザーズ",
        "title": "経営諮問委員（非常勤）",
        "business": "ＥＳＧの総合コンサルティング会社"
       },
       {
        "name": "ＳＭＢＣ日興証券株式会社",
        "title": "非常勤顧問（エグゼクティブアドバイザー）",
        "business": "証券業"
       }
      ]
     },
     {
      "name": "日下　智晴",
      "post": "金融庁監督局銀行第二課地域金融生産性向上支援室長 兼 監督局銀行第二課地域金融企画室長 兼 監督局総務課地域金融支援室長",
      "places": 3,
      "destinations": [
       {
        "name": "クレジオ・パートナーズ株式会社",
        "title": "監査役",
        "business": "企業向け資本政策アドバイザリー"
       },
       {
        "name": "スターリングパートナーズ合同会社",
        "title": "シニアアドバイザー",
        "business": "地域開発のコンサルティングや助言"
       },
       {
        "name": "国立大学法人神戸大学",
        "title": "神戸大学経済経営研究所客員教授",
        "business": "教育・研究"
       }
      ]
     }
    ],
    "消費者庁": [
     {
      "name": "伊藤　明子",
      "post": "消費者庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "住友林業株式会社",
        "title": "顧問",
        "business": "木材建材事業、住宅・建築事業等"
       },
       {
        "name": "大和ハウス工業株式会社",
        "title": "顧問",
        "business": "建築事業、都市開発事業等"
       },
       {
        "name": "株式会社まち・ひと・しごと研究所",
        "title": "取締役",
        "business": "地域活性化・まちづくり事業、女性、高齢者その他多様な人材の育成及び教育事業、執筆講師業他"
       }
      ]
     }
    ],
    "総務省": [
     {
      "name": "小岩　正貴",
      "post": "総務省自治行政局公務員部公務員課給与能率推進室長",
      "places": 6,
      "destinations": [
       {
        "name": "地域協奏事務所地・創・シン",
        "title": "代表",
        "business": "コンサルティング業"
       },
       {
        "name": "医療法人丸山会",
        "title": "顧問（非常勤）",
        "business": "病院等経営"
       },
       {
        "name": "ミュージックセキュリティーズ株式会社",
        "title": "顧問（非常勤）",
        "business": "金融業"
       },
       {
        "name": "株式会社池の平ホテル＆リゾーツ",
        "title": "アドバイザー（非常勤）",
        "business": "ホテル等経営"
       },
       {
        "name": "株式会社ハーレスキーリゾート",
        "title": "社外取締役",
        "business": "スキー場経営"
       },
       {
        "name": "日本テーマパーク開発株式会社",
        "title": "社外取締役",
        "business": "テーマパーク、遊園地等の運営及び管理"
       }
      ]
     },
     {
      "name": "横田　真二",
      "post": "消防庁長官",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社近代消防社",
        "title": "編集委員",
        "business": "書籍の編集・出版"
       },
       {
        "name": "全国町村会",
        "title": "事務総長",
        "business": "都道府県町村会の連絡協調を図り、町村行政の円滑な運営と地方自治の振興発展に寄与すること"
       },
       {
        "name": "一般財団法人全国自治協会",
        "title": "常務理事",
        "business": "地方自治の振興に関する事業を行い、地域社会の健全な発展及び住民福祉の増進に寄与すること"
       },
       {
        "name": "全国町村職員生活協同組合",
        "title": "常務理事",
        "business": "消費生活協同組合法に基づく職域生協として町村職員の火災共済事業、自動車共済事業等"
       }
      ]
     }
    ],
    "法務省": [
     {
      "name": "中川　忠昭",
      "post": "東京矯正管区長",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社日本エネライズ",
        "title": "取締役",
        "business": "太陽光発電・バイオマス発電事業"
       },
       {
        "name": "株式会社ヒューマン・コメディ",
        "title": "顧問",
        "business": "求人誌発行"
       },
       {
        "name": "公益財団法人矯正協会",
        "title": "刑務作業協力事業部調査役",
        "business": "矯正活動に関する調査研究等"
       },
       {
        "name": "株式会社テクアノーツ",
        "title": "社外監査役",
        "business": "潜水工事等"
       }
      ]
     },
     {
      "name": "林　眞琴",
      "post": "検事総長",
      "places": 3,
      "destinations": [
       {
        "name": "弁護士法人森・濱田松本法律事務所",
        "title": "弁護士",
        "business": "弁護士業"
       },
       {
        "name": "株式会社西武ホールディングス",
        "title": "顧問",
        "business": "西武グループ全体の経営戦略策定等"
       },
       {
        "name": "一般社団法人ＡＩ・契約レビューテクノロジー協会",
        "title": "理事",
        "business": "契約レビュー業務に関するＡＩ・テクノロジーの発展・普及のための事業"
       }
      ]
     }
    ],
    "財務省": [
     {
      "name": "小野　尚",
      "post": "財務省大臣官房付",
      "places": 6,
      "destinations": [
       {
        "name": "株式会社日本信用情報機構",
        "title": "取締役",
        "business": "信用情報の収集・登録・管理・提供並びに交流"
       },
       {
        "name": "ＳＢＩホールディングス株式会社",
        "title": "常務取締役",
        "business": "株式等の保有を通じた企業グループの統括・運営等"
       },
       {
        "name": "ＳＢＩネオファイナンシャルサービシーズ株式会社",
        "title": "取締役",
        "business": "地域金融機関へのFintech導入支援、地域金融機関と連携した地方創生事業等"
       },
       {
        "name": "ＳＢＩ地域事業承継投資株式会社",
        "title": "取締役",
        "business": "全国の中堅・中小企業を対象に事業承継をサポートするファンドの運用・管理"
       },
       {
        "name": "ＳＢＩ生命保険株式会社",
        "title": "顧問",
        "business": "保険事業"
       },
       {
        "name": "ＳＢＩ生命保険株式会社",
        "title": "代表取締役社長",
        "business": "保険事業"
       },
       {
        "name": "ＳＢＩホールディングス株式会社",
        "title": "顧問",
        "business": "株式等の保有を通じた企業グループの統括・運営等"
       },
       {
        "name": "ＳＢＩインシュアランスグループ株式会社",
        "title": "取締役",
        "business": "子会社の経営管理およびこれに附帯する業務"
       }
      ]
     },
     {
      "name": "中村　直樹",
      "post": "国税庁東京国税局松戸税務署長",
      "places": 4,
      "destinations": [
       {
        "name": "広沢電機工業株式会社",
        "title": "非常勤監査役",
        "business": "電気機械器具製造業"
       },
       {
        "name": "首都高技術株式会社",
        "title": "非常勤監査役",
        "business": "技術コンサルティング"
       },
       {
        "name": "首都高機械メンテナンス株式会社",
        "title": "非常勤監査役",
        "business": "機械設備等の点検保守"
       },
       {
        "name": "首都高デジタル＆デザイン株式会社",
        "title": "非常勤監査役",
        "business": "技術コンサルティング"
       }
      ]
     },
     {
      "name": "田中　琢二",
      "post": "財務省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "国際通貨基金",
        "title": "理事",
        "business": "加盟国の為替政策の監視、国際収支が著しく悪化した加盟国に対する融資等"
       },
       {
        "name": "自営",
        "title": "-",
        "business": "経営コンサルティング、経営者コーチング"
       },
       {
        "name": "三菱商事株式会社",
        "title": "コーポレートスタッフ部門顧問",
        "business": "総合商社"
       },
       {
        "name": "ＰＣＩソリューションズ株式会社",
        "title": "社外取締役",
        "business": "ソフトウェアの設計・開発等"
       }
      ]
     },
     {
      "name": "古谷　雅彦",
      "post": "財務省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "学校法人駒澤大学",
        "title": "フェロー",
        "business": "教育・研究"
       },
       {
        "name": "株式会社ＨａｓｈＰｏｒｔ",
        "title": "顧問",
        "business": "トークンアーキテクト事業、ブロックチェーンシステム事業、NFT事業"
       },
       {
        "name": "株式会社ヤマップ",
        "title": "顧問",
        "business": "登山アウトドア向けＷｅｂサービス等"
       },
       {
        "name": "ＭＣＰジャパン・ホールディングス株式会社",
        "title": "顧問",
        "business": "オルタナティブ資産運用等"
       }
      ]
     },
     {
      "name": "北原　浩幸",
      "post": "国税庁関東信越国税局課税第二部長",
      "places": 4,
      "destinations": [
       {
        "name": "河西哲也税理士事務所",
        "title": "事務員",
        "business": "税理士業"
       },
       {
        "name": "税理士法人さくら税務",
        "title": "社員税理士",
        "business": "税理士業"
       },
       {
        "name": "一般社団法人さくら税務実務研究所",
        "title": "理事兼研究員",
        "business": "税務事例に関する研究等"
       },
       {
        "name": "株式会社エーコー",
        "title": "監査役",
        "business": "金庫製造・販売事業等"
       }
      ]
     },
     {
      "name": "糸賀　定雄",
      "post": "国税庁東京国税局板橋税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "山崎金属産業株式会社",
        "title": "監査役",
        "business": "金属加工業"
       },
       {
        "name": "首都高電気メンテナンス株式会社",
        "title": "監査役",
        "business": "電気設備等保守業"
       },
       {
        "name": "首都高メンテナンス東東京株式会社",
        "title": "監査役",
        "business": "首都高速道路の維持管理業務等"
       }
      ]
     },
     {
      "name": "山田　亮一",
      "post": "国税庁金沢国税局徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社富山サロン",
        "title": "監査役",
        "business": "家具製造・卸"
       },
       {
        "name": "高岡市農業協同組合",
        "title": "監事",
        "business": "営農指導等"
       },
       {
        "name": "となみ観光交通株式会社",
        "title": "監査役",
        "business": "タクシー業、旅行業"
       }
      ]
     },
     {
      "name": "槇原　耕太郎",
      "post": "国税庁徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "一般社団法人東京法人会連合会",
        "title": "専務理事",
        "business": "税務知識の普及と納税意識の高揚に資する各種事業等"
       },
       {
        "name": "公益財団法人東法連特定退職金共済会",
        "title": "専務理事",
        "business": "中小企業者の退職金共済制度の確立、及びその普及推進"
       },
       {
        "name": "株式会社丹青社",
        "title": "社外取締役",
        "business": "総合ディスプレイ業"
       }
      ]
     },
     {
      "name": "大鹿　行宏",
      "post": "国税庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "三井住友信託銀行株式会社",
        "title": "顧問",
        "business": "金融業"
       },
       {
        "name": "株式会社太平エンジニアリング",
        "title": "社外取締役",
        "business": "空調設備、給排水・衛生設備、ガス設備等建築設備の設計・施工、建築物の総合メンテナンス・サービス、設備のリノベーション、外食事業、不動産事業、保険事業、金融事業、Ｍ＆Ａ事業、海外事業等"
       },
       {
        "name": "株式会社アルテカ",
        "title": "顧問",
        "business": "不動産業"
       }
      ]
     }
    ],
    "厚生労働省": [
     {
      "name": "新　俊彦",
      "post": "厚生労働省大臣官房付",
      "places": 5,
      "destinations": [
       {
        "name": "クラノス株式会社",
        "title": "代表取締役",
        "business": "コンサルタント業"
       },
       {
        "name": "ケイ．アンビエンテ株式会社",
        "title": "契約社員",
        "business": "繊維製品卸売業"
       },
       {
        "name": "株式会社ＴＥＮＥＴ",
        "title": "渉外統括",
        "business": "医療機関向けＤＸ支援事業"
       },
       {
        "name": "ガンシーホールディングス株式会社",
        "title": "取締役（非常勤）",
        "business": "医療機器等の製造販売等"
       },
       {
        "name": "医療法人社団鉄医会",
        "title": "理事兼法務部長",
        "business": "医療事業"
       }
      ]
     },
     {
      "name": "宮嵜　雅則",
      "post": "国立保健医療科学院長",
      "places": 4,
      "destinations": [
       {
        "name": "医療法人社団健育会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人喬成会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人常磐会",
        "title": "理事",
        "business": "医療介護事業"
       },
       {
        "name": "医療法人社団茅ヶ崎セントラルクリニック",
        "title": "顧問",
        "business": "医療業"
       }
      ]
     },
     {
      "name": "鎌田　光明",
      "post": "厚生労働省医薬・生活衛生局長",
      "places": 4,
      "destinations": [
       {
        "name": "公益財団法人ときわ会",
        "title": "顧問",
        "business": "医療事業"
       },
       {
        "name": "一般財団法人脳神経疾患研究所",
        "title": "顧問",
        "business": "医療事業"
       },
       {
        "name": "第一生命保険株式会社",
        "title": "顧問",
        "business": "保険業"
       },
       {
        "name": "国立大学法人東北大学",
        "title": "東北大学特任教授",
        "business": "研究・教育"
       }
      ]
     },
     {
      "name": "髙本　和彦",
      "post": "厚生労働省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社栃木ニコン",
        "title": "本社専属産業医",
        "business": "製造業"
       },
       {
        "name": "株式会社栃木ニコンプレシジョン",
        "title": "本社嘱託産業医",
        "business": "製造業"
       },
       {
        "name": "株式会社ニコンプロダクトサポート",
        "title": "栃木営業所嘱託産業医",
        "business": "ニコングループからの業務請負・受託事業"
       }
      ]
     }
    ],
    "経済産業省": [
     {
      "name": "安藤　久佳",
      "post": "経済産業事務次官",
      "places": 5,
      "destinations": [
       {
        "name": "ＳＢＳホールディングス株式会社",
        "title": "顧問",
        "business": "グループ会社の経営戦略の策定等"
       },
       {
        "name": "株式会社ニトリホールディングス",
        "title": "社外取締役（監査等委員）",
        "business": "グループ会社の経営管理等"
       },
       {
        "name": "クレアシオン・インベストメント株式会社",
        "title": "顧問",
        "business": "Ｍ＆Ａ、資金調達等に関する助言"
       },
       {
        "name": "株式会社豆蔵デジタルホールディングス",
        "title": "社外取締役",
        "business": "デジタルソリューション提供等"
       },
       {
        "name": "丸紅株式会社",
        "title": "社外取締役",
        "business": "内外物資の輸出入、販売業等"
       }
      ]
     },
     {
      "name": "渡邉　政嘉",
      "post": "経済産業省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "ＪＰコアレックスホールディングス株式会社",
        "title": "顧問",
        "business": "家庭紙製造業"
       },
       {
        "name": "コニカミノルタジャパン株式会社",
        "title": "顧問",
        "business": "複合機（ＭＦＰ）などの販売、並びにそれらの関連消耗品、ソリューション・サービス業"
       },
       {
        "name": "日本製紙株式会社",
        "title": "顧問",
        "business": "紙・パルプ製造業"
       },
       {
        "name": "一般社団法人高度技術社会推進協会",
        "title": "調査役",
        "business": "最新の先端技術の情報発信等"
       },
       {
        "name": "一般社団法人高度技術社会推進協会",
        "title": "常務理事",
        "business": "最新の先端技術の情報発信等"
       }
      ]
     },
     {
      "name": "藤本　康二",
      "post": "経済産業省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "日本エマージェンシーアシスタンス株式会社",
        "title": "顧問",
        "business": "医療アシスタンス事業、ライフアシスタンス事業等"
       },
       {
        "name": "Ｅｃｏｎｏｍｉｃ Ｒｅｓｅａｒｃｈ Ｉｎｓｔｉｔｕｔｅ ｆｏｒ ＡＳＥＡＮ ａｎｄ ＥＡＳＴ ＡＳＩＡ",
        "title": "Ｓｐｅｃｉａｌ Ａｄｖｉｓｏｒ ｔｏ ｔｈｅ Ｐｒｅｓｉｄｅｎｔ ｏｎ Ｈｅａｌｔｈｃａｒｅ Ｐｏｌｉｃｙ",
        "business": "東アジアの経済統合に資する政策研究および政策提言等"
       },
       {
        "name": "株式会社Ｋｉｔａｈａｒａ Ｍｅｄｉｃａｌ Ｓｔｒａｔｅｇｉｅｓ Ｉｎｔｅｒｎａｔｉｏｎａｌ",
        "title": "顧問",
        "business": "医療・健康・生活に関わる事業、医療の海外輸出等"
       },
       {
        "name": "住友ファーマ株式会社",
        "title": "社外取締役",
        "business": "医療用医薬品等の製造及び販売"
       }
      ]
     },
     {
      "name": "西野　友浩",
      "post": "中小企業庁経営支援部海外展開支援室",
      "places": 4,
      "destinations": [
       {
        "name": "ＮＩＳＨＩＮＯ経営・技術研究所",
        "title": "副所長",
        "business": "経営コンサルタント"
       },
       {
        "name": "公益財団法人奈良県地域産業振興センター",
        "title": "奈良県よろず支援拠点コーディネーター",
        "business": "コンサルタント"
       },
       {
        "name": "西野中小企業診断士事務所",
        "title": "代表",
        "business": "経営コンサルタント"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "中小企業アドバイザー（経営支援）"
       }
      ]
     },
     {
      "name": "藤井　敏彦",
      "post": "経済産業省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社住宅・都市政策推進機構",
        "title": "顧問",
        "business": "住宅都市事業に関するコンサルティング"
       },
       {
        "name": "株式会社ライフシフト",
        "title": "ストラテジック・アドバイザー",
        "business": "企業の人材育成支援等"
       },
       {
        "name": "自営業",
        "title": "-",
        "business": "コンサルタント業"
       },
       {
        "name": "株式会社Ａｎｇｌｅ ａｎｄ Ｄｅｐｔｈ",
        "title": "代表取締役社長",
        "business": "コンサルタント業"
       }
      ]
     },
     {
      "name": "松岡　建志",
      "post": "経済産業省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社ポピンズ",
        "title": "本社執行役員",
        "business": "児童福祉事業（保育等）"
       },
       {
        "name": "株式会社ウィッシュ",
        "title": "取締役",
        "business": "人材派遣業（保育関連）"
       },
       {
        "name": "株式会社ポピンズエデュケア",
        "title": "取締役",
        "business": "子育て支援サービス（保育施設の運用）"
       },
       {
        "name": "株式会社ポピンズ",
        "title": "取締役",
        "business": "子育て支援サービス（保育施設の運用）"
       },
       {
        "name": "株式会社ウィッシュ",
        "title": "代表取締役",
        "business": "人材派遣業（保育関連）"
       }
      ]
     },
     {
      "name": "藤野　真司",
      "post": "経済産業省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "ユニゾン・キャピタル株式会社",
        "title": "シニア・アドバイザー",
        "business": "プライベート・エクイティ投資ファンドの運営"
       },
       {
        "name": "ＮｕＳｃａｌｅ Ｐｏｗｅｒ Ｃｏｒｐｏｒａｔｉｏｎ",
        "title": "Ｄｉｒｅｃｔｏｒ",
        "business": "小型原子炉の設計・開発"
       },
       {
        "name": "国立大学法人東京農工大学",
        "title": "東京農工大学産学官連携研究員",
        "business": "教育・研究"
       }
      ]
     },
     {
      "name": "佐藤　悦緒",
      "post": "経済産業省電力・ガス監視等委員会事務局長",
      "places": 3,
      "destinations": [
       {
        "name": "税理士法人平川会計パートナーズ",
        "title": "顧問",
        "business": "税務・会計業務全般"
       },
       {
        "name": "合同会社エネルギー経済社会研究所",
        "title": "顧問",
        "business": "エネルギーに関する調査研究及びコンサルティング・アドバイザリー"
       },
       {
        "name": "株式会社三菱ＵＦＪ銀行",
        "title": "経営企画部付シニアアドバイザー",
        "business": "銀行業務全般"
       }
      ]
     }
    ],
    "国土交通省": [
     {
      "name": "脇野　正博",
      "post": "九州運輸局交通政策部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社ビースポーク",
        "title": "公共政策部門 九州地区統括",
        "business": "ＡＩソリューションサービス事業"
       },
       {
        "name": "株式会社ケー・シー・エス",
        "title": "技術顧問（アドバイザー）",
        "business": "コンサルティング事業"
       },
       {
        "name": "株式会社ビースポーク",
        "title": "公共政策部門 九州地区統括（業務委託社員）",
        "business": "ＡＩソリューションサービス事業"
       },
       {
        "name": "日本マクドナルド株式会社",
        "title": "博多バスターミナル店パートタイマー（クルー）",
        "business": "飲食業"
       }
      ]
     },
     {
      "name": "鈴木　康治",
      "post": "北海道運輸局室蘭運輸支局長",
      "places": 3,
      "destinations": [
       {
        "name": "一般社団法人札幌ハイヤー協会",
        "title": "専務理事",
        "business": "札幌交通圏における一般乗用旅客自動車運送事業の適正な運営とその利用者に対するサービスの改善"
       },
       {
        "name": "一般社団法人北海道ハイヤー協会",
        "title": "専務理事",
        "business": "北海道における一般乗用旅客自動車運送事業の適正な運営とその利用者に対するサービスの改善"
       },
       {
        "name": "一般社団法人北海道ハイヤー無線協会",
        "title": "専務理事",
        "business": "一般乗用旅客自動車に使用する無線の能率的利用、運送効率向上及び秩序確立"
       }
      ]
     },
     {
      "name": "井上　智夫",
      "post": "国土交通省水管理・国土保全局長",
      "places": 3,
      "destinations": [
       {
        "name": "西日本旅客鉄道株式会社",
        "title": "建設工事部 技術顧問",
        "business": "鉄道業"
       },
       {
        "name": "ジェイアール西日本コンサルタンツ株式会社",
        "title": "技術顧問",
        "business": "建設コンサルタント"
       },
       {
        "name": "日本製鉄株式会社",
        "title": "顧問",
        "business": "製鉄及びそれに関連する各事業"
       }
      ]
     },
     {
      "name": "多門　勝良",
      "post": "国土交通省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "自営",
        "title": "-",
        "business": "不動産賃貸業"
       },
       {
        "name": "しまなみ石油株式会社",
        "title": "顧問",
        "business": "太陽光による発電及び売電"
       },
       {
        "name": "一般社団法人海洋共育センター",
        "title": "特別顧問",
        "business": "新規船員増加事業及び現船員の再教育支援事業"
       }
      ]
     }
    ]
   }
  },
  "r03": {
   "meta": {
    "period": "令和3年4月1日〜令和4年3月31日",
    "url": "https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/106-25-2/index.html",
    "total_all": 1699,
    "in_office": 224,
    "before": 10,
    "police": 40,
    "total_filings": 1425,
    "unique_persons": 1188,
    "places_2plus": 122,
    "places_3plus": 36,
    "places_4plus": 14,
    "places_5plus": 6,
    "kubun": [
     [
      "国・地方公共団体の機関",
      84
     ],
     [
      "独立行政法人",
      12
     ],
     [
      "国立大学法人",
      26
     ],
     [
      "特殊法人",
      31
     ],
     [
      "認可法人",
      0
     ],
     [
      "公益社団・公益財団法人",
      141
     ],
     [
      "一般社団・一般財団法人",
      296
     ],
     [
      "学校法人・社会福祉法人・更生保護法人",
      71
     ],
     [
      "その他の非営利法人",
      167
     ],
     [
      "営利法人",
      604
     ],
     [
      "自営業",
      182
     ],
     [
      "その他",
      85
     ]
    ]
   },
   "ministries": {
    "国家公安委員会・警察庁": [
     {
      "name": "彦坂　正人",
      "post": "警察庁情報通信局長",
      "places": 5,
      "destinations": [
       {
        "name": "一般財団法人日本自動車交通安全用品協会",
        "title": "監事（非常勤）",
        "business": "自動車交通安全用品の性能の審査、普及"
       },
       {
        "name": "一般社団法人ＵＴＭＳ協会",
        "title": "理事（非常勤）",
        "business": "新交通管理システムに関する調査、研究、開発等"
       },
       {
        "name": "公益財団法人日本交通管理技術協会",
        "title": "専務理事",
        "business": "交通管理に関する技術の研究開発、普及等"
       },
       {
        "name": "一般財団法人道路交通情報通信システムセンター",
        "title": "理事（非常勤）",
        "business": "道路交通情報の収集及び放送メディア等への提供"
       },
       {
        "name": "一般財団法人日本交通安全教育普及協会",
        "title": "評議員（非常勤）",
        "business": "交通安全指導者等の育成、交通安全教育の普及・徹底"
       }
      ]
     },
     {
      "name": "花岡　和道",
      "post": "九州管区警察局長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社紀尾井共済",
        "title": "代表取締役社長",
        "business": "警察職員等に対する厚生業務等"
       },
       {
        "name": "株式会社あさひ共済",
        "title": "代表取締役社長",
        "business": "損害保険の代理店業務等"
       },
       {
        "name": "株式会社たいよう共済",
        "title": "顧問",
        "business": "制度保険及び各種損害保険の代理店業務"
       }
      ]
     }
    ],
    "金融庁": [
     {
      "name": "日下　智晴",
      "post": "金融庁監督局銀行第二課地域金融生産性向上支援室長 兼 監督局銀行第二課地域金融企画室長 兼 監督局総務課地域金融支援室長",
      "places": 8,
      "destinations": [
       {
        "name": "日下企業経営相談所",
        "title": "代表",
        "business": "中小企業等への経営アドバイス"
       },
       {
        "name": "株式会社ジンテック",
        "title": "チーフ・イノベーション・オフィサー",
        "business": "電話使用状況の確認による金融機関への与信判断支援とSMSを活用した営業支援ツールの提供"
       },
       {
        "name": "株式会社ＧＡパートナーズ",
        "title": "社外ＣＦＯ",
        "business": "不動産デベロッパー"
       },
       {
        "name": "国立大学法人広島大学",
        "title": "広島大学大学院人間社会科学研究科客員教授",
        "business": "教育・研究"
       },
       {
        "name": "知的資産マネジメント支援機構株式会社",
        "title": "社外取締役",
        "business": "企業の知的資産分析手法の開発と地方銀行への事業性評価のコンサルティング"
       },
       {
        "name": "フューチャーベンチャーキャピタル株式会社",
        "title": "顧問",
        "business": "ファンド運営（主に事業承継とベンチャー）"
       },
       {
        "name": "株式会社ＹＫプランニング",
        "title": "顧問",
        "business": "会計ソフトの開発と会計事務所向けコンサルティング"
       },
       {
        "name": "株式会社クレジットプライシングコーポレーション",
        "title": "社外取締役",
        "business": "リスク管理システムの開発と金融機関向けコンサルティング"
       },
       {
        "name": "株式会社ＹＫプランニング",
        "title": "社外取締役",
        "business": "会計ソフトの開発と会計事務所向けコンサルティング"
       }
      ]
     },
     {
      "name": "森田　宗男",
      "post": "金融庁金融国際審議官",
      "places": 7,
      "destinations": [
       {
        "name": "ＥＹ Ｊａｐａｎ株式会社",
        "title": "シニア・アドバイザー",
        "business": "コンサルティング業等"
       },
       {
        "name": "株式会社農林中金総合研究所",
        "title": "エグゼクティブ・アドバイザー",
        "business": "一般金融経済及び農林漁業等にかかる調査研究"
       },
       {
        "name": "シティ・ジャパン・ホールディングス合同会社",
        "title": "アドバイザリー・ボード委員",
        "business": "金融業"
       },
       {
        "name": "Ｆｏｒｅ Ｖｉｓｉｏｎ株式会社",
        "title": "非常勤顧問",
        "business": "データ解析・システムの構築等"
       },
       {
        "name": "アンダーソン・毛利・友常法律事務所外国法共同事業",
        "title": "顧問（非常勤）",
        "business": "弁護士業"
       },
       {
        "name": "Ｓａｎｎｅ Ｇｒｏｕｐ Ｊａｐａｎ株式会社",
        "title": "顧問（非常勤）",
        "business": "金融業"
       },
       {
        "name": "Ｌｉｎｅ Ｆｉｎａｎｃｉａｌ株式会社",
        "title": "顧問（非常勤）",
        "business": "金融業"
       }
      ]
     },
     {
      "name": "氷見野　良三",
      "post": "金融庁長官",
      "places": 4,
      "destinations": [
       {
        "name": "東京ファイナンシャル・リサーチ株式会社",
        "title": "編集委員",
        "business": "経済・金融動向に関する分析レポートの提供"
       },
       {
        "name": "国立大学法人東京大学",
        "title": "公共政策大学院客員教授",
        "business": "教育・研究"
       },
       {
        "name": "株式会社富士通フューチャースタディーズ・センター",
        "title": "顧問",
        "business": "国際情勢・技術動向の研究および富士通の中長期戦略支援"
       },
       {
        "name": "株式会社ニッセイ基礎研究所",
        "title": "エグゼクティブ・フェロー",
        "business": "調査研究とコンサルティング"
       }
      ]
     },
     {
      "name": "遠藤　俊英",
      "post": "金融庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社ディーカレット",
        "title": "特別顧問（非常勤）",
        "business": "暗号資産取引事業、デジタル通貨決済・基盤提供事業"
       },
       {
        "name": "ＫＰＭＧ税理士法人",
        "title": "特別顧問",
        "business": "監査、税務、アドバイザリー業務"
       },
       {
        "name": "株式会社ＪｕｓｔＩｎＣａｓｅ",
        "title": "アドバイザリーボード（助言機関）メンバー",
        "business": "スマホ保険、デジタル保険、新しい保険システムを提供するinsurtech系ベンチャー企業"
       }
      ]
     },
     {
      "name": "関川　隆志",
      "post": "金融庁総合政策局リスク分析総括課特別検査官 兼 監督局総務課課付 兼 監督局銀行第一課課付 兼 証券取引等監視委員会事務局証券検査官",
      "places": 3,
      "destinations": [
       {
        "name": "協同乳業株式会社",
        "title": "非常勤監査役",
        "business": "牛乳、アイス、デザート、乳製品の製造、販売"
       },
       {
        "name": "スターゼン株式会社",
        "title": "非常勤取締役",
        "business": "食肉の加工・販売、食肉製品・食品の製造・販売"
       },
       {
        "name": "株式会社丸山製作所",
        "title": "非常勤取締役 監査等委員",
        "business": "農林業用機械等の製造・販売、不動産賃貸事業"
       }
      ]
     }
    ],
    "復興庁": [
     {
      "name": "由木　文彦",
      "post": "復興庁事務次官",
      "places": 3,
      "destinations": [
       {
        "name": "ヤマト運輸株式会社",
        "title": "顧問（非常勤）",
        "business": "運輸業"
       },
       {
        "name": "三井住友海上火災保険株式会社",
        "title": "顧問",
        "business": "損害保険業"
       },
       {
        "name": "武蔵コーポレーション株式会社",
        "title": "顧問（非常勤）",
        "business": "不動産業"
       }
      ]
     }
    ],
    "財務省": [
     {
      "name": "岡本　直之",
      "post": "財務省大臣官房付",
      "places": 6,
      "destinations": [
       {
        "name": "内閣府",
        "title": "国務大臣秘書官",
        "business": "国家公務"
       },
       {
        "name": "株式会社テレコメディア",
        "title": "アドバイザー",
        "business": "テレマーケティング事業等"
       },
       {
        "name": "株式会社リアライズコーポレーション",
        "title": "顧問",
        "business": "コンサルティング等"
       },
       {
        "name": "株式会社三井住友銀行",
        "title": "顧問",
        "business": "金融業"
       },
       {
        "name": "株式会社プレナス",
        "title": "顧問",
        "business": "フランチャイズ業"
       },
       {
        "name": "株式会社エルテス",
        "title": "顧問",
        "business": "デジタルセキュリティー事業"
       }
      ]
     },
     {
      "name": "岡本　薫明",
      "post": "財務事務次官",
      "places": 5,
      "destinations": [
       {
        "name": "株式会社ベクトル",
        "title": "特別顧問",
        "business": "ＰＲ業務代行・コンサルティング等"
       },
       {
        "name": "株式会社よみうりランド",
        "title": "監査役",
        "business": "総合レジャー事業等"
       },
       {
        "name": "株式会社ハウスドゥ",
        "title": "経営諮問委員",
        "business": "フランチャイズ事業等"
       },
       {
        "name": "株式会社読売新聞大阪本社",
        "title": "非常勤監査役",
        "business": "情報・通信業"
       },
       {
        "name": "株式会社読売新聞西部本社",
        "title": "非常勤監査役",
        "business": "情報・通信業"
       }
      ]
     },
     {
      "name": "向谷地　正一",
      "post": "国税庁仙台国税局仙台北税務署長",
      "places": 4,
      "destinations": [
       {
        "name": "菊田陶業株式会社",
        "title": "監査役",
        "business": "コンクリート製品の製造・販売"
       },
       {
        "name": "ゼビオ株式会社",
        "title": "監査役",
        "business": "スポーツ用品・用具、紳士・婦人・子供服の販売"
       },
       {
        "name": "ゼビオコーポレート株式会社",
        "title": "監査役",
        "business": "バックオフィスシェアード業務"
       },
       {
        "name": "ゼビオホールディングス株式会社",
        "title": "補欠監査役",
        "business": "グループ会社株式保有によるグループの経営企画・管理、グループ共有資産管理等"
       }
      ]
     },
     {
      "name": "五十里　秀一朗",
      "post": "国税庁東京国税局調査第四部長",
      "places": 3,
      "destinations": [
       {
        "name": "大日精化工業株式会社",
        "title": "独立委員会委員",
        "business": "化成品・化学品の製造"
       },
       {
        "name": "大日精化工業株式会社",
        "title": "補欠監査役",
        "business": "化成品・化学品の製造"
       },
       {
        "name": "山田電器工業株式会社",
        "title": "監査役",
        "business": "電化製品の開発・製造・販売等"
       },
       {
        "name": "株式会社ステップ",
        "title": "社外監査役",
        "business": "学習塾"
       }
      ]
     },
     {
      "name": "池田　潤",
      "post": "財務省大臣官房総合政策課経済政策分析官（財務省大臣官房付）",
      "places": 3,
      "destinations": [
       {
        "name": "中部国際空港旅客サービス株式会社",
        "title": "監査役",
        "business": "旅客案内及び直営商業店舗運営事業等"
       },
       {
        "name": "中部国際空港情報通信株式会社",
        "title": "監査役",
        "business": "電気通信事業"
       },
       {
        "name": "中部国際空港株式会社",
        "title": "常勤監査役",
        "business": "中部国際空港及び航空保安施設の設置及び管理等"
       }
      ]
     },
     {
      "name": "包原　智幸",
      "post": "国税庁名古屋国税局豊橋税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社トヨコン",
        "title": "非常勤監査役",
        "business": "包装資材及び物流機器販売"
       },
       {
        "name": "トヨコンロジスティクス株式会社",
        "title": "非常勤監査役",
        "business": "一般貨物自動車運業等"
       },
       {
        "name": "ナゴヤ芯材工業株式会社",
        "title": "非常勤監査役",
        "business": "ペーパーコア製品等の開発・製造業"
       }
      ]
     },
     {
      "name": "星野　次彦",
      "post": "国税庁長官",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社日本Ｍ＆Ａセンター",
        "title": "顧問",
        "business": "Ｍ＆Ａ仲介等"
       },
       {
        "name": "東急不動産ホールディングス株式会社",
        "title": "社外取締役",
        "business": "グループ経営管理事業"
       },
       {
        "name": "一般社団法人日本損害保険協会",
        "title": "副会長",
        "business": "損害保険の普及啓発等"
       }
      ]
     },
     {
      "name": "伊藤　達也",
      "post": "国税庁東京国税局北沢税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "伊藤達也税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "有限会社東日本財経センター",
        "title": "社員",
        "business": "記帳代行及び経営コンサルタント"
       },
       {
        "name": "税理士法人村田経理事務所",
        "title": "社員税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "添田　訓嗣",
      "post": "国税庁大阪国税局中京税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "添田訓嗣税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "エリッツホールディングス株式会社",
        "title": "社外取締役",
        "business": "不動産業"
       },
       {
        "name": "光星電工株式会社",
        "title": "総務部長付",
        "business": "電気工事業"
       }
      ]
     },
     {
      "name": "茶木　次司",
      "post": "国税庁金沢国税局徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "ニッコー株式会社",
        "title": "社長付部長",
        "business": "住設関連機器、陶磁器、電子セラミックの各事業"
       },
       {
        "name": "茶木次司税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "辻・本郷税理士法人",
        "title": "社員税理士",
        "business": "税理士業"
       }
      ]
     },
     {
      "name": "樋口　恵二",
      "post": "国税庁関東信越国税局川越税務署長",
      "places": 3,
      "destinations": [
       {
        "name": "樋口恵二税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "税理士法人江本＆パートナーズ",
        "title": "所属税理士",
        "business": "税理士業"
       },
       {
        "name": "株式会社栗原医療器械店",
        "title": "社外監査役",
        "business": "医療事業"
       }
      ]
     },
     {
      "name": "平岡　弘行",
      "post": "国税庁名古屋国税局徴収部長",
      "places": 3,
      "destinations": [
       {
        "name": "平岡弘行税理士事務所",
        "title": "開業税理士",
        "business": "税理士業"
       },
       {
        "name": "稲沢市",
        "title": "監査委員",
        "business": "地方公務"
       },
       {
        "name": "公益社団法人名古屋中村法人会",
        "title": "専務理事補佐",
        "business": "税務知識の普及と納税意識の高揚に資する各種事業"
       }
      ]
     }
    ],
    "文部科学省": [
     {
      "name": "中岡　司",
      "post": "文化庁次長",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人大谷学園",
        "title": "大阪大谷大学事務局長",
        "business": "教育・研究"
       },
       {
        "name": "学校法人宝塚大学",
        "title": "宝塚大学特任教授（非常勤）",
        "business": "教育・研究"
       },
       {
        "name": "株式会社パソナグループ",
        "title": "顧問",
        "business": "人材派遣業等"
       }
      ]
     },
     {
      "name": "堀川　光久",
      "post": "文部科学省大臣官房付",
      "places": 3,
      "destinations": [
       {
        "name": "一般社団法人国際文化協会",
        "title": "事務局長",
        "business": "海外との文化・人的交流を通じた相互理解の促進"
       },
       {
        "name": "株式会社高等教育総合研究所",
        "title": "非常勤顧問",
        "business": "高等教育に関するコンサルタント"
       },
       {
        "name": "学校法人ミスパリ学園",
        "title": "理事長特別補佐",
        "business": "教育・研究"
       }
      ]
     }
    ],
    "厚生労働省": [
     {
      "name": "鈴木　俊彦",
      "post": "厚生労働事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "全国労働者共済生活協同組合連合会",
        "title": "顧問",
        "business": "共済事業"
       },
       {
        "name": "医療法人社団鉄結会",
        "title": "顧問",
        "business": "医療事業"
       },
       {
        "name": "株式会社ミダスキャピタル",
        "title": "顧問",
        "business": "ファンド運用"
       },
       {
        "name": "ＳｈｅｅｐＭｅｄｉｃａｌ株式会社",
        "title": "顧問",
        "business": "ヘルスケア事業"
       }
      ]
     },
     {
      "name": "浅野　浩美",
      "post": "厚生労働省職業安定局総務課職業指導技法研究官（栃木労働局長）",
      "places": 3,
      "destinations": [
       {
        "name": "学校法人新潟総合学園",
        "title": "事業創造大学院大学事業創造研究科教授",
        "business": "教育・研究"
       },
       {
        "name": "学校法人成蹊学園",
        "title": "成蹊大学非常勤講師",
        "business": "教育・研究"
       },
       {
        "name": "ライト工業株式会社",
        "title": "社外取締役",
        "business": "建設業"
       }
      ]
     },
     {
      "name": "井上　一弘",
      "post": "広島労働局広島中央労働基準監督署長",
      "places": 3,
      "destinations": [
       {
        "name": "井上一弘社労士事務所",
        "title": "開業社会保険労務士",
        "business": "社会保険労務士業"
       },
       {
        "name": "井上労働衛生コンサルタント事務所",
        "title": "開業労働衛生コンサルタント",
        "business": "労働衛生コンサルタント業務"
       },
       {
        "name": "広島労働局",
        "title": "賃金調査員（非常勤職員）",
        "business": "国家公務"
       }
      ]
     }
    ],
    "農林水産省": [
     {
      "name": "末松　広行",
      "post": "農林水産事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "ＳＢＩホールディングス株式会社",
        "title": "独立社外取締役",
        "business": "証券、銀行、保険など金融事業を展開する企業グループのホールディングカンパニー"
       },
       {
        "name": "コロナ産業株式会社",
        "title": "取締役",
        "business": "装飾用電灯セット製造販売業"
       },
       {
        "name": "ＴＲＥホールディングス株式会社",
        "title": "取締役",
        "business": "傘下子会社及びグループの経営管理並びにこれに付帯又は関連する業務"
       },
       {
        "name": "株式会社ネクシィーズグループ",
        "title": "取締役",
        "business": "傘下子会社及びグループの経営管理並びにこれに付帯又は関連する業務"
       }
      ]
     }
    ],
    "経済産業省": [
     {
      "name": "西山　圭太",
      "post": "経済産業省商務情報政策局長",
      "places": 5,
      "destinations": [
       {
        "name": "国立大学法人東京大学",
        "title": "未来ビジョン研究センター客員教授",
        "business": "教育・研究"
       },
       {
        "name": "国立大学法人東京大学",
        "title": "総長室アドバイザー",
        "business": "教育・研究"
       },
       {
        "name": "株式会社経営共創基盤",
        "title": "シニア・エグゼクティブ・フェロー",
        "business": "経営コンサルティング業等"
       },
       {
        "name": "三井住友海上火災保険株式会社",
        "title": "顧問",
        "business": "損害保険業等"
       },
       {
        "name": "株式会社ＫＫＲジャパン（ＫＫＲ）",
        "title": "インダストリー・アドバイザー",
        "business": "投資業等"
       },
       {
        "name": "鹿島建設株式会社",
        "title": "アドバイザー",
        "business": "総合建設業"
       }
      ]
     },
     {
      "name": "嶋田　隆",
      "post": "経済産業事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "学校法人東京理科大学",
        "title": "監事",
        "business": "研究・教育"
       },
       {
        "name": "株式会社ドリームインキュベータ",
        "title": "社外取締役",
        "business": "投資、コンサルティング業"
       },
       {
        "name": "日本テレビ放送網株式会社",
        "title": "監査役",
        "business": "放送業"
       },
       {
        "name": "日本テレビホールディングス株式会社",
        "title": "監査役",
        "business": "放送業"
       }
      ]
     },
     {
      "name": "安藤　久佳",
      "post": "経済産業事務次官",
      "places": 4,
      "destinations": [
       {
        "name": "イーレックス株式会社",
        "title": "顧問",
        "business": "バイオマス発電、電力小売、バイオマス燃料供給等"
       },
       {
        "name": "東京東信用金庫",
        "title": "特別顧問",
        "business": "預金の受入れ、資金の貸付け、手形割引等"
       },
       {
        "name": "日本生命保険相互会社",
        "title": "特別顧問",
        "business": "保険業"
       },
       {
        "name": "辻・本郷税理士法人",
        "title": "顧問",
        "business": "納税等に係る税務代理"
       }
      ]
     },
     {
      "name": "佐藤　文一",
      "post": "経済産業省大臣官房付",
      "places": 4,
      "destinations": [
       {
        "name": "日本アルコール産業株式会社",
        "title": "会長付",
        "business": "工業用アルコールの製造"
       },
       {
        "name": "日本アルコール販売株式会社",
        "title": "秘書室部長",
        "business": "工業用アルコールの製造・販売"
       },
       {
        "name": "日本合成アルコール販売株式会社",
        "title": "会長付",
        "business": "工業用合成アルコールの製造"
       },
       {
        "name": "国立大学法人東北大学",
        "title": "参与",
        "business": "教育及び研究"
       }
      ]
     },
     {
      "name": "田中　繁広",
      "post": "経済産業審議官",
      "places": 3,
      "destinations": [
       {
        "name": "自営業",
        "title": "－",
        "business": "不動産賃貸"
       },
       {
        "name": "内閣府",
        "title": "参与",
        "business": "国家公務"
       },
       {
        "name": "東京海上日動火災保険株式会社",
        "title": "顧問",
        "business": "保険業"
       }
      ]
     }
    ],
    "国土交通省": [
     {
      "name": "松浦　茂樹",
      "post": "神戸運輸監理部総務企画部長",
      "places": 3,
      "destinations": [
       {
        "name": "一般財団法人尼崎港湾福利厚生協会",
        "title": "事務局長",
        "business": "港湾関係労働者の福利厚生施設の整備及び福利厚生事業"
       },
       {
        "name": "尼崎西宮港運協会",
        "title": "事務局長",
        "business": "尼崎西宮港における港湾運送事業の安定化、経営改善等事業"
       },
       {
        "name": "尼崎埠頭株式会社",
        "title": "事務員",
        "business": "尼崎西宮港における港湾諸施設の借り受け・管理"
       },
       {
        "name": "一般財団法人尼崎港湾福利厚生協会",
        "title": "専務理事",
        "business": "港湾関係労働者の福利厚生施設の整備及び福利厚生事業"
       },
       {
        "name": "尼崎西宮港運協会",
        "title": "専務理事",
        "business": "尼崎西宮港における港湾運送事業の安定化、経営改善等事業"
       }
      ]
     },
     {
      "name": "上畑　光生",
      "post": "近畿運輸局総務部長",
      "places": 3,
      "destinations": [
       {
        "name": "株式会社キリック",
        "title": "取締役",
        "business": "保険代理店事業・公益事業・シニアライフサポート事業"
       },
       {
        "name": "あいおいニッセイ同和損害保険株式会社",
        "title": "顧問",
        "business": "損害保険業"
       },
       {
        "name": "一般財団法人近畿陸運協会",
        "title": "部長",
        "business": "自動車の安全の確保等に関する調査・研究、自動車検査登録印紙の売り捌き等"
       }
      ]
     },
     {
      "name": "芳鐘　功",
      "post": "国土交通省海事局付",
      "places": 3,
      "destinations": [
       {
        "name": "三井Ｅ＆Ｓ造船株式会社",
        "title": "顧問",
        "business": "艦艇・官公庁船を含む船舶、エアクッション艇、および関連機器・装置などの設計、製作、建造、エンジニアリング、修理・保守業務、建設・据付等"
       },
       {
        "name": "三菱重工業株式会社",
        "title": "顧問（防衛・宇宙セグメント）",
        "business": "エナジー、プラント・インフラ、物流・冷熱・ドライブシステム、航空・防衛・宇宙に係る事業"
       },
       {
        "name": "三菱重工マリタイムシステムズ株式会社",
        "title": "顧問",
        "business": "艦艇・官公庁船事業"
       }
      ]
     },
     {
      "name": "栗田　卓也",
      "post": "国土交通事務次官",
      "places": 3,
      "destinations": [
       {
        "name": "三井住友信託銀行株式会社",
        "title": "顧問",
        "business": "信託業務、銀行業務"
       },
       {
        "name": "国立大学法人東京大学",
        "title": "東京大学大学院新領域創成科学研究科ハビタット・イノベーション研究社会連携講座特任教授",
        "business": "教育・研究"
       },
       {
        "name": "株式会社ディー・エヌ・エー",
        "title": "フェロー",
        "business": "ゲーム事業等"
       }
      ]
     }
    ],
    "環境省": [
     {
      "name": "近藤　智洋",
      "post": "環境省地球環境審議官",
      "places": 4,
      "destinations": [
       {
        "name": "株式会社第一生命経済研究所",
        "title": "顧問（常勤嘱託）",
        "business": "国内外の経済・金融・文化に関する調査・研究等"
       },
       {
        "name": "ＪＦＥスチール株式会社",
        "title": "非常勤顧問",
        "business": "鉄鋼業"
       },
       {
        "name": "スペースワン株式会社",
        "title": "取締役",
        "business": "新世代小型ロケットおよび関連機器の開発・製造・販売、人工衛星の打上げ、ロケット射場の開発および運営事業等"
       },
       {
        "name": "キヤノン電子株式会社",
        "title": "取締役",
        "business": "精密機械器具、電子・電気機械器具、光学機械器具、情報機器、コンピュータ・通信機器ソフトウェア等の開発・生産・販売"
       }
      ]
     }
    ]
   }
  }
 }
};
