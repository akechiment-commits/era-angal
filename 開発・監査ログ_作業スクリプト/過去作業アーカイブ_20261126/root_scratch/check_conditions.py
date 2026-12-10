import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

lines = text.splitlines()

# Search for unreachable or suspicious patterns in the whole file
# 1. References to deleted systems / dead variables / non-existent mechanics
# 2. Impossible IF conditions (e.g., IF 0, conflicting TALENTs, non-existent TALENT numbers)
# 3. TFLAG:13 branches that can NEVER be triggered

# Let's inspect all 'IF' conditions in template
if_lines = []
for idx, l in enumerate(lines):
    ls = l.strip()
    if ls.startswith('IF ') or ls.startswith('ELSEIF ') or ls.startswith('SELECTCASE '):
        if_lines.append((idx+1, ls))

with open('scratch/all_conditions.txt', 'w', encoding='utf-8') as f:
    for lno, c in if_lines:
        f.write(f'{lno}: {c}\n')

print(f'Total conditions: {len(if_lines)}')
