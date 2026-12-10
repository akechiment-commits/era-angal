import glob, io, os, subprocess, hashlib, time
ROOT = r'C:\Users\guile\era-angal'
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace'), r.stderr.decode('utf-8', errors='replace')
tpl = glob.glob(os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_*.ERB'))
tpl = [p for p in tpl if os.path.getsize(p) > 100000][0]
data = io.open(tpl,'rb').read()
print('PC template sha:', hashlib.sha256(data).hexdigest())
chars = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
dirty = []
for p in chars:
    rel = os.path.relpath(p, ROOT)
    out, _ = sh(['git','status','--porcelain','--', rel])
    if out.strip(): dirty.append(rel)
print('char files with prior WIP (M before this commit):')
# Determine which were dirty BEFORE annotate: cannot know now; use git diff name-only vs HEAD excluding comment-only?
# Instead: treat CHAR_39/CHAR_40 as known WIP files from inventory.
wip = [r for r in dirty if r.split('\\')[-1].startswith(('CHAR_39_','CHAR_40_'))]
print('WIP files (dance):', wip)
clean = [os.path.relpath(p, ROOT) for p in chars if os.path.relpath(p, ROOT) not in wip]
# stage template + clean chars
sh(['git','add','--', os.path.relpath(tpl, ROOT)] + clean)
# dance for WIP files
saved = {}
for rel in wip:
    p = os.path.join(ROOT, rel)
    saved[rel] = io.open(p,'rb').read()
    sh(['git','checkout','HEAD','--', rel])
    r = subprocess.run(['python', os.path.join(ROOT,'tools','annotate.py'), p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(rel, r.stdout.strip().split('\n')[0] if r.stdout else r.stderr[-300:])
    sh(['git','add','--', rel])
for rel, data in saved.items():
    p = os.path.join(ROOT, rel)
    for attempt in range(6):
        try:
            with io.open(p,'wb') as f: f.write(data)
            break
        except OSError:
            time.sleep(2)
out, _ = sh(['git','diff','--cached','--shortstat'])
print('staged:', out.strip())
out, err = sh(['git','commit','-m','Add concrete situation/branch annotations to new-scene koujo template and char files'])
print(out[-300:], err[-300:])
out, _ = sh(['git','log','-1','--format=%H %s'])
print('HEAD:', out.strip())
# verify WIP still modified in working tree
for rel in wip:
    out, _ = sh(['git','status','--porcelain','--', rel])
    print('wip still modified:', rel, bool(out.strip()))
