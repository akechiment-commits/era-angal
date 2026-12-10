import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

# Let's inspect sections from start to end
# We want to check:
# 1. KOJO_CASINO_SACRIFICE_K1 (casino sacrifice)
# 2. SELF_KOJO_K1 branches
# 3. KOJO_FAINT_K1
# 4. KOJO_CLUB_K1
# 5. Passive mode / Reverse mode
# 6. KOJO_PUSH_OVER_1
# 7. KOJO_MESSAGE_PLAYERCHANGE_1
# 8. KOJO_MESSAGE_PALAMCNG_1, KOJO_MESSAGE_MARKCNG_1
# 9. KOJO_EVENT_COM_1, KOJO_TRAIN_MESSAGE_K1, COUNTER_KOJO_K1, LOOK_VIDEO_KOJO_K1
# 10. KOJO_LUNCH_K1, MAEKOJO_LUNCH_EXERCISE_K1, KOJO_LUNCH_EXERCISE_K1
# 11. KOJO_USERCOM_1_0, DATE_DATE_K1, COSTUME_SHOW_K1, COSTUME_PLAY_SHOW_K1, KOJO_TEQUIP_ABLE_K1
# 12. KOJO_PRE_OPENING_STORY_M1, KOJO_POST_OPENING_STORY_M1
# 13. KOJO_MESSAGE_COM_MASTER_1, KOJO_MESSAGE_COM_ASSI_1
# 14. KOJO_DECK_BATTLE_K1
# 15. CHAR_UNAWARE_VIRGIN_1, TRAIN_MESSAGE_UNAWARE_VIRGIN_1
# 16. COM310_K1
# 17. KOJO_HATED_*
# 18. KOJO_ASSI_COM_K0

lines = text.splitlines()

# Let's see what comments exist in the template itself about unreachable or deprecated sections!
for idx, l in enumerate(lines):
    if any(k in l for k in ['到達不能', '未実装', '廃止', '使用しない', '旧仕様', '未使用', '奇跡', '互換', '不要']):
        print(f'{idx+1}: {l}')
