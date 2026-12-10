# -*- coding: utf-8 -*-
import os

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB'):
            p = os.path.join(root, f)
            with open(p, 'rb') as fp:
                txt = fp.read()
                if b'TEQUIP:58' in txt:
                    lines = txt.splitlines()
                    for i, l in enumerate(lines):
                        if b'TEQUIP:58' in l:
                            try:
                                decoded = l.decode('cp932')
                            except:
                                decoded = str(l)
                            print(f"{p}:{i+1}: {decoded.strip()}")
