# -*- coding: utf-8 -*-
import re

with open('ERB/CHAR/CHAR_70_神無月ほとり_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

matches = [m.group(0) for m in re.finditer(r'PRINTFORM[LW]\s+[「\"][　\s]*[」\"]', text)]
print('Matches count:', len(matches))
for m in matches:
    print('Empty dialog line:', repr(m))
