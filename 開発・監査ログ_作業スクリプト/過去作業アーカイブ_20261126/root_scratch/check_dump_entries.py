# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/k67_headers_dump.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('\n\n')
print(f'Total entries in dump: {len(entries)}')

for entry in entries:
    lines = entry.splitlines()
    case_line = lines[0]
    cid = int(case_line.split()[1].rstrip(':'))
    raw_line = lines[1]
    cmts = lines[2:]
    
    # Check if raw_line has missing command name
    # raw_line format: "  raw: \tCASE 12\t;"
    case_part = raw_line.replace('  raw: ', '')
    parts = case_part.split(';', 1)
    cname = parts[1].strip() if len(parts) > 1 else ''
    
    if not cname:
        print(f'Case {cid}: missing command name on CASE line!')
    if len(cmts) < 2:
        # report commands with fewer than 2 comments
        pass
