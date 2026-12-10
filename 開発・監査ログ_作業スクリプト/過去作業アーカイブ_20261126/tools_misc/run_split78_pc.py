import glob, io, os, subprocess, sys, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','split78_log.txt'),'w',encoding='utf-8')
spec = importlib.util.spec_from_file_location('split78', os.path.join(ROOT,'tools','split78.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace')
def status(rel):
    return sh(['git','status','--porcelain','--',rel]).strip()
tpl = [p for p in glob.glob(os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_*.ERB')) if os.path.getsize(p)>100000][0]
impl = glob.glob(os.path.join(ROOT,'ERB','CASINO_UNDERGROUND_*.ERB'))[0]
chars = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
chars = [p for p in chars if not os.path.basename(p).startswith('CHAR_39_')]
targets = [(tpl,'koujo'), (impl,'impl')] + [(p,'koujo') for p in chars]
# disk backups of everything we touch
bk = os.path.join(ROOT,'tools','backups','maru_split78_20261105')
os.makedirs(bk, exist_ok=True)
for p,_ in targets:
    io.open(os.path.join(bk, os.path.basename(p)),'wb').write(io.open(p,'rb').read())
log.write(f'backed up {len(targets)} files\n')
dirty_before = {}
for p,_ in targets:
    rel = os.path.relpath(p, ROOT)
    if status(rel): dirty_before[rel] = True
log.write(f'dirty before: {list(dirty_before)}\n')
for p,kind in targets:
    try: S.do_file(p, kind, log)
    except Exception as e: log.write(f'FAIL {os.path.basename(p)}: {e}\n')
log.close()
print('done')
