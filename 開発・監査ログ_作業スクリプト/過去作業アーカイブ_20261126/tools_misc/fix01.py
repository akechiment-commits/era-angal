# -*- coding: utf-8 -*-
import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
f1 = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB'))[0]
f2 = glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_02_*_新設.ERB'))[0]
print('restore rc', run(['git', '-C', ROOT, 'checkout', 'HEAD', '--', f1])[0])
HDR = '''
;---------------------------------------------------------
; Part 14: 次回行動の予約が実行される時（嫌悪時）
;---------------------------------------------------------
'''
KANAE = HDR + '''@KOJO_HATED_NEXTPLAY_K1
; ◆書き方: 予約されていた行動がこれから実行される時の一言。冷たく、あるいは怯えて。
A = RAND:2
IF A == 0
PRINTFORMW 「……次に、それを……？　……嫌です。……本当に、嫌です……」
ELSE
PRINTFORMW 「……好きに、してください……。……どうせ、拒めないんでしょう……」
ENDIF
RETURN 1
'''
YUKI = HDR + '''@KOJO_HATED_NEXTPLAY_K2
; ◆書き方: 予約されていた行動がこれから実行される時の一言。冷たく、あるいは怯えて。
A = RAND:2
IF A == 0
PRINTFORMW 「……つぎ、あれを、するの……？　……やだ……やだよ……」
ELSE
PRINTFORMW 「……先輩の、決めたこと……。……わたし、逆らえない……」
ENDIF
RETURN 1
'''
for f, txt, tag in ((f1, KANAE, 'KOJO_HATED_NEXTPLAY_K1'), (f2, YUKI, 'KOJO_HATED_NEXTPLAY_K2')):
    raw = open(f, 'rb').read().decode('cp932')
    if tag in raw:
        print(os.path.basename(f), 'already has fill'); continue
    text = raw.replace('\r\n', '\n').rstrip('\n') + '\n' + txt
    open(f, 'wb').write(text.replace('\n', '\r\n').encode('cp932'))
    print('appended fill to', os.path.basename(f))
r = subprocess.run(['git', '-C', ROOT, 'diff', '--shortstat', 'HEAD'], capture_output=True)
print('diff vs HEAD now:', r.stdout.decode('utf-8', 'replace')[:120])
