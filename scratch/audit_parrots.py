# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

parrot_patterns = [
    r'互いに.*?弄り合',
    r'二人で.*?弄り合',
    r'二人でお互い',
    r'お互いに.*?なんて',
    r'女の子同士で.*?なんて',
    r'されるなんて.*?そんな',
    r'するなんて.*?そんな',
    r'こんなこと.*?するなんて',
    r'こんなこと.*?されるなんて',
    r'機械的'
]

parrot_findings = []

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
        
        for l in lines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if not m_pr:
                continue
            d = m_pr.group(1).strip()
            if not d:
                continue
            for pat in parrot_patterns:
                if re.search(pat, d):
                    parrot_findings.append((cno, cid, pat, d))
                    break

print(f"Total parrot/repetitive lines found: {len(parrot_findings)}")
for pf in parrot_findings[:30]:
    print(f"K{pf[0]:02d} | CASE {pf[1]:3d} | pat={pf[2]} -> {repr(pf[3][:60])}")
