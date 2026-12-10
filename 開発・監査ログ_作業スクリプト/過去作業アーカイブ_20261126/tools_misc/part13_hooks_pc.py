# -*- coding: utf-8 -*-
# Part 13 hooks: wire hated-branch dispatchers into existing koujo routers.
# Usage: python part13_hooks_pc.py check|apply
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'part13_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)

def rd(p): return open(p, 'rb').read().decode('cp932')
def load_by_line(line_pred):
    hits = []
    for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
        ls = rd(f).replace('\r\n', '\n').split('\n')
        if any(line_pred(l) for l in ls):
            hits.append((f, ls))
    return hits

def find_seq(ls, seq, start=0, end=None):
    n = len(seq); end = len(ls) - n + 1 if end is None else end
    return [i for i in range(start, min(end, len(ls) - n + 1)) if ls[i:i + n] == seq]

def func_range(ls, fname):
    fs = [i for i, l in enumerate(ls) if l == fname]
    assert len(fs) == 1, (fname, fs)
    fe = next((i for i in range(fs[0] + 1, len(ls)) if ls[i].startswith('@')), len(ls))
    return fs[0], fe

def save(p, ls):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))

def hook_block(fn, ret='RETURN 0'):
    return ['IF TARGET >= 0 && CFLAG:TARGET:2 <= -100',
            '\tTRYCALLFORM %s{NO:TARGET}' % fn,
            '\tSIF RESULT == 1',
            '\t\t' + ret,
            'ENDIF']

def wrap_faint(indent, var, arg):
    I = indent
    return [I + 'IF CFLAG:%s:2 <= -100' % var,
            I + '\tTRYCALLFORM KOJO_HATED_FAINT_K{NO:%s}, %s' % (var, arg),
            I + '\tSIF RESULT == 0',
            I + '\t\tTRYCALLFORM KOJO_FAINT_K{NO:%s}, %s' % (var, arg),
            I + 'ELSE',
            I + '\tTRYCALLFORM KOJO_FAINT_K{NO:%s}, %s' % (var, arg),
            I + 'ENDIF']

OPS = []
def op(name, locator, anchor, repl, scope=None, multi=1):
    OPS.append(dict(name=name, locator=locator, anchor=anchor, repl=repl, scope=scope, multi=multi))

# OP1 refusal: head of @COM_ORDER_FAILURE_GROUND
op('refusal', '@COM_ORDER_FAILURE_GROUND', ['SELECTCASE SELECTCOM'],
   [';嫌悪中のキャラには専用の拒否口上を表示する'] + hook_block('KOJO_HATED_REFUSAL_K') + ['', 'SELECTCASE SELECTCOM'],
   scope='@COM_ORDER_FAILURE_GROUND')

# OP2 palam: @KOJO_MESSAGE_PALAMCNG dispatcher
op('palam', '@KOJO_MESSAGE_PALAMCNG', [';キャラ別', 'TRYCALLFORM KOJO_MESSAGE_PALAMCNG_{NO:TARGET}'],
   [';嫌悪分岐'] + hook_block('KOJO_HATED_PALAM_K') + ['', ';キャラ別', 'TRYCALLFORM KOJO_MESSAGE_PALAMCNG_{NO:TARGET}'],
   scope='@KOJO_MESSAGE_PALAMCNG')

# OP7 mark: @KOJO_MESSAGE_MARKCNG dispatcher
op('mark', '@KOJO_MESSAGE_MARKCNG', [';キャラ別', 'TRYCALLFORM KOJO_MESSAGE_MARKCNG_{NO:TARGET}'],
   [';嫌悪分岐'] + hook_block('KOJO_HATED_MARK_K') + ['', ';キャラ別', 'TRYCALLFORM KOJO_MESSAGE_MARKCNG_{NO:TARGET}'],
   scope='@KOJO_MESSAGE_MARKCNG')

# OP12 taiki: @KOJO_TAIKI dispatcher
op('taiki', '@KOJO_TAIKI', [';キャラ別', 'TRYCALLFORM KOJO_TAIKI_K{NO:TARGET}'],
   [';嫌悪分岐'] + hook_block('KOJO_HATED_TAIKI_K') + ['', ';キャラ別', 'TRYCALLFORM KOJO_TAIKI_K{NO:TARGET}'],
   scope='@KOJO_TAIKI')

# OP13 eventcom: @KOJO_EVENT_COM dispatcher
op('eventcom', '@KOJO_EVENT_COM', [';キャラ別', 'TRYCALLFORM KOJO_EVENT_COM_{NO:TARGET}'],
   [';嫌悪分岐'] + hook_block('KOJO_HATED_EVENTCOM_K') + ['', ';キャラ別', 'TRYCALLFORM KOJO_EVENT_COM_{NO:TARGET}'],
   scope='@KOJO_EVENT_COM')

# OP14 counter: @COUNTER_KOJO dispatcher
op('counter', '@COUNTER_KOJO', [';キャラ別', 'TRYCALLFORM COUNTER_KOJO_K{NO:TARGET}'],
   [';嫌悪分岐'] + hook_block('KOJO_HATED_COUNTER_K') + ['', ';キャラ別', 'TRYCALLFORM COUNTER_KOJO_K{NO:TARGET}'],
   scope='@COUNTER_KOJO')

# OP8 jun leave/appoint: extend @KOJO_JUN after the item suppression block
jun_anchor = [';嫌悪中のキャラにはアイテム使用時の口上（TFLAG:600=50-59,61,62）を表示しない',
              'SIF (TFLAG:600 >= 50 && TFLAG:600 <= 59 || TFLAG:600 == 61 || TFLAG:600 == 62) && CFLAG:TARGET:2 <= -100',
              '\tRETURN 0']
jun_repl = jun_anchor + ['',
    ';嫌悪中のパートナー交代（外れる側=22 / 就任側=60）は専用口上へ',
    'IF TFLAG:600 == 22 && CFLAG:TARGET:2 <= -100',
    '\tTRYCALLFORM KOJO_HATED_LEAVE_K{NO:TARGET}',
    '\tSIF RESULT == 1',
    '\t\tRETURN 0',
    'ENDIF',
    'IF TFLAG:600 == 60 && CFLAG:TARGET:2 <= -100',
    '\tTRYCALLFORM KOJO_HATED_APPOINT_K{NO:TARGET}',
    '\tSIF RESULT == 1',
    '\t\tRETURN 0',
    'ENDIF']
op('jun', '@KOJO_JUN', jun_anchor, jun_repl, scope='@KOJO_JUN')

# OP15/16 self_kojo ninsin + add branches
op('ninsin', '@SELF_KOJO', ['\tTRYCALLFORM KOJO_NINSIN_K{NO:TARGET}', '\tRETURN 0'],
   ['\tIF CFLAG:TARGET:2 <= -100',
    '\t\tTRYCALLFORM KOJO_HATED_NINSIN_K{NO:TARGET}',
    '\t\tSIF RESULT == 1',
    '\t\t\tRETURN 0',
    '\tENDIF',
    '\tTRYCALLFORM KOJO_NINSIN_K{NO:TARGET}',
    '\tRETURN 0'], scope='@SELF_KOJO')
op('selfadd', '@SELF_KOJO', ['\tTRYCALLFORM SELF_KOJO_ADD_K{NO:TARGET}', '\tRETURN 0'],
   ['\tIF CFLAG:TARGET:2 <= -100',
    '\t\tTRYCALLFORM KOJO_HATED_SELF_K{NO:TARGET}',
    '\t\tSIF RESULT == 1',
    '\t\t\tRETURN 0',
    '\tENDIF',
    '\tTRYCALLFORM SELF_KOJO_ADD_K{NO:TARGET}',
    '\tRETURN 0'], scope='@SELF_KOJO')

# OP3 orgasm: @ORGASM_PROCESS in SOURCE
op('orgasm', '@ORGASM_PROCESS',
   ['\tTFLAG:710 = LOCAL:5',
    '\tSIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tTRYCALLFORM CHAR_ORGASM_{NO:TARGET}'],
   ['\tTFLAG:710 = LOCAL:5',
    '\tIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\tTRYCALLFORM KOJO_HATED_ORGASM_K{NO:TARGET}',
    '\t\tELSE',
    '\t\t\tRESULT = 0',
    '\t\tENDIF',
    '\t\tSIF RESULT == 0',
    '\t\t\tTRYCALLFORM CHAR_ORGASM_{NO:TARGET}',
    '\tENDIF'], scope='@ORGASM_PROCESS')

# OP4 ejac: @SOURCE_CHECK 712 block
ejac_anchor = ['\tIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tIF TFLAG:703 == 1 || TFLAG:703 == 2\t; 【[射精箇所]==1 / [射精箇所]==2】',
    '\t\t\tTRYCALLFORM CHAR_EJAC_IN_{NO:TARGET}',
    '\t\tELSEIF TFLAG:703 == 4\t; 【[射精箇所]==4】',
    '\t\t\tTRYCALLFORM CHAR_EJAC_MOUTH_{NO:TARGET}',
    '\t\tELSE',
    '\t\t\tTRYCALLFORM CHAR_EJAC_{NO:TARGET}',
    '\t\tENDIF',
    '\tENDIF']
ejac_repl = ['\tIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\tTRYCALLFORM KOJO_HATED_SHOOT_K{NO:TARGET}',
    '\t\tELSE',
    '\t\t\tRESULT = 0',
    '\t\tENDIF',
    '\t\tIF RESULT == 0',
    '\t\t\tIF TFLAG:703 == 1 || TFLAG:703 == 2\t; 【[射精箇所]==1 / [射精箇所]==2】',
    '\t\t\t\tTRYCALLFORM CHAR_EJAC_IN_{NO:TARGET}',
    '\t\t\tELSEIF TFLAG:703 == 4\t; 【[射精箇所]==4】',
    '\t\t\t\tTRYCALLFORM CHAR_EJAC_MOUTH_{NO:TARGET}',
    '\t\t\tELSE',
    '\t\t\t\tTRYCALLFORM CHAR_EJAC_{NO:TARGET}',
    '\t\t\tENDIF',
    '\t\tENDIF',
    '\tENDIF']
op('ejac', '@SOURCE_CHECK', ejac_anchor, ejac_repl, scope='@SOURCE_CHECK')

# OP5 futa ejac
op('futa', '@SOURCE_CHECK',
   ['CALL TARGET_EJAC_CHECK',
    'IF TFLAG:10\t; 【[対象射精]】',
    '\tSIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tTRYCALLFORM CHAR_FUTA_EJAC_{NO:TARGET}',
    'ENDIF'],
   ['CALL TARGET_EJAC_CHECK',
    'IF TFLAG:10\t; 【[対象射精]】',
    '\tIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\tTRYCALLFORM KOJO_HATED_SHOOT_K{NO:TARGET}',
    '\t\tELSE',
    '\t\t\tRESULT = 0',
    '\t\tENDIF',
    '\t\tSIF RESULT == 0',
    '\t\t\tTRYCALLFORM CHAR_FUTA_EJAC_{NO:TARGET}',
    '\tENDIF',
    'ENDIF'], scope='@SOURCE_CHECK')

# OP6 milk
op('milk', '@SOURCE_CHECK',
   ['CALL TARGET_MILK_CHECK',
    'IF TFLAG:11\t; 【[噴乳]】',
    '\tSIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tTRYCALLFORM CHAR_MILK_{NO:TARGET}',
    'ENDIF'],
   ['CALL TARGET_MILK_CHECK',
    'IF TFLAG:11\t; 【[噴乳]】',
    '\tIF TFLAG:899 == 0 && BASE:TARGET:0 > 0\t; 【無[気絶継続中] / TARGET:[体力]>0】',
    '\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\tTRYCALLFORM KOJO_HATED_MILK_K{NO:TARGET}',
    '\t\tELSE',
    '\t\t\tRESULT = 0',
    '\t\tENDIF',
    '\t\tSIF RESULT == 0',
    '\t\t\tTRYCALLFORM CHAR_MILK_{NO:TARGET}',
    '\tENDIF',
    'ENDIF'], scope='@SOURCE_CHECK')

# OP9 appoint at encounter (LOCATION_EVENT)
op('appoint_enc', '@ENCOUNTER_SCENE', ['\tTRYCALLFORM CHAR_FIRST_PARTNER_{NO:A}'],
   ['\tIF CFLAG:A:2 <= -100',
    '\t\tTRYCALLFORM KOJO_HATED_APPOINT_K{NO:A}',
    '\t\tSIF RESULT == 0',
    '\t\t\tTRYCALLFORM CHAR_FIRST_PARTNER_{NO:A}',
    '\tELSE',
    '\t\tTRYCALLFORM CHAR_FIRST_PARTNER_{NO:A}',
    '\tENDIF'], scope='@ENCOUNTER_SCENE')

# OP10 morning greeting (SYSTEM @EVENTSHOP)
op('morning', '@EVENTSHOP', ['\t\t\tTRYCALLFORM CHAR_MORNING_GREETING_{NO:TARGET}'],
   ['\t\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\t\tTRYCALLFORM KOJO_HATED_MORNING_K{NO:TARGET}',
    '\t\t\t\tSIF RESULT == 0',
    '\t\t\t\t\tTRYCALLFORM CHAR_MORNING_GREETING_{NO:TARGET}',
    '\t\t\tELSE',
    '\t\t\t\tTRYCALLFORM CHAR_MORNING_GREETING_{NO:TARGET}',
    '\t\t\tENDIF'], scope='@EVENTSHOP')

# OP11 rest (SHOP @USERSHOP)
op('rest', '@USERSHOP', ['\t\t\tTRYCALLFORM CHAR_REST_{NO:TARGET}'],
   ['\t\t\tIF CFLAG:TARGET:2 <= -100',
    '\t\t\t\tTRYCALLFORM KOJO_HATED_REST_K{NO:TARGET}',
    '\t\t\t\tSIF RESULT == 0',
    '\t\t\t\t\tTRYCALLFORM CHAR_REST_{NO:TARGET}',
    '\t\t\tELSE',
    '\t\t\t\tTRYCALLFORM CHAR_REST_{NO:TARGET}',
    '\t\t\tENDIF'], scope='@USERSHOP')

# OP17-22 faint sites
op('faint_end1', 'KOJO_FAINT_K{NO:TARGET}, 1', ['\t\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 1'], wrap_faint('\t\t', 'TARGET', '1'))
op('faint_end2', 'KOJO_FAINT_K{NO:TARGET}, 2', ['\t\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 2'], wrap_faint('\t\t', 'TARGET', '2'))
op('faint_end3', 'KOJO_FAINT_K{NO:TARGET}, 3', ['\t\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 3'], wrap_faint('\t\t', 'TARGET', '3'))
op('faint_preg', 'KOJO_FAINT_K{NO:MOM}, 4', ['TRYCALLFORM KOJO_FAINT_K{NO:MOM}, 4'], wrap_faint('', 'MOM', '4'))
op('faint_com0', 'KOJO_FAINT_K{NO:TARGET}, 0', ['\t\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 0'], wrap_faint('\t\t', 'TARGET', '0'))
PW1 = '\tPRINTFORMW \uFF08%CALLNAME:TARGET%\u306F\u8870\u5F31\u7642\u990A\u4E2D\uFF08\u304A\u4F11\u307F\uFF09\u3068\u306A\u308A\u307E\u3057\u305F\uFF09'
PW2 = '\t\tPRINTFORMW \uFF08%CALLNAME:TARGET%\u306F\u8870\u5F31\u7642\u990A\u4E2D\uFF08\u304A\u4F11\u307F\uFF09\u3068\u306A\u308A\u307E\u3057\u305F\uFF09'
op('faint_com5a', 'KOJO_FAINT_K{NO:TARGET}, 5', [PW1, '\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 5'], [PW1] + wrap_faint('\t', 'TARGET', '5'))
op('faint_com5b', 'KOJO_FAINT_K{NO:TARGET}, 5', [PW2, '\t\tTRYCALLFORM KOJO_FAINT_K{NO:TARGET}, 5'], [PW2] + wrap_faint('\t\t', 'TARGET', '5'), multi=2)
op('faint_turn6', 'KOJO_FAINT_K{NO:COUNT}, 6', ['\t\tTRYCALLFORM KOJO_FAINT_K{NO:COUNT}, 6'], wrap_faint('\t\t', 'COUNT', '6'))

def main():
    files = {}
    def load(p):
        if p not in files:
            files[p] = rd(p).replace('\r\n', '\n').split('\n')
        return files[p]
    allf = glob.glob(os.path.join(ROOT, 'ERB', '*.ERB'))
    def resolve(loc, anchor):
        if loc.startswith('@'):
            cands = [f for f in allf if any(l == loc for l in load(f))]
        else:
            cands = [f for f in allf if any(loc in l for l in load(f))]
        if len(cands) != 1:
            cands = [f for f in allf if find_seq(load(f), anchor)]
        assert len(cands) == 1, (loc, cands)
        return cands[0]
    ok = True; touched = set()
    for o in OPS:
        p = resolve(o['locator'], o['anchor']); ls = files[p]
        if o['scope'] and any(l == o['scope'] for l in ls):
            defs = [i for i, l in enumerate(ls) if l == o['scope']]
            if len(defs) == 1:
                s, e = func_range(ls, o['scope'])
            else:
                picked = None
                for k in range(len(defs)):
                    seg_next = next((i for i in range(defs[k] + 1, len(ls)) if ls[i].startswith('@')), len(ls))
                    if find_seq(ls, o['anchor'], defs[k], seg_next): picked = (defs[k], seg_next)
                assert picked, o['name']
                s, e = picked
        else:
            s, e = 0, len(ls)
        hits = find_seq(ls, o['anchor'], s, e)
        good = len(hits) == o['multi']
        if not good: ok = False
        print('%-12s %-28s anchor x%d (expect %d) %s' % (o['name'], os.path.basename(p), len(hits), o['multi'], 'OK' if good else 'MISMATCH'))
        if good and hits:
            for i2 in reversed(hits):
                ls[i2:i2 + len(o['anchor'])] = o['repl']
            touched.add(p)
    print('ALL OK' if ok else 'PROBLEMS FOUND')
    if MODE == 'apply':
        if not ok:
            print('NOT APPLIED'); return
        for p in sorted(touched): save(p, files[p])
        print('APPLIED to', len(touched), 'files')

if __name__ == '__main__':
    main()
