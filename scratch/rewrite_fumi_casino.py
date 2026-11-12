# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

# Let's inspect CASE 2 and CASE 3 line boundaries
lines = text.splitlines(keepends=True)

# Find start of CASE 2 and end of CASE 3
idx_c2 = None
idx_c4 = None

for i, l in enumerate(lines):
    if l.startswith('CASE 2'):
        idx_c2 = i
    elif l.startswith('CASE 4'):
        idx_c4 = i
        break

assert idx_c2 is not None and idx_c4 is not None, "CASE 2 or CASE 4 not found"

# New content for CASE 2 and CASE 3
new_c2_c3 = """CASE 2
;--- 生贄ステージ 第2段階 ---
; ▼ 状況: 【Phase 2 屈辱の緊縛拘束・愛撫見せものショー】（※各Phase演出テキストの直前に呼ばれる）
;   身動きを封じられた姿を至近距離で観察され、弄ばれる見世物の段階（固定の仕方や小道具の演出違いが3種ある）。
;   羞恥に加えて苦痛や疲労が積み重なり、苦痛依存Lv1を得ることがある。消耗が大きく、終わりに気絶する描写が出ることもある。
; ◆書き方: 消耗が始まり、羞恥より疲労と痛みが前に出る段階。台詞は短めに、息の乱れを混ぜる。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「拘束するなんて……っ！ やめなさいよ……っ！ 転校生……あたし、動けない……っ！」
	ELSEIF A == 1
		PRINTFORMW 「こんな革ベルトで縛り付けるなんて……っ！ 転校生、見てないで助けなさいよ……っ！」
	ELSE
		PRINTFORMW 「くっ……っ！ 身動きが取れないなんて……冗談じゃないわ……っ。転校生……早くして……っ！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「縄で縛る気……!? やめてよ……っ！ 転校生……こんな姿、見られたくないのに……っ！」
	ELSEIF A == 1
		PRINTFORMW 「台座に固定するなんて……嘘でしょ……っ!? 転校生……あたし、どうなっちゃうの……っ!?」
	ELSE
		PRINTFORMW 「冷たい金属の感触が……っ。動けない……っ、転校生……怖いよぉ……っ！」
	ENDIF
ELSEIF TALENT:76 || TALENT:79 || ((TALENT:70 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3) && ABL:8 >= 2)	; 【本体判定: [淫乱]/[マゾ] / CAN_LUSTかつマゾっ気Lv>=2】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん……拘束してじっくり鑑賞する気……？ 随分と趣味が悪いことね……♪」
	ELSEIF A == 1
		PRINTFORMW 「動けないように縛り上げるなんて……っ。観客の視線で……肌が粟立っちゃうじゃない……♪」
	ELSE
		PRINTFORMW 「逃げられないようにするなんて……っ。新聞部の取材でも、こんな特ダネ……経験できないわ……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「離しなさいよ……っ！ こんな台座に固定して……何を企んでるのよ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「くっ……っ、ベルトがきつすぎるわよ……っ！ 自由を奪うなんて卑劣よ、この犯罪者ども……っ！」
	ELSE
		PRINTFORMW 「……っ！ 近づかないで……っ！ あたしに指一本でも触れたら、明日の朝刊で糾弾してやるんだから……っ！」
	ENDIF
ENDIF

CASE 3
;--- 生贄ステージ 第3段階 ---
; ▼ 状況: 【Phase 3 公開秘所開帳・強制自慰オークション】（※各Phase演出テキストの直前に呼ばれる）
;   大勢の客の前で、自らを晒す行為を強要される競売形式の見世物の段階。
;   （演出は3種: マイク突きつけ＆秘所開帳・自慰強要／透明ガラス板上での下からの覗き込み＆M字開帳／
;   競売台の椅子に固定され入札額に応じて電動器具の出力が引き上げられる）。既成事実Lv1を得る。
;   体力・気力の消耗が極めて激しく、体力が尽きた場合は演出の最後に気絶描写が出る。
; ◆書き方: 演出直前に呼ばれるため、前の段階からの極度の消耗を引きずりつつ、過酷な競売見世物を強要される直前の
;   絶望・恐怖・懇願を書く。言葉は途切れがちに。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、はぁ……っ。そんなこと……命令しないで……っ！ 転校生……あたし、もう……っ」
	ELSEIF A == 1
		PRINTFORMW 「入札……なんて……っ！ あたしは誰のオモチャでもないわ……っ！ 転校生……お願い……助けて……っ！」
	ELSE
		PRINTFORMW 「ステージの上に晒すなんて……っ。見ないで……頼むから、誰も見ないでよ……っ！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「自ら見せろなんて……嘘でしょ……っ!? そんな屈辱……死んでも嫌よ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「転校生……っ、目を逸らして……っ！ こんな破廉恥な競売……あんたに見られたら……っ！」
	ELSE
		PRINTFORMW 「ひっ……っ、オークションなんて……っ！ 誰が……誰があんたたちなんかに……っ！」
	ENDIF
ELSEIF TALENT:76	; 【本体判定: [淫乱]】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、はぁ……っ♪ 競売にかけられるなんて……っ。頭が……クラクラしてきちゃったわ……♪」
	ELSEIF A == 1
		PRINTFORMW 「大勢の前で見せつけろって言うの……？ ふふ……っ、狂った悪夢ね……でも、ゾクゾクするわ……♪」
	ELSE
		PRINTFORMW 「あたしの値打ちが……吊り上がっていく……？ 転校生……あたしの全部、見届けてちょうだい……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、息が……っ。ふざけるな……っ！ 誰が……そんな命令に従うもんですか……っ！」
	ELSEIF A == 1
		PRINTFORMW 「競売台に上げるなんて……っ！ こんな違法な見世物……絶対に許さないんだから……っ！」
	ELSE
		PRINTFORMW 「……っ、これ以上……あたしの尊厳を奪う気……!? 転校生……あんた、これを見て何とも思わないの……っ!?」
	ENDIF
ENDIF

"""

new_lines = lines[:idx_c2] + [new_c2_c3.replace('\r\n', '\n').replace('\n', '\r\n')] + lines[idx_c4:]

with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'wb') as f:
    f.write(''.join(new_lines).encode('cp932'))

print("CASE 2 and CASE 3 rewritten successfully.")
