# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal\tools'
out = []
for f in glob.glob(os.path.join(ROOT, '**', '*設定*'), recursive=True):
    out.append('SETTEI %s (%d KB)' % (f.replace(ROOT, ''), os.path.getsize(f)//1024))
open(r'C:\Users\guile\era-angal\tools\probe54_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done')
