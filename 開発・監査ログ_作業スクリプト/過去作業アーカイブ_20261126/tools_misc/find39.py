import glob, io, os, hashlib
hits = []
for base in [r'C:\Users\guile\era-angal\tools', r'C:\Users\guile\era-angal\scratch', r'C:\Users\guile\era-angal']:
    for p in glob.glob(os.path.join(base,'**','*39*'), recursive=True):
        if os.path.isfile(p) and ('CHAR_39' in os.path.basename(p) or '\u65b0\u8a2d' in os.path.basename(p)):
            hits.append((p, os.path.getsize(p)))
for p, s in hits: print(p.encode('unicode_escape').decode(), s)
# also check recycle / shadow: list era-angal root backups dirs
for d in [r'C:\Users\guile\era-angal\tools\backups']:
    if os.path.isdir(d):
        for x in sorted(os.listdir(d)): print('BACKUPDIR', x)
