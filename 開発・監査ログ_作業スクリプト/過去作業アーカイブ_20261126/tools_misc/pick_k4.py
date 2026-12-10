import glob, shutil, os
base = r'C:\Users\guile\era-angal'
src = [f for f in glob.glob(base + r'\ERB\CHAR\CHAR_04_*_*.ERB') if '新設' in f][0]
shutil.copyfile(src, os.path.join(base, 'tools', 'kiko_live.ERB'))
print('kiko_live', os.path.getsize(src))
