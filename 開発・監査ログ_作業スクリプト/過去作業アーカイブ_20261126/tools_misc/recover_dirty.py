import glob, os, shutil, time
ROOT = r'C:\Users\guile\era-angal'
aside = os.path.join(ROOT,'tools','backups','disclaimer_dirty')
saved = os.path.join(aside,'0.bak')
print('saved exists:', os.path.exists(saved), os.path.getsize(saved) if os.path.exists(saved) else None)
targets = [p for p in glob.glob(os.path.join(ROOT,'ERB','CHAR','*_新設.ERB')) if os.path.basename(p).startswith('CHAR_39_')]
print('targets:', [t.encode('unicode_escape').decode() for t in targets])
p = targets[0]
data = open(saved,'rb').read()
for attempt in range(5):
    try:
        with open(p,'wb') as f: f.write(data)
        print('restored on attempt', attempt)
        break
    except OSError as e:
        print('attempt', attempt, 'error:', e.errno, e)
        time.sleep(3)
print('now size:', os.path.getsize(p))
import hashlib
print('sha restored file:', hashlib.sha256(open(p,'rb').read()).hexdigest())
print('sha saved        :', hashlib.sha256(data).hexdigest())
