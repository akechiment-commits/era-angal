# -*- coding: utf-8 -*-
import glob
import re

def verify_file(filepath, is_template=False):
    print(f"=== Verifying {filepath} ===")
    with open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    # 1. Encoding check (CP932)
    try:
        text = raw_bytes.decode('cp932')
        print("Encoding: CP932 valid OK")
    except Exception as e:
        print(f"Encoding Error: {e}")
        return False

    # 2. CRLF check
    lines = text.splitlines(keepends=True)
    non_crlf = [i+1 for i, l in enumerate(lines) if not l.endswith('\r\n')]
    if non_crlf:
        print(f"CRLF warning: {len(non_crlf)} lines do not end with CRLF (e.g. line {non_crlf[0]})")
    else:
        print("CRLF check: 100% OK")

    # 3. Extract KOJO_ASSI_COM
    m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', text, re.DOTALL)
    if not m:
        print("Error: KOJO_ASSI_COM block not found!")
        return False
    assi_text = m.group(0)
    assi_lines = assi_text.splitlines()

    # 4. Check CASE headers
    cases = []
    missing_names = []
    for idx, line in enumerate(assi_lines):
        m_case = re.match(r'^\s*CASE\s+(\d+)(.*)$', line)
        if m_case:
            cid = int(m_case.group(1))
            after_semi = m_case.group(2).strip().lstrip(';\t ')
            cases.append(cid)
            if not after_semi:
                missing_names.append((cid, idx+1, line))
    
    print(f"CASE count: {len(cases)} (Expected 157)")
    if missing_names:
        print(f"Error: {len(missing_names)} CASEs missing command name: {missing_names}")
    else:
        print("CASE names check: 100% OK (0 missing)")

    # 5. Syntax balance (IF, ELSEIF, ELSE, ENDIF, SELECTCASE, ENDSELECT)
    if_count = len(re.findall(r'^\s*IF\b', assi_text, re.MULTILINE))
    elseif_count = len(re.findall(r'^\s*ELSEIF\b', assi_text, re.MULTILINE))
    else_count = len(re.findall(r'^\s*ELSE\b', assi_text, re.MULTILINE))
    endif_count = len(re.findall(r'^\s*ENDIF\b', assi_text, re.MULTILINE))
    sc_count = len(re.findall(r'^\s*SELECTCASE\b', assi_text, re.MULTILINE))
    ends_count = len(re.findall(r'^\s*ENDSELECT\b', assi_text, re.MULTILINE))

    print(f"Syntax in KOJO_ASSI_COM: IF={if_count}, ELSEIF={elseif_count}, ELSE={else_count}, ENDIF={endif_count}, SELECTCASE={sc_count}, ENDSELECT={ends_count}")
    if if_count != endif_count:
        print(f"Syntax Error: IF ({if_count}) != ENDIF ({endif_count})")
    if sc_count != ends_count:
        print(f"Syntax Error: SELECTCASE ({sc_count}) != ENDSELECT ({ends_count})")

    # 6. Empty slots 「」
    empty_slots = len(re.findall(r'「」', assi_text))
    print(f"Empty slot count: {empty_slots}")
    if is_template:
        expected = 157 * 6
        if empty_slots == expected:
            print(f"Template slots: 100% OK ({empty_slots}/{expected})")
        else:
            print(f"Template slots mismatch: {empty_slots} != {expected}")
    else:
        if empty_slots == 0:
            print("K67 slots: 100% OK (0 empty slots)")
        else:
            print(f"Warning: K67 has {empty_slots} empty slots!")

    return True

tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
verify_file(tmpl_file, is_template=True)

k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
verify_file(k67_file, is_template=False)
