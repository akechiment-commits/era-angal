# -*- coding: utf-8 -*-
from check_all_new_scene_return0 import issues

print(f'Total issues: {len(issues)}')
for f, fn, lno, txt in issues:
    f_base = f.split('\\')[-1]
    print(f'{f_base:25s} [{fn:20s}] line {lno:5d}: {txt}')
