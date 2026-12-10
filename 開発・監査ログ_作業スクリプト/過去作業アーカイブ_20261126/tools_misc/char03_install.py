import glob, hashlib, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
targets = [p for p in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_03_*.ERB')) if p.endswith('_新設.ERB')]
assert len(targets) == 1, targets
target = targets[0]
staged = os.path.join(ROOT, 'tools', 'char03_staged.ERB')
rec_staged = os.path.join(ROOT, 'tools', 'char03_record_staged.txt')
EXPECT = 'c706858bd200ec41ba2280429db4a512ba356c75aa7dc1063c52f1f8115a9a68'
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha(staged) == EXPECT, ('staged sha mismatch', sha(staged))
bdir = os.path.join(ROOT, 'tools', 'backups', 'char03_20261104')
os.makedirs(bdir, exist_ok=True)
shutil.copy2(target, os.path.join(bdir, 'CHAR_03_before_redit.ERB'))
shutil.copy2(staged, target)
assert sha(target) == EXPECT, 'target sha mismatch after install'
rec_dst = os.path.join(ROOT, 'tools', 'era_angal_work', 'misc', 'CHAR_03_ちよ_整合記録.txt')
shutil.copy2(rec_staged, rec_dst)
print('installed:', target)
print('sha256:', sha(target))
print('backup:', os.path.join(bdir, 'CHAR_03_before_redit.ERB'), sha(os.path.join(bdir, 'CHAR_03_before_redit.ERB')))
print('record:', rec_dst, os.path.getsize(rec_dst))
