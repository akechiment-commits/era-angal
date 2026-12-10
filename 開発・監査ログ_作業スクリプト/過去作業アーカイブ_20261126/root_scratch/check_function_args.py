import glob, re, os

# 1. KOJO_CASINO_SACRIFICE
# Callers: CASINO_UNDERGROUND_裏カジノ.ERB
# Let's inspect all CALLs to KOJO_CASINO_SACRIFICE
casino_calls = []
with open('ERB/CASINO_UNDERGROUND_裏カジノ.ERB', 'r', encoding='cp932') as f:
    for idx, l in enumerate(f):
        if 'KOJO_CASINO_SACRIFICE' in l:
            casino_calls.append((idx+1, l.strip()))
print('Casino calls:')
for c in casino_calls:
    print(' ', c)

# 2. KOJO_FAINT
# Callers: AFTERTRA_調教後処理.ERB, etc.
faint_calls = []
for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB') and 'KOUJO' not in root and 'CHAR' not in root:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='cp932', errors='ignore') as fp:
                for idx, l in enumerate(fp):
                    if 'KOJO_FAINT' in l and ('CALL' in l or 'JUMP' in l):
                        faint_calls.append((f, idx+1, l.strip()))
print('Faint calls:')
for c in faint_calls:
    print(' ', c)

# 3. KOJO_DECK_BATTLE
deck_calls = []
with open('ERB/DECK_BATTLE_校内定期戦.ERB', 'r', encoding='cp932') as f:
    for idx, l in enumerate(f):
        if 'KOJO_DECK_BATTLE' in l:
            deck_calls.append((idx+1, l.strip()))
print('Deck battle calls:')
for c in deck_calls:
    print(' ', c)
