# -*- coding: utf-8 -*-
import re

with open('ERB/CHAR/CHAR_70_神無月ほとり_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

# Check for banned patterns
banned_patterns = [
    r'衣服越し',
    r'服の上から',
    r'抱きすくめられ',
    r'押し倒され',
    r'挿入され',
    r'触られながら',
    r'見つめられ',
    r'〜ッス', # Note: wave dash check
]

for pat in banned_patterns:
    found = re.findall(pat, text)
    if found:
        print(f'Pattern "{pat}" found {len(found)} times')
    else:
        print(f'Pattern "{pat}": 0 (Clean)')
