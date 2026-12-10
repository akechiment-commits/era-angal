import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

# find all comments right before IF TFLAG:13 == XX
blocks = re.findall(r'(;---[^\n]+\n(?:;[^\n]*\n)*\s*IF\s+TFLAG:13\s*==\s*(\d+))', text)
print(f'Found {len(blocks)} TFLAG:13 blocks in template')

for full, num in blocks:
    print(f'=== TFLAG:13 == {num} ===')
    for line in full.splitlines()[:5]:
        print('  ', line)
