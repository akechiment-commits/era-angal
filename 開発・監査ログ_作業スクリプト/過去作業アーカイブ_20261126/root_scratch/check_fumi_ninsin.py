# -*- coding: utf-8 -*-
import sys

def check_file(fpath):
    print(f"=== {fpath} ===")
    with open(fpath, 'rb') as f:
        text = f.read().decode('cp932', errors='replace')
    for idx, l in enumerate(text.splitlines(), 1):
        if 'NINSIN' in l or 'PREGNAN' in l or '懐妊' in l or '妊娠' in l:
            print(f"  {idx}: {l.strip()[:80]}")

check_file('ERB/CHAR/CHAR_68_深鳥ふみ.ERB')
check_file('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB')
