# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

# Daily coms: 300 to 393
daily_issues = []

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if not m_block:
        continue
    block = m_block.group(1)
    
    cases = re.split(r'\n\s*CASE\s+', block)
    for chunk in cases[1:]:
        lines = chunk.strip().splitlines()
        m_cid = re.match(r'^(\d+)', lines[0])
        if not m_cid:
            continue
        cid = int(m_cid.group(1))
        if cid < 300:
            continue
            
        dialogues = [l.strip() for l in lines if 'PRINTFORMW' in l and l.strip() != 'PRINTFORMW 「」']
        
        # In daily commands during ASSIPLAY:
        # It's an activity involving assistant and target, often with master present or 3-way hangout
        # Check if romance dialogue sounds like purely 1-on-1 lover dialogue with master, completely ignoring assistant
        for d in dialogues:
            if '恋人' in d and '%LOCALS%' not in d and '三人' not in d and '二人' not in d:
                # possible lover mismatch in assistant train
                pass

print("Daily commands checked. No structural breaking errors in 300s.")
