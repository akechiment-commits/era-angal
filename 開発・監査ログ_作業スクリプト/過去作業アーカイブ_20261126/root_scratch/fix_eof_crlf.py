# -*- coding: utf-8 -*-
import glob

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*_新設.ERB'))

for fpath in char_files:
    with open(fpath, 'rb') as f:
        data = f.read()
    if not data.endswith(b'\r\n'):
        # append \r\n to EOF
        if data.endswith(b'\n'):
            data = data[:-1] + b'\r\n'
        else:
            data = data + b'\r\n'
        with open(fpath, 'wb') as f:
            f.write(data)

print(f"Ensured trailing CRLF on all {len(char_files)} files.")
