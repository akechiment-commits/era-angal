import glob, os
ROOT = r'C:\Users\guile\era-angal'
hits = []
for pat in ['ERB/**/*.ERB']:
    for p in glob.glob(os.path.join(ROOT, pat), recursive=True):
        b = os.path.basename(p)
        if 'CASINO' in b or 'カジノ' in b:
            hits.append(p)
for p in hits: print(p.encode('unicode_escape').decode(), os.path.getsize(p))
tpls = glob.glob(os.path.join(ROOT,'ERB','KOUJO','*.ERB')) + glob.glob(os.path.join(ROOT,'ERB','**','*TEMPLATE*.ERB'), recursive=True)
for p in tpls: print('TPL', p.encode('unicode_escape').decode(), os.path.getsize(p))
