# -*- coding: utf-8 -*-
import glob, re

files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB')
print(f'Total files: {len(files)}')

# Check for any RETURN 0 inside the 18 hated functions across all files
hated_funcs = [
    'KOJO_HATED_TRAIN_START',
    'KOJO_HATED_TRAIN_END',
    'KOJO_HATED_REFUSAL',
    'KOJO_HATED_RESISTANCE',
    'KOJO_HATED_COMMAND_FAIL',
    'KOJO_HATED_DISLIKE',
    'KOJO_HATED_ORGASM',
    'KOJO_HATED_URINATION',
    'KOJO_HATED_EJACULATION',
    'KOJO_HATED_ANAL_EJACULATION',
    'KOJO_HATED_EVENTCOM',
    'KOJO_HATED_FAINT',
    'KOJO_HATED_DAMAGE',
    'KOJO_HATED_FEAR',
    'KOJO_HATED_SELF',
    'KOJO_HATED_EQUIP',
    'KOJO_HATED_UNDRESS',
    'KOJO_NOCONSENT_UNDRESS',
]

issues = []
for f in files:
    with open(f, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    cur_fn = None
    for line_idx, line in enumerate(lines, 1):
        if line.strip().startswith('@'):
            cur_fn = line.strip().split()[0].lstrip('@')
        # Check inside hated functions
        if cur_fn and any(hf in cur_fn for hf in hated_funcs):
            # Check for RETURN 0 (excluding comments)
            stripped = line.strip()
            if not stripped.startswith(';') and re.match(r'^RETURN\s+0\b', stripped):
                issues.append((f, cur_fn, line_idx, stripped))

print(f'Total issues found in hated functions: {len(issues)}')
for iss in issues[:20]:
    print(iss)
