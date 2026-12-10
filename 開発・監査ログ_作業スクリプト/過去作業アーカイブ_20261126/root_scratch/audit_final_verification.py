# -*- coding: utf-8 -*-
import glob
import re

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

errors = []
char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))
template_files = sorted(glob.glob('ERB/KOUJO/*TEMPLATE*.ERB'))

assert len(char_files) == 72, f'Expected 72 char files, found {len(char_files)}'

for fp in char_files + template_files:
    # 1. Encoding & CRLF check
    with open(fp, 'rb') as f:
        raw = f.read()
    
    # Check CRLF
    bare_lf = raw.count(b'\n') - raw.count(b'\r\n')
    if bare_lf > 0:
        errors.append(f'{fp}: {bare_lf} bare LF found')
    
    # Check CP932
    try:
        text = raw.decode('cp932')
    except Exception as e:
        errors.append(f'{fp}: CP932 decode error: {e}')
        continue
    
    # 2. Syntax check in KOJO_ASSI_COM
    assi_idx = text.find('@KOJO_ASSI_COM_')
    if assi_idx == -1:
        errors.append(f'{fp}: @KOJO_ASSI_COM_ not found')
        continue
    
    next_func = text.find('\n@', assi_idx + 1)
    if next_func == -1:
        next_func = len(text)
    
    assi_body = text[assi_idx:next_func]
    
    # Check SELECTCASE / ENDSELECT
    sc_cnt = len(re.findall(r'\bSELECTCASE\b', assi_body))
    es_cnt = len(re.findall(r'\bENDSELECT\b', assi_body))
    if sc_cnt != es_cnt:
        errors.append(f'{fp}: SELECTCASE({sc_cnt}) != ENDSELECT({es_cnt})')
    
    # Check IF / ENDIF
    if_cnt = len(re.findall(r'^\s*IF\b', assi_body, re.MULTILINE))
    endif_cnt = len(re.findall(r'^\s*ENDIF\b', assi_body, re.MULTILINE))
    if if_cnt != endif_cnt:
        errors.append(f'{fp}: IF({if_cnt}) != ENDIF({endif_cnt})')

    # Check CASE count (should be 157)
    cases = set(map(int, re.findall(r'\tCASE (\d+)\b', assi_body)))
    if len(cases) != 157:
        errors.append(f'{fp}: case count is {len(cases)}, expected 157')
    
    # Check CASE 23 & CASE 195 headers
    m23 = re.search(r'\tCASE 23\b[^\r\n]*\r?\n\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる', assi_body)
    if not m23:
        errors.append(f'{fp}: CASE 23 header mismatch')
    m195 = re.search(r'\tCASE 195\b[^\r\n]*\r?\n\t\t; ※【コマンド】助手がキャラの上に跨がって挿入する', assi_body)
    if not m195:
        errors.append(f'{fp}: CASE 195 header mismatch')

    # Extract char number
    m_no = re.search(r'CHAR_(\d+)_', fp)
    if m_no:
        cno = int(m_no.group(1))
        if cno in written_chars:
            # Check for empty PRINTFORMW in written characters
            empty_prints = re.findall(r'PRINTFORMW\s*「\s*」', assi_body)
            if empty_prints:
                errors.append(f'K{cno:02d}: found {len(empty_prints)} empty PRINTFORMW')

print('=== AUDIT RESULTS ===')
print(f'Total files checked: {len(char_files) + len(template_files)}')
print(f'Total errors: {len(errors)}')
if errors:
    for e in errors[:20]:
        print('ERROR:', e)
else:
    print('ALL 74 FILES PASSED VERIFICATION!')
