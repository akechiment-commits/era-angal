# -*- coding: utf-8 -*-
"""
Examine the exact mechanics of all 157 commands in KOJO_ASSI_COM.
Extracts:
- COMF header comments and PRINTL
- SOURCE calculations (who gets what pleasure/pain/service)
- TRAIN_MESSAGE text (who touches whom, who penetrates whom, who serves whom)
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
    event_m_text = f.read()

mechanics = []

for cid in case_ids:
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    comf_text = ''
    if os.path.exists(comf_path):
        with open(comf_path, 'r', encoding='cp932', errors='ignore') as f:
            comf_text = f.read()
            
    # Check TRAIN_MESSAGE in EVENT_M or COMF
    train_msg = ''
    m_msg = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', event_m_text, re.DOTALL)
    if m_msg:
        train_msg = m_msg.group(0)
    else:
        m_msg2 = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', comf_text, re.DOTALL)
        if m_msg2:
            train_msg = m_msg2.group(0)
            
    # Extract descriptive lines from train_msg or comf
    desc_lines = []
    if train_msg:
        for l in train_msg.splitlines():
            l_str = l.strip()
            if l_str.startswith('PRINTFORMW') or l_str.startswith('PRINTFORML') or l_str.startswith('PRINTFORM'):
                desc_lines.append(l_str)
    elif comf_text:
        for l in comf_text.splitlines():
            l_str = l.strip()
            if l_str.startswith('PRINTFORMW') or l_str.startswith('PRINTFORML') or l_str.startswith('PRINTFORM'):
                desc_lines.append(l_str)

    mechanics.append({
        'cid': cid,
        'has_comf': bool(comf_text),
        'has_msg': bool(train_msg),
        'desc_lines': desc_lines[:6]
    })

with open('scratch/all_157_mechanics.txt', 'w', encoding='utf-8') as f:
    for m in mechanics:
        f.write(f"=== CASE {m['cid']:3d} (COMF:{m['has_comf']}, MSG:{m['has_msg']}) ===\n")
        for d in m['desc_lines']:
            f.write(f"  {d}\n")
        f.write("\n")

print(f"Generated mechanics summary for all {len(mechanics)} commands.")
