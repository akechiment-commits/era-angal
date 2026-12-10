import glob, io, os
log = io.open(r'C:\Users\guile\era-angal\tools\probe7071c6_log.txt','w',encoding='utf-8')
for pat in ['CHAR_70_*_\u65b0\u8a2d.ERB','CHAR_71_*_\u65b0\u8a2d.ERB']:
    p = glob.glob(r'C:\Users\guile\era-angal\ERB\CHAR\\'+pat)[0]
    L = io.open(p,'rb').read().decode('cp932').split('\r\n')
    st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_CASINO_SACRIFICE'))
    en = next((i for i in range(st+1,len(L)) if L[i].startswith('@')), len(L))
    log.write(f'=== {os.path.basename(p)} fn at {st}\n')
    for i in range(st, en):
        if L[i].strip()=='CASE 6':
            for j in range(i, min(i+10,en)): log.write(f'{j} {L[j]}\n')
            break
    else:
        log.write('no CASE 6 line; casino CASEs: '+str([L[i] for i in range(st,en) if L[i].strip().startswith('CASE')])+'\n')
log.close()
print('done')
