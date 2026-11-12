# -*- coding: utf-8 -*-
"""
KOUJO_TEMPLATE_新設場面編.ERB から先頭スタブ用 RETURN 0 を削除するスクリプト
"""

tmpl = 'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'

with open(tmpl, 'r', encoding='cp932') as f:
    lines = f.readlines()

new_lines = []
target_funcs = [
    '@KOJO_HATED_COM_K1',
    '@KOJO_HATED_PARTNER_K1',
    '@KOJO_HATED_START_K1',
    '@KOJO_HATED_END_K1',
    '@KOJO_ASSI_COM_K0',
    '@KOJO_HATED_REFUSAL_K1',
    '@KOJO_HATED_ORGASM_K1',
    '@KOJO_HATED_SHOOT_K1',
    '@KOJO_HATED_MILK_K1',
    '@KOJO_HATED_LEAVE_K1',
    '@KOJO_HATED_APPOINT_K1',
    '@KOJO_HATED_MORNING_K1',
    '@KOJO_HATED_REST_K1',
    '@KOJO_HATED_TAIKI_K1',
    '@KOJO_HATED_EVENTCOM_K1',
    '@KOJO_HATED_COUNTER_K1',
    '@KOJO_HATED_FAINT_K1',
    '@KOJO_HATED_NINSIN_K1',
    '@KOJO_HATED_SELF_K1',
    '@KOJO_HATED_UNDRESS_K1',
    '@KOJO_NOCONSENT_UNDRESS_K1',
    '@KOJO_HATED_CMDFAIL_K1',
    '@KOJO_MEMORY_ERASE_K1',
]

in_target = False
removed_count = 0

i = 0
while i < len(lines):
    line = lines[i]
    # 対象関数に入ったか
    for fn in target_funcs:
        if line.startswith(fn):
            in_target = True
            break
    
    # 対象関数内で直後の RETURN 0 を1回だけ除去
    if in_target and line.strip() == 'RETURN 0':
        print(f"Removing RETURN 0 at line {i+1}")
        removed_count += 1
        in_target = False
        i += 1
        continue
    elif line.startswith('@'):
        in_target = False
        for fn in target_funcs:
            if line.startswith(fn):
                in_target = True
                break

    new_lines.append(line)
    i += 1

print(f"Total RETURN 0 removed from template: {removed_count}")

with open(tmpl, 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(new_lines)

print("Saved to", tmpl)
