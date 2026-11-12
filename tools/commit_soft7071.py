import io, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','commit_soft7071_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
files = ['ERB/CHAR/CHAR_70_\u795e\u7121\u6708\u307b\u3068\u308a_\u65b0\u8a2d.ERB','ERB/CHAR/CHAR_71_\u68d7\u3072\u3073\u304d_\u65b0\u8a2d.ERB']
log.write('add: '+sh(['git','add','--']+files)+'\n')
out = sh(['git','commit','-m','Soften casino annotations in CHAR_70/71 (same pass as template commit)'])
log.write('commit: '+out+'\n')
log.write('HEAD: '+sh(['git','log','-1','--format=%h %s']))
log.close()
print('done')
