# -*- coding: utf-8 -*-
import sys

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'rb') as f:
    text = f.read().decode('cp932')

for i, l in enumerate(text.splitlines(), 1):
    if '未実装' in l or '想定' in l:
        print(f'{i}: {l.strip()[:80]}')
