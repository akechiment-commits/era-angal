import glob, shutil, os
base = r'C:\Users\guile\era-angal'
stage = os.path.join(base, 'tools', 'conform_stage')
for num in ('03','05','70','71'):
    src = [f for f in glob.glob(os.path.join(stage, 'CHAR_' + num + '_*_*.ERB'))][0]
    shutil.copyfile(src, os.path.join(base, 'tools', 'stg' + num + '.ERB'))
    print(num, os.path.getsize(src))
# also chiyo live ninsin context: copy live 03 too (already have base in stage? no) 
src = [f for f in glob.glob(os.path.join(base, 'ERB', 'CHAR', 'CHAR_03_*_*.ERB')) if '新設' in f][0]
shutil.copyfile(src, os.path.join(base, 'tools', 'live03.ERB'))
print('live03 copied')
