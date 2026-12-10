# -*- coding: utf-8 -*-
"""
Deep comprehensive audit for KOJO_ASSI_COM in all written character files.
Checks:
1. Role inversion (passive vs active, server vs served)
2. Command collision (e.g. W-fella 66 vs Double-fella 68, Ashikoki 67 vs Ashikoki 37, Fella 4 vs Fella 31)
3. Milk commands (78, 79): secretion prerequisite ("出ない" bug)
4. Reverse rape (23) & active sex (193-195): target must be active/penetrator
5. Mistaken partner (calling assistant "転校生")
6. Dialogue content mismatches (e.g. footjob talking about face collision or oral)
"""
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

findings = []

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    
    m_block = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if not m_block:
        continue
    block = m_block.group(1)
    
    # split by CASE
    case_chunks = re.split(r'\n\s*CASE\s+', block)
    
    for chunk in case_chunks[1:]:
        lines = chunk.strip().splitlines()
        first_line = lines[0]
        m_cid = re.match(r'^(\d+)', first_line)
        if not m_cid:
            continue
        cid = int(m_cid.group(1))
        
        # Extract dialogue texts
        dialogues = [re.sub(r'^\s*PRINTFORMW\s*「|」\s*$', '', l) 
                     for l in lines if 'PRINTFORMW' in l and l.strip() != 'PRINTFORMW 「」']
        
        for d_idx, d in enumerate(dialogues):
            # Check 1: CASE 4 (Fella suru: assistant sucks target penis)
            if cid == 4:
                if any(k in d for k in ['咥えてあげる', '舐めてあげる', '口でしてあげる', '吸ってあげる', 'くわえてあげる', 'お口でして']):
                    findings.append((cno, cid, 'CASE 4 主客逆転', 'キャラ受けなのに奉仕している', d))
            
            # Check 2: CASE 31 (Fellatio: target sucks assistant penis)
            elif cid == 31:
                if any(k in d for k in ['咥えてくれる', '吸ってくれる', '舐めてくれる', '口でしてくれる']):
                    findings.append((cno, cid, 'CASE 31 主客逆転', 'キャラ奉仕なのに受動になっている', d))
            
            # Check 3: CASE 67 (Ashikoki suru: assistant jerks target penis with foot)
            elif cid == 67:
                if any(k in d for k in ['あたしの足', '私の足', '踏んであげる', '踏みつけてあげる', 'シゴいてあげる', '足裏で扱いて', '足でしてあげる']):
                    findings.append((cno, cid, 'CASE 67 主客逆転', '助手にされる側なのにキャラが足で奉仕している', d))
                if any(k in d for k in ['顔、ぶつかる', '口で', '二人で一本']):
                    findings.append((cno, cid, 'CASE 67 内容不一致', '足コキなのに口や顔の描写が入っている', d))

            # Check 4: CASE 37 (Ashikoki: target jerks assistant with foot)
            elif cid == 37:
                if any(k in d for k in ['足で触られる', '足で踏まれる', '足裏でシゴかれる']):
                    findings.append((cno, cid, 'CASE 37 主客逆転', 'キャラ奉仕なのに足でされている', d))

            # Check 5: CASE 66 (W-Fella: target alone serves master & assistant 2 penises)
            elif cid == 66:
                if any(k in d for k in ['二人で、一本', '二人で一本', '二人で分け合', '二人では……。……顔が近すぎて', '一緒に舐め', '一緒にしゃぶ']):
                    findings.append((cno, cid, 'CASE 66 混同（68ダブルフェラ化）', '一人で二本相手なのに二人で一本になっている', d))

            # Check 6: CASE 68 (Double-Fella: target and assistant pair serve master 1 penis)
            elif cid == 68:
                if any(k in d for k in ['二本を相手', '二つの男根を一人で', '交互に二本', '二本も同時に']):
                    findings.append((cno, cid, 'CASE 68 混同（66Ｗフェラ化）', '二人で一本奉仕なのに一人で二本になっている', d))

            # Check 7: CASE 78 (Milk drinking: assistant drinks target's milk)
            elif cid == 78:
                if any(k in d for k in ['吸ってあげる', 'ごくごく飲んであげる', '私が飲んで', '出ないはず']):
                    findings.append((cno, cid, 'CASE 78 主客逆転/分泌矛盾', '飲まれる側/分泌前提なのに逆または出ないと言っている', d))

            # Check 8: CASE 79 (Milk squeeze: assistant squeezes target's breasts for milk)
            elif cid == 79:
                if any(k in d for k in ['出ない', '出もしない', '出るわけない', '出たりしない']):
                    findings.append((cno, cid, 'CASE 79 分泌矛盾', '母乳分泌前提なのに出ないと言っている', d))
                if any(k in d for k in ['搾ってあげる', 'しぼってあげる']):
                    findings.append((cno, cid, 'CASE 79 主客逆転', '搾られる側なのに搾ってあげる側になっている', d))

            # Check 9: CASE 23 (Reverse rape: target penetrates assistant)
            elif cid == 23:
                if any(k in d for k in ['抜いて', '入れないで', '貫かれて', '押し倒されて', 'わたしの中に挿入']):
                    findings.append((cno, cid, 'CASE 23 主客逆転', 'キャラ攻め（挿入する側）なのに挿入されている', d))

            # Check 10: CASE 193-195 (Active sex: target penetrates assistant)
            elif cid in [193, 194, 195]:
                if any(k in d for k in ['入れられて', '貫かれて', '中に広がる', '奥まで入って']):
                    findings.append((cno, cid, f'CASE {cid} 主客逆転', 'キャラ攻めなのに挿入されている', d))

            # Check 11: Transfer student direct address in non-master commands
            if cid not in [62, 64, 66, 68, 300, 301, 302, 303, 304, 305, 306, 307, 309, 310, 312, 313, 314, 315, 316, 318, 320, 321, 323, 340, 341, 342, 360, 361, 362, 363, 364, 365, 366, 367, 370, 371, 372, 381, 390, 392, 393]:
                if re.search(r'^(?:転校生(?:君|さん|くん)?[、…！!？?]|ねえ、転校生)', d):
                    findings.append((cno, cid, '相手誤認（転校生呼び）', '助手相手なのに転校生に話しかけている', d))

print(f"Total findings: {len(findings)}")

# Group by character
by_char = {}
for f in findings:
    cno = f[0]
    by_char.setdefault(cno, []).append(f)

for cno, f_list in sorted(by_char.items()):
    print(f"\n==================== K{cno:02d} ({len(f_list)} issues) ====================")
    for f in f_list:
        print(f"  [CASE {f[1]:3d}] {f[2]} ({f[3]})")
        print(f"    Line: {repr(f[4][:60])}")
