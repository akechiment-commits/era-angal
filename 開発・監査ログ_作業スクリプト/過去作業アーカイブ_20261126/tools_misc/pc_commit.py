import subprocess, os
root = r'C:\Users\guile\era-angal'
rel = 'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'
def run(*a):
    r = subprocess.run(['git', '-C', root] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', a[0], '-> rc', r.returncode)
    print((r.stdout + r.stderr).strip()[:300])
run('add', '--', rel)
run('commit', '-m', 'fix(template): 新設テンプレ突き合わせ修正（TAIKI候補入り申告と分岐条件、記憶消去の74/75 tier削除、流産→臨月ほか注記是正、共通の作法に反復禁止・非恋人分岐・敏感鈍感の3ルール追加）', '--', rel)
run('log', '--oneline', '-1')
run('status', '--porcelain', '--', rel)
