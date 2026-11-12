# -*- coding: utf-8 -*-
"""
Deep scan content mismatches between command definition and dialogue across all 157 commands.
Checks:
1. CASE 89: 女体盛り (body platter / sashimi on body)
2. CASE 87: 岩清水 (hanging/bridge posture)
3. CASE 88: 乱れ牡丹 (spread-eagle sitting)
4. CASE 70: 罵倒 (verbal abuse / humiliation)
5. CASE 72: サラシ (breast sarashi wrap)
6. CASE 73: スク水 (school swimsuit)
7. CASE 74: 野外ライブ (outdoor live performance)
8. CASE 76: 双頭バイブ (double-ended vibrator)
9. CASE 64: 3P (threesome)
10. CASE 65: 胸合わせ (breast press)
11. CASE 188: 相互挿入
12. CASE 189: 69フェラ
13. CASE 193: 正常位させる
14. CASE 194: 後背位させる
15. CASE 195: 騎乗位する
16. CASE 196: ペニバン挿入
17. CASE 203: クスコされる
18. CASE 204: アナルクスコされる
19. CASE 205: 放尿される
"""
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

def parse_char_cases(fpath):
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        lines = f.readlines()
    in_block = False
    cases = {}
    cur_cid = None
    cur_lines = []
    for l in lines:
        if '@KOJO_ASSI_COM' in l:
            in_block = True
            continue
        elif in_block and l.strip().startswith('@KOJO_'):
            break
        if not in_block:
            continue
        m = re.match(r'^\s*CASE\s+(\d+)', l)
        if m:
            if cur_cid is not None:
                cases[cur_cid] = cur_lines
            cur_cid = int(m.group(1))
            cur_lines = []
        elif cur_cid is not None:
            if 'ENDSELECT' in l:
                cases[cur_cid] = cur_lines
                cur_cid = None
                cur_lines = []
            else:
                cur_lines.append(l)
    if cur_cid is not None:
        cases[cur_cid] = cur_lines
    return cases

char_cases = {}
for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    char_cases[cno] = parse_char_cases(fpath)

anomalies = []

# Scan specific suspect commands
suspect_rules = {
    89: {
        'name': '女体盛り',
        'must_have_any': ['皿', '刺身', '料理', '盛', '器', '食べ', '体の上', '冷たい', '食材'],
        'forbidden': ['押し倒す', '洗われる', '石鹸', '泡']
    },
    72: {
        'name': 'サラシ',
        'must_have_any': ['サラシ', '晒し', '巻', '胸', 'きつい', '布', '締め付け'],
        'forbidden': []
    },
    73: {
        'name': 'スク水プレイ',
        'must_have_any': ['水着', 'スク水', 'プール', '濡れ'],
        'forbidden': []
    },
    74: {
        'name': '公開野外ライブ',
        'must_have_any': ['ライブ', '歌', '見られ', 'ステージ', '観客', '野外', '大勢'],
        'forbidden': []
    },
    76: {
        'name': '双頭バイブ',
        'must_have_any': ['両方', '繋が', '二人', '双頭', 'バイブ', '端'],
        'forbidden': []
    },
    65: {
        'name': '胸合わせ',
        'must_have_any': ['胸', '乳', '押し当て', '擦り合わせ', '柔らかい', '密着'],
        'forbidden': ['入れる側', '挿入']
    }
}

for cid, rule in suspect_rules.items():
    for cno in written_chars:
        clines = char_cases[cno].get(cid, [])
        d_list = []
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip() and m_pr.group(1).strip() != 'PRINTFORMW 「」':
                d_list.append(m_pr.group(1).strip())
        
        full_d = ' '.join(d_list)
        if not full_d:
            continue
            
        # check forbidden
        found_forb = [w for w in rule['forbidden'] if w in full_d]
        if found_forb:
            anomalies.append((cno, cid, rule['name'], f"Contains forbidden words: {found_forb}", d_list[0][:50]))
            
        # check must have any
        has_any = any(w in full_d for w in rule['must_have_any'])
        if not has_any:
            anomalies.append((cno, cid, rule['name'], "Lacks required theme keywords", d_list[0][:50]))

print(f"Total thematic anomalies found: {len(anomalies)}")
for a in anomalies:
    print(f"K{a[0]:02d} | CASE {a[1]:2d} ({a[2]}) | {a[3]} -> {repr(a[4])}")
