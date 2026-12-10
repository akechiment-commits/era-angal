import glob, re, os

# Let's check where each TFLAG:13 is assigned, and whether that function/line is reachable.
tflags_to_check = [
    1, 2, 4, 7, 14, 15, 16, 28, 29, 31, 36, 48, 49, 76, 77, 80, 97, 100, 102, 107,
    211, 212, 213, 214, 215, 216, 217, 218, 220, 221, 222, 223, 224, 225
]

assignments = {}
for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB') and 'KOUJO' not in root and 'CHAR' not in root:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='cp932', errors='ignore') as fp:
                for idx, line in enumerate(fp):
                    for tf in tflags_to_check:
                        if re.search(r'TFLAG:13\s*=\s*' + str(tf) + r'\b', line):
                            assignments.setdefault(tf, []).append((p, idx+1, line.strip()))

out = []
for tf in tflags_to_check:
    ass = assignments.get(tf, [])
    out.append(f'=== TFLAG:13 == {tf} ({len(ass)} locations) ===')
    for p, lno, ltxt in ass:
        out.append(f'  {os.path.basename(p)}:{lno}: {ltxt}')

with open('scratch/tflag_callers_deep.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print('Done writing scratch/tflag_callers_deep.txt')
