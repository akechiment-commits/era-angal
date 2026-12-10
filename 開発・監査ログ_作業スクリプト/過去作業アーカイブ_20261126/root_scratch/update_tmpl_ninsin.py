# -*- coding: utf-8 -*-
import glob, re

tpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tpl_file, 'r', encoding='cp932') as fp:
    text = fp.read()

tmpl_ninsin = '''@KOJO_HATED_NINSIN_K1
; 意: 妊娠まわりの各場面。
; 意: 妊娠系の場面。TFLAG:13 で分岐（20,94=妊娠発覚 98=他者の妊娠発覚 25=臨月 21=出産 23=育児 22=産褥）。
SELECTCASE TFLAG:13
CASE 20, 94	; 妊娠発覚
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASE 98	; 他者の妊娠発覚
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASE 25	; 臨月
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASE 21	; 出産
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASE 23	; 育児
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASE 22	; 産褥
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
CASEELSE
	RETURN 1
ENDSELECT
RETURN 1'''

idx = text.find('@KOJO_HATED_NINSIN_K1')
assert idx != -1
next_at = text.find('\n@', idx + 10)
text = text[:idx] + tmpl_ninsin + '\n\n' + text[next_at:]

text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(tpl_file, 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Template KOJO_HATED_NINSIN updated!')
