import glob, shutil, os
base = r'C:\Users\guile\era-angal'
for num, out in (('05','c05s.ERB'), ('72','c72s.ERB')):
    fs = glob.glob(base + r'\ERB\CHAR\CHAR_' + num + '_*_*.ERB')
    src = [f for f in fs if '新設' in f][0]
    shutil.copyfile(src, os.path.join(base, 'tools', out))
    print(out, os.path.getsize(src))
