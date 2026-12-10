import glob, hashlib, os, shutil
ROOT = r'C:\Users\guile\era-angal'
targets = [p for p in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_03_*.ERB')) if p.endswith('_新設.ERB')]
assert len(targets) == 1, targets
target = targets[0]
staged = os.path.join(ROOT, 'tools', 'char03_staged.ERB')
rec_staged = os.path.join(ROOT, 'tools', 'char03_record_staged.txt')
EXPECT = '938a2c9493bd550bf944220abd8d7f77ea05a7236e29bc5eeb5b30fbdeb13174'
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha(staged) == EXPECT, ('staged sha mismatch', sha(staged))
print('current target sha (pre-install):', sha(target))
bdir = os.path.join(ROOT, 'tools', 'backups', 'char03_20261104')
os.makedirs(bdir, exist_ok=True)
backup = os.path.join(bdir, 'CHAR_03_before_fullrewrite.ERB')
shutil.copy2(target, backup)
print('backup:', backup, sha(backup))
shutil.copy2(staged, target)
assert sha(target) == EXPECT, 'target sha mismatch after install'
misc = os.path.join(ROOT, 'tools', 'era_angal_work', 'misc')
recs = [p for p in glob.glob(os.path.join(misc, 'CHAR_03_*.txt'))]
print('record files found:', [os.path.basename(p) for p in recs])
for rec_dst in recs:
    shutil.copy2(rec_staged, rec_dst)
    print('record synced:', os.path.basename(rec_dst), os.path.getsize(rec_dst))
print('installed:', target)
print('sha256:', sha(target))
