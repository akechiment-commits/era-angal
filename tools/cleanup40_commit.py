import glob, io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','cleanup40_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('split78', os.path.join(ROOT,'tools','split78.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
chardir = os.path.join(ROOT,'ERB','CHAR')
# 1) restore the tracked base file CHAR_40_<name>.ERB (no suffix) from HEAD
base = [f for f in os.listdir(chardir) if f.startswith('CHAR_40_') and f.endswith('.ERB') and '_COM' not in f and '\u65b0\u8a2d' not in f][0]
rel_base = 'ERB/CHAR/' + base
out = sh(['git','checkout','HEAD','--', rel_base])
bp = os.path.join(chardir, base)
log.write(f'base restored: {base} size={os.path.getsize(bp)} status=[{sh(["git","status","--porcelain","--",rel_base]).strip()}]\n')
# 2) restore _shinsetsu WIP from disk backup, apply split transform, leave uncommitted
shin = [f for f in os.listdir(chardir) if f.startswith('CHAR_40_') and '\u65b0\u8a2d' in f][0]
sp = os.path.join(chardir, shin)
bk = os.path.join(ROOT,'tools','backups','maru_split78_20261105', shin)
data = io.open(bk,'rb').read()
io.open(sp,'wb').write(data)
lg = io.open(os.devnull,'w'); S.do_file(sp,'koujo',lg)
log.write(f'shinsetsu restored+transformed: size={os.path.getsize(sp)} status=[{sh(["git","status","--porcelain","--","ERB/CHAR/"+shin]).strip()}]\n')
# 3) commit the clean set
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
