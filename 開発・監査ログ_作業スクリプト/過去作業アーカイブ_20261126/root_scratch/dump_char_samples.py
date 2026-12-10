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
    
    # Save to a scratch text file for detailed inspection
    with open(f'scratch/sample_k{cno:02d}.txt', 'w', encoding='utf-8') as out:
        for cid in [0, 4, 23, 31, 66, 67, 68, 78, 79, 191, 192, 193]:
            m_case = re.search(rf'CASE\s+{cid}\b.*?(?=\n\s*CASE\s+|\n\s*ENDSELECT)', block, re.DOTALL)
            if m_case:
                case_txt = m_case.group(0)
                out.write(f"=== CASE {cid} ===\n")
                out.write(case_txt + "\n\n")

print("Dumped samples for all chars to scratch/sample_kXX.txt")
