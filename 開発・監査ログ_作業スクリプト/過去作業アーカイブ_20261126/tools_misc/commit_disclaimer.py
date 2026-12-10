import glob, os, shutil, subprocess
ROOT = r'C:\Users\guile\era-angal'
def run(*args, ok=(0,)):
    r = subprocess.run(['git','-C',ROOT,*args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode not in ok: print('FAIL', args, r.returncode, r.stderr[:300])
    return r
# header sources
base = [p for p in sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_01_*.ERB'))) if '_COM' not in p and '新設' not in p][0]
# NOTE: base file itself is an existing game file, untouched; extract block from a _COM file instead to be safe
com = [p for p in sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_01_*_COM.ERB')))][0]
blines = open(com,'rb').read().split(b'\r\n')[:4]
BLOCK = b'\r\n'.join(blines) + b'\r\n'
plain_lines = []
for l in blines:
    s = l.decode('cp932')
    plain_lines.append(s[2:] if s.startswith('; ') else s[1:] if s.startswith(';') else s)
def prepend_text_header(p):
    data = open(p,'rb').read()
    bom = b''
    if data.startswith(b'\xef\xbb\xbf'): bom, data = b'\xef\xbb\xbf', data[3:]
    try: text, enc = data.decode('utf-8'), 'utf-8'
    except Exception: text, enc = data.decode('cp932'), 'cp932'
    nl = '\r\n' if text.count('\r\n') >= text.count('\n') - text.count('\r\n') else '\n'
    open(p,'wb').write(bom + ((nl.join(plain_lines) + nl + nl) + text).encode(enc))

erbs = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','*_新設.ERB')))
misc = sorted(glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.txt'), recursive=True) + glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.md'), recursive=True))
targets = erbs + misc
# find files dirty BEFORE this change: reconstruct by checking if file was dirty in a pre-apply sense is impossible now;
# instead: files whose working diff vs HEAD contains MORE than the header. Detect: diff numstat deletions>0 or insertions>header lines.
r = run('diff','--numstat','--',*targets)
dirty = []
for line in r.stdout.splitlines():
    parts = line.split('\t')
    if len(parts) < 3: continue
    ins, dele, path = parts[0], parts[1], parts[2]
    p = os.path.join(ROOT, path)
    hdr = 4 if p in erbs else 5
    if dele != '0' or ins != str(hdr):
        dirty.append(p)
print('files with pre-existing changes:', len(dirty))
for p in dirty: print('  ', os.path.basename(p).encode('unicode_escape').decode())
aside = os.path.join(ROOT,'tools','backups','disclaimer_dirty')
os.makedirs(aside, exist_ok=True)
for idx, p in enumerate(dirty):
    saved = os.path.join(aside, f'{idx}.bak')
    shutil.copy2(p, saved)
    run('checkout','HEAD','--',p)
    if p in erbs:
        data = open(p,'rb').read(); open(p,'wb').write(BLOCK + data)
    else:
        prepend_text_header(p)
    run('add','--',p)
    shutil.copy2(saved, p)
    print('staged header-only for dirty:', os.path.basename(p).encode('unicode_escape').decode())
clean = [p for p in targets if p not in dirty]
run('add','--',*clean)
# verify staged
r = run('diff','--cached','--numstat')
bad = []
nfiles = 0
for line in r.stdout.splitlines():
    parts = line.split('\t')
    if len(parts) < 3: continue
    nfiles += 1
    if parts[1] != '0': bad.append(line)
print('staged files:', nfiles, 'staged-with-deletions:', bad[:5])
r = run('commit','-m','Add all-adult disclaimer header to new-scene koujo files (72) and misc work docs (215)')
print(r.stdout.strip()[:300])
run('log','-1','--oneline')
