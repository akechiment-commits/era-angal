import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'noconsent_before_20261031')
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
msg = 'feat: 合意なしで服を脱がせた時の分岐を追加（嫌悪でなくても専用口上に切り替わる）\n\n- [850]の合意なし経路の脱衣を3分岐化（嫌悪／合意なし／通常）\n- @KOJO_NOCONSENT_UNDRESS_K を新設し、全72人＋テンプレートに足場（初回/2回目以降は CFLAG:1299 で分岐）\n- かなえ・ゆきは台詞記入済み'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-1'])[1])
