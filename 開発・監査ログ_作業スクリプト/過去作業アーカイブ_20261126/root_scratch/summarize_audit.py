# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/audit_report_clean.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('\n\n')[1:] # skip header

summary_by_type = {}
for e in entries:
    lines = e.strip().splitlines()
    header = lines[0] # e.g. "K01 | CASE  66 | CMD_COLLISION_66_68"
    desc = lines[1].replace('  Description: ', '')
    parts = [p.strip() for p in header.split('|')]
    c_id = parts[0]
    case_num = parts[1]
    err_type = parts[2]
    
    summary_by_type.setdefault(err_type, []).append((c_id, case_num, desc))

print(f"Total issue categories: {len(summary_by_type)}")
for et, items in summary_by_type.items():
    print(f"\n[{et}] ({len(items)} occurrences):")
    for it in items:
        print(f"  - Character {it[0]}, {it[1]}: {it[2]}")
