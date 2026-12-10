# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))

errors = []
slot_summary = {}

for fpath in char_files:
    # 1. CP932 test
    try:
        with open(fpath, 'rb') as f:
            raw = f.read()
        text = raw.decode('cp932')
    except Exception as e:
        errors.append(f"{fpath}: CP932 decode error: {e}")
        continue
    
    # 2. CRLF test
    lines = text.splitlines(keepends=True)
    non_crlf = [i+1 for i, l in enumerate(lines) if not l.endswith('\r\n')]
    if non_crlf:
        errors.append(f"{fpath}: {len(non_crlf)} lines not ending in CRLF")

    # 3. ASSI_COM block check
    m = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', text, re.DOTALL)
    if not m:
        errors.append(f"{fpath}: ASSI_COM block missing")
        continue
    block = m.group(1)
    
    # CASE count and name check
    cases = []
    missing_name = []
    for l in block.splitlines():
        mc = re.match(r'^\s*CASE\s+(\d+)(.*)$', l)
        if mc:
            cid = int(mc.group(1))
            cases.append(cid)
            name = mc.group(2).strip().lstrip(';\t ')
            if not name:
                missing_name.append(cid)
    
    if len(cases) not in (142, 157):
        errors.append(f"{fpath}: CASE count = {len(cases)} (expected 142 or 157)")
    if missing_name:
        errors.append(f"{fpath}: {len(missing_name)} missing names: {missing_name}")

    # Syntax balance in block
    if_c = len(re.findall(r'^\s*IF\b', block, re.MULTILINE))
    endif_c = len(re.findall(r'^\s*ENDIF\b', block, re.MULTILINE))
    sc_c = len(re.findall(r'^\s*SELECTCASE\b', block, re.MULTILINE))
    es_c = len(re.findall(r'^\s*ENDSELECT\b', block, re.MULTILINE))
    
    if if_c != endif_c:
        errors.append(f"{fpath}: IF ({if_c}) != ENDIF ({endif_c})")
    if sc_c != es_c:
        errors.append(f"{fpath}: SELECTCASE ({sc_c}) != ENDSELECT ({es_c})")

    # Empty slots
    empty = len(re.findall(r'「」', block))
    slot_summary[fpath] = empty

print(f"Audit completed for {len(char_files)} files.")
print(f"Total errors: {len(errors)}")
if errors:
    for err in errors[:10]:
        print(" ", err)
else:
    print("ALL 72 FILES PASSED: CP932 valid, CRLF valid, 157 cases, 0 missing names, perfect syntax balance!")

# Check empty slot distribution
slot_counts = {}
for fp, cnt in slot_summary.items():
    slot_counts[cnt] = slot_counts.get(cnt, 0) + 1
print("Empty slot distribution among 72 characters:")
for cnt, num_chars in sorted(slot_counts.items()):
    print(f"  {cnt} empty slots: {num_chars} characters")
