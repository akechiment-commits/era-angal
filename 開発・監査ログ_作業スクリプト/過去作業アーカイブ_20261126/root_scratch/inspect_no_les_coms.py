# -*- coding: utf-8 -*-
import glob, os

files = [
    'COMF181.ERB', 'COMF182.ERB', 'COMF183.ERB', 'COMF184.ERB', 'COMF190.ERB',
    'COMF198.ERB', 'COMF199.ERB', 'COMF204.ERB',
    'COMF280.ERB', 'COMF281.ERB', 'COMF282.ERB', 'COMF283.ERB', 'COMF284.ERB',
    'COMF323.ERB', 'COMF325.ERB', 'COMF371.ERB', 'COMF390.ERB', 'COMF391.ERB',
    'COMF393.ERB', 'COMF399.ERB', 'COMF7.ERB', 'COMF70.ERB', 'COMF74.ERB',
    'COMF78.ERB', 'COMF79.ERB', 'COMF82.ERB', 'COMF83.ERB'
]

for fname in files:
    p = os.path.join('ERB', 'COMF', fname)
    if not os.path.exists(p):
        continue
    with open(p, 'rb') as f:
        lines = f.readlines()
    com_name = ""
    for l in lines[:30]:
        if l.strip().startswith(b'PRINTL ') or l.strip().startswith(b'STR:0 = '):
            try:
                com_name = l.decode('cp932').strip()
                break
            except:
                pass
    print(f"{fname:12s} -> {com_name}")
