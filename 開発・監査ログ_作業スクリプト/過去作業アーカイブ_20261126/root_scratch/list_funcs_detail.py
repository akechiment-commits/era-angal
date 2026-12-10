import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

lines = text.splitlines()

# Let's inspect each function in the template
# We want to see how each function is called in the codebase, or if it's dead
func_headers = []
for idx, l in enumerate(lines):
    if l.startswith('@'):
        func_headers.append((idx, l.strip()))

for i, (idx, h) in enumerate(func_headers):
    next_idx = func_headers[i+1][0] if i+1 < len(func_headers) else len(lines)
    fn_name = h.split()[0].replace('@', '').split(',')[0]
    comment_lines = []
    # check comments before this function
    for k in range(max(0, idx-10), idx):
        if lines[k].strip().startswith(';'):
            comment_lines.append(lines[k].strip())
    print(f'=== {fn_name} (lines {idx+1} to {next_idx}) ===')
    if comment_lines:
        print('  Comments:', comment_lines[-2:])
