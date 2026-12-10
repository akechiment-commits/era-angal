# -*- coding: utf-8 -*-
import glob, re

# 1. CHAR_01, CHAR_02, CHAR_03
for p in ['CHAR_01', 'CHAR_02', 'CHAR_03']:
    f = glob.glob(f'ERB/CHAR/{p}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        content = fp.read()
    
    # In KOJO_HATED_SELF_K*, replace trailing RETURN 0 with RETURN 1
    cnum = str(int(p.split('_')[1]))
    fn_name = f'KOJO_HATED_SELF_K{cnum}'
    idx = content.find(f'@{fn_name}')
    assert idx != -1, f'{fn_name} not found'
    next_fn = content.find('@', idx + len(fn_name))
    fn_block = content[idx:next_fn] if next_fn != -1 else content[idx:]
    
    # Replace RETURN 0 at end of fn_block
    new_fn_block = re.sub(r'(\n\s*ENDIF\s*\r?\n\s*)RETURN\s+0\b', r'\1RETURN 1', fn_block)
    assert new_fn_block != fn_block, f'Failed to replace RETURN 0 in {fn_name}'
    
    content = content[:idx] + new_fn_block + (content[next_fn:] if next_fn != -1 else '')
    content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(content.encode('cp932'))
    print(f'Fixed {p} {fn_name}')

# 2. CHAR_39 & CHAR_40
for p in ['CHAR_39', 'CHAR_40']:
    f = glob.glob(f'ERB/CHAR/{p}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        content = fp.read()
    cnum = str(int(p.split('_')[1]))
    
    # A. KOJO_HATED_FAINT_K*
    # Replace CASEELSE\n\tRETURN 0 with CASEELSE\n\tRETURN 1
    faint_fn = f'KOJO_HATED_FAINT_K{cnum}'
    idx_f = content.find(f'@{faint_fn}')
    assert idx_f != -1
    next_f = content.find('@', idx_f + len(faint_fn))
    f_block = content[idx_f:next_f]
    new_f_block = re.sub(r'(CASEELSE\s*\r?\n\s*)RETURN\s+0\b', r'\1RETURN 1', f_block)
    assert new_f_block != f_block, f'Failed in {faint_fn}'
    content = content[:idx_f] + new_f_block + content[next_f:]
    
    # B. KOJO_HATED_NINSIN_K*
    ninsin_fn = f'KOJO_HATED_NINSIN_K{cnum}'
    idx_n = content.find(f'@{ninsin_fn}')
    assert idx_n != -1
    next_n = content.find('@', idx_n + len(ninsin_fn))
    n_block = content[idx_n:next_n]
    new_n_block = re.sub(r'(CASEELSE\s*\r?\n\s*)RETURN\s+0\b', r'\1RETURN 1', n_block)
    assert new_n_block != n_block, f'Failed in {ninsin_fn}'
    content = content[:idx_n] + new_n_block + content[next_n:]
    
    # C. KOJO_HATED_SELF_K*
    self_fn = f'KOJO_HATED_SELF_K{cnum}'
    idx_s = content.find(f'@{self_fn}')
    assert idx_s != -1
    next_s = content.find('@', idx_s + len(self_fn))
    s_block = content[idx_s:next_s]
    # Replace all RETURN 0 in this function with RETURN 1
    new_s_block = re.sub(r'\bRETURN\s+0\b', 'RETURN 1', s_block)
    assert new_s_block != s_block, f'Failed in {self_fn}'
    content = content[:idx_s] + new_s_block + content[next_s:]
    
    content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(content.encode('cp932'))
    print(f'Fixed {p} hated functions')

print('All fixes applied successfully!')
