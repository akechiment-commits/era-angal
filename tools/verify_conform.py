import glob, os, re
root = r'C:\Users\guile\era-angal'
def norm(h):
    h = h.split(',')[0].strip().split('\t')[0].split(';')[0].strip()
    return re.sub(r'_(K|M)?\d+$','',h)
def segs(text):
    d={}; cur=None
    for l in text.split('\r\n'):
        s=l.strip()
        if s.startswith('@'): cur=norm(s); d.setdefault(cur,[])
        if cur is not None: d[cur].append(l)
    return d
bad = []
files = sorted([c for c in glob.glob(os.path.join(root,'ERB','CHAR','CHAR_*_*.ERB')) if '新設' in c])
for cf in files:
    raw = open(cf,'rb').read(); text = raw.decode('cp932')
    num = os.path.basename(cf).split('_')[1]
    S = segs(text); probs = []
    if raw.count(b'\n') - raw.count(b'\r\n'): probs.append('loneLF')
    t = '\n'.join(S.get('@KOJO_TAIKI', []))
    if 'TFLAG:120 = 1' not in t: probs.append('taiki-noflag')
    if 'CFLAG:1200' in t: probs.append('taiki-bogus')
    if 'BASE:0 * 4 <= MAXBASE:0' not in t: probs.append('taiki-notired')
    if '25=流産' in text: probs.append('ryuzan-note')
    me = '\n'.join(S.get('@KOJO_MEMORY_ERASE', []))
    if re.search(r'TALENT:(TARGET:)?7[45]\b', me): probs.append('memerase-7475')
    a = S.get('@KOJO_ASSI_COM', [])
    cases = set(int(re.match(r'\s*CASE (\d+)', l).group(1)) for l in a if re.match(r'\s*CASE (\d+)', l))
    if len(cases) != 157: probs.append('assi=%d' % len(cases))
    if len(S) != 53 and num != '01': probs.append('funcs=%d' % len(S))
    if probs: bad.append((num, probs))
print('files checked:', len(files))
print('files with remaining structural problems:', bad if bad else 'NONE')
