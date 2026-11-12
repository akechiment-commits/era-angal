# -*- coding: utf-8 -*-
import glob, os, re

files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))
print(f"Total shinsetsu files: {len(files)}")

stats = []
for f in files:
    m = re.search(r'CHAR_(\d+)_(.+?)_新設\.ERB', f)
    if not m:
        continue
    c_num = int(m.group(1))
    c_name = m.group(2)
    with open(f, 'rb') as fp:
        raw = fp.read()
    try:
        text = raw.decode('cp932')
    except:
        text = raw.decode('utf-8', errors='replace')
    blank_cnt = text.count('「」')
    total_slots = text.count('PRINTFORMW') + text.count('PRINTFORML')
    stats.append((c_num, c_name, blank_cnt, total_slots, f))

stats.sort(key=lambda x: x[0])
print(f"{'No':<4} {'Name':<12} {'Blank':<6} {'Total':<6}")
print("-" * 32)
for num, name, blank, total, f in stats:
    if blank == 0:
        status = "COMPLETE"
    else:
        status = f"{blank} remaining"
    print(f"{num:<4} {name:<12} {blank:<6} {total:<6} {status}")
