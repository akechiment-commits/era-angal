# -*- coding: utf-8 -*-
"""
Exhaustive alignment scan: Check if dialogue content in all 157 commands
matches the actual command name from TRAIN.CSV / COMF.
Identifies commands where dialogue was written for a completely different command
due to historical command ID shifts.
"""
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Parse active TRAIN.CSV
active_csv = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932', errors='ignore') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            cid = int(parts[0])
            if cid not in active_csv or not line.startswith(';'):
                active_csv[cid] = parts[1].strip()

active_csv[64] = "３Ｐ"
active_csv[87] = "岩清水"
active_csv[88] = "乱れ牡丹"

# 2. Get case IDs
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()
m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', text, re.DOTALL)
case_ids = [int(x) for x in re.findall(r'CASE\s+(\d+)', m.group(0))]

# 3. Parse K01, K02, K04, K68 as representative samples
sample_chars = [1, 2, 4, 68]
char_cases = {}
for cno in sample_chars:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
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
        mc = re.match(r'^\s*CASE\s+(\d+)', l)
        if mc:
            if cur_cid is not None:
                cases[cur_cid] = cur_lines
            cur_cid = int(mc.group(1))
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
    char_cases[cno] = cases

full_report = []

for cid in case_ids:
    cname = active_csv.get(cid, '不明')
    # collect dialogues from sample chars
    samples = []
    for cno in sample_chars:
        clines = char_cases[cno].get(cid, [])
        for l in clines:
            m_pr = re.search(r'PRINTFORMW\s*「(.*?)」', l)
            if m_pr and m_pr.group(1).strip() and m_pr.group(1).strip() != 'PRINTFORMW 「」':
                samples.append((cno, m_pr.group(1).strip()))
                break
                
    full_report.append({
        'cid': cid,
        'cname': cname,
        'samples': samples
    })

with open('scratch/all_157_dialogue_samples.txt', 'w', encoding='utf-8') as f:
    for item in full_report:
        f.write(f"CASE {item['cid']:3d}: [{item['cname']}]\n")
        for cno, d in item['samples']:
            f.write(f"  K{cno:02d}: {d[:60]}\n")
        f.write("\n")

print(f"Dumped samples for all {len(full_report)} commands.")
