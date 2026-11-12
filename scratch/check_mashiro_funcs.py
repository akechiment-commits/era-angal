# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

import re
funcs = re.findall(r'(@[A-Z0-9_]+)', text)
print(f"Total function definitions in CHAR_67_新設: {len(funcs)}")
for fn in funcs:
    if not fn.endswith('67'):
        print("  Non-67 function:", fn)
