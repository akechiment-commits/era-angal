# -*- coding: utf-8 -*-
import os

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB'):
            p = os.path.join(root, f)
            with open(p, 'rb') as fp:
                content = fp.read()
                if b'TEQUIP:92' in content or b'TEQUIP:58' in content:
                    print(p)
