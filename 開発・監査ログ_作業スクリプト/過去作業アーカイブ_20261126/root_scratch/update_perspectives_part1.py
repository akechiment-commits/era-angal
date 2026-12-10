# -*- coding: utf-8 -*-
import glob
import re

# 1. Update K03 CASE 23 in KOJO_ASSI_COM
k03_fp = glob.glob('ERB/CHAR/CHAR_03_*新設.ERB')[0]
with open(k03_fp, 'r', encoding='cp932') as f:
    k03_text = f.read()

assi_idx = k03_text.find('@KOJO_ASSI_COM_K3')
before_assi = k03_text[:assi_idx]
assi_body = k03_text[assi_idx:]

k03_c23_new = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぇぇっ!? き、急に押し倒すなんて、わたしびっくりしちゃいます……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あわわ……そんなに強い力で抱きつかれたら、身動きが取れませんよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちょ、ちょっと待ってください……っ、心の準備がまだできてなくて……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……♪ そんなに必死に求められると、わたし全部受け入れたくなっちゃいます……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「えへへ、強引な%LOCALS%もすっごく情熱的で……胸がキュンキュンしちゃいます……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ、ぎゅーって組み伏せられたまま……二人で熱い海に溺れちゃいましょうね……♪」
\t\t\tENDIF
\t\tENDIF"""

c23_pattern = re.compile(r'(\tCASE 23\b.*?)(?=\n\tCASE |\n\tENDSELECT|\Z)', re.DOTALL)
assi_body, count = c23_pattern.subn(k03_c23_new, assi_body, count=1)
assert count == 1, f'K03 replacement count={count}'

full_k03 = before_assi + assi_body
lines = full_k03.replace('\r\n', '\n').replace('\r', '\n').split('\n')
with open(k03_fp, 'wb') as f:
    f.write('\r\n'.join(lines).encode('cp932'))

# 2. Update K04 CASE 195 (remove RETURN 0 and provide full branches)
k04_fp = glob.glob('ERB/CHAR/CHAR_04_*新設.ERB')[0]
with open(k04_fp, 'r', encoding='cp932') as f:
    k04_text = f.read()

k04_195_new = """\tCASE 195\t;騎乗位する
\t\t; ※【コマンド】助手がキャラの上に跨がって挿入する
\t\t; ※【キャラ受け】助手が上に跨がり動く側（キャラは下で支えて受ける側）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「お、おろろ……。上に、乗ってくる……。あたし、下で、受け止めなきゃ……。ドキドキする……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あたし、下から支えます……。重くないです、大丈夫です……！ でも、顔が近くて、恥ずかしいよぉ……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ゆ、ゆっくり動いてほしいです……。あたし、下から見上げると、息が止まりそう……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん……っ♪ 上で、動かれてるの、あたし、中で、感じちゃう……。もっと、腰、落として……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「もっと、激しく、乗って……っ。あたし、乗られるの、好き……。奥まで、届いちゃってるよぉ……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふあぁ……っ♪ %LOCALS%が、上で乱れてるの……すっごく綺麗……。あたしも、下から、支えるね……っ♪」
\t\t\tENDIF
\t\tENDIF"""

c195_pattern = re.compile(r'(\tCASE 195\b.*?)(?=\n\tCASE |\n\tENDSELECT|\Z)', re.DOTALL)
k04_text, count = c195_pattern.subn(k04_195_new, k04_text, count=1)
assert count == 1, f'K04 replacement count={count}'

lines = k04_text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
with open(k04_fp, 'wb') as f:
    f.write('\r\n'.join(lines).encode('cp932'))

# 3. Update K39 and K40 CASE 195 perspective wording
for no, old_str, new_str in [
    (39, '上から見ると、こんなに近いんだね。目が合うと照れるなぁ', '下から見上げると、こんなに近いんだね。目が合うと照れるなぁ'),
    (40, '上から見ると、こんなに近いんだな。目が合うと照れるよ', '下から見上げると、こんなに近いんだな。目が合うと照れるよ')
]:
    fp = glob.glob(f'ERB/CHAR/CHAR_{no:02d}_*新設.ERB')[0]
    with open(fp, 'r', encoding='cp932') as f:
        t = f.read()
    assert old_str in t, f'String not found in K{no}'
    t = t.replace(old_str, new_str)
    lines = t.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    with open(fp, 'wb') as f:
        f.write('\r\n'.join(lines).encode('cp932'))

print('Step 1-3 complete successfully')
