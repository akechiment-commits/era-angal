import glob, io, os
ROOT = r'C:\Users\guile\era-angal'
for pat in ['CHAR_70_*_\u65b0\u8a2d.ERB','CHAR_71_*_\u65b0\u8a2d.ERB']:
    p = glob.glob(os.path.join(ROOT,'ERB','CHAR',pat))[0]
    d = io.open(p,'rb').read().decode('cp932').split('\r\n')
    print('=====', os.path.basename(p).encode('unicode_escape').decode())
    for i,l in enumerate(d):
        s = l.strip()
        if '\u30ab\u30b8\u30ce\u751f\u8d04\uff08\u88cf\u30ab\u30b8\u30ce\uff09' in s or 'CAN_LUST' in s or '\u663c\u98df\u7cfb\u306e\u4f11\u7720' in s or 'CHAR_LUNCH' in s:
            print(i, s[:110])
    # TAIKI region
    st = next((i for i,l in enumerate(d) if l.startswith('@KOJO_TAIKI')), None)
    if st is not None:
        for i in range(st, min(st+30, len(d))):
            print('TK', i, d[i][:90])
