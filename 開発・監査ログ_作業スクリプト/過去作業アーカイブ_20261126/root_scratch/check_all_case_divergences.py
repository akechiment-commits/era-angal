# -*- coding: utf-8 -*-
"""
Exhaustive cross-character perspective comparison across ALL 157 commands.
For every single command from 0 to 393:
1. Parse dialogue from all 12 written characters.
2. Compare the actor/receiver direction among characters.
3. Check against TRAIN_MESSAGE / COMF mechanics.
Outputs a complete divergence report.
"""
import glob
import re
import os
import sys

written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

# Load matrix
with open('scratch/matrix_157_raw.txt', 'r', encoding='utf-8') as f:
    matrix_raw = f.read()

matrix = {}
for entry in matrix_raw.strip().split('=== CASE '):
    if not entry.strip():
        continue
    lines = entry.strip().splitlines()
    cid = int(lines[0].split()[0])
    prints = [l.strip() for l in lines[1:] if l.strip()]
    matrix[cid] = prints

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

# Extract dialogue summary for each cid and each char
all_case_ids = sorted(matrix.keys())

divergence_report = []

for cid in all_case_ids:
    char_dialogues = {}
    for cno in written_chars:
        clines = char_cases[cno].get(cid, [])
        d_list = []
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip() and m_pr.group(1).strip() != 'PRINTFORMW 「」':
                d_list.append(m_pr.group(1).strip())
        char_dialogues[cno] = d_list

    # Classify direction for this command across characters
    # Check indicators:
    # A: target active (target does action to assistant / target penetrates / target on top)
    # P: target passive (assistant does action to target / assistant penetrates / assistant on top)
    # M: mutual / cooperative
    char_perspectives = {}
    for cno, d_list in char_dialogues.items():
        if not d_list:
            continue
        full_d = ' '.join(d_list)
        
        # Check active indicators
        active_score = 0
        passive_score = 0
        
        # Words indicating target is active (doing to assistant)
        if any(w in full_d for w in ['あたしが上', '私が上', 'わたしが上', 'うちが上', 'あたしが攻め', 'わたしが攻め', 'アタシが攻め', 'あたしから入れる', 'わたしから入れる', '動かすの、わたし', '動かすの、あたし', 'リードしてあげる', '押し倒してあげる', 'してあげるね', 'シゴいてあげる', '跨がってあげる']):
            active_score += 2
        if any(w in full_d for w in ['相手の顔が、目の前で変わる', '反応が、全部見える', '声、出てるよ', '奥まで突いてあげる', '貫いちゃう']):
            active_score += 1
            
        # Words indicating target is passive (being done by assistant)
        if any(w in full_d for w in ['上に乗られる', '跨がられる', '跨がって動いて', '下から支えて', '逃げ場が、ない', 'されるがままで', '相手が動く', '乗ってる……', '下から突き上げる', '好きに動いて']):
            passive_score += 2
        if any(w in full_d for w in ['触られてる', '愛撫される', '搾られる', '吸われる', '入れられる', '奥まで入って', 'みっちり広げられて']):
            passive_score += 1

        if active_score > passive_score:
            char_perspectives[cno] = ('ACTIVE', active_score, d_list[0][:40])
        elif passive_score > active_score:
            char_perspectives[cno] = ('PASSIVE', passive_score, d_list[0][:40])
        else:
            char_perspectives[cno] = ('NEUTRAL/MIXED', 0, d_list[0][:40] if d_list else '')

    # Check if there is a divergence among characters
    persp_types = set(p[0] for p in char_perspectives.values() if p[0] != 'NEUTRAL/MIXED')
    if len(persp_types) > 1:
        divergence_report.append({
            'cid': cid,
            'train_msg': matrix[cid][:3],
            'perspectives': char_perspectives
        })

with open('scratch/all_case_divergences.txt', 'w', encoding='utf-8') as f:
    f.write(f"Total commands with perspective divergence among characters: {len(divergence_report)}\n\n")
    for div in divergence_report:
        f.write(f"=== CASE {div['cid']} ===\n")
        f.write("Train message sample:\n")
        for tm in div['train_msg']:
            f.write(f"  {tm}\n")
        f.write("Character perspectives:\n")
        for cno, (ptype, score, sample) in sorted(div['perspectives'].items()):
            f.write(f"  K{cno:02d}: {ptype} -> {sample}\n")
        f.write("\n")

print(f"Divergence check finished. Found {len(divergence_report)} commands with split perspectives.")
