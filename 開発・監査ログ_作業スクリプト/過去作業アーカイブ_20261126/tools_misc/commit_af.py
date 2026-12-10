import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'auditfix_before_20261031')
paths = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) if os.path.basename(f) in set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))]
print('staging', len(paths))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'fix: 嫌悪中の見逃し対策（押し倒し／学校行事・試験の口上／衣装表示／調合）\n\n- @PUSH_OVER: 嫌悪中のキャラには押し倒されないよう冒頭でガード\n- 体育祭・文化祭・知識/学力コンテスト・試験結果: 嫌悪中のパートナーの口上を表示しない\n- @COSTUME_SHOW/@COSTUME_PLAY_SHOW: 嫌悪中は衣装口上を表示しない\n- @COM_ABLE310: 嫌悪中のパートナーとは調合できない'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:160])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-1'])[1])
