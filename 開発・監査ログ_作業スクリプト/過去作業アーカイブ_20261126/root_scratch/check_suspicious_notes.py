# -*- coding: utf-8 -*-
import glob, os, sys

files = glob.glob('ERB/CHAR/*_新設.ERB') + ['ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB']

suspicious = ['エネミー', 'TODO', 'FIXME', '要確認', '未実装', '想定']
for s in suspicious:
    hit_files = []
    for f in files:
        with open(f, 'rb') as fp:
            raw = fp.read().decode('cp932', errors='replace')
        if s in raw:
            hit_files.append(os.path.basename(f))
    print(f'Pattern "{s}": {len(hit_files)} files')
    if hit_files and len(hit_files) <= 5:
        print('   ', hit_files)
