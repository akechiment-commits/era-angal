import glob, io, os, subprocess, sys, hashlib
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','restore39_log.txt'),'w',encoding='utf-8')
bp = glob.glob(os.path.join(ROOT,'tools','backups','char39_before_completion_20261105','*.ERB'))[0]
data = io.open(bp,'rb').read()
target = [p for p in glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_39_*.ERB')) if '\u65b0\u8a2d' in p][0]
io.open(target,'wb').write(data)
log.write(f'restored {len(data)} bytes from backup\n')
r = subprocess.run([sys.executable, os.path.join(ROOT,'tools','annotate.py'), target], capture_output=True)
log.write('annotate rc=%d\n' % r.returncode)
log.write(r.stdout.decode('utf-8', errors='replace'))
log.write(r.stderr.decode('utf-8', errors='replace')[-500:])
d = io.open(target,'rb').read().decode('cp932')
ndlg = sum(1 for l in d.split('\r\n') if 'PRINTFORM' in l and '\u300c' in l)
log.write(f'final bytes={os.path.getsize(target)} ndlg={ndlg}\n')
log.write('marks: overview=%s phase1=%s passive=%s counter=%s\n' % (
  '\u25a0\u30ab\u30b8\u30ce\u751f\u8d04\u306e\u5168\u4f53\u50cf' in d, 'Phase 1 ' in d,
  '\u5f7c\u5973\u306e\u8a98\u3044\u5185\u5bb9' in d, '\u9006\u8abf\u6559\u30a4\u30d9\u30f3\u30c8\u3068\u3057\u3066\u547c\u3070\u308c\u308b' in d))
# git state for 39/40
for pat in ['CHAR_39','CHAR_40']:
    rel = os.path.relpath([p for p in glob.glob(os.path.join(ROOT,'ERB','CHAR',pat+'_*.ERB')) if '\u65b0\u8a2d' in p][0], ROOT)
    r = subprocess.run(['git','status','--porcelain','--',rel], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
    log.write(f'status {pat}: {r.stdout.strip()!r}\n')
# staged set check
r = subprocess.run(['git','diff','--cached','--name-only'], cwd=ROOT, capture_output=True)
names = r.stdout.decode('utf-8', errors='replace').splitlines()
log.write(f'staged count={len(names)}\n')
log.write('staged has 39/40: %s %s\n' % (any('CHAR_39' in n for n in names), any('CHAR_40' in n for n in names)))
log.close()
print('done')
