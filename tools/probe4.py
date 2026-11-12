import glob, os, io
ROOT = r'C:\Users\guile\era-angal\ERB'
for p in glob.glob(os.path.join(ROOT,'**','*.ERB'), recursive=True):
    d = io.open(p,'rb').read().decode('cp932', errors='replace')
    for key in ['CALL KOJO_LUNCH', 'CALL LOOK_VIDEO', 'CALL KOJO_LUNCH_EXERCISE']:
        if key in d and 'EVENT_K' not in p and 'CHAR\\' not in p and 'CHAR/' not in p:
            for i,l in enumerate(d.split('\r\n')):
                if key in l: print(os.path.basename(p).encode('unicode_escape').decode(), i, l.strip()[:100])
