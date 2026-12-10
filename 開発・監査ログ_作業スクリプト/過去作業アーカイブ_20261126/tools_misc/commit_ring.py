import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
paths = glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_ITEM_*.ERB'))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'fix: 嫌悪中はエンゲージリングを渡せないように（対象リストから除外＋USE_ITEM側ガード）'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-1'])[1])
print(run(['git', '-C', ROOT, 'status', '--short'])[1][:200])
