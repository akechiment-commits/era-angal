# -*- coding: utf-8 -*-
import glob, re

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs = [
    'KOJO_HATED_DAMAGE',
    'KOJO_HATED_FEAR',
    'KOJO_HATED_DISLIKE',
    'KOJO_HATED_URINATION',
    'KOJO_HATED_ANAL_EJACULATION',
    'KOJO_HATED_EQUIP',
    'KOJO_HATED_RESISTANCE',
    'KOJO_HATED_TRAIN_START',
    'KOJO_HATED_TRAIN_END'
]

for fn in funcs:
    found = f'@{fn}_K70' in text
    print(f'@{fn}_K70:', 'FOUND' if found else 'NOT FOUND')
