# -*- coding: utf-8 -*-

target = 'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'
with open(target, 'r', encoding='cp932') as f:
    text = f.read()

idx1 = text.find('@KOJO_HATED_COM_K1')
idx2 = text.find('@KOJO_HATED_PARTNER_K1')
assert idx1 != -1 and idx2 != -1, "Template bounds not found"

tmpl_repl = '''@KOJO_HATED_COM_K1
RETURN 0
;============================================================
; 嫌悪状態（好感度-100以下）の個別コマンド口上
; ※ランダム分岐は最低3つ（A = RAND:3）用意してください
; ※愛撫・接触系はIS_HATED_FEELING_PLEASUREによる快感/不本意な身体反応分岐を用意
; ※フェラ・手淫（4, 191）はプレイヤーがふたなりターゲットの男根に奉仕する行為です
;============================================================
SELECTCASE SELECTCOM
	CASE 0	;愛撫
		IF IS_HATED_FEELING_PLEASURE(0)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASE 301	;会話
		A = RAND:3
		IF A == 0
			PRINTFORMW 「」
		ELSEIF A == 1
			PRINTFORMW 「」
		ELSE
			PRINTFORMW 「」
		ENDIF
	CASE 303	;スキンシップ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「」
		ELSEIF A == 1
			PRINTFORMW 「」
		ELSE
			PRINTFORMW 「」
		ENDIF
	CASE 311	;甘い言葉
		A = RAND:3
		IF A == 0
			PRINTFORMW 「」
		ELSEIF A == 1
			PRINTFORMW 「」
		ELSE
			PRINTFORMW 「」
		ENDIF
	CASE 1	;クンニ
		IF IS_HATED_FEELING_PLEASURE(1)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASE 5	;胸愛撫
		IF IS_HATED_FEELING_PLEASURE(5)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASE 8	;指挿入れ
		IF IS_HATED_FEELING_PLEASURE(8)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASE 4	;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）
		IF IS_HATED_FEELING_PLEASURE(4)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASE 191	;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）
		IF IS_HATED_FEELING_PLEASURE(191)
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「」
			ELSEIF A == 1
				PRINTFORMW 「」
			ELSE
				PRINTFORMW 「」
			ENDIF
		ENDIF
	CASEELSE	;その他のコマンド全般
		A = RAND:3
		IF A == 0
			PRINTFORMW 「」
		ELSEIF A == 1
			PRINTFORMW 「」
		ELSE
			PRINTFORMW 「」
		ENDIF
ENDSELECT
RETURN 1
'''

text = text[:idx1] + tmpl_repl + '\n\n' + text[idx2:]
norm = text.strip().replace('\r\n', '\n').replace('\n', '\r\n') + '\r\n'
with open(target, 'wb') as f:
    f.write(norm.encode('cp932'))
print('SUCCESS_UPDATE_TEMPLATE')
