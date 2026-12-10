# -*- coding: utf-8 -*-

target_file = 'ERB/CHAR/CHAR_01_三善かなえ_新設.ERB'
with open(target_file, 'r', encoding='cp932') as f:
    text = f.read()

# 1. Replace @KOJO_HATED_COM_K1 section
idx1 = text.find('@KOJO_HATED_COM_K1')
idx2 = text.find('@KOJO_HATED_PARTNER_K1')
assert idx1 != -1 and idx2 != -1, "com_section bounds not found"

com_section_repl = '''@KOJO_HATED_COM_K1
SELECTCASE SELECTCOM
	CASE 0
		IF IS_HATED_FEELING_PLEASURE(0)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、…………！？　ち、違います……っ、こんなの……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………やめて……っ、からだが勝手に……っ、うそ……っ！」
			ELSE
				PRINTFORMW 「触らないで……っ、気持ち悪いのに……なんで、こんな……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「触らないでください。……あなたの手が触れるたび、虫酸が走るんです」
			ELSEIF A == 1
				PRINTFORMW 「…………やめて……っ！　気安く触らないで、今すぐ手を離して……っ！」
			ELSE
				PRINTFORMW 「……好きにすればいいでしょう。……ですが、私の心までは届きません」
			ENDIF
		ENDIF
	CASE 301
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……私に話しかけないでください。用がないなら、お引き取りを」
		ELSEIF A == 1
			PRINTFORMW 「あなたの声を聞くと、耳障りなんです。……本気です」
		ELSE
			PRINTFORMW 「……雑談？　……あなたに、話す言葉などありません」
		ENDIF
	CASE 303
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！　触らないでください。……汚らわしいのは、あなたの方です」
		ELSEIF A == 1
			PRINTFORMW 「近寄らないで。……あなたの半径一メートルは、立ち入り禁止区域です」
		ELSE
			PRINTFORMW 「……触れた箇所、切り落としたくなります。……冗談ではありません、本気です」
		ENDIF
	CASE 311
		A = RAND:3
		IF A == 0
			PRINTFORMW 「甘い言葉なんて、反吐が出ますね。……私には、毒にしか聞こえません」
		ELSEIF A == 1
			PRINTFORMW 「……黙ってください。……その口は、嘘しか吐けないのですか」
		ELSE
			PRINTFORMW 「口説いているつもりですか。……あなたには、呆れるばかりです」
		ENDIF
	CASE 1	;クンニ
		IF IS_HATED_FEELING_PLEASURE(1)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、ん……っ……！？　やめ……っ、舐めないで……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、汚らわしいのに……っ、あ……っ、声が出ちゃう……っ……！」
			ELSE
				PRINTFORMW 「なんで……っ、絶対に嫌なはずなのに……っ、あ、ひぃ……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「やめてください……っ！　そんなところ、舐めるなんて……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、恥ずかしいです、こんな……近寄らないで……っ」
			ELSE
				PRINTFORMW 「……好きにすればいいでしょう。……ですが、絶対に許しません」
			ENDIF
		ENDIF
	CASE 5	;胸愛撫
		IF IS_HATED_FEELING_PLEASURE(5)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、ん、ぁっ……！？　……っ、さ、触らないでって……言ってるのに……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、感じてなんかい、ません……っ！　なんで……っ！」
			ELSE
				PRINTFORMW 「……っ、あなたの手なんて……っ……っ、感じてない……っ、感じてないのに……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「胸に触らないでください。……あなたの手は、冷たくて不快です」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、揉むな、と言っています……っ！　聞こえませんか」
			ELSE
				PRINTFORMW 「……好きにすればいいでしょう。……感じるかどうかは、別ですが」
			ENDIF
		ENDIF
	CASE 8	;指挿入れ
		IF IS_HATED_FEELING_PLEASURE(8)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、あ、くっ……っ、うご、動かさないで……っ……！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、やめ……っ、て……っ！　……っ、熱い……っ……！」
			ELSE
				PRINTFORMW 「（……っ、一番嫌な相手なのに……っ、からだが……っ）……っ、あ……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「やめて……っ！　指なんか、入れないで……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、ここは私の領域です。……土足で踏み込まないで」
			ELSE
				PRINTFORMW 「……好きにすればいいでしょう。……ですが、心まで届くと思わないで」
			ENDIF
		ENDIF
	CASE 4	;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）
		IF IS_HATED_FEELING_PLEASURE(4)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、あ……っ！？　口、で……やめ……っ！　なんで……こんな、熱く……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、嫌悪しかないのに……っ！　口を、離して……っ、からだが……勝手に……っ！」
			ELSE
				PRINTFORMW 「……っ、ん……っ！　こんなの……っ、汚らわしいのに……っ、お願いですから、やめて……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……口を近づけないでください。……汚らわしいです。吐き気がします」
			ELSEIF A == 1
				PRINTFORMW 「…………そんなところに口をつけるなんて、正気とは思えません。……離れてください」
			ELSE
				PRINTFORMW 「……軽蔑します。……どれだけ屈辱を与えようと、私の心までは穢せません」
			ENDIF
		ENDIF
	CASE 191	;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）
		IF IS_HATED_FEELING_PLEASURE(191)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……っ、あ……っ！　扱かないで……っ！　なんで……っ、あなたの手で、こんな……っ！」
			ELSEIF A == 1
				PRINTFORMW 「…………っ、うそ……っ、固く、なって……っ！？　見ないで……触らないでください……っ！」
			ELSE
				PRINTFORMW 「……っ、く……っ！　憎いのに……っ、からだが、裏切るなんて……っ、やめて……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「……触らないでください。……あなたの手でそこに触れられるだけで、虫酸が走ります」
			ELSEIF A == 1
				PRINTFORMW 「…………手をお引き取りください。……そんなことをされても、嫌悪が増すだけです」
			ELSE
				PRINTFORMW 「……どれほど弄ばれようと、私の憎しみは変わりません。……手を離して」
			ENDIF
		ENDIF
	CASEELSE	;その他のコマンド全般
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……何をしても、無駄です。……あなたへの評価は、地の底ですから」
		ELSEIF A == 1
			PRINTFORMW 「…………やめて、と言っても無駄なんでしょうね。……好きになさってください」
		ELSE
			PRINTFORMW 「……好きにすればいいでしょう。……私は、壁の染みでも数えて待っています」
		ENDIF
ENDSELECT
RETURN 1
'''

text = text[:idx1] + com_section_repl + '\n' + text[idx2:]

# 2. Upgrade the 12 RAND:2 functions in CHAR_01
replacements = [
    # KOJO_HATED_PALAM_K1
    (
        '''ELSE
A = RAND:2
IF A == 0
PRINTFORMW 「…………っ！　……あ、の……やめて……っ」
ELSE
PRINTFORMW 「（うぅ……っ）……っ、触らないで、……っ」
ENDIF
ENDIF''',
        '''ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「…………っ！　……あ、の……やめて……っ」
ELSEIF A == 1
PRINTFORMW 「（うぅ……っ）……っ、触らないで、……っ」
ELSE
PRINTFORMW 「……っ、吐き気が……っ！　……っ、触らないで……っ！」
ENDIF
ENDIF'''
    ),
    # KOJO_HATED_SHOOT_K1
    (
        '''ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
A = RAND:2
IF A == 0
PRINTFORMW 「……っ！　手、は……やめて、……っ！」
ELSE
PRINTFORMW 「（熱……っ……）……っ、最悪、です……っ」
ENDIF''',
        '''ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
A = RAND:3
IF A == 0
PRINTFORMW 「……っ！　手、は……やめて、……っ！」
ELSEIF A == 1
PRINTFORMW 「（熱……っ……）……っ、最悪、です……っ」
ELSE
PRINTFORMW 「……っ、汚らわしい……っ！　……今すぐ、拭き取ってください……っ！」
ENDIF'''
    ),
    # KOJO_HATED_MILK_K1
    (
        '''@KOJO_HATED_MILK_K1
A = RAND:2
IF A == 0
PRINTFORMW 「…………っ！　……出、て……しまうなんて……っ」
ELSE
PRINTFORMW 「なんでも……っ！　……これ以上は……っ」
ENDIF
RETURN 1''',
        '''@KOJO_HATED_MILK_K1
A = RAND:3
IF A == 0
PRINTFORMW 「…………っ！　……出、て……しまうなんて……っ」
ELSEIF A == 1
PRINTFORMW 「なんでも……っ！　……これ以上は……っ」
ELSE
PRINTFORMW 「……っ、こんな姿……っ！　……見ないでください……っ！」
ENDIF
RETURN 1'''
    ),
    # KOJO_HATED_MORNING_K1
    (
        '''@KOJO_HATED_MORNING_K1
A = RAND:2
IF A == 0
PRINTFORMW 「……おはよう、ございます。……用がないなら、部屋に戻ります」
ELSE
PRINTFORMW 「……あ、なたなのですか……おはようございます」
ENDIF
RETURN 1''',
        '''@KOJO_HATED_MORNING_K1
A = RAND:3
IF A == 0
PRINTFORMW 「……おはよう、ございます。……用がないなら、部屋に戻ります」
ELSEIF A == 1
PRINTFORMW 「……あ、なたなのですか……おはようございます」
ELSE
PRINTFORMW 「……朝から顔を見たくありませんでした。……用件だけどうぞ」
ENDIF
RETURN 1'''
    ),
    # KOJO_HATED_TAIKI_K1
    (
        '''@KOJO_HATED_TAIKI_K1
A = RAND:2
IF A == 0
PRINTFORMW 「（一人の時間を、邪魔……っ）……っ、静かに、していてください」
ELSE
PRINTFORMW 「……誰にも、会いたくないように……っ」
ENDIF
RETURN 1''',
        '''@KOJO_HATED_TAIKI_K1
A = RAND:3
IF A == 0
PRINTFORMW 「（一人の時間を、邪魔……っ）……っ、静かに、していてください」
ELSEIF A == 1
PRINTFORMW 「……誰にも、会いたくないように……っ」
ELSE
PRINTFORMW 「……近寄らないでください。……私はここで待機しています」
ENDIF
RETURN 1'''
    ),
    # KOJO_HATED_EVENTCOM_K1
    (
        '''CASEELSE
A = RAND:2
IF A == 0
PRINTFORMW 「……も、う結構でしょう。……これ以上は……っ」
ELSE
PRINTFORMW 「（早く、終わって……っ）……用は、ありませんから」
ENDIF
ENDSELECT''',
        '''CASEELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……も、う結構でしょう。……これ以上は……っ」
ELSEIF A == 1
PRINTFORMW 「（早く、終わって……っ）……用は、ありませんから」
ELSE
PRINTFORMW 「……これ以上の接触は拒否します。……離れてください」
ENDIF
ENDSELECT'''
    ),
    # KOJO_HATED_COUNTER_K1
    (
        '''@KOJO_HATED_COUNTER_K1
A = RAND:2
IF A == 0
PRINTFORMW 「……っ！　近づかないでください……っ！」
ELSE
PRINTFORMW 「（急に、手が……っ）……っ、なんですか」
ENDIF
RETURN 1''',
        '''@KOJO_HATED_COUNTER_K1
A = RAND:3
IF A == 0
PRINTFORMW 「……っ！　近づかないでください……っ！」
ELSEIF A == 1
PRINTFORMW 「（急に、手が……っ）……っ、なんですか」
ELSE
PRINTFORMW 「……っ！　触れないでください。……虫酸が走ります」
ENDIF
RETURN 1'''
    ),
    # KOJO_HATED_UNDRESS_K1
    (
        '''IF CFLAG:1299 == 0
A = RAND:2
IF A == 0
PRINTFORMW 「…………っ！　……なんで……っ！　……お願いですから、脱がさないで……っ！」
ELSE
PRINTFORMW 「…………っ！　……み、ないで……っ！　……自分で……自分で脱ぎます、から……っ！」
ENDIF
ELSE
A = RAND:2
IF A == 0
PRINTFORMW 「…………また、脱がすのですか……。……なんで、こんな……」
ELSE
PRINTFORMW 「……は、やく……服を着せてほしいのに……っ」
ENDIF
ENDIF''',
        '''IF CFLAG:1299 == 0
A = RAND:3
IF A == 0
PRINTFORMW 「…………っ！　……なんで……っ！　……お願いですから、脱がさないで……っ！」
ELSEIF A == 1
PRINTFORMW 「…………っ！　……み、ないで……っ！　……自分で……自分で脱ぎます、から……っ！」
ELSE
PRINTFORMW 「…………っ！　……人の尊厳を、何だと思っているのですか……っ！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「…………また、脱がすのですか……。……なんで、こんな……」
ELSEIF A == 1
PRINTFORMW 「……は、やく……服を着せてほしいのに……っ」
ELSE
PRINTFORMW 「……何度脱がされようと、……軽蔑しかありません」
ENDIF
ENDIF'''
    ),
    # KOJO_NOCONSENT_UNDRESS_K1
    (
        '''IF CFLAG:1299 == 0
A = RAND:2
IF A == 0
PRINTFORMW 「…………っ！　……ま、待ってください……っ！　……まだ、心の準備が……っ」
ELSE
PRINTFORMW 「…………っ！　……目を、逸らして……っ……お願い……っ」
ENDIF
ELSE
A = RAND:2
IF A == 0
PRINTFORMW 「…………また……。……せめて、優しくして……っ」
ELSE
PRINTFORMW 「……慣れて、きましたが……。……恥ずかしいものは、恥ずかしいです……っ」
ENDIF
ENDIF''',
        '''IF CFLAG:1299 == 0
A = RAND:3
IF A == 0
PRINTFORMW 「…………っ！　……ま、待ってください……っ！　……まだ、心の準備が……っ」
ELSEIF A == 1
PRINTFORMW 「…………っ！　……目を、逸らして……っ……お願い……っ」
ELSE
PRINTFORMW 「…………っ！　……無理やり脱がすなんて、……恥を知ってください……っ！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「…………また……。……せめて、優しくして……っ」
ELSEIF A == 1
PRINTFORMW 「……慣れて、きましたが……。……恥ずかしいものは、恥ずかしいです……っ」
ELSE
PRINTFORMW 「……乱暴に脱がされて……、悔しいだけです……っ」
ENDIF
ENDIF'''
    ),
    # KOJO_HATED_CMDFAIL_K1
    (
        '''@KOJO_HATED_CMDFAIL_K1
; 嫌悪: 嫌悪でコマンド実行できない時の台詞。冷徹に。
A = RAND:2
IF A == 0
PRINTFORMW 「……何、するつもりですか？　……結構です。やめて」
ELSE
PRINTFORMW 「……無駄です。……これ以上、近づかないでください」
ENDIF
RETURN 1''',
        '''@KOJO_HATED_CMDFAIL_K1
; 嫌悪: 嫌悪でコマンド実行できない時の台詞。冷徹に。
A = RAND:3
IF A == 0
PRINTFORMW 「……何、するつもりですか？　……結構です。やめて」
ELSEIF A == 1
PRINTFORMW 「……無駄です。……これ以上、近づかないでください」
ELSE
PRINTFORMW 「……言う通りにするつもりはありません。……お引き取りを」
ENDIF
RETURN 1'''
    )
]

for old, new in replacements:
    old_norm = old.replace('\r\n', '\n')
    text_norm = text.replace('\r\n', '\n')
    assert old_norm in text_norm, f"Target pattern not found: {old[:50]}"
    text_norm = text_norm.replace(old_norm, new.replace('\r\n', '\n'), 1)
    text = text_norm

norm = text.strip().replace('\r\n', '\n').replace('\n', '\r\n') + '\r\n'
with open(target_file, 'wb') as f:
    f.write(norm.encode('cp932'))
print('SUCCESS_UPDATE_CHAR01')
