import glob, hashlib, io, os, shutil
root = r'C:\Users\guile\era-angal'
targets = glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_01_*_*.ERB'))
targets = [t for t in targets if '新設' in t]
assert len(targets) == 1, targets
target = targets[0]
print('target:', target)
bdir = os.path.join(root, 'tools', 'backups', 'char01_20261103')
os.makedirs(bdir, exist_ok=True)
shutil.copy2(target, os.path.join(bdir, os.path.basename(target)))
up = os.path.join(root, 'tools', 'char01_upload.ERB')
data = io.open(up, 'rb').read()
io.open(target, 'wb').write(data)
got = hashlib.sha256(io.open(target, 'rb').read()).hexdigest()
print('installed sha256:', got)
rec_up = os.path.join(root, 'tools', 'char01_record_upload.txt')
rec_dst = os.path.join(root, 'tools', 'era_angal_work', 'misc', 'CHAR_01_かなえ_整合記録.txt')
shutil.move(rec_up, rec_dst)
print('record:', rec_dst, os.path.exists(rec_dst))
os.remove(up)
print('done')
