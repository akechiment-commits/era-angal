import glob, os, sys
ROOT = r'C:\Users\guile\era-angal'
# --- exact ERB block bytes from an existing base file ---
base = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_01_*.ERB')))
base = [p for p in base if '_COM' not in p and '新設' not in p][0]
bdata = open(base,'rb').read()
blines = bdata.split(b'\r\n')[:4]
for l in blines: assert l.startswith(b';'), l
BLOCK = b'\r\n'.join(blines) + b'\r\n'
print('block bytes:', len(BLOCK))
# plain-text version: strip leading '; ' or ';'
plain_lines = []
for l in blines:
    s = l.decode('cp932')
    if s.startswith('; '): s = s[2:]
    elif s.startswith(';'): s = s[1:]
    plain_lines.append(s)
PHRASE932 = '【重要】このゲームの登場人物は全員20歳以上'.encode('cp932')
PHRASEU8 = '【重要】このゲームの登場人物は全員20歳以上'.encode('utf-8')

changed, skipped = [], []
erbs = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','*_新設.ERB')))
for p in erbs:
    data = open(p,'rb').read()
    if PHRASE932 in data[:400]: skipped.append(p); continue
    open(p,'wb').write(BLOCK + data)
    changed.append(p)
print('ERB changed:', len(changed), 'skipped:', len(skipped))

misc = sorted(glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.txt'), recursive=True) + glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.md'), recursive=True))
print('MISC targets (recursive):', len(misc))
mc, ms = 0, 0
for p in misc:
    data = open(p,'rb').read()
    if PHRASE932 in data[:700] or PHRASEU8 in data[:700]: ms += 1; continue
    bom = b''
    if data.startswith(b'\xef\xbb\xbf'): bom, data = b'\xef\xbb\xbf', data[3:]
    try:
        text = data.decode('utf-8'); enc = 'utf-8'
    except Exception:
        text = data.decode('cp932'); enc = 'cp932'
    nl = '\r\n' if text.count('\r\n') >= text.count('\n') - text.count('\r\n') else '\n'
    header = nl.join(plain_lines) + nl + nl
    open(p,'wb').write(bom + (header + text).encode(enc))
    mc += 1
print('MISC changed:', mc, 'skipped:', ms)
