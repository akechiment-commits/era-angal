# -*- coding: utf-8 -*-
with open('ERB/TRACHECK_調教チェック.ERB', 'rb') as f:
    lines = f.readlines()

for i in range(1440, 1550):
    try:
        print(f"{i+1}: {lines[i].decode('cp932').rstrip()}")
    except:
        print(f"{i+1}: {lines[i]}")
