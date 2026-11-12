# -*- coding: utf-8 -*-
import glob, re

files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB')

# Functions in modern new-scene template
new_scene_funcs = [
    'KOJO_CASINO_SACRIFICE',
    'KOJO_CLUB',
    'KOJO_TAIKI',
    'KOJO_COUNTER',
    'COUNTER_KOJO',
    'LOOK_VIDEO_KOJO',
    'KOJO_LUNCH',
    'KOJO_LUNCH_EXERCISE',
    'DATE_DATE',
    'COSTUME_SHOW',
    'COSTUME_PLAY_SHOW',
    'KOJO_DECK_BATTLE',
    'KOJO_CARD_EXCHANGE',
    'KOJO_CARD_PRESENT',
    'KOJO_CLOTHES_DISPLAY',
    'KOJO_GROWTH_EVENT',
    'KOJO_MEMORY',
    'KOJO_RING',
]

issues = []
for f in files:
    with open(f, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    cur_fn = None
    for line_idx, line in enumerate(lines, 1):
        if line.strip().startswith('@'):
            cur_fn = line.strip().split()[0].lstrip('@')
        if cur_fn and any(ns in cur_fn for ns in new_scene_funcs):
            stripped = line.strip()
            # Check for RETURN 0 (ignoring comments)
            if not stripped.startswith(';') and re.match(r'^RETURN\s+0\b', stripped):
                issues.append((f, cur_fn, line_idx, stripped))

print(f'Total issues found in new scene functions: {len(issues)}')
for iss in issues[:30]:
    print(iss)
