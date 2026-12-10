# -*- coding: utf-8 -*-
import os, re

pattern = re.compile(rb'TEQUIP(:[A-Za-z0-9_:]*)?\s*:\s*(58|78|92)\s*=')

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB'):
            p = os.path.join(root, f)
            with open(p, 'rb') as fp:
                txt = fp.read()
                m = pattern.findall(txt)
                if m:
                    for i, l in enumerate(txt.splitlines()):
                        if pattern.search(l):
                            print(f"{p}:{i+1}: {l.strip()}")
