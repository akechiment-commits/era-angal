import glob, re

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
chars = glob.glob('ERB/CHAR/*新設*.ERB')
all_files = [tmpl] + chars

func_names = [
    'KOJO_MESSAGE_PLAYERCHANGE',
    'KOJO_MESSAGE_PALAMCNG',
    'KOJO_MESSAGE_MARKCNG',
    'MAEKOJO_LUNCH_EXERCISE',
    'KOJO_USERCOM',
    'KOJO_HATED_PALAM',
    'KOJO_HATED_MARK'
]

for fn in func_names:
    cnt = 0
    for p in all_files:
        with open(p, 'r', encoding='cp932') as f:
            txt = f.read()
            if re.search(r'@' + fn + r'(_K|\b|_)', txt):
                cnt += 1
    print(f'Function @{fn}*: found in {cnt} / {len(all_files)} files')
