import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
P932 = '【重要】このゲームの登場人物は全員20歳以上'.encode('cp932')
PU8 = '【重要】このゲームの登場人物は全員20歳以上'.encode('utf-8')
def dirty_set():
    r = subprocess.run(['git','-C',ROOT,'status','--porcelain'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    s = set()
    for line in r.stdout.splitlines():
        if line.strip():
            p = line[3:].strip().strip('"')
            s.add(p)
    return s
D = dirty_set()
def is_dirty(p):
    rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
    # git may quote non-ascii paths with octal escapes; also test via per-path status
    r = subprocess.run(['git','-C',ROOT,'status','--porcelain','--',p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return bool(r.stdout.strip())
erbs = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','*_新設.ERB')))
print('ERB targets:', len(erbs))
for p in erbs:
    data = open(p,'rb').read()
    print('ERB', 'HAS' if P932 in data[:400] else 'NO ', 'DIRTY' if is_dirty(p) else 'clean', os.path.basename(p).encode('unicode_escape').decode())
misc = sorted(glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','*.txt')) + glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','*.md')))
print('MISC targets:', len(misc))
for p in misc:
    data = open(p,'rb').read()
    try:
        data.decode('utf-8'); enc='utf8'
    except Exception: enc='cp932'
    print('MISC', 'HAS' if (P932 in data[:600] or PU8 in data[:600]) else 'NO ', 'DIRTY' if is_dirty(p) else 'clean', enc, len(data), os.path.basename(p).encode('unicode_escape').decode())
