import glob, os, subprocess, hashlib
ROOT = r'C:\Users\guile\era-angal'
misc = os.path.join(ROOT, 'tools', 'era_angal_work', 'misc')
allf = sorted(glob.glob(os.path.join(misc, 'CHAR_03_*.txt')))
for p in allf:
    print(os.path.basename(p).encode('unicode_escape').decode(), os.path.getsize(p))
recs = [p for p in allf if '整合記録' in p]
others = [p for p in allf if '整合記録' not in p]
print('records:', len(recs), 'others:', [os.path.basename(p).encode('unicode_escape').decode() for p in others])
for p in others:
    r = subprocess.run(['git', '-C', ROOT, 'checkout', 'HEAD', '--', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('checkout', os.path.basename(p).encode('unicode_escape').decode(), '->', r.returncode, r.stderr.strip()[:200])
    print('  size after restore:', os.path.getsize(p))
r = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain', '--', misc], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('misc status after fix:')
print(r.stdout)
