# -*- coding: utf-8 -*-
import glob, hashlib, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
f = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB'))[0]
data = open(f, 'rb').read()
print('pc CHAR_01 sha256:', hashlib.sha256(data).hexdigest())
print('has NEXTPLAY fill:', 'KOJO_HATED_NEXTPLAY_K1' in data.decode('cp932', errors='replace'))
r = subprocess.run(['git', '-C', ROOT, 'status', '--short', '--', f], capture_output=True)
print('git status:', r.stdout.decode('utf-8', 'replace')[:120])
r = subprocess.run(['git', '-C', ROOT, 'diff', '--shortstat', 'HEAD'], capture_output=True)
print('diff vs HEAD:', r.stdout.decode('utf-8', 'replace')[:200])
