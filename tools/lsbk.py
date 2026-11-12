import io, os
log = io.open(r'C:\Users\guile\era-angal\tools\lsbk_log.txt','w',encoding='utf-8')
bk = r'C:\Users\guile\era-angal\tools\backups\maru_split78_20261105'
log.write('exists: '+str(os.path.isdir(bk))+'\n')
if os.path.isdir(bk):
    for f in sorted(os.listdir(bk)):
        if f.startswith('CHAR_4') or f.startswith('CHAR_39') or 'CASINO' in f or 'TEMPLATE' in f:
            log.write(f'{os.path.getsize(os.path.join(bk,f))} {f}\n')
    log.write('total files: '+str(len(os.listdir(bk)))+'\n')
log.close()
print('done')
