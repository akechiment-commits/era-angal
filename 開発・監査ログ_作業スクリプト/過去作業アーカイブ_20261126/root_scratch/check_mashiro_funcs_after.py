# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

import re
funcs = re.findall(r'(@[A-Z0-9_]+)', text)
k1_funcs = [fn for fn in funcs if fn.endswith('K1') or fn.endswith('_1') or fn.endswith('K0')]
print("Remaining K1/1/K0 functions:", k1_funcs)
