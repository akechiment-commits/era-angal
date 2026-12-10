# -*- coding: utf-8 -*-
import hashlib, json, os, shutil, zipfile
ROOT=r'C:\Users\guile\era-angal'
WORK=r'C:\Users\guile\era-angal\tools\fixC_recipe2_work'
BK=r'C:\Users\guile\era-angal\tools\fixC_recipe2_backup_20261113'
LOG=r'C:\Users\guile\era-angal\tools\fixC_recipe2_log.txt'
os.makedirs(WORK, exist_ok=True); os.makedirs(BK, exist_ok=True)
zipfile.ZipFile(os.path.join(WORK,'upload.zip')).extractall(os.path.join(WORK,'files'))
base=json.load(open(os.path.join(WORK,'base_hashes.json'), encoding='utf-8'))
log=[]; installed=0; skipped=0
for rel, want in base.items():
    dst=os.path.join(ROOT, *rel.split('/'))
    cur=hashlib.sha256(open(dst,'rb').read()).hexdigest() if os.path.exists(dst) else 'MISSING'
    if cur!=want:
        log.append(f'SKIP {rel}: PC hash mismatch'); skipped+=1; continue
    shutil.copy2(dst, os.path.join(BK, rel.replace('/','__')))
    shutil.copy2(os.path.join(WORK,'files',*rel.split('/')), dst)
    new=hashlib.sha256(open(dst,'rb').read()).hexdigest()
    log.append(f'INSTALLED {rel} -> {new[:16]}'); installed+=1
log.append(f'installed={installed} skipped={skipped}')
open(LOG,'w',encoding='utf-8').write('\n'.join(log))
