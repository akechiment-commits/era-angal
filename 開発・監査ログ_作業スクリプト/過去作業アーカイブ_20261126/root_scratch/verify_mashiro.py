# -*- coding: utf-8 -*-
import sys
import re

file_path = "ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB"

with open(file_path, "rb") as f:
    raw_bytes = f.read()

# 1. CP932 test
try:
    content = raw_bytes.decode("cp932")
    print("CP932 decode: PASS")
except UnicodeDecodeError as e:
    print(f"CP932 decode: FAIL: {e}")
    sys.exit(1)

# 2. CRLF test
lines_with_crlf = raw_bytes.count(b"\r\n")
total_newlines = raw_bytes.count(b"\n")
print(f"CRLF lines: {lines_with_crlf} / Total newlines: {total_newlines}")
if lines_with_crlf == total_newlines:
    print("Line endings (CRLF): PASS")
else:
    print("Line endings (CRLF): FAIL (mixed newlines found)")

# 3. Blanks test
blank_count = content.count("「」")
print(f"Blank slots count: {blank_count}")
if blank_count == 0:
    print("Blanks: PASS (0 remaining)")
else:
    print("Blanks: FAIL")

# 4. Check syntax balance: IF/ENDIF, SELECTCASE/ENDSELECT
lines = content.splitlines()
if_count = 0
endif_count = 0
select_count = 0
endselect_count = 0

for line in lines:
    s = line.strip()
    if s.startswith(";"):
        continue
    # basic check
    tokens = s.split()
    if not tokens:
        continue
    first = tokens[0]
    if first == "IF":
        if_count += 1
    elif first == "ENDIF":
        endif_count += 1
    elif first == "SELECTCASE":
        select_count += 1
    elif first == "ENDSELECT":
        endselect_count += 1

print(f"IF: {if_count}, ENDIF: {endif_count}")
print(f"SELECTCASE: {select_count}, ENDSELECT: {endselect_count}")
if if_count == endif_count and select_count == endselect_count:
    print("Block structures balance: PASS")
else:
    print("Block structures balance: WARNING (counts differ, checking nesting...)")

# 5. Character consistency checks
hibiki_markers = ["っち", "棗", "ひびき"]
fumi_markers = ["あたし", "深鳥", "ふみ"]

for hm in hibiki_markers:
    matches = [line for line in lines if hm in line and not line.strip().startswith(";")]
    if matches:
        print(f"HIBIKI marker '{hm}' found in non-comment lines ({len(matches)} occurrences):")
        for m in matches[:3]:
            print("  ", m)
    else:
        print(f"HIBIKI marker '{hm}': 0 found (PASS)")

for fm in fumi_markers:
    matches = [line for line in lines if fm in line and not line.strip().startswith(";")]
    if matches:
        print(f"FUMI marker '{fm}' found in non-comment lines ({len(matches)} occurrences):")
        for m in matches[:3]:
            print("  ", m)
    else:
        print(f"FUMI marker '{fm}': 0 found (PASS)")
