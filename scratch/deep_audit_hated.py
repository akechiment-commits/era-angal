# -*- coding: utf-8 -*-
import glob, re

hated_funcs = [
    'KOJO_HATED_COM',
    'KOJO_HATED_PARTNER',
    'KOJO_HATED_START',
    'KOJO_HATED_END',
    'KOJO_HATED_REFUSAL',
    'KOJO_HATED_ORGASM',
    'KOJO_HATED_SHOOT',
    'KOJO_HATED_MILK',
    'KOJO_HATED_LEAVE',
    'KOJO_HATED_APPOINT',
    'KOJO_HATED_MORNING',
    'KOJO_HATED_REST',
    'KOJO_HATED_TAIKI',
    'KOJO_HATED_EVENTCOM',
    'KOJO_HATED_COUNTER',
    'KOJO_HATED_FAINT',
    'KOJO_HATED_NINSIN',
    'KOJO_HATED_SELF',
    'KOJO_HATED_UNDRESS',
    'KOJO_NOCONSENT_UNDRESS',
    'KOJO_HATED_CMDFAIL'
]

tmpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tmpl_file, 'r', encoding='cp932') as fp:
    tmpl_text = fp.read()

hotori_file = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(hotori_file, 'r', encoding='cp932') as fp:
    hotori_text = fp.read()

c39_file = glob.glob('ERB/CHAR/CHAR_39_*_新設.ERB')[0]
with open(c39_file, 'r', encoding='cp932') as fp:
    c39_text = fp.read()

for hf in hated_funcs:
    print(f'==============================')
    print(f'FUNCTION: {hf}')
    
    # Extract from template
    m_t = re.search(r'(?ms)(^@' + hf + r'_K?[0-9]+.*?\n)(?=@|\Z)', tmpl_text)
    t_blk = m_t.group(1).strip() if m_t else 'NOT FOUND'
    
    # Extract from hotori
    m_h = re.search(r'(?ms)(^@' + hf + r'_K?[0-9]+.*?\n)(?=@|\Z)', hotori_text)
    h_blk = m_h.group(1).strip() if m_h else 'NOT FOUND'
    
    # Extract from c39 (which is fully written)
    m_39 = re.search(r'(?ms)(^@' + hf + r'_K?[0-9]+.*?\n)(?=@|\Z)', c39_text)
    c39_blk = m_39.group(1).strip() if m_39 else 'NOT FOUND'
    
    # Analyze lines
    t_lines = t_blk.splitlines()
    h_lines = h_blk.splitlines()
    c39_lines = c39_blk.splitlines()
    
    # Print comment descriptions
    comments = [l for l in t_lines if l.strip().startswith(';')]
    for c in comments[:3]:
        print(f'  {c}')
    
    # Check branch keywords in comments
    comment_text = '\n'.join(comments)
    
    t_dialogs = len([l for l in t_lines if 'PRINTFORM' in l])
    h_dialogs = len([l for l in h_lines if 'PRINTFORM' in l])
    c39_dialogs = len([l for l in c39_lines if 'PRINTFORM' in l])
    
    t_cases = [l.strip() for l in t_lines if l.strip().startswith('CASE ')]
    h_cases = [l.strip() for l in h_lines if l.strip().startswith('CASE ')]
    c39_cases = [l.strip() for l in c39_lines if l.strip().startswith('CASE ')]
    
    print(f'  [Template] dialogs: {t_dialogs:2d}, cases: {len(t_cases)}')
    print(f'  [Hotori  ] dialogs: {h_dialogs:2d}, cases: {len(h_cases)}')
    print(f'  [CHAR_39 ] dialogs: {c39_dialogs:2d}, cases: {len(c39_cases)}')
    
    if len(h_cases) != len(c39_cases) or (c39_dialogs > h_dialogs * 2 and c39_dialogs > 10):
        print(f'  >>> MISMATCH / POTENTIAL MISSING BRANCHES IN HOTORI!')
        if c39_cases:
            print(f'      CHAR_39 cases: {c39_cases}')
        if h_cases:
            print(f'      Hotori  cases: {h_cases}')
