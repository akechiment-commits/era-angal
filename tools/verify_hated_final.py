# -*- coding: utf-8 -*-
import sys

target_files = [
    'ERB/TRAIN_MESSAGE_HATED_嫌悪地の文.ERB',
    'ERB/CHAR/CHAR_01_三善かなえ_新設.ERB',
    'ERB/CHAR/CHAR_02_北川ゆき_新設.ERB',
    'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'
]

all_ok = True

for path in target_files:
    with open(path, 'rb') as f:
        data = f.read()

    # 1. Encoding check
    try:
        decoded = data.decode('cp932')
    except Exception as e:
        print(f"[FAIL] Encoding error in {path}: {e}")
        all_ok = False
        continue

    # 2. Line ending check
    if b'\r\n' not in data or b'\n' in data.replace(b'\r\n', b''):
        print(f"[FAIL] Non-CRLF line ending in {path}")
        all_ok = False

    # 3. Balance checks
    if_count = 0
    endif_count = 0
    select_count = 0
    endselect_count = 0

    lines = decoded.splitlines()
    for line in lines:
        clean = line.strip()
        if clean.startswith(';'):
            continue
        words = clean.split()
        if not words:
            continue
        cmd = words[0].upper()
        if cmd == 'IF':
            if_count += 1
        elif cmd == 'ENDIF':
            endif_count += 1
        elif cmd == 'SELECTCASE':
            select_count += 1
        elif cmd == 'ENDSELECT':
            endselect_count += 1

    if if_count != endif_count:
        print(f"[FAIL] IF/ENDIF mismatch in {path}: IF={if_count}, ENDIF={endif_count}")
        all_ok = False

    if select_count != endselect_count:
        print(f"[FAIL] SELECTCASE/ENDSELECT mismatch in {path}: SELECT={select_count}, ENDSELECT={endselect_count}")
        all_ok = False

    # 4. Check for binary choice (only 2 branches where random is used)
    # E.g. A = RAND:2 or IF RAND:2 == 0 followed by ELSE followed by ENDIF (without RAND:3 or ELSEIF)
    for idx, line in enumerate(lines):
        clean = line.strip()
        if clean == 'A = RAND:2':
            print(f"[FAIL] 'A = RAND:2' found in {path}:{idx+1}")
            all_ok = False
        if clean == 'IF RAND:2 == 0':
            # check if previous was not RAND:3
            prev_lines = [lines[j].strip() for j in range(max(0, idx-5), idx)]
            if not any('RAND:3' in pl for pl in prev_lines):
                print(f"[FAIL] Binary 'IF RAND:2 == 0' without 3-choice cascade in {path}:{idx+1}")
                all_ok = False

if all_ok:
    print("[ALL PASS] Verification succeeded for all 4 files!")
else:
    sys.exit(1)
