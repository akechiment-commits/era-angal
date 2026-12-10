# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

role_checks = {
    4: {
        'name': 'CASE_4_FELLA_PASSIVE',
        'ng': ['咥えてあげる', '舐めてあげる', '口でしてあげる', '吸ってあげる', 'くわえてあげる']
    },
    67: {
        'name': 'CASE_67_ASHIKOKI_PASSIVE',
        'ng': ['踏んであげる', '扱いてあげる', 'シゴいてあげる', '足でしてあげる']
    },
    78: {
        'name': 'CASE_78_MILK_DRINK_PASSIVE',
        'ng': ['吸ってあげる', '飲ませてあげる', 'ごくごく飲んであげる']
    },
    79: {
        'name': 'CASE_79_MILK_SQUEEZE_PASSIVE',
        'ng': ['出ない', '出もしない', '搾ってあげる', 'しぼってあげる']
    },
    23: {
        'name': 'CASE_23_REVERSE_RAPE_ACTIVE',
        'ng': ['犯される', '入れないで', '抜いて']
    },
    66: {
        'name': 'CASE_66_W_FELLA_SOLO',
        'ng': ['一緒に舐めよ', '二人でしゃぶろ']
    },
    68: {
        'name': 'CASE_68_DOUBLE_FELLA_PAIR',
        'ng': ['二本を相手に', '二つの男根を一人で']
    }
}

audit_results = {}

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if not m_block:
        continue
    block = m_block.group(1)
    
    case_chunks = re.split(r'\n\s*CASE\s+', block)
    char_issues = []
    
    for chunk in case_chunks[1:]:
        lines = chunk.strip().splitlines()
        first_line = lines[0]
        m_cid = re.match(r'^(\d+)', first_line)
        if not m_cid:
            continue
        cid = int(m_cid.group(1))
        
        dialogue_lines = [l.strip() for l in lines if 'PRINTFORMW' in l or 'PRINTFORML' in l]
        dialogue_text = ' '.join(dialogue_lines)
        
        # 1. Transfer student direct address check
        if cid not in [62, 64, 66, 68, 300, 301, 302, 303, 304, 305, 306, 307, 309, 310, 312, 313, 314, 315, 316, 318, 320, 321, 323, 340, 341, 342, 360, 361, 362, 363, 364, 365, 366, 367, 370, 371, 372, 381, 390, 392, 393]:
            # address patterns
            m_ten = re.findall(r'「(?:転校生(?:君|さん|くん)?[、…！!？?]|[^」]*?ねえ、転校生)', dialogue_text)
            if m_ten:
                char_issues.append((cid, 'TRANSFER_STUDENT_DIRECT_ADDRESS', len(m_ten)))

        # 2. Specific role checks
        if cid in role_checks:
            rc = role_checks[cid]
            hits = [ng for ng in rc['ng'] if ng in dialogue_text]
            if hits:
                char_issues.append((cid, rc['name'], hits))

    audit_results[cno] = char_issues

print("=== AUDIT SUMMARY ===")
for cno in written_chars:
    issues = audit_results.get(cno, [])
    print(f"K{cno:02d}: {len(issues)} issues")
    for iss in issues:
        print(f"  CASE {iss[0]:3d}: {iss[1]} -> {iss[2]}")
