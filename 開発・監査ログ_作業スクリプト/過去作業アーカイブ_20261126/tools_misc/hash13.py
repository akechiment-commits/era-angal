import glob, hashlib, os
ROOT = r'C:\Users\guile\era-angal'
for pat in ('CHAR_01_*_新設.ERB', 'CHAR_02_*_新設.ERB'):
    f = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', pat))[0]
    print(os.path.basename(f), hashlib.sha256(open(f, 'rb').read()).hexdigest())
