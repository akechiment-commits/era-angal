# -*- coding: utf-8 -*-
import re, os

# Load TRAIN.CSV
train_map = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for line in f:
        line = line.strip()
        if not line: continue
        parts = line.split(',')
        if len(parts) >= 2:
            num_str = parts[0].replace(';', '').strip()
            name_str = parts[1].strip()
            try:
                cnum = int(num_str)
                if cnum not in train_map or not line.startswith(';'):
                    train_map[cnum] = name_str
            except:
                pass

# Load K67
target_file = 'ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB'
with open(target_file, 'r', encoding='cp932') as f:
    text = f.read()

func_start = text.find('@KOJO_ASSI_COM_K67')
func_end = text.find('\n@', func_start + 1)
func_body = text[func_start:func_end]

cases = re.findall(r'(\t*CASE\s+(\d+)\b[^\n]*\n(?:[ \t]*;[^\n]*\n)*)', func_body)

with open('scratch/audit_all_157_annotations_utf8.txt', 'w', encoding='utf-8') as out:
    for header, cnum in cases:
        cnum = int(cnum)
        cname_csv = train_map.get(cnum, '不明')
        out.write(f"=== CASE {cnum} (CSV: {cname_csv}) ===\n")
        out.write(header.strip() + "\n\n")

print(f"Exported {len(cases)} annotations to scratch/audit_all_157_annotations_utf8.txt")
