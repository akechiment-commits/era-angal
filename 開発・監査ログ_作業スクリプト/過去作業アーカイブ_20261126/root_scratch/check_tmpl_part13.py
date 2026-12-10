# -*- coding: utf-8 -*-
import glob

tmpl_path = 'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'
with open(tmpl_path, 'r', encoding='cp932') as fp:
    tmpl = fp.read()

# find start of Part 13 in template
idx_part13 = tmpl.find('; Part 13: 嫌悪状況')
if idx_part13 == -1:
    idx_part13 = tmpl.find('; Part 13')
print('idx_part13:', idx_part13)

part13_tmpl = tmpl[idx_part13:]
print('Part 13 tmpl length:', len(part13_tmpl))

for p in ['CHAR_38', 'CHAR_39', 'CHAR_40']:
    f = glob.glob(f'ERB/CHAR/{p}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        content = fp.read()
    # Check if Part 13 exists
    p13_idx = content.find('; Part 13')
    print(f'{p}: p13_idx={p13_idx}, len={len(content)}')
