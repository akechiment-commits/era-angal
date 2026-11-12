import glob, hashlib, io, os, shutil, subprocess
root = r'C:\Users\guile\era-angal'
misc = os.path.join(root, 'tools', 'era_angal_work', 'misc')
dsts = [d for d in glob.glob(os.path.join(misc, 'KOUJO_RULES*.md'))]
assert len(dsts) == 1, dsts
dst = dsts[0]
up = os.path.join(root, 'tools', 'rules_upload.md')
data = io.open(up, 'rb').read()
shutil.copy2(dst, dst + '.bak_20261103')
io.open(dst, 'wb').write(data)
print('synced:', dst)
print('sha256:', hashlib.sha256(io.open(dst, 'rb').read()).hexdigest())
os.remove(up)
def git(*args):
    r = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode, (r.stdout.strip()[:140] if r.stdout else ''))
    return r
git('add', '--', dst)
git('commit', '-m', '口上ルール §11追加: 声の定量ベースラインと多用語チェック（CHAR_01の教訓）', '--', dst)
git('log', '-1', '--format=%H')
