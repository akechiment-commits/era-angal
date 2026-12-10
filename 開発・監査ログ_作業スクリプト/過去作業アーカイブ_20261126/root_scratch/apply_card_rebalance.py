import os, sys

fpath = 'ERB/EVENT_BOARD_イベントボード周回.ERB'
print('Target file:', fpath)

with open(fpath, 'rb') as fp:
    raw = fp.read()

text = raw.decode('cp932')
assert '\r\n' in text, 'File does not use CRLF'

old_block_1 = """\t;カード収集ボーナス。カード戦力（×35）＋所持種数ボーナス（×150）
\tLOCAL:1 += CFLAG:Z:303 * 35
\tLOCAL:1 += CFLAG:Z:304 * 35
\tLOCAL:1 += CFLAG:Z:305 * 35
\tLOCAL:1 += (CFLAG:Z:306 / 2) * 35
\tLOCAL:1 += CFLAG:Z:308 * 150"""

new_block_1 = """\t;カード収集ボーナス：基礎補正＋種数自乗シナジー（少数では控えめ、たくさん集めるほど加速度的に効果を発揮）
\tLOCAL:4 = CFLAG:Z:303 + CFLAG:Z:304 + CFLAG:Z:305 + CFLAG:Z:306 / 2
\tLOCAL:5 = CFLAG:Z:308
\tLOCAL:1 += LOCAL:4 * (100 + LOCAL:5 * LOCAL:5) / 100 + LOCAL:5 * LOCAL:5 * 10"""

old_block_2 = """\t;カードボーナス（カード戦力×35＋所持種数ボーナス×150）
\tLOCAL:3 = (CFLAG:Z:303 + CFLAG:Z:304 + CFLAG:Z:305 + CFLAG:Z:306 / 2) * 35 + CFLAG:Z:308 * 150"""

new_block_2 = """\t;カードボーナス：基礎補正＋種数自乗シナジー（少数では控えめ、たくさん集めるほど加速度的に効果を発揮）
\tLOCAL:4 = CFLAG:Z:303 + CFLAG:Z:304 + CFLAG:Z:305 + CFLAG:Z:306 / 2
\tLOCAL:5 = CFLAG:Z:308
\tLOCAL:3 = LOCAL:4 * (100 + LOCAL:5 * LOCAL:5) / 100 + LOCAL:5 * LOCAL:5 * 10"""

for name, ob, nb in [('Block 1', old_block_1, new_block_1),
                      ('Block 2', old_block_2, new_block_2)]:
    ob_crlf = ob.replace('\n', '\r\n')
    nb_crlf = nb.replace('\n', '\r\n')
    if ob_crlf not in text:
        print(f'ERROR: {name} not found in text!')
        sys.exit(1)
    cnt = text.count(ob_crlf)
    print(f'{name}: found {cnt} occurrence(s).')
    assert cnt == 1, f'{name}: expected exactly 1 occurrence'
    text = text.replace(ob_crlf, nb_crlf)

# Also update the header descriptions in EVENT_BOARD_SHOW_SCORE
lines = text.split('\r\n')
header_changed = 0
for idx in range(len(lines)):
    if 'カード重視）' in lines[idx] and idx > 4300:
        lines[idx] = lines[idx].replace('カード重視）', 'カード収集シナジー）')
        header_changed += 1

print(f'Header lines updated: {header_changed}')
text = '\r\n'.join(lines)

with open(fpath, 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Successfully applied card rebalance to', fpath)
