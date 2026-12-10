# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_03_小野ちよ_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'CASE 23\b', text)]
print(f"CASE 23 matches count: {len(matches)}")
for idx in matches:
    print(f"Match at pos {idx}:")
    print(text[idx-20:idx+80])
