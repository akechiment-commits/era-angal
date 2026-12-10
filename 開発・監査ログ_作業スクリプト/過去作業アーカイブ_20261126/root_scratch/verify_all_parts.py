# -*- coding: utf-8 -*-
import re

files = [
    'scratch/part1_hotori_utf8.txt',
    'scratch/part2_hotori_utf8.txt',
    'scratch/part3a_hotori_utf8.txt',
    'scratch/part3b_hotori_utf8.txt',
    'scratch/part4_5_hotori_utf8.txt',
    'scratch/part6_hotori_utf8.txt'
]

full_text = ''
for fpath in files:
    with open(fpath, 'r', encoding='utf-8') as f:
        full_text += f.read() + '\n'

log = []
log.append('=== 1. CP932 Encoding Check ===')
try:
    encoded = full_text.encode('cp932')
    log.append('SUCCESS: All text can be encoded to CP932 cleanly.')
except UnicodeEncodeError as e:
    log.append(f'ERROR: CP932 encode error: {e}')

log.append('=== 2. Prohibited Characters Check ===')
prohibited = ['\u2014', '\u2665', '~']
for p in prohibited:
    cnt = full_text.count(p)
    if cnt > 0:
        log.append(f'WARNING: Prohibited char {repr(p)} found {cnt} times.')
    else:
        log.append(f'OK: Prohibited char {repr(p)} not found.')

log.append('=== 3. Syntax Balance Check ===')
lines = full_text.splitlines()
if_count = 0
endif_count = 0
select_count = 0
endselect_count = 0

for idx, line in enumerate(lines):
    l = line.strip()
    if l.startswith('IF ') or l.startswith('IF\t'):
        if_count += 1
    elif l == 'ENDIF':
        endif_count += 1
    elif l.startswith('SELECTCASE ') or l.startswith('SELECTCASE\t'):
        select_count += 1
    elif l == 'ENDSELECT':
        endselect_count += 1

log.append(f'IF: {if_count}, ENDIF: {endif_count} -> Diff: {if_count - endif_count}')
log.append(f'SELECTCASE: {select_count}, ENDSELECT: {endselect_count} -> Diff: {select_count - endselect_count}')

log.append('=== 4. Check Against CHAR_71 Dialogues (Plagiarism Check) ===')
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932', errors='replace') as f:
    text71 = f.read()

pats71 = set(re.findall(r'PRINTFORMW 「(.*?)」', text71))
pats70 = set(re.findall(r'PRINTFORMW 「(.*?)」', full_text))

exact_matches = pats71.intersection(pats70)
# Ignore very short or empty
exact_matches = [m for m in exact_matches if len(m) > 5]
log.append(f'Exact matching dialogues between CHAR_71 and CHAR_70: {len(exact_matches)}')
for m in exact_matches:
    log.append(f'  Match: {m}')

log.append('=== 5. Check Viewpoint Guidelines ===')
assert 'KOJO_PUSH_OVER_70' in full_text
log.append('KOJO_PUSH_OVER_70 present.')

assert 'SIF CFLAG:2 <= -100' in full_text
log.append('Faint hated guard present.')

log.append(f'Total lines: {len(lines)}')
log.append(f'Total dialogues: {len(pats70)}')

with open('scratch/verify_result.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(log))
print('Verification completed. Check scratch/verify_result.txt')
