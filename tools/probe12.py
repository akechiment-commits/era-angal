# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
def grab(prefix, fname, span, tag):
    f = glob.glob(os.path.join(ROOT, 'ERB', '**', prefix + '*.ERB'), recursive=True)[0]
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith(fname):
            out.append('===== %s (%s:%d) =====' % (tag, os.path.basename(f), i + 1))
            for x in ls[i:i + span]: out.append(x)
            return
    out.append('NOT FOUND: ' + tag)
grab('COMORDER_', '@COM_ORDER_FAILURE_GROUND', 42, 'FAILURE_GROUND')
grab('EVENT_K_', '@KOJO_MESSAGE_PALAMCNG', 30, 'PALAMCNG dispatcher')
grab('EVENT_K_', '@SELF_KOJO', 60, 'SELF_KOJO dispatcher (case labels)')
grab('COMMON_', '@PUSH_OVER', 30, 'PUSH_OVER head')
open(os.path.join(ROOT, 'tools', 'probe12_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
