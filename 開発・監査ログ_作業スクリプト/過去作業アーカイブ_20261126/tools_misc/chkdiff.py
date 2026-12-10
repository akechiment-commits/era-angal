# -*- coding: utf-8 -*-
import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'nextplay_before_20261101')
mine = set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))
mine |= set(os.path.basename(f) for f in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_0[12]_*_新設.ERB')))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.stdout.decode('utf-8', 'replace')
names = run(['git', '-C', ROOT, 'diff', '--name-only', 'HEAD']).splitlines()
print('changed files:', len(names))
foreign = [n for n in names if os.path.basename(n) not in mine]
print('NOT mine (%d):' % len(foreign))
for n in foreign: print('  ', n)
for pat in ('CHAR_01_*_新設.ERB', 'CHAR_02_*_新設.ERB'):
    f = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', pat))[0]
    d = run(['git', '-C', ROOT, 'diff', 'HEAD', '--', f])
    print('=== diff', pat, 'chars', len(d))
    print(d[:600])
