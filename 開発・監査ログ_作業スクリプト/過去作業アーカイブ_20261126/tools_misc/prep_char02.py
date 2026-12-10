import glob, os, shutil
root = r'C:\Users\guile\era-angal'
dl = os.path.join(root, 'tools', 'char02_dl')
os.makedirs(dl, exist_ok=True)
# char file
chars = [t for t in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_02_*_*.ERB')) if '新設' in t]
print('char files:', len(chars))
assert len(chars) == 1
shutil.copy2(chars[0], os.path.join(dl, 'char02_new.ERB'))
print('char size:', os.path.getsize(chars[0]))
# primary dialogue + related
out = os.path.join(root, 'tools', 'output')
hits = []
for f in glob.glob(os.path.join(out, '*.txt')):
    base = os.path.basename(f)
    if 'ゆき' in base or 'ユキ' in base:
        hits.append(f)
print('output hits:', len(hits))
for i, f in enumerate(hits):
    print(i, os.path.getsize(f), os.path.basename(f).encode('unicode_escape').decode())
    shutil.copy2(f, os.path.join(dl, 'yuki_src_%d.txt' % i))
