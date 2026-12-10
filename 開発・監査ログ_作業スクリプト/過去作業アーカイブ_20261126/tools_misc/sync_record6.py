import glob, hashlib, os, shutil, subprocess
ROOT = r'C:\Users\guile\era-angal'
misc = os.path.join(ROOT,'tools','era_angal_work','misc')
recs = sorted(p for p in glob.glob(os.path.join(misc,'CHAR_03_*.txt')) if '整合記録' in p)
assert len(recs) == 2, recs
staged = open(os.path.join(ROOT,'tools','char03_record_staged.txt'),'rb').read()
for p in recs:
    cur = open(p,'rb').read()
    assert staged.startswith(cur), ('staged is not current+suffix for', os.path.basename(p).encode('unicode_escape').decode())
    print('suffix-only OK:', os.path.basename(p).encode('unicode_escape').decode(), 'added bytes:', len(staged)-len(cur))
for p in recs: shutil.copy2(os.path.join(ROOT,'tools','char03_record_staged.txt'), p)
def run(*args):
    r = subprocess.run(['git','-C',ROOT,*args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode)
    if r.stdout.strip(): print(r.stdout.strip()[:300])
    if r.returncode != 0: print('STDERR:', r.stderr.strip()[:300])
    return r
run('add','--',*recs)
run('commit','-m','CHAR_03 record: addendum 6 (disclaimer header rollout)')
run('log','-1','--oneline')
