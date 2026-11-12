# -*- coding: utf-8 -*-
"""
Cross-check written dialogue against exact in-game specifications.
Scans characters: 1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71.
Identifies:
- Perspective / actor-receiver mismatches
- Command collisions (e.g. 66 vs 68, 37 vs 67, 4 vs 31)
- Condition conflicts (e.g. 78, 79 status prerequisite)
- Partner address mismatches
"""
import glob
import re
import sys

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

# Load specs
with open('scratch/full_157_specs.txt', 'r', encoding='utf-8') as f:
    specs_raw = f.read()

spec_dict = {}
for entry in specs_raw.strip().split('ID '):
    if not entry.strip():
        continue
    lines = entry.strip().splitlines()
    first = lines[0].split(':')
    cid = int(first[0].strip())
    cname = first[1].strip()
    text_lines = [l.strip() for l in lines if l.strip().startswith('PRINT')]
    spec_dict[cid] = {'name': cname, 'texts': text_lines}

# Parse characters
def parse_char(fpath):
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

report = []

for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    cases = parse_char(fpath)
    
    for cid, clines in sorted(cases.items()):
        dialogues = []
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip():
                dialogues.append(m_pr.group(1).strip())
        
        # Verify specific known collision pairs
        for d in dialogues:
            # 1. Collision: 66 vs 68
            if cid == 66:
                if any(w in d for w in ['二人で、一本', '二人で一本', '二人で分け合', '一緒に舐め', '顔が近すぎて、息も']):
                    report.append((cno, cid, 'CMD_COLLISION_66_68', 'CASE 66 has CASE 68 pair-cooperation dialogue', d))
            elif cid == 68:
                if any(w in d for w in ['二本を相手', '二つの男根を一人で', '交互に二本']):
                    report.append((cno, cid, 'CMD_COLLISION_68_66', 'CASE 68 has CASE 66 solo-dual dialogue', d))

            # 2. Collision: 37 vs 67
            if cid == 67: # assistant acts on target
                if any(w in d for w in ['あたしの足に、擦りつけて', 'あたしの足裏', 'あたしの足で、出させ', 'あたしの足でそんな顔', '足、つるかもしれね～だろ。あたし、運動部']):
                    report.append((cno, cid, 'ROLE_INVERSION_67', 'Target acts with feet instead of being acted upon by assistant', d))
            elif cid == 37: # target acts on assistant
                if any(w in d for w in ['足で触られると', '足で踏まれる', '足裏でシゴかれる']):
                    report.append((cno, cid, 'ROLE_INVERSION_37', 'Target is acted upon instead of acting with feet', d))

            # 3. Collision: 4 vs 31
            if cid == 4: # assistant acts on target
                if any(w in d for w in ['咥えてあげる', '舐めてあげる', '口でしてあげる', '吸ってあげる', 'くわえてあげる']):
                    report.append((cno, cid, 'ROLE_INVERSION_4', 'Target serves instead of being served', d))
            elif cid == 31: # target acts on assistant
                if any(w in d for w in ['咥えてくれるの', '吸ってくれるの', '舐めてくれるの']):
                    report.append((cno, cid, 'ROLE_INVERSION_31', 'Target is served instead of serving', d))

            # 4. Prerequisite: 78 & 79 (milk secretion)
            if cid == 79:
                if any(w in d for w in ['出るわけない', '出ないわよ', '何も出ないよ', 'コップ一杯分も出ない', '出もしない']):
                    report.append((cno, cid, 'PREREQ_CONTRADICTION_79', 'Denies secretion despite secretion prerequisite', d))
            elif cid == 78:
                if any(w in d for w in ['まだ、出ないはず', '出ないはず']):
                    report.append((cno, cid, 'PREREQ_CONTRADICTION_78', 'Denies secretion despite secretion prerequisite', d))

            # 5. Partner address: direct address in pure assistant scene
            if cid not in [62, 64, 66, 68, 300, 301, 302, 303, 304, 305, 306, 307, 309, 310, 312, 313, 314, 315, 316, 318, 320, 321, 323, 340, 341, 342, 360, 361, 362, 363, 364, 365, 366, 367, 370, 371, 372, 381, 390, 392, 393]:
                if re.match(r'^(?:転校生(?:君|さん|くん)?[、…！!？?])', d):
                    if any(w in d for w in ['もっと触って', 'キスして', '抱いて', '入れて']):
                        report.append((cno, cid, 'PARTNER_MISMATCH', 'Directly demanding action from master in assistant-only scene', d))

# Output clean summary
with open('scratch/audit_report_clean.txt', 'w', encoding='utf-8') as f:
    f.write(f"Total findings: {len(report)}\n\n")
    for r in report:
        f.write(f"K{r[0]:02d} | CASE {r[1]:3d} | {r[2]}\n")
        f.write(f"  Description: {r[3]}\n")
        f.write(f"  Excerpt: {r[4][:50]}\n\n")

print(f"Audit completed. Total issues: {len(report)}")
