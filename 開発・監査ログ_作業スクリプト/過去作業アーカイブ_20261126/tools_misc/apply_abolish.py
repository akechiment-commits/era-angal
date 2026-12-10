# -*- coding: utf-8 -*-
import zipfile, os, hashlib, json, shutil, io
ROOT=r'C:\Users\guile\era-angal'
lines=[]
zf=zipfile.ZipFile(os.path.join(ROOT,'tools','abolish_upload.zip'))
base=json.load(io.open(os.path.join(ROOT,'tools','abolish_base_hashes.json'),encoding='utf-8'))
os.makedirs(os.path.join(ROOT,'tools','futa_abolish_backup_20261113'), exist_ok=True)
ok=skip=0
for rel,h in base.items():
    win=rel.replace('/', os.sep)
    dst=os.path.join(ROOT,win)
    cur=open(dst,'rb').read()
    if hashlib.sha256(cur).hexdigest()!=h:
        lines.append('SKIP (drifted): '+rel); skip+=1; continue
    bak=os.path.join(ROOT,'tools','futa_abolish_backup_20261113', win)
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    shutil.copy2(dst,bak)
    data=zf.read('work/'+rel)
    with open(dst,'wb') as fo: fo.write(data)
    assert hashlib.sha256(open(dst,'rb').read()).hexdigest()==hashlib.sha256(data).hexdigest()
    ok+=1
lines.append(f'installed={ok} skipped={skip}')
with io.open(os.path.join(ROOT,'tools','abolish_log.txt'),'w',encoding='utf-8') as fo: fo.write('\n'.join(lines))
print('done')
