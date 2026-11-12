import glob, re

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
chars = glob.glob('ERB/CHAR/*新設*.ERB')
all_files = [tmpl] + chars

for tf in [48, 102, 221]:
    pat = f'IF TFLAG:13 == {tf}'
    cnt = 0
    for p in all_files:
        with open(p, 'r', encoding='cp932') as f:
            if pat in f.read():
                cnt += 1
    print(f'TFLAG:13 == {tf}: found in {cnt} / {len(all_files)} files')
