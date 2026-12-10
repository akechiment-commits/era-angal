# -*- coding: utf-8 -*-
import glob
import subprocess

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))
print(f'Staging {len(char_files)} files...')

for fpath in char_files:
    subprocess.run(['git', 'add', fpath.replace('\\', '/')], check=True)

print('All 72 files staged successfully.')
