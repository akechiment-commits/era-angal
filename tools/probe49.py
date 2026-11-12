# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'YU-SYS_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if l.strip().startswith('@NEXT_PLAY_EVENTTRAIN'):
        out.append('===== @NEXT_PLAY_EVENTTRAIN :%d' % (i+1))
        for x in ls[i:i+50]: out.append(x)
        break
for i, l in enumerate(ls):
    s = l.strip()
    if 'NEXTCOM' in s and ('=' in s) and not s.startswith(';'):
        out.append('ASSIGN :%d | %s' % (i+1, s[:95]))
open(r'C:\Users\guile\era-angal\tools\probe49_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
