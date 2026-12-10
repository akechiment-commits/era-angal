import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'undress_before_20261031')
for b in glob.glob(os.path.join(BK, 'USERCOM_*.ERB')):
    hits = glob.glob(os.path.join(ROOT, 'ERB', os.path.basename(b)))
    assert len(hits) == 1, hits
    shutil.copy2(b, hits[0]); print('restored', hits[0])
