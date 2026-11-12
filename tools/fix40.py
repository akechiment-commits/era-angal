import io, os
log = io.open(r'C:\Users\guile\era-angal\tools\fix40_log.txt','w',encoding='utf-8')
chardir = r'C:\Users\guile\era-angal\ERB\CHAR'
live = [f for f in os.listdir(chardir) if f.startswith('CHAR_40_')][0]
lp = os.path.join(chardir, live)
log.write(f'live: {live} size={os.path.getsize(lp)}\n')
bkdir = r'C:\Users\guile\era-angal\tools\backups\maru_split78_20261105'
bkf = [f for f in os.listdir(bkdir) if f.startswith('CHAR_40_')][0]
bp = os.path.join(bkdir, bkf)
log.write(f'backup: {bkf} size={os.path.getsize(bp)}\n')
log.write(f'names equal: {live==bkf}\n')
log.write(f'live name repr: {live!r}\n')
log.write(f'bk name repr: {bkf!r}\n')
if os.path.getsize(lp) != os.path.getsize(bp):
    data = io.open(bp,'rb').read()
    io.open(lp,'wb').write(data)
    log.write(f'restored live from backup, new size={os.path.getsize(lp)}\n')
log.close()
print('done')
