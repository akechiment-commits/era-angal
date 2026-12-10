# -*- coding: utf-8 -*-
"""
Extract exact in-game specifications for all 157 commands in KOJO_ASSI_COM.
Sources:
1. ERB/COMF/COMF{cid}.ERB
2. ERB/EVENT_M_調教メッセージ.ERB (@TRAIN_MESSAGE_COM{cid})
3. CSV/TRAIN.CSV
Outputs a comprehensive, objective specification table.
"""
import glob
import re
import os
import sys

# 1. Parse TRAIN.CSV
csv_names = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932', errors='ignore') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            cid = int(parts[0])
            if cid not in csv_names or not line.startswith(';'):
                csv_names[cid] = parts[1].strip()

csv_names[64] = "３Ｐ"
csv_names[87] = "岩清水"
csv_names[88] = "乱れ牡丹"

# 2. Get 157 case IDs
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()

m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', text, re.DOTALL)
case_ids = [int(x) for x in re.findall(r'CASE\s+(\d+)', m.group(0))]

with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932', errors='ignore') as f:
    event_m = f.read()

specs = []

for cid in case_ids:
    cname = csv_names.get(cid, '不明')
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    comf_content = ''
    if os.path.exists(comf_path):
        with open(comf_path, 'r', encoding='cp932', errors='ignore') as f:
            comf_content = f.read()
            
    # Find train message
    msg_block = ''
    m_msg = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', event_m, re.DOTALL)
    if m_msg:
        msg_block = m_msg.group(0)
    else:
        m_msg2 = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', comf_content, re.DOTALL)
        if m_msg2:
            msg_block = m_msg2.group(0)
            
    # Extract descriptive PRINT lines
    desc_lines = []
    source = msg_block if msg_block else comf_content
    for line in source.splitlines():
        l_str = line.strip()
        if any(l_str.startswith(p) for p in ['PRINTFORMW', 'PRINTFORML', 'PRINTFORM', 'PRINTW', 'PRINTL']):
            # skip debug/internal prints
            if not any(k in l_str for k in ['EXPNAME', 'ABLNAME', 'MARKNAME', 'PALAMNAME', 'TALENTNAME', '実行値', 'LV,']):
                desc_lines.append(l_str)

    # Check prerequisites from COMF
    prereqs = []
    if comf_content:
        for line in comf_content.splitlines():
            l_str = line.strip()
            if l_str.startswith(';') and any(k in l_str for k in ['必須', 'じゃないと', '中じゃないと', '処女', '母乳体質', 'オトコ', 'ふたなり']):
                prereqs.append(l_str.lstrip(';').strip())

    specs.append({
        'cid': cid,
        'cname': cname,
        'has_comf': bool(comf_content),
        'has_msg': bool(msg_block),
        'prereqs': prereqs[:3],
        'desc_lines': desc_lines[:5]
    })

# Save full specs to scratch
with open('scratch/full_157_specs.txt', 'w', encoding='utf-8') as f:
    for s in specs:
        f.write(f"ID {s['cid']:3d}: {s['cname']}\n")
        if s['prereqs']:
            f.write(f"  Prereqs: {', '.join(s['prereqs'])}\n")
        f.write("  Text:\n")
        for d in s['desc_lines']:
            f.write(f"    {d}\n")
        f.write("\n")

print(f"Extracted specifications for all {len(specs)} commands into scratch/full_157_specs.txt")
