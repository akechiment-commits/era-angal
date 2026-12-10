# -*- coding: utf-8 -*-
"""Split casino settlement koujo: CASEELSE(7) stays aftermath, add CASE 8 (safe exit).
Also patch casino impl to dispatch 7/8. Log to file (UTF-8), print ASCII only."""
import glob, io, os, subprocess, sys, hashlib
from collections import Counter

CASE8 = [
 'CASE 8',
 ';--- 精算・帰還（ARG=8: 今回の訪問で無事だった場合） ---',
 '; ▼ 状況: 身代わりが執行されず、無事に裏カジノを退出する場面。同伴したパートナーとして',
 ';   カジノを後にする一言。勝ち負けへの反応や、遊び疲れ・見学の感想など、日常の温度で書く。',
 '; ◆書き方: 生贄の事後（ARG=7）とは切り替えた、カジノ帰りの軽い一言。関係性が深いほど',
 ';   他愛ない甘えや感想が出る。借金が残っている場合は精算時に強制執行されるため、',
 ';   この場面は借金の心配がない（または返済が済んだ）退出になる。',
 '; ※未執筆の間は下の RETURN 0 で無言にする。執筆する時は RETURN 0 を外すこと。',
 'RETURN 0',
 'IF TALENT:89 || TALENT:88\t; 【相愛/親愛】',
 'A = RAND:3',
 'IF A == 0',
 'PRINTFORMW 「」',
 'ELSEIF A == 1',
 'PRINTFORMW 「」',
 'ELSE',
 'PRINTFORMW 「」',
 'ENDIF',
 'ELSEIF TALENT:85\t; 【恋慕】',
 'A = RAND:3',
 'IF A == 0',
 'PRINTFORMW 「」',
 'ELSEIF A == 1',
 'PRINTFORMW 「」',
 'ELSE',
 'PRINTFORMW 「」',
 'ENDIF',
 'ELSE',
 'A = RAND:3',
 'IF A == 0',
 'PRINTFORMW 「」',
 'ELSEIF A == 1',
 'PRINTFORMW 「」',
 'ELSE',
 'PRINTFORMW 「」',
 'ENDIF',
 'ENDIF',
]
OLD_V = ['; ▼ 状況: 裏カジノの精算・退出のたびに呼ばれる（@UNDERGROUND_SETTLEMENT の最後）。',
 ';   生贄にされた直後の退出では、ボロボロになった彼女を主人公が抱き起こして帰る場面。',
 ';   ただし生贄にされなかった通常の退出でも同じ口上が呼ばれるので、「壊された直後」と',
 ';   決めつけた台詞にすると通常退出で破綻する。帰還の安堵と疲労に留め、温度は控えめに。']
NEW_V = ['; ▼ 状況: 今回の訪問で身代わりステージが執行された後の精算・帰還（@UNDERGROUND_SETTLEMENT',
 ';   の最後に ARG=7 で呼ばれる）。ボロボロになった彼女を主人公が抱き起こして帰る場面。',
 ';   無事に退出する場合の台詞は ARG=8 側に書く。']

def transform_koujo(text):
    lines = text.split('\r\n')
    st = next(i for i,l in enumerate(lines) if l.startswith('@KOJO_CASINO_SACRIFICE'))
    en = next((i for i in range(st+1, len(lines)) if lines[i].startswith('@')), len(lines))
    log = []
    def rep1(old, new, scope=None):
        a, b = scope if scope else (0, len(lines))
        idx = [i for i in range(a,b) if lines[i]==old]
        assert len(idx)==1, f'rep {old[:30]!r} count={len(idx)}'
        lines[idx[0]] = new; log.append('rep ok')
    # header updates (file scope)
    rep1(';  ・精算: @UNDERGROUND_SETTLEMENT の帰還描写の直後に',
         ';  ・精算: @UNDERGROUND_SETTLEMENT の帰還描写の直後に、今回の訪問で生贄が執行されて')
    rep1(';      TRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, 7',
         ';      いれば 7、無事なら 8 で呼ぶ（振り分けは本体側。ステージ執行の有無で判定）')
    rep1(';      6=廃棄処分・生贄執行 7=精算・帰還（裏カジノ退出のたび）',
         ';      6=廃棄処分・生贄執行 7=精算・帰還（生贄にされた後） 8=精算・帰還（無事だった場合）')
    # CASEELSE -> CASE 7 within casino function
    ce = next(i for i in range(st,en) if lines[i].strip()=='CASEELSE' and '精算・帰還' in lines[i+1])
    lines[ce] = 'CASE 7'; log.append('caseelse->7')
    rep1(';--- 精算・帰還（ARG=7 で呼ぶ想定） ---', ';--- 精算・帰還（ARG=7: 今回の訪問で生贄にされた場合） ---', (st,en))
    # replace OLD_V sequence
    vi = next(i for i in range(st,en) if lines[i]==OLD_V[0])
    assert lines[vi:vi+4]==OLD_V, 'V block mismatch'
    lines[vi:vi+4] = NEW_V; log.append('V replaced')
    # insert CASE 8 before ENDSELECT of the casino SELECTCASE
    es = next(i for i in range(st,en) if lines[i].strip()=='ENDSELECT')
    lines[es:es] = CASE8; log.append('case8 inserted')
    return '\r\n'.join(lines), log

def transform_impl(text):
    lines = text.split('\r\n')
    log = []
    i = lines.index('INITIAL_CHIP = 0')
    lines[i+1:i+1] = ['\tTFLAG:111 = 0\t; 【今回の訪問で身代わりが執行されたか（精算・帰還口上の 7/8 振り分け用）】']; log.append('main reset')
    st = next(i for i,l in enumerate(lines) if l.startswith('@UNDERGROUND_STAGE_PENALTY'))
    j = next(i for i in range(st, len(lines)) if lines[i].strip()=='WAS_BROKEN = IS_UNDERGROUND_PARTNER_BROKEN(TARGET)')
    lines[j+1:j+1] = ['\tTFLAG:111 = 1\t; 【この訪問で身代わり執行あり】']; log.append('penalty set')
    k = next(i for i,l in enumerate(lines) if l.strip()=='TRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, 7')
    lines[k:k+1] = ['IF TFLAG:111\t; 【今回の訪問で生贄にされた場合は 7、無事なら 8】',
                    '\tTRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, 7',
                    'ELSE',
                    '\tTRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, 8',
                    'ENDIF']; log.append('settlement dispatch')
    return '\r\n'.join(lines), log

def dlgset(text):
    return Counter(l for l in text.split('\r\n') if 'PRINTFORM' in l and '「' in l and '「」' not in l)

def do_file(path, kind, log):
    raw = io.open(path,'rb').read()
    text = raw.decode('cp932')
    before = dlgset(text)
    new, lg = (transform_impl(text) if kind=='impl' else transform_koujo(text))
    after = dlgset(new)
    if kind != 'impl':
        assert before == after, f'dialogue changed in {path}'
    io.open(path,'wb').write(new.encode('cp932'))
    log.write(f'OK {os.path.basename(path)} {lg}\n')

if __name__ == '__main__':
    mode = sys.argv[1]
    log = io.open(sys.argv[2],'w',encoding='utf-8')
    if mode == 'local':
        for p in sys.argv[3:]:
            kind = 'impl' if 'casino_impl' in p else 'koujo'
            try: do_file(p, kind, log)
            except Exception as e: log.write(f'FAIL {p}: {e}\n')
    log.close()
    print('done')
