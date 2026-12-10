# -*- coding: utf-8 -*-
with open('tools/era_angal_work/misc/CHAR_67_日滝ましろ_設定.txt', 'rb') as f:
    raw = f.read()

for enc in ['utf-8', 'cp932', 'euc-jp', 'shift_jis']:
    try:
        t = raw.decode(enc)
        print(f"Decoded with {enc}: first 100 chars ->")
        print(t[:100])
        print("-" * 40)
    except Exception as e:
        print(f"Failed with {enc}: {e}")
