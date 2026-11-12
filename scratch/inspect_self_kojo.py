import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    text = f.read()

lines = text.splitlines()

# Let's inspect SELF_KOJO_K1 in detail:
# Check every single IF TFLAG:13 == XX block and its comments / code.
self_start = None
self_end = None
for idx, l in enumerate(lines):
    if l.startswith('@SELF_KOJO_K1'):
        self_start = idx
    elif self_start and l.startswith('@'):
        self_end = idx
        break

self_lines = lines[self_start:self_end]

blocks = []
current_header = []
current_body = []
for l in self_lines:
    if l.strip().startswith(';---'):
        if current_header or current_body:
            blocks.append((current_header, current_body))
        current_header = [l.strip()]
        current_body = []
    elif current_body or l.strip().startswith('IF TFLAG:13'):
        current_body.append(l.strip())
    elif current_header:
        current_header.append(l.strip())

if current_header or current_body:
    blocks.append((current_header, current_body))

out = []
for h, b in blocks:
    hdr = h[0] if h else 'No header'
    first_b = [x for x in b if x.startswith('IF TFLAG:13')]
    tf_str = first_b[0] if first_b else 'No IF TFLAG:13'
    # Also find any other conditions inside this block
    sub_conditions = [x for x in b if x.startswith('IF ') and not x.startswith('IF TFLAG:13') or x.startswith('ELSEIF ')]
    out.append(f'{hdr} | {tf_str}')
    for c in h[1:]:
        out.append(f'   comment: {c}')
    for sc in sub_conditions:
        out.append(f'   sub-if: {sc}')

with open('scratch/self_kojo_detailed_blocks.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print('Done writing scratch/self_kojo_detailed_blocks.txt')
