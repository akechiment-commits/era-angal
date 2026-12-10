# -*- coding: utf-8 -*-
import glob, re

for cid in ['70', '71']:
    files = [f for f in glob.glob(f'ERB/CHAR/CHAR_{cid}_*.ERB') if '新設' in f or 'V' in f]
    fpath = files[0]
    with open(fpath, 'r', encoding='cp932') as fp:
        content = fp.read()
    
    # 1. Replace 'ELSEIF A == 1\n\t\tRETURN 0\n\tELSE\n\t\tRETURN 0' with empty slots
    content = re.sub(
        r'ELSEIF A == 1\r?\n\t*RETURN 0\r?\n\t*ELSE\r?\n\t*RETURN 0',
        'ELSEIF A == 1\n\t\tPRINTFORMW 「」\n\tELSE\n\t\tPRINTFORMW 「」',
        content
    )

    # 2. Fix Undress block
    undress_start = content.find(f'@KOJO_HATED_UNDRESS_K{cid}')
    cmd_fail_pos = content.find(f'@KOJO_HATED_CMDFAIL_K{cid}')
    assert undress_start != -1 and cmd_fail_pos != -1
    
    if cid == '70':
        new_undress_block = '''@KOJO_HATED_UNDRESS_K70
; 意: 嫌悪状態で服を脱がされた時。
; 意: 脱がされた時の一言。初・2回目以降で分岐。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（脱がされた）
; CFLAG:1299==0 で初。表示後に呼び出し元で 1 になる。
;---------------------------------------------------------
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……脱がすなッス！ ジロジロ見んな……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1


@KOJO_NOCONSENT_UNDRESS_K70
; 意: 通常状態で、合意を得ずに服を脱がされた時。
; 意: 合意を得ずに脱がされた時の一言。初・2回目以降で分岐。
;---------------------------------------------------------
; Part 13追加: 合意なしの脱がせ（[850]で合意値に届かず脱衣）
; 通常の脱がせ後に呼ばれる。CFLAG:1299==0 で初。
;---------------------------------------------------------
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……勝手に服を剥ぐなんて、信じらんないッス!? 触んないで……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1


'''
    else:
        new_undress_block = '''@KOJO_HATED_UNDRESS_K71
; 意: 嫌悪状態で服を脱がされた時。
; 意: 脱がされた時の一言。初・2回目以降で分岐。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（脱がされた）
; CFLAG:1299==0 で初。表示後に呼び出し元で 1 になる。
;---------------------------------------------------------
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……脱がすな！ ジロジロ見んな……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1


@KOJO_NOCONSENT_UNDRESS_K71
; 意: 通常状態で、合意を得ずに服を脱がされた時。
; 意: 合意を得ずに脱がされた時の一言。初・2回目以降で分岐。
;---------------------------------------------------------
; Part 13追加: 合意なしの脱がせ（[850]で合意値に届かず脱衣）
; 通常の脱がせ後に呼ばれる。CFLAG:1299==0 で初。
;---------------------------------------------------------
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……脱がすなんて、最低！ 触んないで……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1


'''
    content = content[:undress_start] + new_undress_block + content[cmd_fail_pos:]

    # 3. Expand single-line hated functions to 3-branch slot if not already
    single_funcs = [
        'KOJO_HATED_LEAVE', 'KOJO_HATED_APPOINT', 'KOJO_HATED_REST',
        'KOJO_HATED_TAIKI', 'KOJO_HATED_COUNTER', 'KOJO_HATED_NINSIN',
        'KOJO_HATED_SELF', 'KOJO_HATED_CMDFAIL'
    ]
    for fn in single_funcs:
        pattern = r'(@' + fn + f'_K{cid}\b[\s\S]*?)(PRINTFORMW\s+「[^」]+」)(\s*RETURN 1)'
        m = re.search(pattern, content)
        if m and 'A = RAND:3' not in m.group(1):
            prefix = m.group(1)
            dlg = m.group(2)
            suffix = m.group(3)
            expansion = (
                prefix +
                'A = RAND:3\nIF A == 0\n\t' + dlg +
                '\nELSEIF A == 1\n\tPRINTFORMW 「」\nELSE\n\tPRINTFORMW 「」\nENDIF' +
                suffix
            )
            content = content[:m.start()] + expansion + content[m.end():]

    # Normalize CRLF
    content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(fpath, 'wb') as fp:
        fp.write(content.encode('cp932'))
    print(f'CHAR_{cid} hated functions successfully updated!')
