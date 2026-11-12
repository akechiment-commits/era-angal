import glob, hashlib, io, os, shutil
root = r'C:\Users\guile\era-angal'
target = [t for t in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_01_*_*.ERB')) if '新設' in t]
assert len(target) == 1
target = target[0]
bdir = os.path.join(root, 'tools', 'backups', 'char01_20261103')
shutil.copy2(target, os.path.join(bdir, 'CHAR_01_before_rhythm.ERB'))
up = os.path.join(root, 'tools', 'char01_upload.ERB')
io.open(target, 'wb').write(io.open(up, 'rb').read())
print('installed sha256:', hashlib.sha256(io.open(target, 'rb').read()).hexdigest())
rec_up = os.path.join(root, 'tools', 'char01_record_upload.txt')
rec_dst = os.path.join(root, 'tools', 'era_angal_work', 'misc', 'CHAR_01_かなえ_整合記録.txt')
shutil.move(rec_up, rec_dst)
os.remove(up)
import subprocess
def git(*args):
    r = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode, (r.stdout.strip()[:200] if r.stdout else ''))
    return r
git('add', '--', target, rec_dst)
git('commit', '-m', 'CHAR_01 かなえ: 今回執筆分の「……」過多を原作並みに修正（リズム見直し）', '--', target, rec_dst)
git('log', '-1', '--format=%H')
