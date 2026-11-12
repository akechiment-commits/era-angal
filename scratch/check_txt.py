import glob, sys
sys.stdout.reconfigure(encoding='utf-8')

for fn in glob.glob('*.txt'):
    if 'readme' in fn.lower(): continue
    with open(fn, 'rb') as fp:
        raw = fp.read()
    t = raw.decode('cp932', errors='ignore')
    for line in t.splitlines():
        if 'レベルアップ' in line or '全回復' in line or '体力' in line:
            print(f'{fn}: {line}')
