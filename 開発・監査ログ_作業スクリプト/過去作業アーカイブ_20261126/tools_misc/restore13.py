import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'part13_before_20261031')
n = 0
for b in glob.glob(os.path.join(BK, '*.ERB')):
    dst = os.path.join(ROOT, 'ERB', os.path.basename(b))
    assert os.path.exists(dst), dst
    shutil.copy2(b, dst); n += 1
print('restored', n, 'files')
