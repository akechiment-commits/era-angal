import glob, os, shutil, subprocess, time
ROOT = r'C:\Users\guile\era-angal'
def run(*args):
    r = subprocess.run(['git','-C',ROOT,*args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0: print('FAIL', args[0], r.returncode, r.stderr[:200])
    return r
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
def is_known_dirty(p):
    b = os.path.basename(p)
    if p in erbs: return b.startswith('CHAR_39_') or b.startswith('CHAR_40_')
    return (b.startswith('CHAR_39_') and '設定' in b) or b == 'KOUJO_RULES_今回の学び.md' or b == '口上作成手順書.md' or b.startswith('口上作業手引書_現行版')
dirty = [p for p in targets if is_known_dirty(p)]
print('known dirty:', len(dirty))
for p in dirty: print('  ', os.path.basename(p).encode('unicode_escape').decode())
aside = os.path.join(ROOT,'tools','backups','disclaimer_dirty')
os.makedirs(aside, exist_ok=True)
def write_retry(path, data):
    for a in range(6):
        try:
            with open(path,'wb') as f: f.write(data)
            return
        except OSError as e:
            print('write retry', a, os.path.basename(path).encode('unicode_escape').decode(), e.errno)
            time.sleep(3)
    raise RuntimeError('write failed: '+path)
for idx, p in enumerate(dirty):
    saved = os.path.join(aside, f'{idx}.bak')
    orig = open(p,'rb').read()
    with open(saved,'wb') as f: f.write(orig)
    run('checkout','HEAD','--',p)
    if p in erbs:
        data = open(p,'rb').read(); open(p,'wb').write(BLOCK + data)
    else:
        prepend_text_header(p)
    run('add','--',p)
    write_retry(p, orig)
    print('restored dirty working file:', os.path.basename(p).encode('unicode_escape').decode())
clean = [p for p in targets if p not in dirty]
run('add','--',*clean)
# verify staged with -z numstat
r = subprocess.run(['git','-C',ROOT,'diff','--cached','--numstat','-z'], capture_output=True)
fields = r.stdout.split(b'\x00')
entries = []
for f in fields:
    if not f.strip(): continue
    parts = f.split(b'\t')
    if len(parts) >= 3:
        entries.append((parts[0].decode(), parts[1].decode(), parts[2].decode('utf-8', 'replace')))
print('staged entries:', len(entries))
bad = [e for e in entries if e[1] != '0' or e[0] not in ('4','5')]
print('non-header-only staged:', len(bad))
for e in bad[:10]: print('  BAD', e[0], e[1], e[2].encode('unicode_escape').decode())
if bad:
    print('ABORT: not committing')
else:
    r = run('commit','-m','Add all-adult disclaimer header to new-scene koujo files (72) and misc work docs (215)')
    print(r.stdout.strip()[:200])
    run('log','-1','--oneline')
