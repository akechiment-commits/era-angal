# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
cnt = 0; files = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    t = open(f, 'rb').read().decode('cp932', errors='replace')
    if '@KOJO_HATED_REFUSAL_K' in t:
        cnt += 1; files.append(os.path.basename(f))
print('files with REFUSAL def:', cnt)
tpl = [f for f in files if 'TEMPLATE' in f]
print('template among them:', tpl)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    t = open(f, 'rb').read().decode('cp932', errors='replace')
    for l in t.replace('\r\n', '\n').split('\n'):
        if l.startswith('@PRINT_BAR'):
            print('PRINT_BAR def:', os.path.basename(f), '|', l[:50]); break
