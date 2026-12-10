# -*- coding: utf-8 -*-
import glob, os

files = [
    'COMF78.ERB', 'COMF79.ERB', 'COMF82.ERB', 'COMF83.ERB', 'COMF190.ERB',
    'COMF198.ERB', 'COMF199.ERB', 'COMF204.ERB',
    'COMF280.ERB', 'COMF281.ERB', 'COMF282.ERB', 'COMF283.ERB', 'COMF284.ERB',
    'COMF323.ERB', 'COMF325.ERB', 'COMF391.ERB', 'COMF399.ERB', 'COMF70.ERB', 'COMF74.ERB'
]

for fname in files:
    p = os.path.join('ERB', 'COMF', fname)
    if not os.path.exists(p):
        continue
    with open(p, 'rb') as f:
        lines = f.readlines()
    com_name = ""
    for l in lines[:40]:
        stripped = l.strip()
        if stripped.startswith(b'PRINTL ') or stripped.startswith(b'STR:0 = '):
            com_name = stripped.decode('cp932', errors='replace')
            break
        elif stripped.startswith(b'@COM'):
            com_name = stripped.decode('cp932', errors='replace')
    print(f"{fname:12s} -> {repr(com_name)}")
