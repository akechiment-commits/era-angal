# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))
print(f'Target char files count: {len(char_files)}')

for fpath in char_files:
    with open(fpath, 'r', encoding='cp932') as f:
        content = f.read()
    m_func = re.search(r'@KOJO_ASSI_COM_K\d+', content)
    func_name = m_func.group(0) if m_func else 'NOT_FOUND'
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if m_block:
        block = m_block.group(1)
        cases = re.findall(r'CASE\s+(\d+)', block)
        empty = len(re.findall(r'「」', block))
        if len(cases) != 157:
            print(f'{fpath}: func={func_name}, cases={len(cases)}, empty={empty}')
    else:
        print(f'{fpath}: NO ASSI_COM BLOCK')

print('All 72 files checked.')
