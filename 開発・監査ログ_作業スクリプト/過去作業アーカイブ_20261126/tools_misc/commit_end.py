import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
paths = glob.glob(os.path.join(ROOT, 'ERB', 'ENDING_*.ERB'))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'fix: 嫌悪中のキャラをエンディングの相手に選べないように（選択リスト除外＋番号直打ちガード＋卒業時の自動選択ガード）'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-3'])[1])
