# -*- coding: utf-8 -*-
"""
Apply verified canonical annotations for KOJO_ASSI_COM to all 72 CHAR files.
Preserves:
- Exact function signature (@KOJO_ASSI_COM_K{NO})
- All dialogue content, branches, and empty slots
- CRLF and CP932 encoding
"""
import json
import glob
import re

with open('scratch/canonical_headers.json', 'r', encoding='utf-8') as f:
    canonical_headers = json.load(f)
canonical_headers = {int(k): v for k, v in canonical_headers.items()}

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))
print(f'Total target files: {len(char_files)}')

def update_file(filepath):
    with open(filepath, 'r', encoding='cp932', newline='') as f:
        content = f.read()
    
    # Normalize line endings to \n temporarily for clean splitting
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    lines = content.split('\n')
    
    in_assi = False
    new_lines = []
    i = 0
    replaced_count = 0
    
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
                # Add canonical header lines
                for h in canonical_headers[cid]:
                    new_lines.append(h)
                replaced_count += 1
                i += 1
                # Skip old comments and blank lines until body starts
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

    # Join with \r\n and write back
    out_text = '\r\n'.join(new_lines)
    with open(filepath, 'wb') as f:
        f.write(out_text.encode('cp932'))
    
    return replaced_count

results = []
for fpath in char_files:
    cnt = update_file(fpath)
    results.append((fpath, cnt))

print(f"Updated {len(results)} files.")
mismatches = [r for r in results if r[1] != 157]
if mismatches:
    print(f"Warning: Files with != 157 replacements: {len(mismatches)}")
    for m in mismatches:
        print(f"  {m[0]}: {m[1]} replacements")
else:
    print("All 72 files successfully replaced 157 headers each!")
