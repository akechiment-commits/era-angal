# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cno in [1, 2, 3, 4, 38, 39, 40, 68, 69, 70, 71]:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if not m_block:
        continue
    block = m_block.group(1)
    
    # inspect sample cases: Case 0, Case 4, Case 31, Case 66, Case 67, Case 68, Case 78, Case 79
    print(f"=== K{cno:02d} Sample Inspection ===")
    for cid in [0, 4, 23, 31, 66, 67, 68, 78, 79]:
        m_case = re.search(rf'CASE\s+{cid}\b.*?(?=\n\s*CASE\s+|\n\s*ENDSELECT)', block, re.DOTALL)
        if m_case:
            case_txt = m_case.group(0)
            dialogues = [l.strip() for l in case_txt.splitlines() if 'PRINTFORMW' in l][:2]
            print(f"  CASE {cid:2d}: {dialogues}")
