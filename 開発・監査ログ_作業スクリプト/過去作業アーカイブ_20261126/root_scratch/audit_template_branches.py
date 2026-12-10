import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    lines = f.readlines()

print('Loaded template lines:', len(lines))

# Collect all top-level sections / functions and their comments / notes
current_func = None
func_blocks = []
current_lines = []

for idx, line in enumerate(lines):
    if line.startswith('@'):
        if current_func:
            func_blocks.append((current_func, current_lines))
        current_func = (idx+1, line.strip())
        current_lines = []
    else:
        current_lines.append((idx+1, line))
if current_func:
    func_blocks.append((current_func, current_lines))

print(f'Total functions: {len(func_blocks)}')
for (lno, fn), blines in func_blocks:
    print(f'Line {lno}: {fn} ({len(blines)} lines)')
