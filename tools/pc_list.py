import glob, os, hashlib, io, datetime
base = r'C:\Users\guile\era-angal\ERB\CHAR'
files = glob.glob(os.path.join(base, '*.ERB'))
rows = []
for p in files:
    st = os.stat(p)
    h = hashlib.sha256(io.open(p, 'rb').read()).hexdigest()[:10]
    rows.append((st.st_mtime, os.path.basename(p).encode('unicode_escape').decode(), st.st_size, h))
rows.sort(reverse=True)
print('total', len(rows))
for mt, name, size, h in rows[:18]:
    print(datetime.datetime.fromtimestamp(mt).strftime('%m-%d %H:%M'), size, h, name)
