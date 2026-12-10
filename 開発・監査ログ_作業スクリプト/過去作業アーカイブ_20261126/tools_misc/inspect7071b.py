import glob, io, os
ROOT = r'C:\Users\guile\era-angal'
out = io.open(os.path.join(ROOT,'tools','inspect7071.txt'),'w',encoding='utf-8')
for pat in ['CHAR_70_*_\u65b0\u8a2d.ERB','CHAR_71_*_\u65b0\u8a2d.ERB']:
    p = glob.glob(os.path.join(ROOT,'ERB','CHAR',pat))[0]
    d = io.open(p,'rb').read().decode('cp932').split('\r\n')
    out.write('===== ' + os.path.basename(p) + '\n')
    out.write('--- head comments 0-60\n')
    for i in range(0,60):
        if d[i].strip().startswith(';'): out.write(f'{i}: {d[i]}\n')
    for fn in ['@KOJO_LUNCH_K','@KOJO_TAIKI_K']:
        st = next((i for i,l in enumerate(d) if l.startswith(fn)), None)
        out.write(f'--- {fn} at {st}\n')
        if st is not None:
            for i in range(max(0,st-6), min(st+8, len(d))):
                out.write(f'{i}: {d[i]}\n')
out.close()
print('done')
