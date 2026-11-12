import glob, io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','commit78b_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('split78', os.path.join(ROOT,'tools','split78.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
# restore CHAR_40 from disk backup (pre-transform WIP), re-apply transform, leave uncommitted
c40 = glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_40_*.ERB'))[0]
bk = os.path.join(ROOT,'tools','backups','maru_split78_20261105', os.path.basename(c40))
io.open(c40,'wb').write(io.open(bk,'rb').read())
lg = io.open(os.devnull,'w'); S.do_file(c40,'koujo',lg)
log.write('char40 restored+transformed, status: '+sh(['git','status','--porcelain','--',os.path.relpath(c40,ROOT)]))
tpl = [p for p in glob.glob(os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_*.ERB')) if os.path.getsize(p)>100000][0]
impl = glob.glob(os.path.join(ROOT,'ERB','CASINO_UNDERGROUND_*.ERB'))[0]
chars = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
chars = [p for p in chars if not os.path.basename(p).startswith(('CHAR_39_','CHAR_40_','CHAR_70_'))]
rel = lambda p: os.path.relpath(p, ROOT)
allf = [rel(tpl), rel(impl)] + [rel(p) for p in chars]
out = sh(['git','add','--'] + allf); log.write('add: '+out+'\n')
log.write('staged files: '+str(len([l for l in sh(['git','diff','--cached','--name-only']).split('\n') if l.strip()]))+'\n')
out = sh(['git','commit','-m','Split casino settlement koujo: ARG7 = return after sacrifice, ARG8 = safe return (impl dispatch via TFLAG:111); CASE 7/CASE 8 in template and character files'])
log.write('commit: '+out+'\n')
log.write('HEAD: '+sh(['git','log','-1','--format=%h %s']))
log.write('show files: '+str(len([l for l in sh(['git','show','--numstat','--format=','HEAD']).strip().split('\n') if l.strip()]))+'\n')
log.close()
print('done')
