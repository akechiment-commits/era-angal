# -*- coding: utf-8 -*-
import glob, re

def inspect_functions(fpath):
    with open(fpath, 'r', encoding='cp932') as fp:
        text = fp.read()
    
    # Split by @function
    funcs = re.split(r'(?m)^(?=@)', text)
    func_info = {}
    for fn in funcs:
        lines = fn.strip().splitlines()
        if not lines: continue
        fn_header = lines[0].strip()
        fn_name = fn_header.split()[0].lstrip('@').split(',')[0]
        
        # Check comments for "意: ... 分岐" or "で分岐"
        branch_hints = [l for l in lines if '分岐' in l or 'SELECT' in l]
        # Check actual control structures
        has_select = any(l.strip().startswith('SELECTCASE') for l in lines)
        select_cases = [l.strip() for l in lines if l.strip().startswith('CASE ')]
        has_if = any(l.strip().startswith('IF ') for l in lines)
        if_conds = [l.strip() for l in lines if l.strip().startswith('IF ') or l.strip().startswith('ELSEIF ')]
        
        # Check dialog count
        dialog_lines = [l for l in lines if re.search(r'PRINTFORMW?\s+[「\"]', l)]
        non_empty_dialogs = [l for l in lines if re.search(r'PRINTFORMW?\s+[「\"][^」\"]+[」\"]', l)]
        
        func_info[fn_name] = {
            'header': fn_header,
            'branch_hints': branch_hints,
            'has_select': has_select,
            'select_cases': select_cases,
            'has_if': has_if,
            'if_conds': if_conds,
            'dialog_count': len(dialog_lines),
            'non_empty': len(non_empty_dialogs),
            'lines_count': len(lines)
        }
    return func_info

# Inspect template
tmpl_path = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
tmpl_info = inspect_functions(tmpl_path)

# Inspect Hotori (CHAR_70)
hotori_path = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
hotori_info = inspect_functions(hotori_path)

# Inspect Hibiki (CHAR_71)
hibiki_path = glob.glob('ERB/CHAR/CHAR_71_*_新設.ERB')[0]
hibiki_info = inspect_functions(hibiki_path)

# Inspect Hajime (CHAR_69)
hajime_path = glob.glob('ERB/CHAR/CHAR_69_*_新設.ERB')[0]
hajime_info = inspect_functions(hajime_path)

# Compare functions
print(f'Template has {len(tmpl_info)} functions')
print(f'Hotori has {len(hotori_info)} functions')

for fn_name, t_data in tmpl_info.items():
    # find corresponding in hotori
    h_data = None
    for k in hotori_info:
        if fn_name.replace('K1', '').replace('_1', '') == k.replace('K70', '').replace('_70', ''):
            h_data = hotori_info[k]
            break
    
    # Check if template or comments mention branches but function has few dialogs or no branches
    comments = ' '.join(t_data['branch_hints'])
    h_dialogs = h_data['dialog_count'] if h_data else 0
    t_dialogs = t_data['dialog_count']
    
    # Look for functions where comments say 分岐 but has_select is False or case count is low
    suspicious = False
    if '分岐' in comments and not t_data['has_select'] and len(t_data['if_conds']) <= 1:
        suspicious = True
    
    if suspicious or (h_data and h_data['dialog_count'] <= 3 and '分岐' in comments):
        print(f'=== Suspicious: {fn_name} ===')
        print(f'  Comments hints: {comments[:120]}')
        print(f'  Template: select={t_data["has_select"]} (cases={len(t_data["select_cases"])}), if={len(t_data["if_conds"])}, dialogs={t_dialogs}')
        if h_data:
            print(f'  Hotori:   select={h_data["has_select"]} (cases={len(h_data["select_cases"])}), if={len(h_data["if_conds"])}, dialogs={h_dialogs} (non-empty={h_data["non_empty"]})')
