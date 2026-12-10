# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932') as fp:
    lines = fp.readlines()

for i in range(100, 200):
    print(f'{i+1:4d}: {lines[i]}', end='')
