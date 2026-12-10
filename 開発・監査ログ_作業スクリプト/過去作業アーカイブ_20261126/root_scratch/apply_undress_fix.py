# -*- coding: utf-8 -*-
import glob

fpath = [f for f in glob.glob('ERB/CHAR/CHAR_69*') if '新設' in f or 'V' in f][0]

with open(fpath, 'rb') as f:
    raw = f.read()

text = raw.decode('cp932')

start_marker = '@KOJO_HATED_UNDRESS_K69'
end_marker = '@KOJO_HATED_CMDFAIL_K69'

start_idx = text.find(start_marker)
end_idx = text.find(end_marker)

assert start_idx != -1 and end_idx != -1

new_undress_block = '''@KOJO_HATED_UNDRESS_K69
; ▼状況: 嫌悪状態で服を脱がされた時。
; ◆書き方: 服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（服を脱がされた時）
; CFLAG:1299==0 が人生初回。表示後に呼び出し側で 1 になる。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……脱がさないで！ じろじろ見ないでほしいよ……っ！」
\tELSEIF A == 1
\t\tPRINTFORMW 「やめて……っ！ 剥ぎ取らないで！ 恥辱でどうにかなりそうだよ……っ」
\tELSE
\t\tPRINTFORMW 「勝手に肌を晒させないで……！ 汚らわしい視線を向けないでほしいよ」
\tENDIF
ELSE
\t; 2回目以降
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……また脱がすの？ 何度わたしの尊厳を踏みにじれば気が済むの……っ」
\tELSEIF A == 1
\t\tPRINTFORMW 「やめて……っ。何度肌を晒されたって、あなたに心を許すことなんて絶対にないよ」
\tELSE
\t\tPRINTFORMW 「……冷たい風が肌に染みるたび、あなたへの軽蔑が深まるだけだよ」
\tENDIF
ENDIF
RETURN 1


@KOJO_NOCONSENT_UNDRESS_K69
; ▼状況: 通常状態で、合意を得ずに服を脱がされた時。
; ◆書き方: 合意を得ずに服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 合意なしの脱衣（[850]で合意値に届かず脱がせた時）
; 通常の脱衣口上より先に呼ばれる。CFLAG:1299==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……勝手に服を剥ぐなんて、正気なの!? 触らないで……っ！」
\tELSEIF A == 1
\t\tPRINTFORMW 「何をするの……っ！ 無理やり肌を暴くなんて、許されると思っているの!?」
\tELSE
\t\tPRINTFORMW 「乱暴に脱がさないで……っ！ 礼節も持たない獣と同じだよ、あなたは……！」
\tENDIF
ELSE
\t; 2回目以降
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……また勝手に脱がすの？ 嫌がっているのが、本当に分からないのかな……」
\tELSEIF A == 1
\t\tPRINTFORMW 「やめて……っ。脱ぐなら自分で脱ぐから、無理やり手を出さないでほしいよ」
\tELSE
\t\tPRINTFORMW 「……ため息しか出ないよ。人の心を無視して肌を暴いて、何が楽しいの？」
\tENDIF
ENDIF
RETURN 1


'''

new_text = text[:start_idx] + new_undress_block + text[end_idx:]

new_bytes = new_text.encode('cp932')
new_bytes_crlf = new_bytes.replace(b'\r\n', b'\n').replace(b'\r', b'\n').replace(b'\n', b'\r\n')

with open(fpath, 'wb') as f:
    f.write(new_bytes_crlf)

print('Successfully applied 2nd-time undress branches!')
