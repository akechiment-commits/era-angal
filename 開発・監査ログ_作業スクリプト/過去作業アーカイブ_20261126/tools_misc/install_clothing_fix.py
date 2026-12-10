import glob, hashlib, io, os, shutil, subprocess
root = r'C:\Users\guile\era-angal'
def git(*args):
    r = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode, (r.stdout.strip()[:120] if r.stdout else ''), (r.stderr.strip()[:150] if r.returncode else ''))
    return r
jobs = [
    ('CHAR_01_*_*.ERB', 'char01_20261103', 'CHAR_01_before_clothing.ERB', 'char01_upload.ERB', 'char01_record_upload.txt', 'CHAR_01_かなえ_整合記録.txt',
     'CHAR_01 かなえ: 着衣系の前提言い直しセリフ9行を反応のセリフに書き換え（服のまま解説の除去）'),
    ('CHAR_02_*_*.ERB', 'char02_20261103', 'CHAR_02_before_clothing.ERB', 'char02_upload.ERB', 'char02_record_upload.txt', 'CHAR_02_ゆき_整合記録.txt',
     'CHAR_02 ゆき: 着衣系の前提言い直しセリフ17行を反応のセリフに書き換え（服のまま・制服のまま解説の除去）'),
]
for pat, bdir_name, bname, upname, rec_up, rec_name, msg in jobs:
    target = [t for t in glob.glob(os.path.join(root, 'ERB', 'CHAR', pat)) if '新設' in t]
    assert len(target) == 1, target
    target = target[0]
    bdir = os.path.join(root, 'tools', 'backups', bdir_name)
    os.makedirs(bdir, exist_ok=True)
    shutil.copy2(target, os.path.join(bdir, bname))
    up = os.path.join(root, 'tools', upname)
    io.open(target, 'wb').write(io.open(up, 'rb').read())
    print('installed sha256:', hashlib.sha256(io.open(target, 'rb').read()).hexdigest())
    rec_dst = os.path.join(root, 'tools', 'era_angal_work', 'misc', rec_name)
    shutil.move(os.path.join(root, 'tools', rec_up), rec_dst)
    os.remove(up)
    git('add', '--', target, rec_dst)
    git('commit', '-m', msg, '--', target, rec_dst)
    git('log', '-1', '--format=%H')
