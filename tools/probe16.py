# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'ERB', 'LOCATION_EVENT_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if l.startswith('@ENCOUNTER_SCENE'):
        out.append('===== @ENCOUNTER_SCENE (%d) =====' % (i+1))
        for x in ls[i:i+115]: out.append(x)
        break
open(os.path.join(ROOT, 'tools', 'probe16_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
