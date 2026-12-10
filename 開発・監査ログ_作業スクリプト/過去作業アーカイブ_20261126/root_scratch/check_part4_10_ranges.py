# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

# Let's inspect function ranges between KOJO_FAINT_K67 and COM310_K67
targets = [
    '@KOJO_FAINT_K67',
    '@KOJO_CLUB_K67',
    '@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K67',
    '@KOJO_TAIKI_K67',
    '@KOJO_PUSH_OVER_67',
    '@KOJO_EVENT_COM_67',
    '@KOJO_TRAIN_MESSAGE_K67',
    '@COUNTER_KOJO_K67',
    '@LOOK_VIDEO_KOJO_K67',
    '@KOJO_LUNCH_K67',
    '@KOJO_LUNCH_EXERCISE_K67',
    '@DATE_DATE_K67',
    '@COSTUME_SHOW_K67',
    '@COSTUME_PLAY_SHOW_K67',
    '@KOJO_DECK_BATTLE_K67',
    '@CHAR_UNAWARE_VIRGIN_67',
    '@COM310_K67',
    '@KOJO_HATED_COM_K67'
]

for idx, l in enumerate(lines, 1):
    for t in targets:
        if l.startswith(t):
            print(f"{idx}: {l.strip()[:60]}")
            break
