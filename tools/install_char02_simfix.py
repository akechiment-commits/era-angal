import glob, hashlib, io, os, shutil, subprocess
root = r'C:\Users\guile\era-angal'
target = [t for t in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_02_*_*.ERB')) if '新設' in t]
assert len(target) == 1, target
target = target[0]
bdir = os.path.join(root, 'tools', 'backups', 'char02_20261103')
os.makedirs(bdir, exist_ok=True)
shutil.copy2(target, os.path.join(bdir, 'CHAR_02_before_similarity_fix.ERB'))
up = os.path.join(root, 'tools', 'char02_upload.ERB')
io.open(target, 'wb').write(io.open(up, 'rb').read())
print('installed sha256:', hashlib.sha256(io.open(target, 'rb').read()).hexdigest())
rec_dst = os.path.join(root, 'tools', 'era_angal_work', 'misc', 'CHAR_02_ゆき_整合記録.txt')
shutil.move(os.path.join(root, 'tools', 'char02_record_upload.txt'), rec_dst)
os.remove(up)
def git(*args):
    r = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode, (r.stdout.strip()[:150] if r.stdout else ''), (r.stderr.strip()[:200] if r.returncode else ''))
    return r
git('add', '--', target, rec_dst)
git('commit', '-m', 'CHAR_02 ゆき: かなえとの類似を全面解消（位置対応監査で命題単位に書き換え、嫌悪妊娠・デッキ戦は全面刷新）＋メタ発言を台詞から除去', '--', target, rec_dst)
git('log', '-1', '--format=%H')
