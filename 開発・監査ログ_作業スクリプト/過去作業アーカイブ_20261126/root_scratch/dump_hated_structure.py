# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

cur_func = None
for i, line in enumerate(lines):
    if line.startswith('@'):
        fn = line.split()[0].rstrip(',')
        if 'KOJO_HATED' in fn or fn in ['@KOJO_NOCONSENT_UNDRESS_K67', '@KOJO_MEMORY_ERASE_K67']:
            cur_func = fn
            print(f"\n=== {cur_func} (line {i}) ===")
        else:
            cur_func = None
    elif cur_func:
        if line.strip().startswith('CASE ') or line.strip().startswith('IF ') or line.strip().startswith(';---') or line.strip() == 'PRINTFORMW 「」':
            print(f"  {line.strip()}")
