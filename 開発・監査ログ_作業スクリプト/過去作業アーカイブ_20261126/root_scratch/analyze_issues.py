# -*- coding: utf-8 -*-
import glob, re

# Count occurrences per file
from check_all_new_scene_return0 import issues

file_counts = {}
for f, fn, lno, txt in issues:
    f_base = f.split('\\')[-1]
    file_counts[f_base] = file_counts.get(f_base, 0) + 1

print(f'Files with RETURN 0 in new scene functions ({len(file_counts)} files):')
for fb, cnt in sorted(file_counts.items(), key=lambda x: x[1], reverse=True):
    print(f'  {fb}: {cnt}')
