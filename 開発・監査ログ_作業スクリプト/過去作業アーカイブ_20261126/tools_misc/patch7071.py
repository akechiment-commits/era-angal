import glob, io, os
ROOT = r'C:\Users\guile\era-angal'
OVERVIEW = ['; ■カジノ生贄の全体像（執筆前に読むこと）',
 ';  流れ: 裏カジノで借金（CFLAG:MASTER:785）が返済不能になると破産宣告イベントが発生し、',
 ';   パートナーが担保として差し出される。身代わりステージが1回執行されるごとに担保進行度',
 ';   Level（TFLAG:110）が1上がり、それがそのまま ARG の段階になる。ステージ後には救済チップ',
 ';   （20+15×Level 枚）が渡され、再勝負か退出かを選ぶ。借金を残して退出しようとした場合は、',
 ';   精算時にも強制的に破産イベントが発生する。',
 ';  CFLAG:786 = そのキャラが身代わりにされた累計回数。最大体力・最大気力の両方が下限（300）',
 ';   まで削れると「壊れきった（WAS_BROKEN）」扱いになり、担保価値なしとされる。',
 ';  口上の表示位置: 各ステージとも、そのステージの地の文（Phase見出しと描写）の直前。',
 ';   台詞が先に出て、続く地の文で何をされるかが描かれる前提で書くこと。']
LUNCHNOTE = ['; ▼注記: この関数の受け口（EVENT_K @KOJO_LUNCH）には現行コードに呼び出し元がなく休眠中。',
 ';  実働の昼食口上は CHAR_LUNCH 系。将来の組み込みに備えた予備として置いてある。']
def load(p): return io.open(p,'rb').read().decode('cp932').split('\r\n')
def save(p, lines): io.open(p,'wb').write('\r\n'.join(lines).encode('cp932'))
# CHAR_70
p70 = glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_70_*_\u65b0\u8a2d.ERB'))[0]
L = load(p70)
idx = next(i for i,l in enumerate(L) if l.startswith('; ◆書き方（共通）: 段階が進むほど'))
L[idx+1:idx+1] = OVERVIEW
st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_TAIKI_K'))
for i in range(st, st+40):
    if L[i] == 'ELSE' and L[i+1] == 'A = RAND:3' and L[i-1].strip() == 'ENDIF':
        L[i+1:i+1] = ['; 【通常時（体力が十分な時）】']; break
st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_LUNCH_K'))
L[st+1:st+1] = LUNCHNOTE
save(p70, L); print('70 patched')
# CHAR_71
p71 = glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_71_*_\u65b0\u8a2d.ERB'))[0]
L = load(p71)
st = next(i for i,l in enumerate(L) if l.startswith('@KOJO_LUNCH_K'))
L[st+1:st+1] = LUNCHNOTE
save(p71, L); print('71 patched')
