import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'cmdfail_before_20261031')
wanted = set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))
paths = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) if os.path.basename(f) in wanted]
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_02_*_新設.ERB'))
paths = sorted(set(paths))
print('staging', len(paths), 'files')
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'feat: 嫌悪時にコマンドが条件不足で実行できなかった時も専用口上に分岐\n\n- @SELF_KOJO の旧口上経路で TFLAG:13==99 の時だけ嫌悪用を先行させる\n- @KOJO_HATED_CMDFAIL_K を新設し、全72人＋テンプレートに足場、かなえ・ゆき記入'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-3'])[1])
