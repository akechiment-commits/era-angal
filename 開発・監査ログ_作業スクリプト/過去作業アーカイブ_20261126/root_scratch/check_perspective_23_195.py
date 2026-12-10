# -*- coding: utf-8 -*-
"""
Inspect dialogue lines for CASE 23, 193, 194, 195 across all 12 written characters.
Checks whether the character's perspective correctly reflects being ridden/penetrated into assistant,
or if there are contradictions/confusion in perspective.
"""
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]
target_cids = [23, 193, 194, 195]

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

out_lines = []
for cno in written_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    cases = parse_char(fpath)
    out_lines.append(f"=== K{cno:02d} ===")
    for cid in target_cids:
        clines = cases.get(cid, [])
        dialogues = []
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip():
                dialogues.append(m_pr.group(1).strip())
        out_lines.append(f"  CASE {cid} ({len(dialogues)} dialogues):")
        for d in dialogues:
            out_lines.append(f"    - {d}")

with open('scratch/perspective_check_23_195.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out_lines))

print(f"Dumped perspective check for {len(written_chars)} chars to scratch/perspective_check_23_195.txt")
