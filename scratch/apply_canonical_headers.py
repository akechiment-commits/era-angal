# -*- coding: utf-8 -*-
import json
import glob
import re

with open('scratch/canonical_headers.json', 'r', encoding='utf-8') as f:
    canonical_headers = json.load(f)
# keys are string, convert to int
canonical_headers = {int(k): v for k, v in canonical_headers.items()}

def update_file_headers(filepath):
    with open(filepath, 'r', encoding='cp932') as f:
        lines = f.readlines()
    
    in_assi = False
    new_lines = []
    i = 0
    total_replaced = 0
    
    while i < len(lines):
        line = lines[i]
        if '@KOJO_ASSI_COM' in line:
            in_assi = True
            new_lines.append(line)
            i += 1
            continue
        elif in_assi and line.strip().startswith('@KOJO_'):
            in_assi = False
            new_lines.append(line)
            i += 1
            continue
        
        if not in_assi:
            new_lines.append(line)
            i += 1
            continue
        
        # Check if line is CASE xxx
        m = re.match(r'^\s*CASE\s+(\d+)', line)
        if m:
            cid = int(m.group(1))
            if cid in canonical_headers:
                # Add canonical header
                for h in canonical_headers[cid]:
                    new_lines.append(h + '\r\n')
                total_replaced += 1
                i += 1
                # Skip existing old comments until body starts (IF or A =)
                while i < len(lines):
                    next_l = lines[i]
                    if next_l.strip().startswith(';') or next_l.strip() == '':
                        i += 1
                    else:
                        break
                continue
            else:
                new_lines.append(line)
                i += 1
        else:
            new_lines.append(line)
            i += 1

    with open(filepath, 'wb') as f:
        for l in new_lines:
            f.write(l.encode('cp932'))
    
    return total_replaced

# 1. Update template
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
tmpl_count = update_file_headers(tmpl_file)
print(f"Template {tmpl_file}: replaced {tmpl_count} case headers.")

# 2. Update K67
k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
k67_count = update_file_headers(k67_file)
print(f"K67 {k67_file}: replaced {k67_count} case headers.")
