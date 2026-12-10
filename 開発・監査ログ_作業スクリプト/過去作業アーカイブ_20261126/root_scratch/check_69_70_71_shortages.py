# -*- coding: utf-8 -*-
import glob, re

def check_char(cid):
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932') as fp:
        text = fp.read()
    
    issues = []
    # 1. Check CASE 311 in KOJO_HATED_COM
    m_com = re.search(r'@KOJO_HATED_COM_K\d+\b.*?(?=\n@|\Z)', text, re.DOTALL)
    if m_com:
        if 'CASE 311' not in m_com.group(0):
            issues.append('KOJO_HATED_COM: CASE 311 (甘い言葉) is missing')
    
    # 2. Check KOJO_HATED_SHOOT
    m_shoot = re.search(r'@KOJO_HATED_SHOOT_K\d+\b.*?(?=\n@|\Z)', text, re.DOTALL)
    if m_shoot:
        shoot_blk = m_shoot.group(0)
        # Check if all branches have RAND:3
        # Count RAND:3
        rand_cnt = shoot_blk.count('RAND:3')
        if rand_cnt < 4:
            issues.append(f'KOJO_HATED_SHOOT: only {rand_cnt}/4 branches have RAND:3')
    
    # 3. Check KOJO_HATED_ORGASM
    m_org = re.search(r'@KOJO_HATED_ORGASM_K\d+\b.*?(?=\n@|\Z)', text, re.DOTALL)
    if m_org:
        org_blk = m_org.group(0)
        rand_cnt = org_blk.count('RAND:3')
        if rand_cnt < 2:
            issues.append(f'KOJO_HATED_ORGASM: only {rand_cnt}/2 branches have RAND:3')
    
    # 4. Check single-line hated funcs
    single_funcs = [
        'KOJO_HATED_LEAVE',
        'KOJO_HATED_APPOINT',
        'KOJO_HATED_REST',
        'KOJO_HATED_TAIKI',
        'KOJO_HATED_COUNTER',
        'KOJO_HATED_SELF',
        'KOJO_HATED_CMDFAIL'
    ]
    for sf in single_funcs:
        m_sf = re.search(r'@' + sf + r'_K\d+\b.*?(?=\n@|\Z)', text, re.DOTALL)
        if m_sf:
            sf_blk = m_sf.group(0)
            if 'RAND:3' not in sf_blk:
                issues.append(f'{sf}: missing RAND:3 (single dialog)')
    
    return issues

for cid in ['69', '70', '71']:
    iss = check_char(cid)
    print(f'=== CHAR_{cid} issues ({len(iss)}) ===')
    for x in iss:
        print(' ', x)
