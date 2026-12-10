# CHAR_34 桐島かいり：新設場面用 原作照合

## 原作の事実

- 正本 `tools/output/かいり.txt` は全2,305件。`かいり_転校生.txt` は64ブロック、`かいり_関係性分析.txt` は関係性の補助資料。2026-11-14に正本を先頭から末尾まで再読した。
- 一人称の中心は自分の名前「かいり」。`あたし` は0件。「わたし／私」はごく少数で、平常時の一人称として使わない。
- 主人公への中心呼称は「転校生くん」。原作全文では132件。`あんた` と `お前` は0件。`あなた` は原作にあるが、みさきを指す用例が多く、主人公の基本呼称にはしない。
- 主な文末は「ですの」(35.66%)、「ますの」(20.13%)、「ですのよ」(5.38%)。日常コーパスの平均は31.37字、読点1.18個/行 (3.75%)、句点0.48個/行 (1.53%)、`……` は平均0.24群/行。割合は2,305件を対象に測定。
- 「うふふ」0.91%、「あはは」0.78%、「えへへ」1.08%。いずれも原作の用例はあるが、頻度に合わせて散らし、決め台詞のように連打しない。
- 恐怖や驚きでは「ひっ」「うひっ!?」「うわぁん」、泣き・すねでは「ぶーぶー」「いいもんいいもん」、嬉しさでは「えへへ」「うふふ♪」が原作にある。出現数の少ない表現は状況を絞る。

## 原作実例

### 主人公との距離・信頼

- [tools/output/かいり.txt:15] [94]「転校生くんと一緒に雑貨屋さんに行けるなんて、かいり幸せすぎて倒れちゃいそうですの〜。」
- [tools/output/かいり.txt:743] [1285]「転校生くんの腕に抱きついたりして〜♪　むぎゅ〜っ♪」
- [tools/output/かいり.txt:981] [1633]「ふふ、転校生くんは力持ちですの～。体力の補給に、ちょっとぐらいつまみ食いしても構いませんのよ。」
- [tools/output/かいり.txt:1759] [2117] みんなが探していると知り、「転校生くんも、よかったらご一緒しません？」と誘う。
- [tools/output/かいり.txt:1916] [2332] 転校生くんを頼りにし、ゆうの世話を任せる。

### 恐怖・羞恥・怒り

- [tools/output/かいり.txt:44] [152]「うひっ!?　う、うう……わかりましたから睨まないでっ、怖いっ！」
- [tools/output/かいり.txt:108] [361]「うわぁん、ゆうちゃんの意地悪〜っ！」
- [tools/output/かいり.txt:1749,1751] [2117]「ふわっ!?」「あぁ、あなたが噂の『転校生くん』ですの？」
- [tools/output/かいり.txt:2049] [2346]「み、見世物じゃありませんの！　かいりは普通の女の子ですのに～っ！」

## 文章上の特徴

- 天真爛漫で甘えん坊、すねやすく、妄想を「そういう設定になるんですの」と押し通す。小柄で臆病だが、世話役・司会として周りを励まし、自分を立て直す面もある。
- 名門・桐島家への矜持はあるが、高飛車な「わたくし」調ではない。怖い場面では強い説明を続けず、声が震える、問い返す、懇願する、泣くなど、原作の反応へ崩す。
- 合唱部、メリメロ、甘いもの、可愛いものは原作に根拠がある。深刻な場面で一つの趣味や口癖を全行に貼らず、感情の芯を優先する。
- 主人公との関係は親しさと信頼が前提。嫌悪分岐は、最初から他人だったかのように扱わず、頼っていた相手に意思を踏みにじられた驚き・痛み・拒絶を分散させる。

## 新設場面 第1部：カジノ生贄の編集ロック

- 対象ファイル：`ERB/CHAR/CHAR_34_桐島かいり_新設.ERB`
- 対象関数：`@KOJO_CASINO_SACRIFICE_K34, ARG`
- 呼出元：`ERB/CASINO_UNDERGROUND_裏カジノ.ERB` の `@UNDERGROUND_BANKRUPTCY_EVENT`、`@UNDERGROUND_STAGE_PENALTY`、`@UNDERGROUND_DISPOSAL_STAGE_EVENT`、`@UNDERGROUND_SETTLEMENT`。
- 発話者：TARGET＝かいり。聞き手は主人公、支配人、または観客。関数の呼出位置より後に起こる被害を先に経験した台詞にしない。
- ARG 0は破産宣告直後、主人公の選択前。ARG 1〜4は各段階の演出直前。ARG 5はPhase 5初回またはPhase 5+反復で、`CFLAG:TARGET:786` を使って分ける。ARG 6は既に壊れた相手が壇上へ連行された直後。ARG 7/8は生贄執行後／無事な場合の精算後。
- `@UNDERGROUND_STAGE_PENALTY` はPhase 1–4で実ARG 1–4を渡し、CASEELSE（Phase 5+）は既に口上ARG 5で呼んでいる。初回と反復は担保回数で区別する。
- 気絶のコード指標は `BASE:TARGET:0 <= 0`。意識を失っている時点では状況を理解した台詞を出さない。壊れた相手のARG 6は、意識のある場合も呻き・断片だけにする。
- 嫌悪は `CFLAG:TARGET:2 <= -100` で既存呼出し側から除外されない。嫌悪時は既知の信頼関係の断絶を示すが、別の引き金を推測で断定しない。
- Phase 5の「完璧な愛」はコードの条件どおり、相愛/親愛、好感度8000以上、親密度5以上、欲望または奉仕精神5以上の全条件を使う。

## 禁止・要注意

- 台詞で「カジノ生贄」「Phase」「ステージ」「競売」「調教」など、場面・システム名を読み上げない。
- 呼び出し前の発話では、衣服剥奪、緊縛、公開自慰、乱交、拷問など、その段階でまだ起きていない出来事を経験済みとして語らせない。
- 恋愛関係のない枝に愛や夫婦の主張を入れない。CAN_LUSTでも非合意を楽しげな合意へ置き換えない。
- 崩壊・気絶中は地の文を引用するような台詞や、見聞きしていない記憶を言わせない。
- 既存の別CHARの新設口上を文体・文型の参照元にしない。


## 朝キス（TFLAG:13 == 19）

- `EVENT_MORNING_朝のイベント.ERB` は反発感情 `CFLAG:2 <= -100` で朝キスを止め、`TFLAG:13 = 19` を設定してから前口上を呼ぶ。目覚めの描写後に `SELF_KOJO` が呼ばれるため、発話者は起きているTARGET（かいり）、聞き手はキスで起きた主人公。
- 分岐は雛形どおり相愛/親愛、恋人、淫乱、恋慕のみ。相愛/親愛は安心と朝の幸福、恋人は照れた親密さ、淫乱はキスを求める反応、恋慕のみは勇気を出した後の不安を軸にする。
- 原作の声の根拠は `[1637]` の「無理に起こすのも可哀想」という気遣い、`[1638]` の起床直後のいたわりと飴、`[2332]` の穏便に起こしたい気持ち。キス場面そのものは原作にないため、行為の詳細を原作の既成事実とは扱わない。
- 現在は実装済みのTFLAG 19・3・87・8・9・103・10・86・83・84・90・91・93・105・106・28・29・7・31・49・100・36・77だけを通し、残りの未執筆イベントにある空台詞枠へ流れないよう関数先頭で無音に戻す。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB`（反発感情判定、TFLAG設定、`SELF_KOJO`の呼び出し）、`ERB/EVENT_K_コマンドイベント・口上連携.ERB`（通常新設イベントの振り分けと気絶時の抑止）。


## 朝フェラ（TFLAG:13 == 3）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_F` は条件成立時にTFLAG 3を設定し、前口上・「主人公はTARGETのフェラで目覚めた」という状況文の後に `SELF_KOJO` を呼ぶ。発話者は起きているTARGET（かいり）。
- 到達条件は、かいりの欲望Lv8以上・奉仕精神Lv6以上・[恋慕]または[淫乱]。主人公が男性/ふたなり/半人半妖で、かいりの精液中毒Lv1以上、朝イベント未カット、かいりが猫舌でなく好感度>-100などの条件もある。雛形注釈に「通常は到達しない」とあるが、実イベントに明示的なTFLAG設定がある。
- 分岐は相愛/親愛、恋人/恋慕、淫乱。行為名を読み上げず、目覚めた直後の甘さ・照れ・積極性を分ける。
- 現在はTFLAG3も関数先頭の許可条件に追加し、他の空欄イベントは引き続き無音。


## 朝クンニ（TFLAG:13 == 87）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_F` は、主人公に[オトコ]がなく、かいりのレズ中毒Lv1以上などの条件でTFLAG 87を設定する。猫舌・朝イベントカット・反発感情の対象は除外される。
- 朝、主人公がかいりのクンニで目覚めた状況文の後に `SELF_KOJO` が呼ばれる。かいり自身の行為を先に起きたこととして受け、さらに後の主人公の反応は先取りしない。
- 分岐は相愛/親愛、恋人/恋慕、淫乱。恋愛の親密さ、恋慕の照れ、淫乱の熱っぽさを分ける。主人公の性別表現が揺れないよう、この枝は固定呼称を避けた。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 1517（条件）、1583（TFLAG設定）、1602（本編呼出し）。


## 朝パイズリ（TFLAG:13 == 8）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_PI` は、朝イベント未カット・反発感情なし・主人公が男性/ふたなり/半人半妖、かいりが[恋慕]を持ち、欲望Lv8・奉仕精神Lv8・精液中毒Lv1以上などの条件で到達する。
- TFLAG8を設定した後、主人公が目を覚ましてかいりの行為に気づく状況文が入り、`SELF_KOJO` が呼ばれる。話者はTARGET＝かいり。まだ台詞時点で起きていない返答や後の展開は言わせない。
- 雛形どおり相愛/親愛、恋人、淫乱、恋慕のみの4枝。胸への言及は状況に結びつけるが、行為名を台詞で読み上げない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 224–232（入口条件）、301（TFLAG設定）、313–335（状況文・本編口上）。


## 朝セックス（TFLAG:13 == 9）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_SEX` は、かいりが[恋慕]または[淫乱]、欲望/奉仕精神Lv8以上、[合意]を持ち、相手種別・経験・朝イベント未カット等の条件を満たすとTFLAG 9を設定する。嫌悪対象は呼び出し前に除外される。
- 状況文は主人公が起床し、かいりが上にいることに気づく内容。その直後に `SELF_KOJO` が呼ばれ、さらに後でかいりが達して抱きつく。台詞では呼び出し後の絶頂を先取りしない。
- 分岐は相愛/親愛、恋人/恋慕、淫乱。合意のある朝の親密さを軸にし、分岐ごとに甘さ・照れ・積極性を分ける。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 395–412（入口条件）、481（TFLAG設定）、491–501（状況文と本編口上）。


## 朝セックス派生（TFLAG:13 == 103）

- `EVENT_NEWDAY_SEX` の別ルート。主人公・かいりの双方に[オトコ]がなく、レズ中毒Lv1以上、朝イベント未カット、外側の欲望/奉仕精神・[恋慕]/[淫乱]/[合意]条件を満たすとTFLAG 103を設定する。好感度が-100以下なら発生しない。
- 主人公が目覚め、かいりが密着している状況文の直後に `SELF_KOJO` が呼ばれ、その後にかいりが達する。台詞は呼出し時点の呼吸・視線・照れに留め、絶頂を先取りしない。
- 分岐は相愛/親愛、恋人/恋慕、淫乱。主人公の性別を固定しないよう、固定呼称は使わない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 410（共通恋愛/合意条件）、539（両者の種別と中毒度）、605（TFLAG設定）、617–625（状況文と本編口上）。


## 朝・嫁（TFLAG:13 == 10）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_YOME` は、エプロン所持・相愛・合意、相手/経験条件、朝イベント未カットなどを満たすとTFLAG 10を設定する。主人公が朝食の匂いで起き、裸エプロンのかいりを見つけて背後から襲いかかった状況文の後に `SELF_KOJO` が呼ばれる。反発感情は除外。
- 分岐は恋人、淫乱、相愛のみ。執筆した台詞はこの時点の相愛・合意を前提に、朝食準備中の驚きと親密さを出す。後の行為回数や絶頂は先取りしない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 662–678（入口条件）、745（TFLAG設定）、755–766（状況文と本編口上）。


## 朝・嫁派生（TFLAG:13 == 86）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_YOME` には、TFLAG10の後にTFLAG86を設定する派生経路がある。共通条件は相愛・エプロン所持・反発感情なし。二つ目の分岐では `TALENT:TARGET:152`（合意）を呼出し側が明示確認していない。
- そのため新設口上ではTFLAG86内で合意を確認し、合意ありなら恋人/淫乱/相愛の台詞、合意なしなら拒絶のRAND:3を出す。合意がない状態を歓迎する台詞にしない。
- 呼出しは朝食の匂い、裸エプロン、背後から襲われた状況文の後。主人公の性別を決め打ちする呼称を避ける。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 677–678（TFLAG10側の合意条件）、805（TFLAG86側の合意条件抜け）、862–913（反発感情・TFLAG設定・状況文・口上呼出し）。


## 朝・添い寝（TFLAG:13 == 83）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_SOINE` は朝イベント未カット、親密Lv6以上、[恋慕]、好感度>-100などで発生し、TFLAG 83を設定する。主人公が先に起きて隣で眠るかいりを見た状況文の後、かいりを揺り起こす描写より前に `SELF_KOJO` が呼ばれる。
- 話者は眠気の残るTARGET＝かいり。寝言や寝起きの断片として書き、彼女が主人公を見たり起床後の出来事を知っている前提にしない。
- 分岐は相愛/親愛、恋人、淫乱、恋慕のみ。安心、離れたくなさ、少しずつ目が覚める様子を関係ごとに分ける。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 1639–1644（条件）、1698（TFLAG設定）、1709–1718（状況文と口上）、1724以降（台詞後に起こす描写）。


## 朝・寝顔（TFLAG:13 == 84）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_NEGAO` は、朝イベント未カット、親密Lv6以上、[恋慕]、好感度>-100などでTFLAG 84を設定する。
- 主人公が目を覚まし、すぐ近くにいるかいりと目が合う状況文の後に `SELF_KOJO` が呼ばれる。かいりは既に起きており、目を合わせているため、目覚めた後の対面反応を出す。
- 分岐は相愛/親愛、恋人、淫乱、恋慕のみ。静かな愛おしさ、照れ、朝の欲情を関係に合わせて分ける。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 1755–1757（条件）、1811（TFLAG設定）、1821–1833（状況文・本編口上）。


## 嫌悪時の朝の騒音（TFLAG:13 == 85）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_OTO` は好感度-1000以下、朝イベント未カットでTFLAG85を設定する。主人公が金属音で起き、口上呼出し直後にR>0ならかいりが鍋とお玉を持って立ち、R<=0なら走り去る。
- `SELF_KOJO_BODY` は嫌悪時に `KOJO_HATED_SELF_K34` を先に呼び、結果1なら通常の `SELF_KOJO_ADD_K34` を通さない。TFLAG85の台詞はこの専用関数に置き、立ち向かう枝は拒絶/怒り、逃げる枝は恐怖/距離を求める。
- 嫌悪の原因を決めつけず、呼出し後に見える鍋・走り去る描写を経験済みとして先に話させない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 1890–1895（条件）、1971–1993（TFLAG/呼出し）、1999–2011（R別の後続描写）、`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 191–197（嫌悪時の優先振分け）。


## 朝・手（TFLAG:13 == 90）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_TE` は朝イベント未カット、親密Lv8以上、欲望Lv8以上、[恋慕]/[淫乱]/[相愛]などでTFLAG 90を設定する。好感度-100以下は除外。
- 状況文で主人公は目覚め、かいりの手が動いているのに気づく。その後に `SELF_KOJO` が呼ばれ、さらに後でかいりが手を引く/身を寄せる。口上では手の動きへの反応に留め、その後の反応を先取りしない。
- 雛形の「通常は到達しない」と異なり、`@EVENT_NEWDAY_TE` に実際のTFLAG設定がある。分岐は相愛/親愛、恋人/恋慕、淫乱。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 2028–2033（条件）、2074（TFLAG設定）、2084–2104（状況文・本編口上）。


## 朝・耳（TFLAG:13 == 91）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_MIMI` は朝イベント未カット、親密Lv6以上、奉仕精神Lv5以上、好感度>-100などでTFLAG 91を設定する。
- 主人公が温かい息でゆっくり目を開けた後、かいりが耳元にいる状況文に続いて `SELF_KOJO` が呼ばれる。発話時点で主人公は起きており、かいりも場面を認識している。
- 分岐は恋人/恋慕と通常側の2群。くすぐったさ、照れ、親密な誘いを分け、先に起きる台詞や触れ方を経験済みとして語らない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 2149–2154（条件）、2204（TFLAG設定）、2214–2232（状況文と本編口上）。


## 朝・首筋（TFLAG:13 == 93）

- `@EVENT_NEWDAY_KUBISUJI` は朝イベント未カット、親密Lv7以上、欲望Lv6以上、好感度>-100などでTFLAG 93を設定する。主人公は首筋の湿った感触で目を覚まし、かいりが近くにいる状況文の後に `SELF_KOJO` が呼ばれる。
- 分岐は恋人/恋慕と通常側。くすぐったさ・驚き・近さへの照れを話し、呼出し後に唇を離す動作を先取りしない。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 2392–2397（条件）、2444（TFLAG設定）、2454–2472（状況文・本編口上）。


## 朝・すり寄り（TFLAG:13 == 105）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_SURI` は朝イベント未カット、親密/欲望Lv9以上、[淫乱]/[相愛]/能力付き[恋慕]、好感度>-100などでTFLAG 105を設定する。
- 主人公が目覚めた際、かいりの体が密着し動いている状況文の後に `SELF_KOJO` が呼ばれる。呼出し側は[合意]を要求しないため、台詞側でTALENT:152を確認し、ない場合は謝罪して動きを止める反応を出す。
- 合意ありは相愛/親愛、恋人/恋慕、淫乱の3群。行為名は台詞で読み上げず、密着の温度と関係性に焦点を置く。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 2521–2526（条件）、2571（TFLAG設定）、2581–2599（状況文・口上）。


## 朝・足腰（TFLAG:13 == 106）

- `EVENT_MORNING_朝のイベント.ERB` の `@EVENT_NEWDAY_ASHIKOSHI` は朝イベント未カット、親密Lv10・欲望Lv10以上、[サド]/[淫乱]/高い[相愛]などでTFLAG106を設定する。反発感情は除外。
- 主人公が目を覚ます前からかいりが身体を重ねていた状況文の後に `SELF_KOJO` が呼ばれ、さらに後でかいりが離れる描写。呼出し側は[合意]を確認しないため、台詞側でTALENT:152を見て、ない場合は止めて謝る。
- 合意ありは相愛/親愛、淫乱、サド等の3群。動きや絶頂を先取りせず、目覚めた直後の反応にする。
- 根拠コード：`ERB/EVENT_MORNING_朝のイベント.ERB` 2648–2653（条件）、2698（TFLAG設定）、2708–2726（状況文・口上）、2732以降（動きを止める後続描写）。


## 成長イベント・体力/気力（TFLAG:13 == 28/29）

- `EVENT_G_成長イベント.ERB` は運動後に体力の上限が伸びたときTFLAG28、気力の上限が伸びたときTFLAG29を設定して `SELF_KOJO` を呼ぶ。上限値を実際に更新するコードは呼出し後。
- そのため台詞では数値が上がった事実を先取りせず、今の軽さ・疲れにくさの実感（28）と落ち着き/集中の手応え（29）を話す。
- 体力は消費後の値、気力は消費量と上限差を使って上昇量が決まり、イベントが毎回発生するわけではない。
- 根拠コード：`ERB/EVENT_G_成長イベント.ERB` 83–112（TFLAG28）、134–165（TFLAG29）。


## 指輪贈呈補助（TFLAG:13 == 7）

- `COMF302` は `TFLAG:17 == 6` のエンゲージリングで強制大成功し、TFLAG7を先行口上に設定する。地の文カット時はSELF口上が本編プロポーズより先、通常時は `CHAR_ENGAGE_RING_{n}` の長文プロポーズ後、正式な受諾表示より前にSELF口上が来る。
- TFLAG7は既存の本格プロポーズを繰り返さず、驚き・喜び・返答に詰まる短い反応だけを足す。指輪が既に指にはまった、受諾が済んだとは決めつけない。
- 根拠コード：`ERB/COMF/COMF302.ERB` 441–475。既存長文関数は各CHAR本体の `CHAR_ENGAGE_RING_{n}`。

## 合意/到達監査で保留中の枝

- TFLAG88/89（朝の口淫/騎乗）は、主人公が眠っている間に行為が始まる。`EVENT_MORNING_朝のイベント.ERB` の各入口に主人公側の合意判定はないため保留。
- TFLAG92（朝・ノリ）は寝ている主人公をまたがり押さえ込む一方、`@EVENT_NEWDAY_NORI` に主人公側の合意判定がない。TFLAG107（淫乱集団朝襲撃）も複数人による強制襲撃描写で、主人公の合意判定がない。
- TFLAG212（助手とのレズ行為後）は `SELF_セルフコマンド.ERB @AFTER_L_CHECK` に対象/助手の合意判定が見当たらない。TFLAG215/216（昼食後の運動）は `LUNCH_EXERCISE_1`/押し倒し側へ進むが合意チェックがない。
- TFLAG222（サド取得）では調教後に主人公を押し倒す描写、TFLAG223（主人公のマゾ取得）もサド人数のみで発火し、合意チェックがない。
- 上記88/89/92/107/212/215/216/222/223は許可ガードに入れず、歓迎・快感・所有を表す台詞を置かない。該当する通常枝は未記入のまま保留。
- TFLAG85は好感度-1000以下の騒音イベントだけで設定され、`SELF_KOJO_BODY` から `KOJO_HATED_SELF_K34` が先に呼ばれて処理する。通常 `SELF_KOJO_ADD` 側の6枠は到達しない。TFLAG2は昼食後の運動本体が `KOJO_LUNCH_EXERCISE_K34` を直接呼ぶため、このSELF側の6枠は未使用。
- `KOJO_ASSI_COM_K34` は `ASSIPLAY` 時に対象キャラの反応として呼ばれ、`ABL:9 <= 2`（羞恥/抵抗）と高値（受容）で分岐する。今回 `SELECTCOM 0–10` を記述し、未記入コマンドは先頭の限定ガードで `RETURN 0` として通常COMへ戻す。


## 助手可能になった瞬間（TFLAG:13 == 31）

- `EVENT_TRAIN_調教イベント処理.ERB` の `@EVENTTURNEND` は、TARGETが健康で、親密/欲望/レズっ気の基準、好感度1000以上、[合意]、または[恋人]などのいずれかを満たし、CFLAG:1が1以下の場合にTFLAG31を設定する。
- `SELF_KOJO` は「助手可能になりました」の表示と `CFLAG:1 = 2` の前に呼ばれる。台詞は役割が解放済みと告げず、頼られることへの反応として書く。
- 分岐は恋人/恋慕と通常側。根拠コード：`ERB/EVENT_TRAIN_調教イベント処理.ERB` 113–125。


## 失禁（TFLAG:13 == 49）

- `EVENT_ETC_その他イベント.ERB` の `@EVENT_MORASI` は主人公側の気づきの後にTFLAG49を設定して `SELF_KOJO` を呼び、その後に濡れた寝具が描写される。台詞は発覚直後の羞恥/弁解に留め、後の説明を先取りしない。
- 分岐は恋人/恋慕と通常側。幼児化等のコード条件でおねしょ/粗相の表現が変わるが、CHAR34の台詞は幼児性を推測せず反応だけを出す。
- 根拠コード：`ERB/EVENT_ETC_その他イベント.ERB` 207–218、`ERB/EVENT_K_コマンドイベント・口上連携.ERB` の通常TFLAG49振り分け。


## 寝落ち（TFLAG:13 == 100）

- `KOTATSU_SLEEP_CHECK` は炬燵装備中、コマンド368/369でなく、予兆フラグが立っている次の行動に1/2で寝落ちを決め、成功時TFLAG100を設定して `SELF_KOJO` を呼ぶ。
- 呼出しは「TARGETは炬燵で眠ってしまった」の直後、寝具イベント終了後に `BEGIN AFTERTRAIN` へ移る前。かいりは眠っているため、台詞は寝言/眠りの浅い断片だけにする。
- 分岐は恋人/恋慕と通常。根拠コード：`ERB/COMF/COMF314.ERB` 217–234。


## 素質変化（TFLAG:13 == 36/77）

- `TRACHECK_調教チェック.ERB` の `@YOKUBO_UP_CHECK` は欲望Lv6以上で[抑圧]/[抵抗]が未昇華ならTFLAG36を設定し、口上後に該当特性を更新する。`@JUJUN_UP_CHECK` は親密Lv10以上・[反抗的]・[ツンデレ]の組合せでTFLAG77を設定し、口上後に反抗的から素直へ変える。
- 両方とも `SELF_KOJO` は特性を書き換える前に呼ばれる。36は身体の疼き/抑えが薄れる戸惑い、77は言い返す気持ちが弱まることへの驚きや迷いを話す。数値名や特性名を読み上げない。
- 根拠コード：`ERB/TRACHECK_調教チェック.ERB` 2032–2048、2056–2065。


## 昼食後の運動・直接口上（TFLAG:13 == 1/2）

- `LUNCH_EX_昼食拡張.ERB` の選択肢1は `TFLAG:13=1`（主人公が押し倒す）、選択肢0は `TFLAG:13=2`（主人公が衝動を抑える）として `MAEKOJO_LUNCH_EXERCISE` 後に場面を描写し、`KOJO_LUNCH_EXERCISE` を直接呼ぶ。`SELF_KOJO_BODY` は通らないので、`SELF_KOJO_ADD_K34` 内の同番号枝はここでは未使用。
- 実際の発話関数は `ERB/CHAR/CHAR_34_桐島かいり_新設.ERB` の `@KOJO_LUNCH_EXERCISE_K34`。TFLAG1ではTALENT:152（合意）ありの反応と、なしの拒絶を分ける。TFLAG2は主人公が退出し、かいりが一人になった後の反応。
- 根拠コード：`ERB/LUNCH_EX_昼食拡張.ERB` 89–105（選択肢）、114–223（中止後と対象の反応）、327–350（押し倒し側）、`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 263–268（直接振り分け）。


## 気絶後の覚醒・ARG1–3

- `AFTERTRA_調教後処理.ERB` は気絶中の不本意行為フラグに応じ、目覚め直後にARG1（処女喪失）、ARG2（体内に残る精液への気づき）、ARG3（体の痕跡への気づき）を `KOJO_FAINT_K` へ渡す。嫌悪状態は別関数 `KOJO_HATED_FAINT_K` へ振り分ける。
- CHAR34は意識を取り戻した後に発話する。恋慕があってもショックと不信を先にし、加害者や行為の詳細を推測しない。ARG2では妊娠を確定せず、妊娠への不安までに留める。
- 追加監査で `SYSTEM` / `EVENT_N` の直接呼出しを確認。ARG0（失神直前）、ARG4（気絶中の妊娠告知）、ARG5（療養入り）、ARG6（療養復帰）は現行コードで配線済み。ARG7（過負荷ペナルティ発生中）は発話できない気絶中で、現行呼出しもないため対象外。
- 根拠コード：`ERB/AFTERTRA_調教後処理.ERB` 42–75（分岐と呼出し）、`ERB/CHAR/CHAR_34_桐島かいり_新設.ERB` の `KOJO_FAINT_K34` ARG1–3。


## 部活動アクティビティ（KOJO_CLUB / TFLAG:82）

- `CLUB_ACTIVITY_部活動システム.ERB` は放課後メニューからTFLAG82=0運動/1表現/2知識/3自習/4生活を設定し、`DO_ACTIVITY` 内で `KOJO_CLUB_K{NO:TARGET}` を直接呼ぶ。TARGET未選択・体力切れ・嫌悪時はメニューから除外される。
- 呼出しは活動の地の文の直後、技能値の成長表示より前。かいりの表現系枝では原作照合済みの合唱部・歌の軸を用い、他の活動もその活動内容に即した短い感想と同席への反応にする。
- 生成口上は恋人/恋慕と通常の2群、各活動3択。口上後に得られる技能値を先取りしない。
- 根拠コード：`ERB/CLUB_ACTIVITY_部活動システム.ERB` 31–43（入口条件）、117–153（運動）、205–214（表現）、250–259（知識）、297–301（自習）、326–331（生活）。


## 待機中のひとこと（KOJO_TAIKI_K34）

- `SYSTEM_基本システム処理.ERB` の `@KOJO_TAIKI_CHECK` は口上関数冒頭の `TFLAG:120=1` を候補条件にし、別れ/体力切れを除いて候補から一人を選ぶ。呼出し側で `TFLAG:17=CFLAG:13` としてから `KOJO_TAIKI` を呼ぶ。
- `KOJO_TAIKI` は嫌悪時に専用口上を優先する。通常時のCHAR34口上は体力が低い場合と通常時で分け、待機中の短い声だけにする。
- 根拠コード：`ERB/SYSTEM_基本システム処理.ERB` 980–1025、`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 381–397。


## 合意押し倒し/酩酊押し倒し（KOJO_PUSH_OVER_1）

- `COMMON_共通処理.ERB` は通常の押し倒しを `TALENT:TARGET:152`（合意）＋ムード条件でのみ呼ぶ。別の酩酊ルートは `TFLAG:48=1` で呼び、地の文にも返事が不明瞭とあるため、口上は混乱/休憩の反応にする。
- `KOJO_PUSH_OVER_1` は `COMMON @PUSH_OVER` から直接呼ばれる。通常は恋人/恋慕と通常の2群、酩酊は別3択。`SELF_KOJO_ADD` 内のTFLAG1はこのルートでは使われない。
- 根拠コード：`ERB/COMMON_共通処理.ERB` 1076–1104（合意ルート）、1105–1120（酩酊ルート）。


## コマンド後の愛撫補助（KOJO_EVENT_COM_1 / SELECTCOM=0）

- `EVENT_K_コマンドイベント・口上連携.ERB` はコマンド処理の最後にKOJO_EVENT_COMを呼ぶ。気絶中/嫌悪は先に除外され、SELECTCOM=0でCOM0の補助反応が出る。
- `KOJO_EVENT_COM_1` はTFLAG13=99（拒否/失敗）の時は補助台詞を出さず、同意がない状態では拒絶、合意ありは後味だけをRAND:3で追加する。本口上とコマンド名を繰り返さない。
- 根拠コード：`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 132–148、`ERB/SOURCE_ソース計算・口上呼び出し.ERB` 683–686。


## デート出発/衣装表示（DATE_DATE_K34 / COSTUME_SHOW_K34）

- `EVENT_K` の `@DATE_DATE` は `DATE_DATE_K{NO:TARGET}` をデート先の存在判定として呼ぶ。CHAR34は恋慕/通常で出発のひと言を返す。
- `@COSTUME_SHOW` は嫌悪を除外して `COSTUME_SHOW_K{NO:TARGET}` を呼び、戻り値1で共通表示と排他にする。衣装の種類は呼出側の地の文から参照できないため、具体的な衣装名を決め打ちせず本人の感想だけを出す。
- `@COSTUME_PLAY_SHOW` も別口で呼ばれる。TFLAGと衣装名は渡らないので短い、衣装に対する反応に留める。
- 根拠コード：`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 399–404、443–468。


## 昼食のひとこと（KOJO_LUNCH_K34）

- `EVENT_K_コマンドイベント・口上連携.ERB` の `@KOJO_LUNCH` はFLAG7が有効なとき `KOJO_LUNCH_K{NO:TARGET}` を直接呼ぶ。呼出側に嫌悪除外がないため、CHAR34関数内で好感度-100以下の距離を置く枝を先に出す。
- その他は恋人/恋慕と通常の2群×RAND:3。献立は呼出情報にないため決め打ちしない。かいりの甘党設定は自然な軽い言及に使う。
- 根拠コード：`ERB/EVENT_K_コマンドイベント・口上連携.ERB` 249–257。


## 校内定期戦（KOJO_DECK_BATTLE_K34, ARG0–5）

- `DECK_BATTLE_校内定期戦.ERB` はARG0を対戦相手スコア表示後/結果発表前、ARG1–4を圧勝/勝利/惜敗/敗北後にパーティ各員へ呼ぶ。かいりは一人称の意気込み・感想に留め、他メンバーを名指ししない。
- ARG5は勝利後の集団祝勝会で、参加者の親愛/相愛/淫乱は確認するが主人公の合意を確認しない。CHAR34は空台詞の代わりにARG5で無音を返す。
- 根拠コード：`ERB/DECK_BATTLE_校内定期戦.ERB` 392–495、882（参加条件と呼出し）、`ERB/CHAR/CHAR_34_桐島かいり_新設.ERB` の `KOJO_DECK_BATTLE_K34`。


## 無自覚処女喪失の発覚（CHAR_UNAWARE_VIRGIN_1）

- `SOURCE_ソース計算・口上呼び出し.ERB` は、CFLAG:1245==1、TFLAG:19、気絶継続なし、BASE>0の時、意識のある性交中に「既に処女でない」ことへ気づく場面でキャラ別口上を呼ぶ。
- 反応は恋慕/親愛/相愛でも絶望と動揺が先。前回のARG1（気絶から目覚めた直後）とは違い、今回は性交中の発覚だが、過去の喪失原因や相手を決めつけない。
- 根拠コード：`ERB/SOURCE_ソース計算・口上呼び出し.ERB` 103–125、`ERB/CHAR/CHAR_34_桐島かいり_新設.ERB` の `CHAR_UNAWARE_VIRGIN_1`。


## 調合結果（COM310_K34）

- `COMF310.ERB` はRECIPE後に結果処理へ入り、TFLAG18=0（成功）/−1（失敗作）を立ててから `COM310_K{NO:TARGET}` を試す。キャラ別関数が存在すればアイテム別の共通結果文は置き換わる。
- CHAR34は成功/失敗×恋人・恋慕/通常の2群×RAND:3。出た品の種類や効能を当て推量せず、作業の成否への反応に絞る。
- 根拠コード：`ERB/COMF/COMF310.ERB` 236–271、`ERB/CHAR/CHAR_34_桐島かいり_新設.ERB` の `COM310_K34`。


## 嫌悪時の選択/開始/終了

- `LOCATION_EVENT_場所遭遇・パートナー選択.ERB` は好感度-100以下で `KOJO_HATED_PARTNER_K`（選択）と `KOJO_HATED_START_K`（開始）を通常口上より先に呼ぶ。`AFTERTRA_調教後処理.ERB` は同条件で `KOJO_HATED_END_K` を先に呼ぶ。
- 各場面は3択。選択時は拒絶と傷つき、開始時は接触への恐怖と境界、終了時は疲弊と距離を求める声。嫌悪原因を推測して断定しない。
- 根拠コード：`ERB/LOCATION_EVENT_場所遭遇・パートナー選択.ERB` 548–553、663–666、687–693、`ERB/AFTERTRA_調教後処理.ERB` 26–35。


## LOOK_VIDEO_KOJO_K34（2026-11-14）
- EVENT_K @LOOK_VIDEO は FLAG:31〜40 の記録を P:1〜10 に読み、選択中の記録番号を P:12 に保持してから対象口上を呼ぶ。P:12 は番号であり、映像の内容を示す分類値ではないため台詞は特定の行為・衣装・結果に依存させない。
- 恋人 TALENT:153 または人妻 TALENT:85 の枝3種と、通常枝3種を実装。撮影映像を見返す気恥ずかしさと、二人で見る距離感だけを表現。
- CALLSITE に嫌悪・同意の分岐は見当たらない。映像の成立自体を追加解釈せず、具体的な撮影経緯も断定しない。


## 夜這い後の口上（TFLAG:13 == 5 / 104）
- `ERB/SELF_セルフコマンド.ERB` の `@SELF_CHECK` → `@SELF_CHECK2` に恋慕と合意のゲートがあることを確認。TFLAG:5 は夜這い（挿入判定あり）、TFLAG:104 は挿入なし側。
- それぞれ12枠（相愛/親愛、恋人、淫乱、通常の4枝×3）を記述。行為の細部は断定せず、会いに来た側の気持ちと相手の意思を確かめる言葉に寄せた。


## 一人になった後の余韻（TFLAG:13 == 211）
- `ERB/SELF_セルフコマンド.ERB` では主人公が退出した後の自慰反応として呼ばれる。地の文カット設定により本編前後のどちらで発話する場合もあるため、行為の完了や具体的な動作を台詞で断定しない。
- 相愛/親愛、恋人/人妻、淫乱、通常の4枝×3枠を記述。親密さ・気持ちの高ぶり・一人の時間への照れに留めた。


## 感覚・素質の変化（TFLAG:13 == 217/218/82/220/224/225）
- `ERB/EVENT_S_特殊イベント.ERB` では、C/V/A/B感覚の敏感化は `SELF_KOJO` 呼出し後に対応素質を設定する。自慰しやすい・両刀の素質も口上の後に設定される。
- 変化の確定や素質名の自己申告にせず、感じ始めた違和感・戸惑いとして各6枠を記述。恋人/人妻枝は安心して打ち明ける調子、通常枝は自分の変化を探る調子。


## 行事後の親密な時間（TFLAG:13 == 4）
- `ERB/SCHOOL_EVENT_体育祭・文化祭.ERB` では学校行事・季節行事の親密な場面後に `SELF_KOJO` を呼ぶ。呼出し箇所は複数行事を共用するため、台詞は行事名や具体的な行為に依存させない。
- 相愛/親愛、恋人/人妻、通常の3枝×3枠。頑張った後の安堵と一緒に過ごせた喜びを中心にした。


## 調教後の自発的な奉仕の申し出（TFLAG:13 == 97）
- `ERB/SELF_セルフコマンド.ERB` は調教後、対象が自分から奉仕を申し出た回数が正の時だけ本口上を呼ぶ。何をするかの詳細は引数に渡らないため、行為を限定しない。
- 相愛/親愛、恋人/人妻、淫乱、通常の4枝×3枠。申し出と、相手の希望を確認する言葉で構成。


## 嫌悪時の通常コマンド口上（KOJO_HATED_COM_K34）
- `ERB/EVENT_K_コマンドイベント・口上連携.ERB` では `CFLAG:TARGET:2 <= -100` の時、通常口上より先に `KOJO_HATED_COM_K{NO:TARGET}` を呼ぶ。対象はコマンド実行条件を通過した会話・接触等。
- 愛撫/クンニ/胸/挿入系は `IS_HATED_FEELING_PLEASURE` で身体反応の有無を分けるが、どちらも拒絶と境界を維持する。会話・スキンシップ・甘い言葉にも明確な拒絶を用意。計48枠。
- ふたなり条件専用のケースも、将来設定差があっても空行にならないよう、身体部位を限定しない拒絶で埋めた。


## 合意後の夜間イベントと事後反応（TFLAG:13 == 76/80/213/214）
- 夜間の `SELF_CHECK2` は呼出し元 `@SELF_CHECK` が `TALENT:152`（合意）を条件に呼ぶ。TFLAG:76 は夜這いキス、80は添い寝。システム上は事前の合意ルート内。
- TFLAG:213/214 は `AFTER_V_CHECK` 内。`SELF_CHECK` で `TALENT:152 && TFLAG:44` を満たす場合のみ候補となり、さらに恋慕が必要。213/214は挿入判定で区別されるため、口上は身体部位や具体行為に依存させず事後の安堵にした。
- 各枝の関係性分類に合わせ、76/80は各12枠、213/214は各12枠を記述。


## 嫌悪状態の気絶・発覚・療養（KOJO_HATED_FAINT_K34, ARG0–6/else）
- `SYSTEM`、`AFTERTRA`、`EVENT_N` から好感度 `CFLAG:2 <= -100` の時に専用関数へ分岐する。ARG1–3は意識のない間の純潔喪失・精液の発覚・不本意な行為の発覚、ARG4は妊娠中の気絶、ARG0/5は気絶/療養、ARG6は療養復帰。
- 21枠を記述。発覚時は困惑・怒り・説明要求、妊娠時は本人の意思に反した出来事への苦痛、療養時も距離を置く反応とした。快感・恋愛・同意を示す表現は使わない。


## 嫌悪時の注文拒否（KOJO_HATED_REFUSAL_K34）
- `EVENT_K_コマンドイベント・口上連携.ERB` は実行拒否が成立した `TFLAG:13 == 99` に限り、本関数を嫌悪時の最優先口上として呼ぶ。拒絶成立時はコマンド自体が実行されない。
- `SELECTCOM` の6分類（注文対象コマンド、共通拒否）に各3枠、計18枠。拒否の成立を明確に伝え、通常口上へ流れない。


## 嫌悪・合意なしの妊娠/性反応/脱衣フック（2026-11-14）
- `KOJO_HATED_NINSIN_K34` は TFLAG20/94妊娠発覚、98他者妊娠発覚、25臨月、21出産、23育児、22産褥の6分類×3枠。父親・妊娠の望ましさ・親子関係を決めつけず、本人の意思と距離を守る台詞にした。
- `KOJO_HATED_SHOOT_K34`（TFLAG:703/TFLAG:10別の12枠）、`KOJO_HATED_ORGASM_K34`（6枠）、`KOJO_HATED_MILK_K34`（3枠）は、身体反応を同意と扱わず拒否を維持。
- `KOJO_HATED_UNDRESS_K34`（嫌悪時6枠）と `KOJO_NOCONSENT_UNDRESS_K34`（通常好感度で合意未取得時6枠）は別フック。初回/再発の差をつけて、どちらも脱衣への明確な拒否を伝える。


## 嫌悪時の日常・パートナー切替口上（2026-11-14）
- `EVENT_K` / `SYSTEM` / `SHOP` から嫌悪状態時に呼ばれる `KOJO_HATED_LEAVE/APPOINT/MORNING/REST/TAIKI/EVENTCOM/COUNTER_K34` の各3枠を記述。交代・指名・朝・休憩・待機・コマンド終了・カウンターの場面に応じ、短い拒絶や距離の要望とした。


## 話者語彙の再点検（2026-11-14）
- 追記した口上を原作照合資料の語彙頻度と照合し、一人称は「かいり」、主人公の呼称は「転校生くん」に統一。セリフ内の「私/あなた/あたし/わたし」を含む131行を修正した。


## 記憶消去薬・会話地の文（2026-11-14）
- `SHOP_ITEM_ショップアイテム定義.ERB` は記憶消去薬の使用直後、関係素質が残った状態で `KOJO_MEMORY_ERASE_K` を呼ぶ。5関係枝に一言ずつ実装。感情の名残と記憶の空白への混乱を表し、消去方法や前関係の具体的な出来事は語らせない。
- `KOJO_TRAIN_MESSAGE_K34` は `EVENT_K @KOJO_TRAIN_MESSAGE` のCOM300会話時に呼ばれる個別地の文。無効化用の先頭 `RETURN 0` を除き、3つの三人称描写を追加。`TFLAG:99=1` による共通文との二重表示防止は既存処理を維持。


### 会話地の文の嫌悪分岐（追記）
- `KOJO_TRAIN_MESSAGE_K34` は通常時の仕草に加え、嫌悪時は視線を避け、短く返答して距離を取る3種の描写へ分岐。


## パートナーターン／リバースモード口上（2026-11-14）
- `PASSIVE_パートナーターン.ERB` と `REVMODE_リバースモード.ERB` の `ACTIVEPHASE`/`PASSIVEPHASE` から、プレイヤーの選択後に各12枠が呼ばれる。4関数計48枠。
- 愛撫反応は消極的/積極的、その他の反応は恋慕・恋人/通常で分岐。具体的なコマンド番号や身体動作を決め打ちせず、かいりの主導・照れ・反応を台詞にした。実装済み関数に合わせ、先頭の未実装 `RETURN 0` を外し、末尾の既存復帰値は維持。


## モード中の個別地の文（2026-11-14）
- PASSIVEMODE/REVMODE各 `TRAIN_MESSAGE_*` の4関数に、行動の細部を限定しない3人称描写を各6枠追加。通常/逆モードと主導/受け身で、視線・仕草・反応を分けた。未実装ガードを外し、共通の最終復帰値は維持。


## カウンター後の確認（COUNTER_KOJO_K34）
- `EVENT_K @COUNTER_KOJO` はサド傾向と主人公の高い消耗条件で呼ばれるが、明示的な合意判定はない。親愛/恋慕と通常の2枝×3枠を記述し、所有・服従の昂揚には寄せず、意識・体調の確認と休息を促す。


## 無自覚処女喪失発覚の地の文（TRAIN_MESSAGE_UNAWARE_VIRGIN_K34）
- `SOURCE_ソース計算・口上呼び出し.ERB` は `CFLAG:1245` と当日の挿入条件成立後、まず個別地の文を呼び、次に本人の台詞を呼ぶ。台詞9枠に対応する3関係枝×3種の三人称描写を追加し、先頭の未実装 `RETURN 0` を外した。
- 体の具体描写や相手の特定をせず、理解の遅れ、声が出ない様子、距離を取る反応に留めた。

### 2026-11-14: CHAR34 assistant COM cases 0-10
- Removed the blanket empty-file stub and replaced it with an allowlist for fully authored SELECTCOM 0–10. Each case has six lines (ABL:9<=2 vs receptive, three variants each). Unfilled and unsupported commands return 0 before the switch, so they cannot print empty dialogue.
- Remaining quoted placeholder count: 828 (750 other assistant COM cases, 75 held SELF_KOJO_ADD cases, 3 unreachable HATED_CMDFAIL fallbacks).

### 2026-11-14: CHAR34 assistant COM cases 11 and 13–19
- Added 48 variants across eight more SELECTCOM branches, including ABL:9 reluctance/embarrassment and receptive reactions. Extended the allowlist; unfilled commands still fall through without empty speech.
- Remaining quoted placeholder count: 828 (750 other assistant COM cases, 75 held SELF_KOJO_ADD cases, 3 unreachable HATED_CMDFAIL fallbacks).

### 2026-11-14: CHAR34 assistant COM cases 20–29
- Added 60 variants for the ten position/penetration COMs. Case 23 reverses the speaker role, so its lines have Kairi leading and checking the assistant; other cases remain non-specific to the exact position.
- The allowlist now covers 0–11 and 13–29 (174 voiced variants). Remaining quoted placeholder count: 642 (564 other assistant COM cases, 75 held SELF_KOJO_ADD cases, 3 unreachable HATED_CMDFAIL fallbacks).

### 2026-11-14: CHAR34 assistant COM cases 30–39
- Added 60 variants for the target’s service actions, seated/position changes, and bath activity. Lines keep the target’s ABL:9 response split, use `%LOCALS%` for the assistant where natural, and avoid naming the command/tool.
- The assistant allowlist now covers SELECTCOM 0–11 and 13–39 (234 voiced variants); code 12 is absent. Remaining quoted placeholder count: 708 (630 other assistant COM, 75 held SELF_KOJO_ADD, 3 unreachable HATED_CMDFAIL).

### 2026-11-14: CHAR34 assistant COM cases 40–46 and 50–53
- Added 66 variants for impact/restraint, blindfold/bondage, lotion/drugs, and recording reactions. Low ABL:9 responses preserve reluctance or ask for the action to stop; higher ABL:9 responses remain shy and bounded.
- The allowlist now covers SELECTCOM 0–11, 13–46, 50–53 (300 voiced variants). Remaining quoted placeholder count: 642 (564 other assistant COM, 75 held SELF_KOJO_ADD, 3 unreachable HATED_CMDFAIL).

### 2026-11-14: CHAR34 assistant COM cases 54/57–60/62–63
- Added 42 variants for outdoor/shame/bath/newlywed scenes, target-initiated kiss, shared service, and mutual contact. Kept the forced cunnilingus case 61 outside the authored allowlist because its caller has no consent gate.
- The allowlist now covers 0–11, 13–46, 50–60, and 62–63 (342 voiced variants). The remaining assistant COM cases still fall through before the switch.

## 合意不足で実行されたコマンドの拒否口上（2026-11-14）
- `EVENT_K` は `TFLAG:106 == 1` でCOM20/2/6/11/13/22を実行した場合、嫌悪・通常口上より先に対応する `KOJO_NOCONSENT_COM*_K34` を呼び、返値1なら通常口上を止める。6関数×12枠（嫌悪/通常×初回/再発×3）を記述。
- 初回と再発、嫌悪とそれ以外で怒りや驚きの強さを分け、全枝で拒絶を明確にした。

### 2026-11-14: CHAR34 assistant COM cases 66–80
- Added 66 variants for shared service, mutual contact, exhibition, roleplay, humiliation, lactation, and oral reactions. The explicitly coercive COM61/65/86 cases remain outside the allowlist pending a consent route.
- The allowlist now covers 0–11, 13–46, 50–60, 62–63, 66–69, 71, 73, 75, 76, 78, 79, 80 (408 voiced variants).

### 2026-11-14: CHAR34 assistant COM cases 84–124
- Added 54 variants for G-spot response, voluntary urination, service, speculum, and kissing positions. Explicitly forced urination (COM86) remains outside the allowlist.
- The allowlist now covers 0–11, 13–46, 50–60, 62–63, 66–69, 71, 73, 75, 76, 78–80, 84–85, 90, 110, 120–124 (462 voiced variants).

### 2026-11-14: CHAR34 assistant COM daily and kiss cases
- Added 132 variants for study, talk, gifts, casual affection, shared chores/activities, dates, and three kissing types. Low ABL:9 remains shy/hesitant; higher ABL:9 is warm and responsive.
- The allowlist now covers 0–11, 13–46, 50–60, 62–63, 66–69, 71, 73, 75, 76, 78–80, 84–85, 90, 110, 120–124, 300–307, 309–310, 312–316, 318, 320–321, 323, 340–342 (594 variants).

### 2026-11-14: CHAR34 assistant COM cases 160–205 selected
- Added 126 variants across mutual contact, condom use, medication questions, gentle treatment, active/passive sex variants, and shared daily scenes. Medication lines ask for information before use; physical-response lines preserve the ABL:9 split and include checks to slow/stop.
- Cases 182/183 (semen ingestion) and 204 (command to penetrate assistant) remain outside the allowlist pending clearer consent handling. Allowlist now includes 720 variants.

Current assistant COM status: all 864 authored variants are enabled; the partial allowlist guard has been removed. 75 consent/route-gated SELF_KOJO_ADD placeholders remain.


### 2026-11-14: CHAR34 assistant COM cases 257/360–367/370/372/390/393
- Added 78 variants for shaving consent checks, clothing interactions, hugging, casual contact, and games/social scenes. The remaining explicit or high-risk cases stay outside the allowlist.

### 2026-11-14: assistant COM current allowlist and held cases
- The partial assistant allowlist now enables 798 voiced variants. Eleven cases remain outside it: 61, 65, 86, 182, 183, 204, 255, 256, 371, 381, and 392. They cover explicitly forced actions, semen ingestion, deeper penetration, diapering, or clothing tearing without a clear consent route.
- Exact remaining quoted placeholder count: 144 (66 assistant COM lines across those 11 held cases, 75 held SELF_KOJO_ADD lines, and 3 unreachable HATED_CMDFAIL lines). Other unfilled assistant commands return 0 through the allowlist guard before reaching their empty lines.

### 2026-11-14: assistant COM completion and refusal branches
- Removed the partial assistant allowlist after writing the remaining 66 variants. Cases 61/65/86/182/183/204/255/256/371/381/392 now voice post-success reactions (surprise, embarrassment, pain, or concern) because this handler runs only after successful execution; pre-action refusal is reserved for the dedicated refusal hooks. Unknown SELECTCOM values still return 0 through the existing CASEELSE.
- All 864 assistant COM dialogue slots are filled. Exact remaining quoted placeholder count: 78 (75 consent-held/dormant SELF_KOJO_ADD slots, 3 unreachable HATED_CMDFAIL fallbacks).

## 原作記号・柔らかい語尾の再現パス（2026-11-14）
- 正本2,305件で確認した記号頻度: ♪596件（25.9%）、☆58件（2.5%）、～475件（20.6%）、〜126件（5.5%）。♪/☆は楽しさ・親愛・照れが明るく出る台詞に使い、拒絶・恐怖・被害発覚の台詞には付けない。語尾伸ばしの「～っ」は原作例に合わせ、泣き声や抗議など声が崩れる文脈に限る。
- 温かい/前向きな未装飾393台詞を再調整。40箇所に☆、その他に♪、大半に～/〜の伸ばしを入れ、うふふ/えへへ/あははも原作頻度に合わせて控えめに散らした。
- 修正後の口上記号カウント: ♪=463, ☆=40, ～=354, 〜=0, うふふ=13, えへへ=16, あはは=12（台詞行数=1918）。

### 2026-11-14: CP932記号正規化
- 原作コーパスの `〜`/`～` は別文字だが、CP932で保存する新設ERBでは `〜` が `～` に正規化される。実ファイルの内訳は `♪=463, ☆=40, ～=354, 〜=0`。どちらも伸ばし表現として表示される。


## 嫌悪口上の原作口調リライト（2026-11-14）
- `KOJO_HATED_COM_K34`（48枠）と `KOJO_HATED_REFUSAL_K34`（18枠）を、拒絶の内容は保ったまま、かいりの一人称・呼び方、どもり、問い返し、懇願、すねを交えた口調へ書き直した。
- 恐怖や嫌悪の枝に原作由来の「うひっ!?」「ひっ」「うわぁん」「ぶーぶー」を少量使い、♪/☆は足していない。

### 2026-11-14: hated daily/self/counter lines rewritten
- Rewrote 45 additional lines across partner selection, start/end, leave/appointment/morning/rest/wait/command-end, counter, SELF noise, undressing, and command-fail fallback. Kairi’s fear, hesitation, wounded trust, and sulky protest replace neutral/formal refusals.

### 2026-11-14: hated trauma/reaction lines rewritten
- Rewrote 60 hatred lines for fainting, pregnancy/recovery, orgasm, ejaculation, and lactation. Used Kairi’s stammering, first-person name, frightened questions, and pleas; kept ARG2 uncertainty about pregnancy and avoided music/star decoration.

### 2026-11-14: hated voice pass complete
- Rewrote 171 HATED dialogue lines with Kairi’s source voice; filled the three HATED_CMDFAIL fallback lines too. That fallback remains unreachable in the current dispatcher because HATED_REFUSAL always returns 1.
- Empty quoted placeholder count is now 75, all in SELF_KOJO_ADD branches held by the scene/consent routing audit.

### 2026-11-14: assistant COM timing correction
- Rewrote the 11 flagged cases as reactions after successful action rather than impossible pre-action refusals. Case381 now reflects Kairi’s after-action surprise/embarrassment and checks on the assistant.

### 2026-11-14: assistant COM post-success audit expanded
- After confirming this handler only runs following successful COM execution, revised clear pre-action refusal variants in 30 additional cases; 41 case IDs have now received timing or role corrections, including the earlier 11 cases.
- Rechecked all 144 assistant COM cases (864 voiced variants): no explicit pre-action refusal phrasing remains except CASE75, which responds to an insult. CASE194 was also corrected to Kairi as the active participant.
