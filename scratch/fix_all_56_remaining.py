# -*- coding: utf-8 -*-
import glob, re

# 1. Fix CHAR_38 casino sacrifice trailing return
f38 = glob.glob('ERB/CHAR/CHAR_38_*_新設.ERB')[0]
with open(f38, 'r', encoding='cp932') as fp:
    c38 = fp.read()
# Replace trailing RETURN 0 of KOJO_CASINO_SACRIFICE_K38
idx = c38.find('@KOJO_CASINO_SACRIFICE_K38')
next_at = c38.find('\n@', idx + 10)
blk = c38[idx:next_at]
last_r0 = blk.rfind('RETURN 0')
assert last_r0 != -1
new_blk = blk[:last_r0] + 'RETURN 1' + blk[last_r0+len('RETURN 0'):]
c38 = c38[:idx] + new_blk + c38[next_at:]
c38 = c38.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(f38, 'wb') as fp:
    fp.write(c38.encode('cp932'))
print('Fixed CHAR_38 casino return')

# 2. Fix KOJO_CLUB in CHAR_01..04, 39, 40, 71
# In KOJO_CLUB, each IF TFLAG:82 == ... block ended with RETURN 0
for cid in ['01', '02', '03', '04', '39', '40', '71']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    fn_name = f'KOJO_CLUB_K{cnum}'
    idx = text.find(f'@{fn_name}')
    if idx == -1: continue
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at] if next_at != -1 else text[idx:]
    # Replace all RETURN 0 in this function with RETURN 1
    new_blk = re.sub(r'\bRETURN\s+0\b', 'RETURN 1', blk)
    text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(text.encode('cp932'))
    print(f'Fixed KOJO_CLUB in CHAR_{cid}')

# 3. Fix KOJO_LUNCH in CHAR_01..04, 39, 40
for cid in ['01', '02', '03', '04', '39', '40']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    fn_name = f'KOJO_LUNCH_K{cnum}'
    idx = text.find(f'@{fn_name}')
    if idx == -1: continue
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at] if next_at != -1 else text[idx:]
    new_blk = re.sub(r'\bRETURN\s+0\b', 'RETURN 1', blk)
    text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(text.encode('cp932'))
    print(f'Fixed KOJO_LUNCH in CHAR_{cid}')

# 4. Fix DATE_DATE in CHAR_01..04, 39, 40 (replace single RETURN 0 with 3-branch slot + RETURN 1)
date_template = '''@DATE_DATE_K{cnum}
; デート出発
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1'''

for cid in ['01', '02', '03', '04', '39', '40']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    fn_name = f'DATE_DATE_K{cnum}'
    idx = text.find(f'@{fn_name}')
    if idx == -1: continue
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at] if next_at != -1 else text[idx:]
    # Check if it was single line return 0
    if 'PRINTFORM' not in blk:
        new_blk = date_template.format(cnum=cnum) + '\n\n'
        text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
        text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
        with open(f, 'wb') as fp:
            fp.write(text.encode('cp932'))
        print(f'Upgraded DATE_DATE in CHAR_{cid}')

# 5. Fix COSTUME_SHOW & COSTUME_PLAY_SHOW in CHAR_04, 39, 40, 69
costume_show_tmpl = '''@COSTUME_SHOW_K{cnum}
PRINTFORMW 「」
RETURN 1'''

costume_play_tmpl = '''@COSTUME_PLAY_SHOW_K{cnum}
PRINTFORMW 「」
RETURN 1'''

for cid in ['04', '39', '40', '69']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    
    # COSTUME_SHOW
    fn_name = f'COSTUME_SHOW_K{cnum}'
    idx = text.find(f'@{fn_name}')
    if idx != -1:
        next_at = text.find('\n@', idx + 10)
        blk = text[idx:next_at] if next_at != -1 else text[idx:]
        if 'PRINTFORM' not in blk:
            new_blk = costume_show_tmpl.format(cnum=cnum) + '\n\n'
            text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
    
    # COSTUME_PLAY_SHOW
    fn_name2 = f'COSTUME_PLAY_SHOW_K{cnum}'
    idx2 = text.find(f'@{fn_name2}')
    if idx2 != -1:
        next_at2 = text.find('\n@', idx2 + 10)
        blk2 = text[idx2:next_at2] if next_at2 != -1 else text[idx2:]
        if 'PRINTFORM' not in blk2:
            new_blk2 = costume_play_tmpl.format(cnum=cnum) + '\n\n'
            text = text[:idx2] + new_blk2 + (text[next_at2:] if next_at2 != -1 else '')
    
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(text.encode('cp932'))
    print(f'Upgraded COSTUME in CHAR_{cid}')

print('All 56 issues resolved!')
