import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

lines = text.splitlines()

def inspect_func(fname):
    start = None
    end = None
    for idx, l in enumerate(lines):
        if l.startswith(f'@{fname}'):
            start = idx
        elif start is not None and l.startswith('@'):
            end = idx
            break
    if end is None:
        end = len(lines)
    flines = lines[start:end]
    print(f'=== {fname} ({len(flines)} lines) ===')
    for idx, l in enumerate(flines):
        ls = l.strip()
        if ls.startswith('SELECTCASE') or ls.startswith('CASE ') or ls.startswith('IF ') or ls.startswith('ELSEIF '):
            print(f'  line {start+idx+1}: {ls}')

inspect_func('KOJO_CASINO_SACRIFICE_K1')
inspect_func('KOJO_FAINT_K1')
inspect_func('KOJO_DECK_BATTLE_K1')
