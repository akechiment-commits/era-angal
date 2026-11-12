# -*- coding: utf-8 -*-
import glob, re

search_terms = [
    'KOJO_CLUB',
    'KOJO_TAIKI',
    'COUNTER_KOJO',
    'LOOK_VIDEO_KOJO',
    'KOJO_LUNCH',
    'DATE_DATE',
    'KOJO_DECK_BATTLE',
    'KOJO_HATED_',
]

erb_files = [f for f in glob.glob('ERB/**/*.ERB', recursive=True) if 'CHAR' not in f and 'KOUJO' not in f]

for term in search_terms:
    print(f'=== Calls to {term} ===')
    for f in erb_files:
        with open(f, 'r', encoding='cp932', errors='replace') as fp:
            lines = fp.readlines()
        for i, line in enumerate(lines, 1):
            if term in line and not line.strip().startswith(';'):
                print(f'{f}:{i}: {line.strip()[:80]}')
