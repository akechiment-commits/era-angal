import glob, re, os

# Let's inspect all 50 TFLAG:13 branches in SELF_KOJO_K1 and their actual trigger conditions.
# For each TFLAG:13, see the actual code in the triggering file.
fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

pattern = r';--- ([^\n]+) \(TFLAG:13 == (\d+)\) ---'
matches = re.findall(pattern, text)
print(f'Found {len(matches)} TFLAG:13 headers in template')

out = []
for title, num in matches:
    tf = int(num)
    # search where TFLAG:13 = tf is called
    callers = []
    for root, dirs, files in os.walk('ERB'):
        for f in files:
            if f.endswith('.ERB') and 'KOUJO' not in root and 'CHAR' not in root:
                p = os.path.join(root, f)
                with open(p, 'r', encoding='cp932', errors='ignore') as fp:
                    for idx, line in enumerate(fp):
                        if re.search(r'TFLAG:13\s*=\s*' + str(tf) + r'\b', line):
                            callers.append((f, idx+1, line.strip()))
    out.append(f'[{tf}] {title} -> {len(callers)} caller(s)')
    for f, idx, line in callers:
        out.append(f'     {f}:{idx} -> {line}')

with open('scratch/tflag_all_status.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print('Done writing scratch/tflag_all_status.txt')
