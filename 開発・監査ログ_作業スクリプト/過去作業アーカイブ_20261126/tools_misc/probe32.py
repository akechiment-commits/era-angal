# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', 'COMF391.ERB')):
    ls = rd(f)
    out.append('===== COMF391 head =====')
    for x in ls[:30]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', 'AUTO_TRAIN_*.ERB')):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@AUTO_TRAIN_EVENTCOMEND'):
            out.append('===== @AUTO_TRAIN_EVENTCOMEND (%s:%d) =====' % (os.path.basename(f), i+1))
            for x in ls[i:i+45]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_ETC_*.ERB')):
    ls = rd(f)
    out.append('===== EVENT_ETC 160-205 =====')
    for x in ls[159:205]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', 'USERCOM_*.ERB')):
    ls = rd(f)
    for i, l in enumerate(ls):
        if 'TFLAG:600 = 4' in l or 'TFLAG:600 = 7' in l:
            out.append('===== USERCOM site (%d) %s =====' % (i+1, l.strip()))
            for x in ls[max(0,i-14):i+2]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe32_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
