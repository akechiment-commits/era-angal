# -*- coding: utf-8 -*-
with open('CSV/Tequip.csv', 'r', encoding='cp932') as f:
    lines = f.readlines()

for l in lines:
    l_str = l.strip()
    if any(k in l_str for k in ['92', '58', '54', '57', '78', '風呂', '野外']):
        print(repr(l_str))
