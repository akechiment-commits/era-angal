# -*- coding: utf-8 -*-
import os, json, zipfile, hashlib, io, shutil

ROOT = r'C:\Users\guile\era-angal'
TOOLS = os.path.join(ROOT, 'tools')
ZIP = os.path.join(TOOLS, 'install_queue.zip')
HASHES = os.path.join(TOOLS, 'install_queue_hashes.json')
BACKUP = os.path.join(TOOLS, 'install_queue_backup_20261114')
LOG = os.path.join(TOOLS, 'install_queue_log.txt')

def sha(b): return hashlib.sha256(b).hexdigest()

log = []
hashes = json.load(io.open(HASHES, encoding='utf-8'))
z = zipfile.ZipFile(ZIP)
names = set(z.namelist())
installed = 0; skipped = 0
os.makedirs(BACKUP, exist_ok=True)
for rel, d in sorted(hashes.items()):
    parts = rel.split('/')
    dest = os.path.join(ROOT, *parts)
    if rel not in names:
        log.append('MISSING-IN-ZIP ' + rel); skipped += 1; continue
    cur = open(dest, 'rb').read()
    if sha(cur) != d['base']:
        log.append('BASE-MISMATCH ' + rel); skipped += 1; continue
    bdir = os.path.join(BACKUP, *parts[:-1])
    os.makedirs(bdir, exist_ok=True)
    shutil.copyfile(dest, os.path.join(bdir, parts[-1]))
    data = z.read(rel)
    open(dest, 'wb').write(data)
    got = sha(open(dest, 'rb').read())
    if got != d['new']:
        log.append('NEW-VERIFY-FAIL ' + rel); skipped += 1; continue
    installed += 1
    log.append('OK ' + rel)
log.append('installed=%d skipped=%d' % (installed, skipped))
io.open(LOG, 'w', encoding='utf-8').write('\n'.join(log) + '\n')
print('DONE')
