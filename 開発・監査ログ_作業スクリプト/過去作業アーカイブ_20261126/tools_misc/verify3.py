import subprocess
ROOT = r'C:\Users\guile\era-angal'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')
print(run(['git', '-C', ROOT, 'log', '--oneline', '-3']))
print(run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no']))
