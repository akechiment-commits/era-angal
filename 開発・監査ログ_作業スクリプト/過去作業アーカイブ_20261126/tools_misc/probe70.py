import glob, io, os
log = io.open(r'C:\Users\guile\era-angal\tools\probe70_log.txt','w',encoding='utf-8')
p = glob.glob(r'C:\Users\guile\era-angal\ERB\CHAR\CHAR_70_*.ERB')[0]
L = io.open(p,'rb').read().decode('cp932').split('\r\n')
st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_CASINO_SACRIFICE'))
en = next((i for i in range(st+1,len(L)) if L[i].startswith('@')), len(L))
for i in range(st, st+40): log.write(f'{i} {L[i]}\n')
log.write('--- caseelse zone\n')
for i in range(st, en):
    if L[i].strip()=='CASEELSE' or '精算' in L[i]:
        for j in range(i, min(i+8, en)): log.write(f'{j} {L[j]}\n')
        log.write('...\n')
log.close()
print('done')
