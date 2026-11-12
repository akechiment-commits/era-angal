# -*- coding: utf-8 -*-
import re

fp = 'ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB'
with open(fp, 'r', encoding='cp932') as f:
    text = f.read()

# Replace function definitions
text = re.sub(r'^@([A-Z0-9_]+)_K1\b', r'@\1_K66', text, flags=re.MULTILINE)
text = re.sub(r'^@([A-Z0-9_]+)_1\b', r'@\1_66', text, flags=re.MULTILINE)
text = text.replace('@KOJO_ASSI_COM_K0', '@KOJO_ASSI_COM_K66')

# Check functions
funcs = re.findall(r'^@([A-Z0-9_]+)', text, re.MULTILINE)
remaining_k1 = [f for f in funcs if f.endswith('_K1') or f.endswith('_1') or f.endswith('_K0')]
assert len(remaining_k1) == 0, f'Remaining dummy IDs: {remaining_k1}'

lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
with open(fp, 'wb') as f:
    f.write('\r\n'.join(lines).encode('cp932'))

print(f'Successfully renamed {len(funcs)} functions to ID 66.')
