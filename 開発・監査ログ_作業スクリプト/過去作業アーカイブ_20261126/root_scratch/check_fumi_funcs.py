# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

import re
funcs = re.findall(r'(@[A-Z0-9_]+)', text)
print(f"Total function definitions in CHAR_68_新設: {len(funcs)}")
for fn in funcs[:30]:
    print(" ", fn)
