# -*- coding: utf-8 -*-
import glob, re

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    content = fp.read()

# 1. Update KOJO_HATED_COM_K70 to include CASE 311
case_311 = '''	CASE 311	; 甘い言葉
; 口頭系。好意的な囁きへの拒絶
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……虫唾が走るッス。そんな歯の浮くような台詞、あんたに言われても寒気がするだけッスよ」
		ELSEIF A == 1
			PRINTFORMW 「……耳元で囁かないでほしいッス。鳥肌が立って仕方ないんスけど」
		ELSE
			PRINTFORMW 「……はぁ、白々しいッスね。あんたの言葉なんて一言も信じる気はないッスよ」
		ENDIF
	CASEELSE'''

assert 'CASE 311' not in content
assert '\tCASEELSE' in content or 'CASEELSE' in content
content = re.sub(r'(\tCASEELSE|CASEELSE)', case_311, content, count=1)

# 2. Update KOJO_HATED_SHOOT_K70
new_shoot = '''@KOJO_HATED_SHOOT_K70
; 射精
IF TFLAG:10
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ！ 最悪……っ！ こんな屈辱……絶対に忘れないッスからね……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ……！ あんたなんかにこんな……消えてなくなりたいッスよ……っ！」
	ELSE
		PRINTFORMW 「……はぁ……っ、信じらんない……。あんたの気配が残るだけでも吐き気がするッス……」
	ENDIF
ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ！ 中に……出すなッス……！ 汚らわしい……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ……！ 最低ッス……！ 全部……吐き出したい……っ！」
	ELSE
		PRINTFORMW 「あんたの子なんて……絶対に産まないッスからね……っ！」
	ENDIF
ELSEIF TFLAG:703 == 4
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、胸に……っ！ 気色悪いッス……最低……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ！ 汚いモノ飛ばさないでほしいッス……っ！ 早くどっか行って……！」
	ELSE
		PRINTFORMW 「……うぅ……っ、ベタベタして最悪ッス……。今すぐ洗い流したいッスよ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ！ 汚い……っ、こっちに飛ばさないでほしいッス……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ……！ 満足したなら離れてほしいッス。顔も見たくないんで……」
	ELSE
		PRINTFORMW 「……はぁ、ホントうんざりッスね。無駄に汚されてたまったもんじゃないッスよ」
	ENDIF
ENDIF
RETURN 1'''

idx_s = content.find('@KOJO_HATED_SHOOT_K70')
assert idx_s != -1
next_s = content.find('\n@', idx_s + 10)
content = content[:idx_s] + new_shoot + '\n\n' + content[next_s:]

# 3. Update KOJO_HATED_ORGASM_K70
new_org = '''@KOJO_HATED_ORGASM_K70
; 絶頂時
IF V
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、あ……っ！ うそ……っ、なんで……あんたなんかに……イカなきゃいけないんスか……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ……！ こんなの……認めないッス……！ 身体が勝手に……っ、悔しい……っ！」
	ELSE
		PRINTFORMW 「……はぁっ……く……っ！ あんたに屈したわけじゃないッス……！ 勘違いしないでほしいッスね……っ！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、あ……っ！ く……っ！ 身体が……勝手に震えて……っ、やだ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ、嫌だ……っ！ 止まらない……っ！ なんで……なんでこんな……っ！」
	ELSE
		PRINTFORMW 「……っ、あ……っ！ あんたの思い通りになんて……なりたくないのに……っ！」
	ENDIF
ENDIF
RETURN 1'''

idx_o = content.find('@KOJO_HATED_ORGASM_K70')
assert idx_o != -1
next_o = content.find('\n@', idx_o + 10)
content = content[:idx_o] + new_org + '\n\n' + content[next_o:]

# 4. Update single-line funcs
single_replacements = [
    ('KOJO_HATED_LEAVE_K70', '''@KOJO_HATED_LEAVE_K70
; パートナー解除
A = RAND:3
IF A == 0
	PRINTFORMW 「……やっと解放ッスね。二度と関わらないでほしいッス」
ELSEIF A == 1
	PRINTFORMW 「……せいせいしたッス。あんたの顔を見ずに済むなら、何よりッスね」
ELSE
	PRINTFORMW 「……はぁ、どっと疲れたッス……。部屋に戻って泥のように眠るッスよ」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_APPOINT_K70', '''@KOJO_HATED_APPOINT_K70
; パートナー指名
A = RAND:3
IF A == 0
	PRINTFORMW 「……あたしッスか？ 本気で嫌がらせッスね……」
ELSEIF A == 1
	PRINTFORMW 「……お断りしたいんスけど。あんたと居ても体力が削られるだけッスよ」
ELSE
	PRINTFORMW 「……はぁ、最悪ッス。なんであたしなんスか……他に誰か居るっしょ……」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_REST_K70', '''@KOJO_HATED_REST_K70
; 休憩時
A = RAND:3
IF A == 0
	PRINTFORMW 「……休憩？ 結構ッス。あたしは一人にしてほしいッスね」
ELSEIF A == 1
	PRINTFORMW 「……あんたが隣に居たら休めるわけないっしょ。どっか行ってほしいッス」
ELSE
	PRINTFORMW 「……はぁ、やっと静かになるッスか。無駄な体力使わせないでほしいッスよ」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_TAIKI_K70', '''@KOJO_HATED_TAIKI_K70
; 待機時
A = RAND:3
IF A == 0
	PRINTFORMW 「……溜息しか出ないッス。早くここから出たいッス……」
ELSEIF A == 1
	PRINTFORMW 「……ボーッとしてるわけじゃないッス。あんたの顔を見ないようにしてるだけッスよ」
ELSE
	PRINTFORMW 「……はぁ、無駄な時間ッスね。部屋で寝てた方が億倍有意義ッスよ」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_COUNTER_K70', '''@KOJO_HATED_COUNTER_K70
; カウンター
A = RAND:3
IF A == 0
	PRINTFORMW 「……触るなッス！ 近寄らないでって言ってるっしょ！」
ELSEIF A == 1
	PRINTFORMW 「……ッ、馴れ馴れしいんスよ！ 手ぇ引っ込めてほしいッスね！」
ELSE
	PRINTFORMW 「……無駄な体力使わせないでほしいッス。さっさと離れるッスよ！」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_SELF_K70', '''@KOJO_HATED_SELF_K70
; SELF時
A = RAND:3
IF A == 0
	PRINTFORMW 「……見てんじゃねぇッス！ 最低……っ、あっち行ってほしいッス！」
ELSEIF A == 1
	PRINTFORMW 「……っ……！ 覗かないでほしいッス！ どこまであたしを侮辱すれば気が済むんスか！」
ELSE
	PRINTFORMW 「……消えて……ッ！ あんたに見られるくらいなら、死んだ方がマシッスよ……っ！」
ENDIF
RETURN 1'''),
    ('KOJO_HATED_CMDFAIL_K70', '''@KOJO_HATED_CMDFAIL_K70
; コマンド実行失敗
A = RAND:3
IF A == 0
	PRINTFORMW 「……やってらんないッス。あんたの思い通りになんて、なるわけないっしょ」
ELSEIF A == 1
	PRINTFORMW 「……無駄なことして疲れないんスか？ こっちに従う気なんてゼロッスよ」
ELSE
	PRINTFORMW 「……失敗してやんの。あんたに振り回されるのもご免なんで、諦めてほしいッスね」
ENDIF
RETURN 1'''),
]

for fn_name, new_code in single_replacements:
    idx = content.find(f'@{fn_name}')
    assert idx != -1, f'{fn_name} not found'
    next_at = content.find('\n@', idx + 10)
    content = content[:idx] + new_code + '\n\n' + content[next_at:]

content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(fpath, 'wb') as fp:
    fp.write(content.encode('cp932'))

print('Successfully upgraded all remaining branches for Hotori (CHAR_70)!')
