# -*- coding: utf-8 -*-
import re

with open('ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

m = re.search(r'@KOJO_ASSI_COM_K66[\s\S]*?(?=\n@KOJO_HATED_REFUSAL_K66)', text)
body = m.group(0)

cases = list(re.finditer(r'CASE\s+(\d+)\s*(.*?)(?=\n)', body))
print('Total cases found in template:', len(cases))

with open('scratch/true_157_specs.txt', 'w', encoding='utf-8') as out:
    for i, c in enumerate(cases):
        c_num = int(c.group(1))
        c_comment = c.group(2).strip()
        next_pos = cases[i+1].start() if i+1 < len(cases) else len(body)
        sub = body[c.start():next_pos]
        sub_comments = [l.strip() for l in sub.splitlines() if l.strip().startswith(';')]
        out.write(f"{c_num}\t{c_comment}\t{' / '.join(sub_comments)}\n")

print('true_157_specs.txt written successfully')
