# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cno in [38, 39, 40]:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    block = m_block.group(1)
    
    cases = re.split(r'\n\s*CASE\s+', block)
    empty_cases = []
    for chunk in cases[1:]:
        lines = chunk.strip().splitlines()
        m_cid = re.match(r'^(\d+)', lines[0])
        if not m_cid:
            continue
        cid = int(m_cid.group(1))
        empty_cnt = chunk.count('「」')
        if empty_cnt > 0:
            empty_cases.append((cid, empty_cnt))
            
    print(f"K{cno:02d}: empty cases = {empty_cases}")
