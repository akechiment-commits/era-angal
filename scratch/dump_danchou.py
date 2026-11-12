# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

in_func = None
with open('scratch/danchou_inspect.txt', 'w', encoding='utf-8') as out:
    for i, line in enumerate(lines):
        if line.startswith('@'):
            in_func = line.split()[0].rstrip(',')
        if not line.strip().startswith(';'):
            if '団長' in line:
                out.write(f"[{in_func}:{i+1}] {line.strip()}\n")

print("Wrote danchou_inspect.txt")
