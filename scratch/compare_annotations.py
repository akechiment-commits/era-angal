# -*- coding: utf-8 -*-
import glob
import re

# Find files
k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]

print('K67 target file:', k67_file)
print('Template target file:', tmpl_file)

def extract_assi_cases(filepath):
    with open(filepath, 'r', encoding='cp932') as f:
        lines = f.readlines()
    in_assi = False
    cases = {}
    current_case = None
    header_lines = []
    for line in lines:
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
                cases[current_case]['headers'] = header_lines
            current_case = int(m.group(1))
            cases[current_case] = {'line': line, 'inline_comment': m.group(2), 'headers': []}
            header_lines = []
        elif current_case is not None:
            if line.strip().startswith(';'):
                header_lines.append(line)
            elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
                cases[current_case]['headers'] = header_lines
                header_lines = []
    if current_case is not None and header_lines:
        cases[current_case]['headers'] = header_lines
    return cases

tmpl_cases = extract_assi_cases(tmpl_file)
k67_cases = extract_assi_cases(k67_file)

print(f'Template cases count: {len(tmpl_cases)}')
print(f'K67 cases count: {len(k67_cases)}')
diff_keys = set(tmpl_cases.keys()) ^ set(k67_cases.keys())
print(f'Case keys difference: {diff_keys}')

missing_in_k67 = []
for cid, data in k67_cases.items():
    inline = data['inline_comment'].strip().lstrip(';\t ')
    if not inline:
        missing_in_k67.append(cid)

missing_in_tmpl = []
for cid, data in tmpl_cases.items():
    inline = data['inline_comment'].strip().lstrip(';\t ')
    if not inline:
        missing_in_tmpl.append(cid)

print(f'K67 missing inline comment names count: {len(missing_in_k67)}, IDs: {missing_in_k67}')
print(f'Template missing inline comment names count: {len(missing_in_tmpl)}, IDs: {missing_in_tmpl}')
