import io, os, subprocess, time
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','facts40_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace')
chardir = os.path.join(ROOT,'ERB','CHAR')
for f in sorted(os.listdir(chardir)):
    if f.startswith('CHAR_40'):
        st = os.stat(os.path.join(chardir,f))
        log.write(f'{f} size={st.st_size} ctime={time.strftime("%m-%d %H:%M:%S", time.localtime(st.st_ctime))} mtime={time.strftime("%m-%d %H:%M:%S", time.localtime(st.st_mtime))}\n')
log.write('--- git ls-files CHAR_40:\n'+sh(['git','ls-files','ERB/CHAR/CHAR_40*'])+'\n')
log.write('--- git status CHAR_40:\n'+sh(['git','status','--porcelain','--','ERB/CHAR/CHAR_40*'])+'\n')
log.write('--- HEAD version exists for stray? \n'+sh(['git','cat-file','-s','HEAD:ERB/CHAR/CHAR_40_\u591c\u9727\u306f\u3084\u3066.ERB'])+'\n')
log.close()
print('done')
