# -*- coding: utf-8 -*-
import os, re

pattern = re.compile(rb'TEQUIP(:[A-Za-z0-9_:]*)?\s*:\s*92\s*=')
pattern2 = re.compile(rb'TEQUIP(:[A-Za-z0-9_:]*)?\[92\]\s*=')

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB'):
            p = os.path.join(root, f)
            with open(p, 'rb') as fp:
                txt = fp.read()
                if b'92' in txt and b'TEQUIP' in txt:
                    for i, l in enumerate(txt.splitlines()):
                        if b'92' in l and b'TEQUIP' in l and b'=' in l and not b'==' in l:
                            print(f"{p}:{i+1}: {l}")
