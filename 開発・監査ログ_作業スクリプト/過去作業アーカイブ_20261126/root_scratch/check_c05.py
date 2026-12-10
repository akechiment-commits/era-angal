# -*- coding: utf-8 -*-
from check_all_new_scene_return0 import issues

c05_issues = [iss for iss in issues if 'CHAR_05' in iss[0]]
for f, fn, lno, txt in c05_issues:
    print(f'{fn} (line {lno}): {txt}')
