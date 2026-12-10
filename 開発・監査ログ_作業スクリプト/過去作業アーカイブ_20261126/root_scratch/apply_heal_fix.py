import glob, os, sys

fpath = [p for p in glob.glob('ERB/SYSTEM_*.ERB') if 'AUTO' not in p and 'DEBUG' not in p][0]
print('Target file:', fpath)

with open(fpath, 'rb') as fp:
    raw = fp.read()

text = raw.decode('cp932')
assert '\r\n' in text, 'File does not use CRLF'

old_block = """\t;回復処理
\t;料理技能で回復量増加
\tIF A < 1000000
\t\tA = A * (100 + ABL:COUNT:90 * 3) / 100
\tELSE
\t\tA = A / 100 * (100 + ABL:COUNT:90 * 3)
\tENDIF
\tIF B < 1000000
\t\tB = B * (100 + ABL:COUNT:90 * 3) / 100
\tELSE
\t\tB = B / 100 * (100 + ABL:COUNT:90 * 3)
\tENDIF"""

new_block = """\t;回復処理
\t;料理技能で回復量増加（女の子のみ適用、上限Lv10相当で最大+30%までに制限し、主人公および高技能時の全回復インフレを防止）
\tIF COUNT != MASTER
\t\tLOCAL:96 = LIMIT(ABL:COUNT:90, 0, 10) * 3
\t\tIF A < 1000000
\t\t\tA = A * (100 + LOCAL:96) / 100
\t\tELSE
\t\t\tA = A / 100 * (100 + LOCAL:96)
\t\tENDIF
\t\tIF B < 1000000
\t\t\tB = B * (100 + LOCAL:96) / 100
\t\tELSE
\t\t\tB = B / 100 * (100 + LOCAL:96)
\t\tENDIF
\tENDIF"""

old_block_crlf = old_block.replace('\n', '\r\n')
new_block_crlf = new_block.replace('\n', '\r\n')

if old_block_crlf not in text:
    print('ERROR: old_block_crlf not found in text!')
    sys.exit(1)

count = text.count(old_block_crlf)
print(f'Found {count} occurrence(s).')
assert count == 1, 'Expected exactly 1 occurrence'

text = text.replace(old_block_crlf, new_block_crlf)

with open(fpath, 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Successfully applied fix to', fpath)
