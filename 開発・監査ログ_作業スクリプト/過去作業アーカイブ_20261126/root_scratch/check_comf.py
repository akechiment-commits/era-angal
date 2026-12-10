# -*- coding: utf-8 -*-
import glob
import os

files = ['ERB/COMF/COMF64.ERB', 'ERB/COMF/COMF87.ERB', 'ERB/COMF/COMF88.ERB']
for fpath in files:
    if os.path.exists(fpath):
        with open(fpath, 'r', encoding='cp932', errors='replace') as f:
            first_lines = [f.readline().strip() for _ in range(10)]
        print(fpath)
        for l in first_lines:
            if 'COM_NAME' in l or 'PRINT' in l or 'TSTR' in l or ';' in l:
                print('  ', repr(l))
