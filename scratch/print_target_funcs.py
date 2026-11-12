import glob, re

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(tmpl, 'r', encoding='cp932') as f:
    lines = f.readlines()

def print_func_block(target_name):
    start = None
    header_start = None
    for idx, l in enumerate(lines):
        if l.startswith('@' + target_name):
            start = idx
            # find comment header
            k = idx - 1
            while k >= 0 and lines[k].strip().startswith(';'):
                k -= 1
            header_start = k + 1
            break
    if start is None:
        print(f'Function @{target_name} not found')
        return
    # find end (next @ or EOF)
    end = len(lines)
    for k in range(start + 1, len(lines)):
        if lines[k].startswith('@'):
            end = k
            break
    print(f'=== @{target_name} (lines {header_start+1} to {end}) ===')
    for k in range(header_start, end):
        print(f'{k+1}: {lines[k].rstrip()}')

func_names = [
    'KOJO_MESSAGE_PLAYERCHANGE_1',
    'KOJO_MESSAGE_PALAMCNG_1',
    'KOJO_MESSAGE_MARKCNG_1',
    'MAEKOJO_LUNCH_EXERCISE_K1',
    'KOJO_USERCOM_1_0',
    'KOJO_HATED_PALAM_K1',
    'KOJO_HATED_MARK_K1'
]

for fn in func_names:
    print_func_block(fn)
