import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
paths = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB')) + glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_02_*_新設.ERB'))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
rc, out = run(['git', '-C', ROOT, 'commit', '-m', 'fix: 脱衣口上の初回セリフを書き直し（「初めて」と状況を説明するのではなく、その場の反応のセリフに）'])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-1'])[1])
