# -*- coding: utf-8 -*-
import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
paths = glob.glob(os.path.join(ROOT, 'ERB', 'YU-SYS_*.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))
paths = sorted(set(paths))
print('my files:', len(paths))
# sanity: every staged file's diff must mention NEXTPLAY
bad = []
for f in paths:
    d = run(['git', '-C', ROOT, 'diff', 'HEAD', '--', f])[1]
    if 'NEXTPLAY' not in d: bad.append(os.path.basename(f))
print('files whose diff lacks NEXTPLAY:', bad)
rc, out = run(['git', '-C', ROOT, 'diff', '--shortstat', 'HEAD', '--'] + paths)
print('my diff:', out.strip())
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'feat: 次回行動の予約が実行される時に嫌悪分岐を追加（復活した予約経路に嫌悪分岐が無かった）\n\n- @KOJO_NEXT_PLAY に嫌悪時の割り込みを追加\n- @KOJO_HATED_NEXTPLAY_K を新設し、全72人＋テンプレートに足場、かなえ・ゆき記入'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:140])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-1'])[1])
