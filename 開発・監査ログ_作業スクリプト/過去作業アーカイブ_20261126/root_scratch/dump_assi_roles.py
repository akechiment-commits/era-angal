# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

in_assi = False
with open('scratch/dump_assi_roles.txt', 'w', encoding='utf-8') as out:
    for i, line in enumerate(lines):
        if line.startswith('@KOJO_ASSI_COM_K67'):
            in_assi = True
            continue
        if in_assi:
            if line.startswith('@'):
                break
            if line.strip().startswith('CASE '):
                cur_case = line.strip()
                comments = []
                for k in range(i+1, min(len(lines), i+8)):
                    l_str = lines[k].strip()
                    if l_str.startswith(';'):
                        comments.append(l_str)
                    elif l_str.startswith('IF'):
                        break
                out.write(f"{cur_case} ||| {' // '.join(comments)}\n")

print("Dumped assi roles.")
