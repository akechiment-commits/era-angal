import glob, sys
sys.stdout.reconfigure(encoding='utf-8')

for fn in glob.glob('*.txt'):
    if 'readme' in fn.lower(): continue
    with open(fn, 'r', encoding='utf-8', errors='ignore') as fp:
        lines = fp.readlines()
    for i, line in enumerate(lines):
        if any(k in line for k in ['体力', '主人公', '毎ターン', '全回復']):
            print(f'{fn}:{i+1}: {line.strip()}')
