# -*- coding: utf-8 -*-
import subprocess, os, sys, difflib, re, time
from collections import Counter

root = r'C:\Users\guile\era-angal'

def git_bytes(args):
    r = subprocess.run(['git', '-C', root, '-c', 'core.quotepath=false'] + args,
                       capture_output=True)
    return r

# status
r = git_bytes(['status', '--porcelain'])
status_text = r.stdout.decode('utf-8', errors='replace')
entries = []
for line in status_text.splitlines():
    if not line.strip():
        continue
    code = line[:2]
    path = line[3:]
    entries.append((code, path))
print('TOTAL MODIFIED/UNTRACKED ENTRIES:', len(entries))
codecnt = Counter(c for c, _ in entries)
print('STATUS CODES:', dict(codecnt))
char_entries = [(c, p) for c, p in entries if p.replace('\\', '/').startswith('ERB/CHAR/')]
other_entries = [(c, p) for c, p in entries if not p.replace('\\', '/').startswith('ERB/CHAR/')]
print('CHAR FILES TOUCHED:', len(char_entries))
print('OTHER FILES TOUCHED:', len(other_entries))
for c, p in other_entries[:40]:
    print('  OTHER', c, p.encode('unicode_escape').decode('ascii'))

# mtimes of char files
mtimes = []
for c, p in char_entries:
    fp = os.path.join(root, p.replace('/', os.sep))
    try:
        mtimes.append(os.path.getmtime(fp))
    except Exception:
        pass
if mtimes:
    print('CHAR MTIME RANGE:', time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(min(mtimes))),
          '->', time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(max(mtimes))))

# per-file line diff vs HEAD
tot_old = tot_new = tot_del = tot_ins = tot_rep_old = tot_rep_new = 0
per_file = []
func_counter = Counter()
removed_counter = Counter()
added_counter = Counter()
samples = []
for c, p in char_entries:
    rel = p.replace('\\', '/')
    fp = os.path.join(root, rel.replace('/', os.sep))
    try:
        new_bytes = open(fp, 'rb').read()
    except Exception as e:
        per_file.append((rel, 'READFAIL', str(e)))
        continue
    gr = git_bytes(['show', 'HEAD:' + rel])
    if gr.returncode != 0:
        per_file.append((rel, 'NEWFILE', len(new_bytes)))
        continue
    old_bytes = gr.stdout
    old = old_bytes.decode('cp932', errors='replace').splitlines()
    new = new_bytes.decode('cp932', errors='replace').splitlines()
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    d = i = ro = rn = 0
    curfunc = ''
    funcmap_old = []
    # map old line index -> function
    cf = ''
    for ln in old:
        s = ln.strip()
        if s.startswith('@'):
            cf = s.split(',')[0]
        funcmap_old.append(cf)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        if tag in ('delete', 'replace'):
            d += (i2 - i1) if tag == 'delete' else 0
            ro += (i2 - i1) if tag == 'replace' else 0
            for k in range(i1, i2):
                func_counter[funcmap_old[k]] += 1
                t = old[k].strip()
                if t:
                    removed_counter[t] += 1
        if tag in ('insert', 'replace'):
            i += (j2 - j1) if tag == 'insert' else 0
            rn += (j2 - j1) if tag == 'replace' else 0
            for k in range(j1, j2):
                t = new[k].strip()
                if t:
                    added_counter[t] += 1
        if len(samples) < 400 and tag != 'equal':
            for k in range(i1, min(i2, i1 + 1)):
                samples.append(('OLD', rel, old[k].strip()))
            for k in range(j1, min(j2, j1 + 1)):
                samples.append(('NEW', rel, new[k].strip()))
    tot_old += len(old); tot_new += len(new)
    tot_del += d; tot_ins += i; tot_rep_old += ro; tot_rep_new += rn
    per_file.append((rel, len(old), len(new), d, i, ro, rn))

print('AGGREGATE: old_lines=%d new_lines=%d pure_del=%d pure_ins=%d replaced_old=%d replaced_new=%d' %
      (tot_old, tot_new, tot_del, tot_ins, tot_rep_old, tot_rep_new))
print('PER-FILE (rel, old, new, del, ins, rep_old, rep_new):')
for row in per_file:
    print('  ', row)
print('TOP FUNCTIONS WITH REMOVED/REPLACED LINES:')
for f, n in func_counter.most_common(20):
    print('  ', n, f.encode('unicode_escape').decode('ascii'))
print('TOP REMOVED LINES (count>=3):')
for t, n in removed_counter.most_common(25):
    if n >= 3:
        print('  ', n, t[:90].encode('unicode_escape').decode('ascii'))
print('TOP ADDED LINES (count>=3):')
for t, n in added_counter.most_common(25):
    if n >= 3:
        print('  ', n, t[:90].encode('unicode_escape').decode('ascii'))
print('SAMPLES (first 24):')
for kind, rel, t in samples[:24]:
    print('  ', kind, rel.split('/')[-1].encode('unicode_escape').decode('ascii'), '|', t[:90].encode('unicode_escape').decode('ascii'))
