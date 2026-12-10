# -*- coding: utf-8 -*-
import json
import glob
import re

with open('scratch/canonical_headers.json', 'r', encoding='utf-8') as f:
    canonical_headers = json.load(f)
canonical_headers = {int(k): v for k, v in canonical_headers.items()}

def fix_file_crlf(filepath):
    with open(filepath, 'r', encoding='cp932', newline='') as f:
        content = f.read()
    
    # Normalize all line endings to \r\n first
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    lines = content.split('\n')
    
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
        
        m = re.match(r'^\s*CASE\s+(\d+)', line)
        if m:
            cid = int(m.group(1))
            if cid in canonical_headers:
                for h in canonical_headers[cid]:
                    new_lines.append(h)
                total_replaced += 1
                i += 1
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

    # Join with \r\n
    output_text = '\r\n'.join(new_lines)
    with open(filepath, 'wb') as f:
        f.write(output_text.encode('cp932'))
    
    return total_replaced

tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
tmpl_count = fix_file_crlf(tmpl_file)
print(f"Template: replaced {tmpl_count} headers.")

k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
k67_count = fix_file_crlf(k67_file)
print(f"K67: replaced {k67_count} headers.")
