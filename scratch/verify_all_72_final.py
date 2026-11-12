# -*- coding: utf-8 -*-
import glob

files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB')
print(f'Total new-scene files found: {len(files)}')
assert len(files) == 72, f'Expected 72 files, got {len(files)}'

errors = []
for f in files:
    with open(f, 'rb') as fp:
        raw = fp.read()
    # Check CP932
    try:
        text = raw.decode('cp932')
    except Exception as e:
        errors.append((f, 'CP932 Decode Error', str(e)))
        continue
    # Check CRLF
    lone_lf = raw.replace(b'\r\n', b'').find(b'\n')
    if lone_lf != -1:
        errors.append((f, 'Lone LF found', f'at byte {lone_lf}'))

print(f'Total errors: {len(errors)}')
for err in errors:
    print(err)
if len(errors) == 0:
    print('ALL 72 CHARACTERS CP932 & CRLF VERIFICATION PASSED!')
