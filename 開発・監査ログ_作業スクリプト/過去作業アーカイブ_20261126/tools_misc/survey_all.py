# -*- coding: utf-8 -*-
import glob, os, re
from collections import Counter

root = r'C:\Users\guile\era-angal'
DEAD_SELF = {14, 15, 16, 50, 200, 221}
DEAD_ASSI = {77,101,102,103,104,105,106,107,108,109,111,112,113,114,115}

def norm_func(header):
    h = header.split(',')[0].strip()
    h = h.split('\t')[0].split(';')[0].strip()
    return re.sub(r'_K?\d+$', '', h)

def segments(text):
    segs = {}
    cur = None
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith('@'):
            cur = norm_func(s)
            segs.setdefault(cur, [])
        if cur is not None:
            segs[cur].append(l)
    return segs

def nonempty_dlg(seg):
    n = 0
    for l in seg or []:
        m = re.search(r'「(.+)」', l)
        if m and m.group(1).strip('…、。 　・'):
            n += 1
    return n

def analyze(path):
    raw = open(path,'rb').read()
    text = raw.decode('cp932', errors='replace')
    segs = segments(text)
    r = {}
    r['funcs'] = len(segs)
    r['lone'] = raw.count(b'\n') - raw.count(b'\r\n')
    # TAIKI
    t = segs.get('@KOJO_TAIKI')
    if t is None: r['taiki'] = 'ABSENT'
    else:
        body = '\n'.join(t)
        head = [l.strip() for l in t[1:6] if l.strip() and not l.strip().startswith(';')]
        r['taiki'] = {
            'flag': 'TFLAG:120 = 1' in body,
            'tired': 'BASE:0 * 4 <= MAXBASE:0' in body,
            'bogus': ('CFLAG:1200' in body) or ('BASE:0 <= 0' in body),
            'headret0': bool(head) and head[0] == 'RETURN 0',
            'lines': nonempty_dlg(t),
            'ryoyo_note': '療養中' in body,
        }
    # HATED_NINSIN note
    hn = segs.get('@KOJO_HATED_NINSIN')
    if hn is None: r['ninsin'] = 'ABSENT'
    else:
        body = '\n'.join(hn)
        r['ninsin'] = {'ryuzan_note': '25=流産' in body, 'lines': nonempty_dlg(hn)}
    # MEMORY_ERASE
    me = segs.get('@KOJO_MEMORY_ERASE')
    if me is None: r['memerase'] = 'ABSENT'
    else:
        code = '\n'.join(l for l in me if not l.strip().startswith(';'))
        r['memerase'] = {
            't7475': ('TALENT:74' in code) or ('TALENT:75' in code),
            't8889': 'TALENT:88' in code or 'TALENT:TARGET:88' in code,
            't85153': 'TALENT:85' in code,
            't76': 'TALENT:76' in code,
            'hated': '<= -100' in code,
            'lines': nonempty_dlg(me),
        }
    # ASSI
    a = segs.get('@KOJO_ASSI_COM')
    if a is None: r['assi'] = 'ABSENT'
    else:
        cases = set()
        for l in a:
            m = re.match(r'\s*CASE (\d+)', l)
            if m: cases.add(int(m.group(1)))
        r['assi'] = {'n': len(cases), 'dead': sorted(cases & DEAD_ASSI)}
    # SELF dead values (CASE n or TFLAG:13 == n)
    s = segs.get('@SELF_KOJO_ADD')
    if s is None: r['selfdead'] = 'ABSENT'
    else:
        vals = set()
        for l in s:
            m = re.match(r'\s*CASE (\d+)', l)
            if m: vals.add(int(m.group(1)))
            m2 = re.search(r'TFLAG:13 == (\d+)', l)
            if m2: vals.add(int(m2.group(1)))
        r['selfdead'] = sorted(vals & DEAD_SELF)
    # TRAIN_MESSAGE heads
    tm = {}
    for fname, seg in segs.items():
        if fname.startswith('@TRAIN_MESSAGE_PASSIVEMODE') or fname.startswith('@TRAIN_MESSAGE_REVMODE') or fname.startswith('@TRAIN_MESSAGE_UNAWARE'):
            body = seg
            head_txt = '\n'.join(body[:10])
            ok = ('TFLAG:99 = 0' in head_txt) or any(l.strip() == 'RETURN 0' for l in body[1:4])
            tm[fname.replace('@TRAIN_MESSAGE_','')] = {'ok': ok, 'lines': nonempty_dlg(seg)}
    r['tm'] = tm
    # COSTUME
    co = {}
    for fname in ('@COSTUME_SHOW', '@COSTUME_PLAY_SHOW'):
        seg = segs.get(fname)
        if seg is None: co[fname] = 'ABSENT'
        else:
            body = [l.strip() for l in seg]
            co[fname] = {'lines': nonempty_dlg(seg),
                         'ret1': any(l == 'RETURN 1' for l in body),
                         'ret0': any(l == 'RETURN 0' for l in body)}
    r['costume'] = co
    # forbidden conditions (code lines)
    forb = Counter()
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith(';'): continue
        for w in ('MARK:3', 'TALENT:86', 'TALENT:180'):
            if w in s: forb[w] += 1
    r['forb'] = dict(forb)
    r['dlg_total'] = nonempty_dlg(text.split('\r\n'))
    return r

char_files = sorted([c for c in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_*_*.ERB')) if '新設' in c])
print('files:', len(char_files))
tally = Counter()
for cf in char_files:
    num = os.path.basename(cf).split('_')[1]
    a = analyze(cf)
    flags = []
    tk = a['taiki']
    if tk == 'ABSENT': flags.append('TAIKI-ABSENT')
    else:
        if not tk['flag']: flags.append('TAIKI-noflag')
        if tk['bogus']: flags.append('TAIKI-bogus')
        if not tk['tired'] and tk['lines'] > 0: flags.append('TAIKI-notired')
        if tk['headret0'] and tk['lines'] > 0: flags.append('TAIKI-ret0filled')
        if tk['ryoyo_note']: flags.append('TAIKI-ryoyoNote')
    if a['ninsin'] != 'ABSENT' and a['ninsin']['ryuzan_note']: flags.append('NINSIN-ryuzanNote')
    me = a['memerase']
    if me == 'ABSENT': flags.append('ME-ABSENT')
    else:
        if me['t7475']: flags.append('ME-7475(lines=%d)' % me['lines'])
        if not (me['t8889'] and me['t85153'] and me['t76'] and me['hated']): flags.append('ME-partial(lines=%d)' % me['lines'])
    if a['assi'] == 'ABSENT': flags.append('ASSI-ABSENT')
    else:
        if a['assi']['n'] < 157: flags.append('ASSI-%d' % a['assi']['n'])
        if a['assi']['dead']: flags.append('ASSI-dead%s' % a['assi']['dead'])
    if a['selfdead'] not in ('ABSENT', []): flags.append('SELF-dead%s' % a['selfdead'])
    for k, v in a['tm'].items():
        if not v['ok'] and v['lines'] == 0: flags.append('TM-%s' % k)
        elif not v['ok']: flags.append('TMfilled-%s' % k)
    for k, v in a['costume'].items():
        if v != 'ABSENT' and v['lines'] == 0 and v['ret1'] and not v['ret0']: flags.append('COSTUME-suppress')
    if a['forb']: flags.append('FORB%s' % a['forb'])
    if a['lone']: flags.append('LONE=%d' % a['lone'])
    if a['funcs'] != 53: flags.append('FUNCS=%d' % a['funcs'])
    for f in flags: tally[f.split('(')[0].split('-')[0] + '-' + (f.split('-',1)[1].split('(')[0] if '-' in f else '')] += 1
    print(num, 'dlg=%d' % a['dlg_total'], ' | '.join(flags) if flags else 'OK')
print('=== TALLY ===')
for k, v in sorted(tally.items()): print(k, v)
