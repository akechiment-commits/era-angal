# -*- coding: utf-8 -*-
import glob
import sys
sys.stdout.reconfigure(encoding='utf-8')

all_erb = glob.glob('ERB/**/*.ERB', recursive=True)
assi_files = []
for f in all_erb:
    with open(f, 'r', encoding='cp932', errors='ignore') as fp:
        content = fp.read()
    if '@KOJO_ASSI_COM' in content:
        assi_files.append(f)

print(f'Total files with @KOJO_ASSI_COM in ERB: {len(assi_files)}')
for f in assi_files:
    print(' ', f)
