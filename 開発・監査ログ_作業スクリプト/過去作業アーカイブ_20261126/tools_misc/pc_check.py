import glob, io, re, os
root = r'C:\Users\guile\era-angal\ERB'
targets = [p for p in glob.glob(os.path.join(root, '*.ERB')) if any(k in os.path.basename(p) for k in ['EVENT_S', 'SELF', 'LUNCH', 'MORNING'])]
want = {107, 211, 212, 213, 214, 215, 216, 217, 218, 220, 222, 223, 224, 225}
found = {}
for p in targets:
    t = io.open(p, 'rb').read().decode('cp932', 'replace')
    for i, l in enumerate(t.splitlines()):
        if l.strip().startswith(';'): continue
        for m in re.finditer(r'TFLAG:13\s*=\s*(\d+)', l):
            v = int(m.group(1))
            if v in want: found.setdefault(v, []).append('%s:%d' % (os.path.basename(p).encode('unicode_escape').decode(), i + 1))
for v in sorted(want):
    print(v, '->', found.get(v, 'NO SETTER'))
