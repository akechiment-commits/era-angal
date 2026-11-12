# -*- coding: utf-8 -*-
import glob
import re

p = glob.glob('ERB/CHAR/CHAR_69_*新設.ERB')[0]
print('Auditing:', p)

with open(p, 'rb') as f:
    raw = f.read()

# 1. CP932 & CRLF
try:
    text = raw.decode('cp932')
    print('CP932 decode: OK')
except Exception as e:
    print('CP932 decode: FAIL', e)

if b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b''):
    print('CRLF check: OK')
else:
    print('CRLF check: FAIL (found naked LF)')

lines = text.splitlines()
print('Total lines:', len(lines))

# 2. Blank check
blanks = [i+1 for i, l in enumerate(lines) if 'PRINTFORMW 「」' in l or 'PRINTFORML 「」' in l]
print('Remaining blanks:', len(blanks))
assert len(blanks) == 0, f'Found blanks at {blanks[:10]}'

# 3. IF/ENDIF, SELECTCASE/ENDSELECT
if_count = 0
endif_count = 0
sel_count = 0
endsel_count = 0

for i, l in enumerate(lines):
    # コメント行を除外
    s = l.strip()
    if s.startswith(';'):
        continue
    # セミコロンより前を取得
    code = s.split(';')[0].strip()
    tokens = code.split()
    if not tokens:
        continue
    op = tokens[0].upper()
    if op == 'IF':
        if_count += 1
    elif op == 'ENDIF':
        endif_count += 1
    elif op == 'SELECTCASE':
        sel_count += 1
    elif op == 'ENDSELECT':
        endsel_count += 1

print(f'IF: {if_count}, ENDIF: {endif_count}')
assert if_count == endif_count, f'IF mismatch: {if_count} vs {endif_count}'

print(f'SELECTCASE: {sel_count}, ENDSELECT: {endsel_count}')
assert sel_count == endsel_count, f'SELECTCASE mismatch: {sel_count} vs {endsel_count}'

# 4. 一人称・他キャラ口調チェック
# 「私」「あたし」「うち」「ボク」「俺」
# 「〜ッス」「〜っち」「〜やねん」「〜やで」
bad_keywords = ['私', 'あたし', 'うち', 'ボク', '俺', 'ッス', '〜っち', 'やねん', 'やで', 'せやな', 'せや']
found_bad = []
for i, l in enumerate(lines):
    s = l.strip()
    if s.startswith(';'):
        continue
    for kw in bad_keywords:
        # 台詞内のチェック
        if 'PRINTFORMW' in s or 'PRINTFORML' in s:
            if kw in s:
                # 「私」が「わたし」以外の漢字として使われていないか
                found_bad.append((i+1, kw, s))

print('Bad keywords in dialogs:', len(found_bad))
for ln, kw, s in found_bad[:10]:
    print(f'  L{ln}: [{kw}] {s}')

# 5. 着衣系の禁止語チェック（COM360〜367、381）
in_assi = False
cur_case = None
bad_clothing_words = ['服の上から', '下着をずらし', '服を着たまま', '服のまま', '制服のまま', '〜なんて', '〜されるなんて', 'されるなんて', '組み敷かれる']
clothing_bads = []

for i, l in enumerate(lines):
    s = l.strip()
    if l.startswith('@KOJO_ASSI_COM_K69'):
        in_assi = True
    elif l.startswith('@KOJO_HATED_REFUSAL_K69'):
        in_assi = False
    
    if in_assi and s.startswith('CASE '):
        cmd_num = int(s.split()[1].split(';')[0])
        cur_case = cmd_num
    
    if in_assi and cur_case in [360, 361, 362, 363, 364, 365, 366, 367, 381]:
        if 'PRINTFORMW' in s or 'PRINTFORML' in s:
            for cw in bad_clothing_words:
                if cw in s:
                    clothing_bads.append((i+1, cur_case, cw, s))

print('Clothing prohibited words:', len(clothing_bads))
for ln, cc, cw, s in clothing_bads:
    print(f'  L{ln} (CASE {cc}): [{cw}] {s}')

# 6. 関数の冒頭の早期 RETURN 0 のチェック
func_early_returns = []
for i, l in enumerate(lines):
    if l.startswith('@'):
        fn = l.strip().split()[0]
        # 次の非コメント行をチェック
        for k in range(i+1, min(i+10, len(lines))):
            next_l = lines[k].strip()
            if next_l.startswith(';'):
                continue
            if next_l == 'RETURN 0':
                func_early_returns.append((i+1, fn, k+1))
            break

print('Functions with early RETURN 0:', len(func_early_returns))
for ln, fn, rln in func_early_returns:
    print(f'  L{ln}: {fn} (RETURN 0 at L{rln})')

print('=== AUDIT COMPLETE ===')
