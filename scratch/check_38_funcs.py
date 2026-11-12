# -*- coding: utf-8 -*-
import glob

fpath = glob.glob('ERB/CHAR/CHAR_38_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    content = fp.read()

# Check what functions exist in CHAR_38
import re
funcs = re.findall(r'(?m)^@([A-Za-z0-9_]+)', content)
print('Total functions in CHAR_38:', len(funcs))
print('Functions list:')
for fn in funcs:
    print(' ', fn)
