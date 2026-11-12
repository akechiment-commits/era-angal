import glob, io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','soften_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('soften', os.path.join(ROOT,'tools','soften.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
tpl = [p for p in glob.glob(os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_*.ERB')) if os.path.getsize(p)>100000][0]
chars = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
targets = [tpl] + chars
applied = []
for p in targets:
    text = io.open(p,'rb').read().decode('cp932')
    if '@KOJO_CASINO_SACRIFICE' not in text:
        log.write(f'SKIP (no casino fn) {os.path.basename(p)}\n'); continue
    try:
        S.do_file(p, log); applied.append(p)
    except Exception as e:
        log.write(f'FAIL {os.path.basename(p)}: {e}\n')
log.write(f'applied: {len(applied)}\n')
rel = lambda p: os.path.relpath(p, ROOT)
commit_files = [rel(p) for p in applied if not os.path.basename(p).startswith(('CHAR_39_','CHAR_40_'))]
out = sh(['git','add','--'] + commit_files); log.write('add: '+out+'\n')
log.write('staged: '+str(len([l for l in sh(['git','diff','--cached','--name-only']).split('\n') if l.strip()]))+'\n')
out = sh(['git','commit','-m','Soften casino koujo annotations (euphemistic wording) and set ARG8 exit tone: witness to high-stakes underground gambling'])
log.write('commit: '+out+'\n')
log.write('HEAD: '+sh(['git','log','-1','--format=%h %s']))
log.close()
print('done')
