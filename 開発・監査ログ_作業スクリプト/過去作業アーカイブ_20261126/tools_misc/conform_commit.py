# -*- coding: utf-8 -*-
import glob, os, subprocess

root = r'C:\Users\guile\era-angal'
def rel(num):
    f = [x for x in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_' + num + '_*_*.ERB')) if '新設' in x][0]
    return os.path.relpath(f, root).replace(os.sep, '/')
def run(args):
    r = subprocess.run(args, cwd=root, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$', args[1], '->', r.returncode, (r.stdout or r.stderr).strip().split('\n')[0][:110])
    return r
def commit(nums, msg):
    paths = [rel(n) for n in nums]
    run(['git', 'add', '--'] + paths)
    run(['git', 'commit', '-m', msg])
    run(['git', 'log', '-1', '--format=%H'])

regen = ['%02d' % n for n in range(5, 70)] + ['72']
commit(regen, '新設テンプレ適合: 未執筆キャラ66名の枠を再調整済みテンプレで再生成（台詞なし・構造のみ）')
commit(['03', '04', '70'], '新設テンプレ適合: ちよ・きこ・ほとりの構造修正（待機の申告と疲労条件、臨月の注記、記憶消去の削除段の除去、ほとりの記憶消去枠と助手枠の追加。台詞は不変更）')
commit(['71'], '新設テンプレ適合: ひびきの構造修正（待機の申告と疲労条件、臨月の注記、記憶消去の削除段の除去、助手枠の追加。既存台詞は不変更）')
