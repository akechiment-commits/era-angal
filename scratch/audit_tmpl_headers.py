# -*- coding: utf-8 -*-
import glob
import re

train_csv = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            train_csv[int(parts[0])] = parts[1].strip()

tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932') as f:
    tmpl_lines = f.readlines()

in_assi = False
tmpl_headers = {}
current_case = None
buf = []
for line in tmpl_lines:
    if '@KOJO_ASSI_COM' in line:
        in_assi = True
        continue
    elif in_assi and line.strip().startswith('@KOJO_'):
        break
    if not in_assi:
        continue
    
    m = re.match(r'^\s*CASE\s+(\d+)(.*)$', line)
    if m:
        if current_case is not None:
            tmpl_headers[current_case] = (case_raw, buf)
        current_case = int(m.group(1))
        case_raw = line.rstrip()
        buf = []
    elif current_case is not None:
        if line.strip().startswith(';'):
            buf.append(line.rstrip())
        elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
            tmpl_headers[current_case] = (case_raw, buf)
            current_case = None
            buf = []

print(f'Parsed {len(tmpl_headers)} cases from template.')

# Check every case:
# 1. Has CSV command name
# 2. Number of comment lines
# 3. Content of comments
issues = []
for cid, (case_raw, comments) in sorted(tmpl_headers.items()):
    csv_name = train_csv.get(cid, 'UNKNOWN')
    
    # check inline comment
    parts = case_raw.split(';', 1)
    inline_name = parts[1].strip() if len(parts) > 1 else ''
    
    # check if inline_name is missing or empty
    if not inline_name:
        issues.append((cid, 'MISSING_INLINE_NAME', csv_name, case_raw, comments))
    
    # check comment lines
    if len(comments) == 0:
        issues.append((cid, 'NO_COMMENTS', csv_name, case_raw, comments))

print(f'Total issues found: {len(issues)}')
for iss in issues:
    print(f'Case {iss[0]} ({iss[2]}): {iss[1]} -> raw: {repr(iss[3])}, comments count: {len(iss[4])}')
