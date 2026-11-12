# -*- coding: utf-8 -*-
import glob, os

files = glob.glob('ERB/COMF/COMF*.ERB')

missing_les = []
has_les = []

for p in sorted(files):
    fname = os.path.basename(p)
    with open(p, 'rb') as f:
        content = f.read()

    # コマンド定義があるか (@COM数字)
    if b'@COM' not in content:
        continue

    # EXP:40 が含まれているか
    if b'EXP:40' in content or b'EXPNAME:40' in content:
        has_les.append(fname)
    else:
        missing_les.append(fname)

print(f"Total commands with EXP:40: {len(has_les)}")
print(f"Total commands WITHOUT EXP:40: {len(missing_les)}")
print("\nCommands WITHOUT EXP:40:")
for fn in missing_les:
    print(f"  {fn}")
