# -*- coding: utf-8 -*-
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/role_inspection_all_chars.txt', 'r', encoding='utf-8') as f:
    text = f.read()

chars_data = text.split('=== K')

inconsistencies = []

for c_block in chars_data[1:]:
    lines = c_block.splitlines()
    cno = int(lines[0].split()[0])
    
    cur_cid = None
    cur_lines = []
    cases = {}
    for l in lines[1:]:
        m = re.match(r'^\s*CASE\s+(\d+)', l)
        if m:
            if cur_cid is not None:
                cases[cur_cid] = cur_lines
            cur_cid = int(m.group(1))
            cur_lines = []
        elif cur_cid is not None and l.strip().startswith('-'):
            cur_lines.append(l.strip().lstrip('- '))
    if cur_cid is not None:
        cases[cur_cid] = cur_lines
        
    # Check each case for K{cno}
    # 1. CASE 4: should be target being fellated, NOT target fellating
    if 4 in cases:
        for l in cases[4]:
            if any(k in l for k in ['咥えてあげる', '舐めてあげる', '口でしてあげる', '吸ってあげる', 'くわえてあげる', '口を開けて', 'お口でして']):
                inconsistencies.append((cno, 4, 'CASE 4 (フェラされる側なのにキャラが奉仕している)', l[:40]))
                
    # 2. CASE 23: should be target raping assistant, NOT target being raped
    if 23 in cases:
        for l in cases[23]:
            if any(k in l for k in ['抜いて', '入れないで', '痛い', '犯される', '中に', '貫かれて', '押し倒されて']):
                inconsistencies.append((cno, 23, 'CASE 23 (逆レイプ・攻めなのにキャラが挿入されている)', l[:40]))

    # 3. CASE 66: W-Fella (one target serving two penises), NOT pair cooperating
    if 66 in cases:
        for l in cases[66]:
            if any(k in l for k in ['一緒に舐め', '二人でしゃぶ', '一緒に咥え', '二人で並んで', '二人で挟んで']):
                inconsistencies.append((cno, 66, 'CASE 66 (Ｗフェラ・一人で二本なのに二人で協力になっている)', l[:40]))

    # 4. CASE 67: Ashikoki suru (target being jerked by assistant foot), NOT target jerking assistant
    if 67 in cases:
        for l in cases[67]:
            if any(k in l for k in ['踏んであげる', '踏みつけてあげる', '足裏で扱いて', 'シゴいてあげる', '足でしてあげる']):
                inconsistencies.append((cno, 67, 'CASE 67 (足コキされる側なのにキャラが足で奉仕している)', l[:40]))

    # 5. CASE 68: Double fella (target and assistant pair serving master), NOT one serving two
    if 68 in cases:
        for l in cases[68]:
            if any(k in l for k in ['二本を相手', '二つの男根を一人で', '交互に二本', '二本咥え']):
                inconsistencies.append((cno, 68, 'CASE 68 (ダブルフェラ・二人で奉仕なのに一人で二本になっている)', l[:40]))

    # 6. CASE 78: Milk drinking (target milk drunk by assistant), NOT target drinking
    if 78 in cases:
        for l in cases[78]:
            if any(k in l for k in ['吸ってあげる', 'ごくごく飲んであげる', '私が飲んで']):
                inconsistencies.append((cno, 78, 'CASE 78 (母乳飲まれる側なのにキャラが吸っている)', l[:40]))

    # 7. CASE 79: Milk squeeze (milk secretion required, NOT "no milk")
    if 79 in cases:
        for l in cases[79]:
            if any(k in l for k in ['出ない', '出もしない', '出るわけない', '出たりしない']):
                inconsistencies.append((cno, 79, 'CASE 79 (乳搾り・分泌前提なのに「出ない」と言っている)', l[:40]))

print(f"Total inconsistencies detected: {len(inconsistencies)}")
for inc in inconsistencies:
    print(f"K{inc[0]:02d} | CASE {inc[1]:2d} | {inc[2]} -> {repr(inc[3])}")
