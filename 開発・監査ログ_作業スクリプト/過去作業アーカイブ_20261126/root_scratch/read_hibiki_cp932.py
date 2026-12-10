# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932') as fp:
    lines = fp.readlines()

with open('scratch/hibiki_sample_lines.txt', 'w', encoding='utf-8') as out:
    for i in range(100, 150):
        out.write(f'{i+1:4d}: {lines[i]}')

print('Done')
