# -*- coding: utf-8 -*-
import glob, os

for f in sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB')):
    base = os.path.basename(f)
    parts = base.split('_')
    cid = parts[1]
    if cid in ['68', '69', '70', '71', '72']:
        print(f'CHAR_{cid}: {parts[2]}')
