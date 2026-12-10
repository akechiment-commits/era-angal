# -*- coding: utf-8 -*-
import glob, re

for cid in ['01', '02', '03', '04']:
    files = [f for f in glob.glob(f'ERB/CHAR/CHAR_{cid}_*.ERB') if '新設' in f or 'V' in f]
    fpath = files[0]
    with open(fpath, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    
    # 1. Remove Casino middle RETURN 0 and update tail to RETURN 1
    cas_idx = None
    for i, l in enumerate(lines[:100]):
        if 'KOJO_CASINO_SACRIFICE' in l:
            cas_idx = i
            break
    assert cas_idx is not None
    
    # search for middle return 0
    for i in range(cas_idx, cas_idx + 450):
        if lines[i].strip() == 'RETURN 0' and 'TALENT:89' in lines[i+1]:
            if lines[i-1].startswith(';'):
                del lines[i-1:i+1]
            else:
                del lines[i]
            break
            
    # search for tail return 0
    for i in range(cas_idx, cas_idx + 450):
        if lines[i].strip() == 'RETURN 0' and '第3節' in lines[i+2]:
            lines[i] = 'RETURN 1\n'
            break
        elif lines[i].strip() == 'RETURN 0' and 'SELF_KOJO_ADD' in lines[i+2]:
            lines[i] = 'RETURN 1\n'
            break

    # 2. In CHAR_04, fix KOJO_HATED_SELF_K4
    if cid == '04':
        for i, l in enumerate(lines):
            if l.strip() == '@KOJO_HATED_SELF_K4':
                if lines[i+1].strip() == 'RETURN 0':
                    self_block = [
                        'A = RAND:3\n',
                        'IF A == 0\n',
                        '\tPRINTFORMW 「」\n',
                        'ELSEIF A == 1\n',
                        '\tPRINTFORMW 「」\n',
                        'ELSE\n',
                        '\tPRINTFORMW 「」\n',
                        'ENDIF\n',
                        'RETURN 1\n'
                    ]
                    lines[i+1:i+2] = self_block
                break

    # Reconstruct text ensuring CRLF
    content = ''.join(lines)
    content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(fpath, 'wb') as fp:
        fp.write(content.encode('cp932'))
    print(f'CHAR_{cid} successfully updated!')
