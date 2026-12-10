import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    template_lines = f.readlines()

funcs = []
for i, l in enumerate(template_lines):
    if l.startswith('@'):
        fname = l.strip().split()[0].replace('@', '').split(',')[0]
        funcs.append((i+1, fname))

results = {}
for lno, fn in funcs:
    base_fn = re.sub(r'(_K)?(1|0)$', '', fn)
    results[fn] = {'line': lno, 'base': base_fn, 'callers': []}

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB') and 'KOUJO' not in root and 'CHAR' not in root:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='cp932', errors='ignore') as fp:
                for idx, line in enumerate(fp):
                    for fn in results:
                        bf = results[fn]['base']
                        if bf in line and ('CALL' in line or 'JUMP' in line or 'TRY' in line):
                            results[fn]['callers'].append((f, idx+1, line.strip()))

out = []
for fn, d in results.items():
    cnt = len(d['callers'])
    lno = d['line']
    bf = d['base']
    s = f"{lno}: {fn} (base: {bf}) -> {cnt} callers"
    out.append(s)
    for c in d['callers'][:3]:
        out.append(f"     {c[0]}:{c[1]} -> {c[2]}")

with open('scratch/template_callers.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('Written', len(out))
