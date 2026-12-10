# -*- coding: utf-8 -*-
import zipfile, os, hashlib, json, shutil, io, sys
ROOT=r'C:\Users\guile\era-angal'
LOG=os.path.join(ROOT,'tools','fixB_log.txt')
lines=[]
def log(s): lines.append(s)
zf=zipfile.ZipFile(os.path.join(ROOT,'tools','fixB_upload.zip'))
base=json.load(io.open(os.path.join(ROOT,'tools','base_hashes.json'),encoding='utf-8'))
os.makedirs(os.path.join(ROOT,'tools','fixB_backup_20261112'), exist_ok=True)
ok=skip=0
for rel, h in base.items():
    win=rel.replace('/', os.sep)
    dst=os.path.join(ROOT, win)
    cur=open(dst,'rb').read()
    if hashlib.sha256(cur).hexdigest()!=h:
        log(f'SKIP (drifted since snapshot): {rel}'); skip+=1; continue
    bak=os.path.join(ROOT,'tools','fixB_backup_20261112', win)
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    shutil.copy2(dst, bak)
    data=zf.read('work/'+rel)
    with open(dst,'wb') as f: f.write(data)
    now=hashlib.sha256(open(dst,'rb').read()).hexdigest()
    assert now==hashlib.sha256(data).hexdigest()
    ok+=1
log(f'installed={ok} skipped={skip}')
with io.open(LOG,'w',encoding='utf-8') as f: f.write('\n'.join(lines))
print('done')
