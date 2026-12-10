import glob, shutil, os
base = r'C:\Users\guile\era-angal'
out = os.path.join(base, 'tools')
src = [f for f in glob.glob(base + r'\ERB\CHAR\CHAR_03_*_*.ERB') if '新設' in f][0]
shutil.copyfile(src, os.path.join(out, 'chiyo_live.ERB'))
print('chiyo_live', os.path.getsize(src))
tools_out = r'C:\Users\guile\era-angal\tools\output'
allf = os.listdir(tools_out)
print('output dir files with ちよ:', [f for f in allf if 'ちよ' in f])
for f in allf:
    if 'ちよ' in f:
        tag = 'src' + str(abs(hash(f)) % 10000)
        shutil.copyfile(os.path.join(tools_out, f), os.path.join(out, 'chiyo_' + tag + '.txt'))
        print('copied', f, '->', 'chiyo_' + tag + '.txt', os.path.getsize(os.path.join(tools_out, f)))
