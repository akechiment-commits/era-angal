# -*- coding: utf-8 -*-
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/CHAR/CHAR_02_北川ゆき_新設.ERB', 'r', encoding='cp932', errors='ignore') as f:
    content = f.read()

m = re.search(r'(@KOJO_ASSI_COM_K2.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
block = m.group(1)

case_chunks = re.split(r'\n\s*CASE\s+', block)

for chunk in case_chunks[1:]:
    lines = chunk.strip().splitlines()
    first_line = lines[0]
    m_cid = re.match(r'^(\d+)(.*)', first_line)
    if not m_cid:
        continue
    cid = int(m_cid.group(1))
    cname = m_cid.group(2).strip().lstrip(';\t ')
    
    dialogues = [re.sub(r'^\s*PRINTFORMW\s*「|」\s*$', '', l) 
                 for l in lines if 'PRINTFORMW' in l and l.strip() != 'PRINTFORMW 「」']
    
    # Check if dialogue seems completely unrelated to command
    # Print cases around 60-70
    if 60 <= cid <= 70:
        print(f"CASE {cid:3d} ({cname}):")
        for d in dialogues[:2]:
            print(f"   {repr(d)}")
