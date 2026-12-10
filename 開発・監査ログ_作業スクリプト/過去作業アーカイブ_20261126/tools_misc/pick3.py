import glob, shutil, os
base = r'C:\Users\guile\era-angal'
jobs = [(glob.glob(base + r'\ERB\CHAR\CHAR_05_*_*.ERB'), 'c05.ERB'),
        (glob.glob(base + r'\ERB\CHAR\CHAR_72_*_*.ERB'), 'c72.ERB'),
        (glob.glob(base + r'\ERB\KOUJO\*_*.ERB'), None)]
for fs, name in jobs:
    for f in fs:
        if name and os.path.basename(f).encode('cp932', 'ignore'):
            pass
    # pick the 新設 one: longest name with 3 underscores parts
for fs, name in [(jobs[0][0], 'c05.ERB'), (jobs[1][0], 'c72.ERB')]:
    cand = [f for f in fs if len(os.path.basename(f)) > 12]
    src = cand[0]
    shutil.copyfile(src, os.path.join(base, 'tools', name))
    print(name, os.path.getsize(src))
tpl = [f for f in glob.glob(base + r'\ERB\KOUJO\*.ERB') if os.path.getsize(f) > 100000][0]
shutil.copyfile(tpl, os.path.join(base, 'tools', 'tpl.ERB'))
print('tpl', os.path.getsize(tpl))
