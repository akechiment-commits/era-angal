import glob, io, os, subprocess, importlib.util, hashlib
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','install39_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace')
chardir = os.path.join(ROOT,'ERB','CHAR')
live_name = [f for f in os.listdir(chardir) if f.startswith('CHAR_39_') and '\u65b0\u8a2d' in f][0]
live = os.path.join(chardir, live_name)
rec = os.path.join(ROOT,'tools','char39_reconstructed.ERB')
assert os.path.exists(rec), 'reconstruction missing'
# 1) disk backup of current live state
bkdir = os.path.join(ROOT,'tools','backups','maru_char39_reinstall_20261105')
os.makedirs(bkdir, exist_ok=True)
io.open(os.path.join(bkdir, live_name),'wb').write(io.open(live,'rb').read())
log.write(f'backed up current live ({os.path.getsize(live)} bytes)\n')
# 2) install reconstruction
data = io.open(rec,'rb').read()
io.open(live,'wb').write(data)
log.write(f'installed reconstruction ({len(data)} bytes)\n')
# 3) annotate
spec = importlib.util.spec_from_file_location('annotate', os.path.join(ROOT,'tools','annotate.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
rep = A.apply(live)
bad = [r for r in rep if not r[0].startswith('OK')]
log.write(f'annotate: OK {len(rep)-len(bad)}/{len(rep)} bad={bad}\n')
# 4) split 7/8
spec2 = importlib.util.spec_from_file_location('split78', os.path.join(ROOT,'tools','split78.py'))
S = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(S)
lg = io.open(os.devnull,'w'); S.do_file(live,'koujo',lg)
text = io.open(live,'rb').read().decode('cp932')
ndlg = sum(1 for l in text.split('\r\n') if 'PRINTFORM' in l and '\u300c' in l)
log.write(f'final: size={os.path.getsize(live)} dialogue lines={ndlg}\n')
log.write('status: '+sh(['git','status','--porcelain','--','ERB/CHAR/'+live_name]))
log.close()
print('done')
