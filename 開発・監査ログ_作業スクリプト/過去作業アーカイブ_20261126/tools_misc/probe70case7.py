import io, os
log = io.open(r'C:\Users\guile\era-angal\tools\probe70case7_log.txt','w',encoding='utf-8')
chardir = r'C:\Users\guile\era-angal\ERB\CHAR'
name = [f for f in os.listdir(chardir) if f.startswith('CHAR_70_') and f.endswith('_' + chr(0x65b0) + chr(0x8a2d) + '.ERB')][0]
L = io.open(os.path.join(chardir, name),'rb').read().decode('cp932').split('\r\n')
st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_CASINO_SACRIFICE'))
en = next((i for i in range(st+1,len(L)) if L[i].startswith('@')), len(L))
c7 = next(i for i in range(st,en) if L[i].strip()=='CASE 7')
for i in range(c7-3, en): log.write('%d|%s\n' % (i, L[i]))
log.close()
print('done')
