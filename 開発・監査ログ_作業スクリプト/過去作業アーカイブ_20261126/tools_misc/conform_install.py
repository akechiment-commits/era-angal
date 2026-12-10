# -*- coding: utf-8 -*-
import glob, os, re, hashlib, json, shutil

root = r'C:\Users\guile\era-angal'
stage = os.path.join(root, 'tools', 'conform_stage')
backup = os.path.join(root, 'tools', 'backups', 'tpl_conform_20261104')
os.makedirs(backup, exist_ok=True)
report = json.load(open(os.path.join(stage, 'report.json'), encoding='utf-8'))

def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()

done, conflict = [], []
for num, info in sorted(report['files'].items()):
    live = [f for f in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_' + num + '_*_*.ERB')) if '新設' in f][0]
    staged = os.path.join(stage, os.path.basename(live))
    cur = sha(live)
    if cur != report['base_sha'][num]:
        conflict.append((num, cur))
        continue
    shutil.copyfile(live, os.path.join(backup, os.path.basename(live)))
    shutil.copyfile(staged, live)
    ok = sha(live) == info['sha']
    assert ok, (num, 'post-install sha mismatch')
    done.append(num)
print('installed:', len(done))
print('conflicts:', conflict)
