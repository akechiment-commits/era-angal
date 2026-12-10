import glob, io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','commit78_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('split78', os.path.join(ROOT,'tools','split78.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
tpl = [p for p in glob.glob(os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_*.ERB')) if os.path.getsize(p)>100000][0]
impl = glob.glob(os.path.join(ROOT,'ERB','CASINO_UNDERGROUND_*.ERB'))[0]
chars = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
chars = [p for p in chars if not os.path.basename(p).startswith(('CHAR_39_','CHAR_70_'))]
rel = lambda p: os.path.relpath(p, ROOT)
# CHAR_40 dance: WIP already disk-backed in maru_split78_20261105
c40 = [p for p in chars if os.path.basename(p).startswith('CHAR_40_')][0]
bk = os.path.join(ROOT,'tools','backups','maru_split78_20261105', os.path.basename(c40))
assert os.path.exists(bk), 'disk backup missing'
sh(['git','checkout','HEAD','--', rel(c40)])
lg = io.open(os.devnull,'w')
try: S.do_file(c40, 'koujo', lg)
except Exception as e: log.write(f'char40 transform FAIL: {e}\n'); raise
log.write('char40 transformed from HEAD\n')
allf = [rel(tpl), rel(impl)] + [rel(p) for p in chars]
out = sh(['git','add','--'] + allf); log.write('add: '+out+'\n')
log.write('staged count: '+sh(['git','diff','--cached','--name-only']).count('\n').__str__()+'\n')
out = sh(['git','commit','-m','Split casino settlement koujo into ARG7 (after sacrifice) and ARG8 (safe exit): dispatch in casino impl via TFLAG:111, CASE 7/CASE 8 structure in template and all character files'])
log.write('commit: '+out+'\n')
io.open(c40,'wb').write(io.open(bk,'rb').read())
log.write('char40 WIP restored: '+sh(['git','status','--porcelain','--',rel(c40)]))
log.write('HEAD: '+sh(['git','log','-1','--format=%h %s']))
log.write('numstat lines: '+str(len(sh(['git','show','--numstat','--format=','HEAD']).strip().split('\n')))+'\n')
log.close()
print('done')
