# -*- coding: utf-8 -*-
import glob

files = glob.glob('ERB/CHAR/CHAR_69_*新設.ERB')
print('Found files:', files)
assert len(files) == 1
target_path = files[0]

with open('scratch/apply_hajime_assi_block1.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for l in lines:
    if 'with open(\'ERB/CHAR/' in l:
        mode = "'r'" if "'r'" in l else "'w'"
        if mode == "'w'":
            new_lines.append(f"with open(target_path, 'w', encoding='cp932', newline='\\r\\n') as f:\n")
        else:
            new_lines.append(f"import glob; target_path = glob.glob('ERB/CHAR/CHAR_69_*新設.ERB')[0]\nwith open(target_path, 'r', encoding='cp932') as f:\n")
    else:
        new_lines.append(l)

with open('scratch/apply_hajime_assi_block1.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print('Updated apply_hajime_assi_block1.py with glob target_path!')
