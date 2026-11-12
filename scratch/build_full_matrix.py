# -*- coding: utf-8 -*-
"""
Build complete actor-receiver matrix for all 157 commands in KOJO_ASSI_COM.
Extracts the EXACT interaction from TRAIN_MESSAGE and COMF files:
- Who is doing the action? (PLAYER=Assistant, TARGET=Character, MASTER=Player, or Both/Pair)
- Who is receiving the action?
- What physical positions/roles are described?
"""
import glob
import re
import os
import sys

# Get all 157 case IDs
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()
m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', text, re.DOTALL)
case_ids = [int(x) for x in re.findall(r'CASE\s+(\d+)', m.group(0))]

with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932', errors='ignore') as f:
    event_m = f.read()

matrix = {}

for cid in case_ids:
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    comf_txt = ''
    if os.path.exists(comf_path):
        with open(comf_path, 'r', encoding='cp932', errors='ignore') as f:
            comf_txt = f.read()

    # Search train message
    m_msg = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', event_m, re.DOTALL)
    msg_txt = m_msg.group(0) if m_msg else ''
    if not msg_txt:
        m_msg2 = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', comf_txt, re.DOTALL)
        msg_txt = m_msg2.group(0) if m_msg2 else ''

    # Analyze who acts on whom
    # Keywords in PRINT lines
    combined = msg_txt if msg_txt else comf_txt
    print_lines = [l.strip() for l in combined.splitlines() if any(l.strip().startswith(p) for p in ['PRINTFORMW', 'PRINTFORM', 'PRINTL', 'PRINTW'])]

    matrix[cid] = {
        'cid': cid,
        'prints': print_lines[:8]
    }

with open('scratch/matrix_157_raw.txt', 'w', encoding='utf-8') as f:
    for cid in case_ids:
        f.write(f"=== CASE {cid} ===\n")
        for p in matrix[cid]['prints']:
            f.write(f"  {p}\n")
        f.write("\n")

print(f"Matrix built for {len(matrix)} commands.")
