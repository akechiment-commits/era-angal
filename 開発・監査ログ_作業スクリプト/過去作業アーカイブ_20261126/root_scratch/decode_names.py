# -*- coding: utf-8 -*-
import unicodedata

def get_text(p):
    with open(p, 'rb') as f:
        lines = f.readlines()
    for l in lines:
        if l.startswith(b'@COM') and not l.startswith(b'@COM_ABLE') and not l.startswith(b'@COM_ORDER'):
            # その直後数行
            idx = lines.index(l)
            for k in range(idx, min(len(lines), idx+10)):
                line_k = lines[k].strip()
                if line_k.startswith(b'PRINTL ') or line_k.startswith(b'STR:0 = '):
                    s = line_k.split(b' ', 1)[1].split(b'=')[-1].strip().decode('cp932', errors='replace')
                    return f"{os.path.basename(p)}: {s}"
    return f"{os.path.basename(p)}: (none)"

import os
for f in ['COMF78.ERB', 'COMF79.ERB', 'COMF82.ERB', 'COMF83.ERB', 'COMF190.ERB', 'COMF198.ERB', 'COMF199.ERB', 'COMF204.ERB', 'COMF280.ERB', 'COMF323.ERB', 'COMF325.ERB', 'COMF399.ERB']:
    print(get_text(os.path.join('ERB/COMF', f)))
