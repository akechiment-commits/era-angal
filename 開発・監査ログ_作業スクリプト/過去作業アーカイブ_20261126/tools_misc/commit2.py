import io, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','commit2_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace'), r.stderr.decode('utf-8', errors='replace'), r.returncode
out, err, rc = sh(['git','diff','--cached','--shortstat'])
log.write('staged shortstat: ' + out.strip() + '\n')
out, err, rc = sh(['git','commit','-m','Add concrete situation and branch annotations to koujo template and char files'])
log.write(out[-400:] + err[-200:] + f'\nrc={rc}\n')
out, _, _ = sh(['git','log','-1','--format=%H %s'])
log.write('HEAD: ' + out.strip() + '\n')
for pat in ['CHAR_39','CHAR_40']:
    out, _, _ = sh(['git','status','--porcelain','--',f'ERB/CHAR/{pat}_dummy'])
log.close()
print('done')
