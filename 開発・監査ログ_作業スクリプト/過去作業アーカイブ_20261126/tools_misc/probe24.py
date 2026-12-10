# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
def ctx(f, i, before, after, tag):
    out.append('--- %s (%s:%d)' % (tag, os.path.basename(f), i+1))
    for x in ls_global[max(0, i-before):i+after]: out.append(x)
ls_global = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    base = os.path.basename(f)
    ls_global = rd(f); cur = ''
    for i, l in enumerate(ls_global):
        if l.startswith('@'): cur = l.strip()[:38]
        for name in ('CHAR_EJAC_', 'CHAR_EJAC_IN_', 'CHAR_EJAC_MOUTH_', 'CHAR_FUTA_EJAC_', 'CHAR_MILK_', 'CHAR_VIRGIN_', 'CHAR_UNAWARE_VIRGIN_', 'CHAR_ORGASM_'):
            if ('TRYCALLFORM ' + name) in l or ('TRYCCALLFORM ' + name) in l or ('CALLFORM ' + name) in l:
                ctx(f, i, 4, 3, name + ' @' + cur)
        if l.startswith('@ORGASM_PROCESS'):
            out.append('===== @ORGASM_PROCESS (%s:%d)' % (base, i+1))
        if l.startswith('@COUNTER_KOJO'):
            out.append('===== @COUNTER_KOJO (%s:%d)' % (base, i+1))
            for x in ls_global[i:i+14]: out.append(x)
        if l.startswith('@KOJO_TAIKI'):
            out.append('===== %s (%s:%d)' % (l.strip()[:30], base, i+1))
            for x in ls_global[i:i+12]: out.append(x)
        if 'CHAR_MORNING_GREETING_' in l and 'CALL' in l:
            ctx(f, i, 8, 3, 'MORNING_GREETING site @' + cur)
        if 'CHAR_REST_' in l and 'CALL' in l:
            ctx(f, i, 10, 3, 'REST site @' + cur)
        if l.startswith('@LUNCH_EXERCISE_0'):
            out.append('===== @LUNCH_EXERCISE_0 (%s:%d)' % (base, i+1))
            for x in ls_global[i:i+20]: out.append(x)
        if l.startswith('@KOJO_EVENT_COM_1'):
            out.append('===== @KOJO_EVENT_COM_1 sample (%s:%d)' % (base, i+1))
            for x in ls_global[i:i+12]: out.append(x)
        if l.startswith('@KOJO_USERCOM'):
            out.append('===== %s (%s:%d)' % (l.strip()[:34], base, i+1))
            for x in ls_global[i:i+10]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe24_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('lines:', len(out))
