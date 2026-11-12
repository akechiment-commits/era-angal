import glob, os, io, re, sys
ROOT = r'C:\Users\guile\era-angal\ERB'
targets = ['UNDERGROUND_SETTLEMENT', 'PASSIVEMODE', 'REVMODE', 'COUNTER_KOJO', 'LOOK_VIDEO', 'KOJO_LUNCH', 'LUNCH_EXERCISE']
files = glob.glob(os.path.join(ROOT,'**','*.ERB'), recursive=True)
def dec(p):
    return io.open(p,'rb').read().decode('cp932', errors='replace')
mode = sys.argv[1]
if mode == 'files':
    for t in targets:
        hits = []
        for p in files:
            try: d = dec(p)
            except: continue
            if t in d: hits.append(os.path.relpath(p, ROOT))
        print(t, '->', hits[:12])
elif mode == 'reaction':
    # find COM500-508 / REACTION definitions
    for p in files:
        d = dec(p)
        if 'REACTION' in d or re.search(r'COM50[0-8]', d):
            for i,l in enumerate(d.split('\r\n')):
                if 'REACTION' in l or re.search(r'50[0-8]', l) and ('PRINT' in l or ';' in l):
                    print(os.path.basename(p).encode('unicode_escape').decode(), i, l.strip()[:120])
