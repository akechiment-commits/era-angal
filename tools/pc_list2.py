import glob, os, hashlib, io, datetime
root = r'C:\Users\guile\era-angal'
print('== template-named files anywhere ==')
for dp, dn, fn_ in os.walk(root):
    if '.git' in dp: continue
    for f in fn_:
        if 'template' in f.lower():
            p = os.path.join(dp, f)
            st = os.stat(p)
            print(datetime.datetime.fromtimestamp(st.st_mtime).strftime('%m-%d %H:%M'), st.st_size, p.encode('unicode_escape').decode())
print('== CHAR 01-05, 70-72 sizes ==')
for p in sorted(glob.glob(os.path.join(root, 'ERB', 'CHAR', '*.ERB'))):
    b = os.path.basename(p)
    num = b.split('_')[1] if '_' in b else '??'
    if num in ('01', '02', '03', '04', '05', '70', '71', '72'):
        print(num, os.stat(p).st_size, hashlib.sha256(io.open(p, 'rb').read()).hexdigest()[:10], b.encode('unicode_escape').decode())
