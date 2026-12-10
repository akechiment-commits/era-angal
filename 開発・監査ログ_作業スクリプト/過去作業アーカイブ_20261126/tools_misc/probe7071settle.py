import glob, io, os
log = io.open(r'C:\Users\guile\era-angal\tools\probe7071settle_log.txt','w',encoding='utf-8')
for pat in ['CHAR_70_*_\u65b0\u8a2d.ERB','CHAR_71_*_\u65b0\u8a2d.ERB']:
    p = glob.glob(r'C:\Users\guile\era-angal\ERB\CHAR\\'+pat)[0]
    L = io.open(p,'rb').read().decode('cp932').split('\r\n')
    st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_CASINO_SACRIFICE'))
    en = next((i for i in range(st+1,len(L)) if L[i].startswith('@')), len(L))
    log.write(f'=== {os.path.basename(p)}\n')
    log.write('CASE lines: '+str([(i,L[i].strip()) for i in range(st,en) if L[i].strip().startswith('CASE')])+'\n')
    for i in range(st,en):
        if '精算' in L[i] and ('---' in L[i] or '▼' in L[i]):
            for j in range(i-1, min(i+6,en)): log.write(f'{j} {L[j]}\n')
            log.write('...\n')
log.close()
print('done')
