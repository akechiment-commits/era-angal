import glob

f70 = [f for f in glob.glob('ERB/CHAR/CHAR_70*') if '新設' in f or 'V' in f][0]
f69 = [f for f in glob.glob('ERB/CHAR/CHAR_69*') if '新設' in f or 'V' in f][0]

def get_func_last_returns(fpath):
    with open(fpath, 'r', encoding='cp932') as f:
        lines = f.readlines()
    funcs = {}
    cur = None
    for idx, l in enumerate(lines):
        if l.startswith('@'):
            cur = l.strip().split(',')[0].strip()
            funcs[cur] = []
        elif cur and l.strip().startswith('RETURN '):
            funcs[cur].append((idx+1, l.strip()))
    res = {}
    for k, v in funcs.items():
        if v:
            res[k] = v[-1]
    return res

r70 = get_func_last_returns(f70)
r69 = get_func_last_returns(f69)

print('=== Mismatches between CHAR_70 and CHAR_69 last returns ===')
for k69, v69 in r69.items():
    k70 = k69.replace('69', '70')
    if k70 in r70:
        v70 = r70[k70]
        if v69[1] != v70[1]:
            print(f'{k69}: CHAR_69 has "{v69[1]}" (line {v69[0]}) but CHAR_70 has "{v70[1]}" (line {v70[0]})')
