import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

# Extract all TFLAG:13 branches in SELF_KOJO_K1
pattern = r'IF\s+TFLAG:13\s*==\s*(\d+)'
tflags_in_template = [int(m) for m in re.findall(pattern, text)]
print('TFLAG:13 values in template:', sorted(set(tflags_in_template)))

# Now search where each TFLAG:13 is assigned in the codebase (outside KOUJO/ and CHAR/)
assignments = {}
for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB') and 'KOUJO' not in root and 'CHAR' not in root:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='cp932', errors='ignore') as fp:
                for idx, line in enumerate(fp):
                    m = re.findall(r'TFLAG:13\s*=\s*(\d+)', line)
                    for val in m:
                        val = int(val)
                        assignments.setdefault(val, []).append((f, idx+1, line.strip()))

for tf in sorted(set(tflags_in_template)):
    ass = assignments.get(tf, [])
    active_ass = [a for a in ass if not a[2].startswith(';')]
    print(f'TFLAG:13 == {tf}: in template, {len(ass)} assignments found ({len(active_ass)} uncommented)')
    if len(active_ass) == 0:
        print(f'  >>> ZERO ACTIVE ASSIGNMENTS for TFLAG:13 == {tf}!')
        for a in ass:
            print(f'      (commented): {a[0]}:{a[1]} -> {a[2]}')
