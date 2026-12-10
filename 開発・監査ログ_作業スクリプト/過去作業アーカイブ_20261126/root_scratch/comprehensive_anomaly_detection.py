# -*- coding: utf-8 -*-
"""
Robust case-by-case anomaly detection for all 12 written characters.
Parses exact CASE boundaries without regex bleed.
"""
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

def parse_cases_strictly(filepath):
    with open(filepath, 'r', encoding='cp932', errors='ignore') as f:
        lines = f.readlines()
    
    in_assi = False
    cases = {}
    cur_cid = None
    cur_lines = []
    
    for line in lines:
        if '@KOJO_ASSI_COM' in line:
            in_assi = True
            continue
        elif in_assi and line.strip().startswith('@KOJO_'):
            break
        if not in_assi:
            continue
            
        m = re.match(r'^\s*CASE\s+(\d+)', line)
        if m:
            if cur_cid is not None:
                cases[cur_cid] = cur_lines
            cur_cid = int(m.group(1))
            cur_lines = []
        elif cur_cid is not None:
            if 'ENDSELECT' in line or line.strip() == 'ENDSELECT':
                cases[cur_cid] = cur_lines
                cur_cid = None
                cur_lines = []
            else:
                cur_lines.append(line)
                
    if cur_cid is not None:
        cases[cur_cid] = cur_lines
        
    return cases

all_issues = []

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    cases = parse_cases_strictly(fpath)
    
    for cid, clines in sorted(cases.items()):
        dialogues = []
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip():
                dialogues.append(m_pr.group(1).strip())
                
        for d in dialogues:
            # 1. CASE 4: assistant sucks target penis (target is served)
            if cid == 4:
                if any(k in d for k in ['咥えてあげる', '舐めてあげる', '口でしてあげる', '吸ってあげる', 'くわえてあげる', 'お口でしてあげる', '吸い付いてあげる']):
                    all_issues.append((cno, cid, 'CASE 4 主客逆転', '助手にされる側なのにキャラが奉仕している', d))
            
            # 2. CASE 31: target sucks assistant penis (target serves)
            elif cid == 31:
                if any(k in d for k in ['咥えてくれるの', '吸ってくれるの', '舐めてくれるの', '口でしてくれるの']):
                    all_issues.append((cno, cid, 'CASE 31 主客逆転', 'キャラ奉仕なのに助手にされる側になっている', d))

            # 3. CASE 23: target rapes assistant (target is penetrator/active)
            elif cid == 23:
                # check if target sounds like the one being penetrated
                if any(k in d for k in ['わたしの中に挿入', '私の中に挿入', 'あたしの中に挿入', '中に入れないで', '抜いて……', '中に広がる', '入れないで']):
                    all_issues.append((cno, cid, 'CASE 23 主客逆転', 'キャラ攻め（挿入側）なのに挿入されている', d))

            # 4. CASE 37: target footjobs assistant (target serves with foot)
            elif cid == 37:
                if any(k in d for k in ['足で触られる', '足で踏まれる', '足裏でシゴかれる']):
                    all_issues.append((cno, cid, 'CASE 37 主客逆転', 'キャラ奉仕なのに足でされている', d))

            # 5. CASE 66: W-Fella (target alone serves TWO penises: master & assistant)
            elif cid == 66:
                if any(k in d for k in ['二人で、一本', '二人で一本', '二人で分け合', '二人では……。……顔が近すぎて', '一緒に舐めようね', '二人で並んで舐め', '二人でくわえる']):
                    all_issues.append((cno, cid, 'CASE 66 混同（68ダブルフェラ化）', '一人で二本相手なのに二人で一本になっている', d))

            # 6. CASE 67: Ashikoki suru (assistant footjobs target penis: target is served)
            elif cid == 67:
                if any(k in d for k in ['あたしの足に、擦りつけて', 'あたしの足裏', 'あたしの足で、出させ', 'あたしの足でそんな顔', '足、つるかもしれね～だろ。あたし、運動部だけど']):
                    all_issues.append((cno, cid, 'CASE 67 主客逆転', '助手にされる側なのにキャラが足で奉仕している', d))

            # 7. CASE 68: Double-fella (target & assistant pair serve master's 1 penis)
            elif cid == 68:
                if any(k in d for k in ['二本を相手', '二つの男根を一人で', '交互に二本', '二本も同時に']):
                    all_issues.append((cno, cid, 'CASE 68 混同（66Ｗフェラ化）', '二人で一本奉仕なのに一人で二本相手になっている', d))

            # 8. CASE 78: Milk drinking (assistant drinks target's milk)
            elif cid == 78:
                if any(k in d for k in ['吸ってあげる', 'ごくごく飲んであげる', '私が飲んであげる', '出ないはず']):
                    all_issues.append((cno, cid, 'CASE 78 主客逆転/分泌矛盾', '飲まれる側/分泌前提なのに逆または出ないと言っている', d))

            # 9. CASE 79: Milk squeeze (assistant squeezes target's breasts; secretion required!)
            elif cid == 79:
                if any(k in d for k in ['出るわけない', '出ないわよ', '何も出ないよ', 'コップ一杯分も出ない', '出もしない', '出たりしない']):
                    all_issues.append((cno, cid, 'CASE 79 分泌矛盾', '母乳分泌前提なのに出ないと言っている', d))
                if any(k in d for k in ['搾ってあげる', 'しぼってあげる']):
                    all_issues.append((cno, cid, 'CASE 79 主客逆転', '搾られる側なのに搾る側になっている', d))

            # 10. CASE 193-195: active sex
            elif cid in [193, 194, 195]:
                if any(k in d for k in ['わたしの中に', '私の中に', 'あたしの中に', '中に入って', '貫かれて']):
                    all_issues.append((cno, cid, f'CASE {cid} 主客逆転', 'キャラ能動（挿入側）なのに挿入されている', d))

            # 11. Mistaken transfer student address in pure assistant/lesbian commands
            if cid not in [62, 64, 66, 68, 300, 301, 302, 303, 304, 305, 306, 307, 309, 310, 312, 313, 314, 315, 316, 318, 320, 321, 323, 340, 341, 342, 360, 361, 362, 363, 364, 365, 366, 367, 370, 371, 372, 381, 390, 392, 393]:
                # direct vocative like 「転校生、〜」 where the partner is mistaken
                if re.match(r'^(?:転校生(?:君|さん|くん)?[、…！!？?])', d):
                    # verify if talking TO transfer student as actor (e.g. "転校生、もっと触って")
                    if any(k in d for k in ['もっと触って', 'キスして', '抱いて', '気持ちいいよ、転校生', '入れて']):
                        all_issues.append((cno, cid, '相手誤認（転校生相手と混同）', '助手が相手なのに転校生に行為を求めている', d))

print(f"Definitive total issues found: {len(all_issues)}")
for iss in all_issues:
    print(f"K{iss[0]:02d} | CASE {iss[1]:3d} | {iss[2]}")
    print(f"   Reason: {iss[3]}")
    print(f"   Line  : {repr(iss[4][:60])}")
