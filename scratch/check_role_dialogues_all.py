# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

target_cids = [4, 23, 66, 67, 68, 78, 79, 191, 192, 193, 194, 195, 203, 204, 205]
written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

report_lines = []

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if not m_block:
        continue
    block = m_block.group(1)
    
    char_report = [f"=== K{cno:02d} ==="]
    
    for cid in target_cids:
        m_case = re.search(rf'CASE\s+{cid}\b.*?(?=\n\s*CASE\s+|\n\s*ENDSELECT)', block, re.DOTALL)
        if not m_case:
            char_report.append(f"  CASE {cid:3d}: NOT FOUND")
            continue
        case_txt = m_case.group(0)
        # extract all PRINTFORMW / PRINTFORML lines
        dialogues = [l.strip() for l in case_txt.splitlines() if 'PRINTFORMW' in l or 'PRINTFORML' in l]
        # remove PRINTFORMW 「 and 」
        clean_d = [re.sub(r'PRINTFORMW\s*「|」', '', d) for d in dialogues if d != 'PRINTFORMW 「」']
        char_report.append(f"  CASE {cid:3d} ({len(clean_d)} lines):")
        for d in clean_d[:3]: # first 3 lines
            char_report.append(f"    - {d}")
            
    report_lines.extend(char_report)

with open('scratch/role_inspection_all_chars.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(report_lines))

print(f"Wrote inspection report to scratch/role_inspection_all_chars.txt ({len(report_lines)} lines).")
