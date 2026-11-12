# -*- coding: utf-8 -*-
import glob, os, re, subprocess
from collections import Counter

root = r'C:\Users\guile\era-angal'
DEAD_ASSI = {77,101,102,103,104,105,106,107,108,109,111,112,113,114,115}

def read_text(path):
    raw = open(path,'rb').read()
    lone = raw.count(b'\n') - raw.count(b'\r\n')
    return raw.decode('cp932', errors='replace'), lone, len(raw)

def segments(text):
    """return dict funcname -> list of lines (funcname without args)"""
    segs = {}
    cur = None
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith('@'):
            cur = s.split(',')[0].strip()
            segs.setdefault(cur, [])
        if cur:
            segs[cur].append(l)
    return segs

def base_func(name):
    return re.sub(r'_K\d+$', '', name)

def analyze(path):
    text, lone, size = read_text(path)
    segs = segments(text)
    funcs = {}
    for k, v in segs.items():
        funcs.setdefault(base_func(k), []).append((k, v))
    res = {'path': path, 'size': size, 'lone_lf': lone}
    res['func_count'] = len(segs)
    res['funcs'] = sorted(base_func(k) for k in segs)
    # dialogue count + empty placeholders
    dlg = 0; empty = 0
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith('PRINTFORM') and '「' in l:
            m = re.search(r'「(.*)」', l)
            if m:
                dlg += 1
                if m.group(1).strip('…、。 ') == '': empty += 1
    res['dialogue'] = dlg; res['empty_dlg'] = empty
    # TAIKI
    taiki = None
    for k, v in segs.items():
        if base_func(k) == '@KOJO_TAIKI': taiki = v
    if taiki is None: res['taiki'] = 'MISSING'
    else:
        body = '\n'.join(taiki)
        res['taiki'] = {
            'tflag120': 'TFLAG:120 = 1' in body,
            'tired_cond': 'BASE:0 * 4 <= MAXBASE:0' in body,
            'bogus_cond': ('CFLAG:1200' in body) or ('BASE:0 <= 0' in body),
        }
    # MEMORY_ERASE
    me = None
    for k, v in segs.items():
        if base_func(k) == '@KOJO_MEMORY_ERASE': me = v
    if me is None: res['memory_erase'] = 'MISSING'
    else:
        body = '\n'.join(me)
        code = '\n'.join(l for l in me if not l.strip().startswith(';'))
        res['memory_erase'] = {
            'has_74_75': ('TALENT:74' in code) or ('TALENT:75' in code),
            'hated_cond': ('<= -100' in code),
            'rand3': body.count('RAND:3'),
        }
    # HATED_NINSIN
    hn = None
    for k, v in segs.items():
        if base_func(k) == '@KOJO_HATED_NINSIN': hn = v
    if hn is None: res['hated_ninsin'] = 'MISSING'
    else:
        body = '\n'.join(hn)
        res['hated_ninsin'] = {'ryuzan': '流産' in body, 'ringetsu': '臨月' in body}
    # ASSI
    assi = None
    for k, v in segs.items():
        if base_func(k) == '@KOJO_ASSI_COM': assi = v
    if assi is None: res['assi'] = 'MISSING'
    else:
        cases = []
        for l in assi:
            m = re.match(r'\s*CASE (\d+)', l)
            if m: cases.append(int(m.group(1)))
        res['assi'] = {'count': len(cases), 'dead_present': sorted(set(cases) & DEAD_ASSI),
                       'cases': sorted(set(cases))}
    # SELF TFLAG:13 values
    selfseg = None
    for k, v in segs.items():
        if base_func(k) == '@SELF_KOJO_ADD': selfseg = v
    if selfseg is None: res['self_values'] = 'MISSING'
    else:
        vals = []
        for l in selfseg:
            m = re.match(r'\s*CASE (\d+)', l)
            if m: vals.append(int(m.group(1)))
        res['self_values'] = sorted(set(vals))
    # TRAIN_MESSAGE suppression heads
    tm = {}
    for k, v in segs.items():
        bf = base_func(k)
        if bf.startswith('@TRAIN_MESSAGE_PASSIVEMODE') or bf.startswith('@TRAIN_MESSAGE_REVMODE') or bf.startswith('@TRAIN_MESSAGE_UNAWARE'):
            head = [l.strip() for l in v[1:8] if l.strip() and not l.strip().startswith(';')]
            tm[bf] = ('RETURN 0' in head[:3]) or ('TFLAG:99 = 0' in '\n'.join(v[:8]))
    res['train_msg_heads'] = tm
    # COSTUME suppression: function returns 1 with no real PRINTFORM text line
    cost = {}
    for k, v in segs.items():
        bf = base_func(k)
        if bf in ('@KOJO_COSTUME_SHOW', '@KOJO_COSTUME_PLAY_SHOW', '@COSTUME_SHOW', '@COSTUME_PLAY_SHOW') or 'COSTUME' in bf and 'SHOW' in bf:
            body = [l.strip() for l in v]
            has_text = any(l.startswith('PRINTFORM') and ('「' in l or len(l) > 12) for l in body)
            cost[bf] = {'has_text': has_text, 'return1': any(l == 'RETURN 1' for l in body)}
    res['costume'] = cost
    # forbidden conditions in code lines
    forb = Counter()
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith(';'): continue
        for w in ('MARK:3', 'TALENT:86', 'TALENT:180'):
            if w in s: forb[w] += 1
    res['forbidden'] = dict(forb)
    return res

tpl_list = glob.glob(os.path.join(root, 'ERB', 'KOUJO', '*新設場面編*'))
print('TEMPLATE FILES:', [os.path.basename(t) for t in tpl_list])
tpl = tpl_list[0]
t = analyze(tpl)
print('=== TEMPLATE ===')
for k in ('size','lone_lf','func_count','dialogue','empty_dlg','taiki','memory_erase','hated_ninsin','forbidden','train_msg_heads','costume'):
    print(' ', k, '=', t[k])
print('  assi count:', t['assi']['count'], 'dead:', t['assi']['dead_present'])
print('  self values:', t['self_values'])

char_files = sorted(glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_*_*.ERB')))
char_files = [c for c in char_files if '新設' in c]
print('CHAR FILES:', len(char_files))

def git_status(path):
    rel = os.path.relpath(path, root).replace(os.sep, '/')
    r = subprocess.run(['git','-C',root,'-c','core.quotepath=false','status','--porcelain','--',rel],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.strip()[:2] if r.stdout.strip() else 'clean'

tpl_funcs = set(t['funcs']); tpl_assi = set(t['assi']['cases']); tpl_self = set(t['self_values'])
problems = {}
for cf in char_files:
    a = analyze(cf)
    name = os.path.basename(cf)
    probs = []
    if a['lone_lf']: probs.append('loneLF=%d' % a['lone_lf'])
    if set(a['funcs']) != tpl_funcs:
        probs.append('funcdiff +%s -%s' % (sorted(set(a['funcs'])-tpl_funcs), sorted(tpl_funcs-set(a['funcs']))))
    if a['taiki'] == 'MISSING' or not a['taiki'].get('tflag120') or not a['taiki'].get('tired_cond') or a['taiki'].get('bogus_cond'):
        probs.append('TAIKI:%s' % (a['taiki'],))
    if a['memory_erase'] == 'MISSING' or a['memory_erase'].get('has_74_75') or not a['memory_erase'].get('hated_cond'):
        probs.append('MEMERASE:%s' % (a['memory_erase'],))
    if a['hated_ninsin'] == 'MISSING' or a['hated_ninsin'].get('ryuzan'):
        probs.append('NINSIN:%s' % (a['hated_ninsin'],))
    if a['assi'] == 'MISSING' or a['assi']['dead_present'] or set(a['assi']['cases']) != tpl_assi:
        probs.append('ASSI count=%s dead=%s casediff=%s' % (a['assi'].get('count'), a['assi'].get('dead_present'),
                      (sorted(set(a['assi']['cases'])-tpl_assi), sorted(tpl_assi-set(a['assi']['cases']))) if a['assi']!='MISSING' else ''))
    if a['self_values'] == 'MISSING' or set(a['self_values']) != tpl_self:
        probs.append('SELF valuediff +%s -%s' % (sorted(set(a['self_values'])-tpl_self) if a['self_values']!='MISSING' else '?',
                      sorted(tpl_self-set(a['self_values'])) if a['self_values']!='MISSING' else '?'))
    for bf, ok in a['train_msg_heads'].items():
        if not ok: probs.append('TMHEAD %s' % bf)
    for bf, c in a['costume'].items():
        if c['return1'] and not c['has_text']: probs.append('COSTUME-SUPPRESS %s' % bf)
    if a['forbidden']: probs.append('FORBIDDEN:%s' % (a['forbidden'],))
    problems[name] = (probs, a['dialogue'], git_status(cf))

print('=== PER-FILE RESULTS (only files with problems, plus 70/71) ===')
for name in sorted(problems):
    probs, dlg, st = problems[name]
    num = name.split('_')[1]
    if probs or num in ('70','71'):
        print(name.encode('unicode_escape').decode('ascii'), '| git:', st, '| dialogue:', dlg)
        for p in probs: print('   ', p)
print('=== CLEAN FILES COUNT ===')
clean = [n for n,(p,_,_) in problems.items() if not p]
print(len(clean), 'files with no structural problems')
