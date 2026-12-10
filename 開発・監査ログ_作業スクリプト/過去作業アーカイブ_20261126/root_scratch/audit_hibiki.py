with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932', errors='replace') as f:
    lines = f.readlines()

print(f'Total lines in CHAR_71: {len(lines)}')

blanks = []
for i, l in enumerate(lines):
    if 'PRINTFORMW 「」' in l or 'PRINTFORMW 「　」' in l or 'PRINTFORMW ""' in l or 'PRINTFORML 「」' in l:
        blanks.append((i+1, l.strip()))

print(f'Total blank lines in CHAR_71: {len(blanks)}')
for b in blanks[:30]:
    print(b)

# Check all functions in CHAR_71 and what is in them
funcs = []
cur_func = None
cur_start = 0
for i, l in enumerate(lines):
    if l.startswith('@'):
        if cur_func:
            funcs.append((cur_func, cur_start, i))
        cur_func = l.strip().split(';')[0].strip()
        cur_start = i
if cur_func:
    funcs.append((cur_func, cur_start, len(lines)))

for fn, st, ed in funcs:
    fn_lines = lines[st:ed]
    p_cnt = sum(1 for l in fn_lines if 'PRINTFORMW' in l or 'PRINTFORML' in l)
    b_cnt = sum(1 for l in fn_lines if 'PRINTFORMW 「」' in l or 'PRINTFORMW 「　」' in l or 'PRINTFORML 「」' in l)
    has_ret0 = False
    for j in range(1, min(6, len(fn_lines))):
        if fn_lines[j].strip() == 'RETURN 0':
            has_ret0 = True
    print(f'{fn:45s} lines: {ed-st:4d} | prints: {p_cnt:3d} | blanks: {b_cnt:3d} | ret0: {has_ret0}')
