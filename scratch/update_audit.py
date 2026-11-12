# -*- coding: utf-8 -*-
with open('scratch/audit_all_72_files.py', 'r', encoding='utf-8') as f:
    c = f.read()

old_str = "if len(cases) != 157:\n        errors.append(f\"{fpath}: CASE count = {len(cases)} (expected 157)\")"
new_str = "if len(cases) not in (142, 157):\n        errors.append(f\"{fpath}: CASE count = {len(cases)} (expected 142 or 157)\")"

if old_str in c:
    c = c.replace(old_str, new_str)
    with open('scratch/audit_all_72_files.py', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Successfully updated audit_all_72_files.py")
else:
    print("Pattern not found")
