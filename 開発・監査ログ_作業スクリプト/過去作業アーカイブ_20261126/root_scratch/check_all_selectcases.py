import glob, re, os

fpath = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
with open(fpath, 'r', encoding='cp932') as f:
    lines = f.readlines()

selectcases = []
for idx, l in enumerate(lines):
    if l.startswith('SELECTCASE'):
        selectcases.append(idx)

out = []
for sc_idx in selectcases:
    end_idx = None
    for k in range(sc_idx, len(lines)):
        if lines[k].startswith('ENDSELECT'):
            end_idx = k
            break
    end_str = str(end_idx+1) if end_idx else 'unknown'
    out.append(f'=== SELECTCASE at line {sc_idx+1}: {lines[sc_idx].strip()} (ends at {end_str}) ===')
    for k in range(sc_idx, end_idx if end_idx else len(lines)):
        l = lines[k].strip()
        if l.startswith('CASE ') or l.startswith('CASEELSE') or l.startswith(';---'):
            out.append(f'   line {k+1}: {l}')

with open('scratch/selectcases_out.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print('Done writing scratch/selectcases_out.txt')
