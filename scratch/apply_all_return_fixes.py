# -*- coding: utf-8 -*-
import glob

fpath = [f for f in glob.glob('ERB/CHAR/CHAR_69*') if '新設' in f or 'V' in f][0]

with open(fpath, 'rb') as f:
    raw = f.read()

text = raw.decode('cp932')
lines = text.splitlines(keepends=True)

# 1. @KOJO_CASINO_SACRIFICE_K69 (around line 415 and 445)
found_casino_gate = False
for idx in range(350, 460):
    if lines[idx].strip().startswith(';') and 'RETURN 0' in lines[idx]:
        if lines[idx+1].strip() == 'RETURN 0':
            print(f'Removing disabled RETURN 0 at line {idx+2}')
            lines[idx+1] = '' # remove
            found_casino_gate = True
            break

assert found_casino_gate, 'Casino gate RETURN 0 not found!'

for idx in range(350, 460):
    if 'ENDSELECT' in lines[idx] and idx < 455:
        if lines[idx+1].strip() == 'RETURN 0':
            print(f'Changing casino end RETURN 0 to RETURN 1 at line {idx+2}')
            lines[idx+1] = 'RETURN 1\r\n'
            break

# 2. @KOJO_FAINT_K69 (around line 2294)
found_faint = False
for idx in range(2090, 2310):
    if 'ENDSELECT' in lines[idx] and idx > 2280:
        if lines[idx+1].strip() == 'RETURN 0':
            print(f'Changing faint end RETURN 0 to RETURN 1 at line {idx+2}')
            lines[idx+1] = 'RETURN 1\r\n'
            found_faint = True
assert found_faint, 'Faint end RETURN 0 not found!'

# 3. @KOJO_CLUB_K69 (around line 2303 to 2446)
found_club = False
for idx in range(2300, 2455):
    if lines[idx].startswith('@KOJO_MESSAGE_PASSIVEMODE'):
        for k in range(idx-1, 2300, -1):
            if lines[k].strip() == 'RETURN 0':
                print(f'Changing club final RETURN 0 to RETURN 1 at line {k+1}')
                lines[k] = 'RETURN 1\r\n'
                found_club = True
                break
        break
assert found_club, 'Club final return not found!'

# Remove internal RETURN 0 inside club branches
for idx in range(2300, 2430):
    if lines[idx].strip() == 'RETURN 0' and 'ENDIF' in lines[idx+1]:
        print(f'Removing internal club RETURN 0 at line {idx+1}')
        lines[idx] = ''

# 4. Trailing returns for other functions
functions_to_set_return_1 = [
    '@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K69',
    '@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K69',
    '@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K69',
    '@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K69',
    '@KOJO_TAIKI_K69',
    '@KOJO_PUSH_OVER_69',
    '@KOJO_EVENT_COM_69',
    '@COUNTER_KOJO_K69',
    '@LOOK_VIDEO_KOJO_K69',
    '@KOJO_LUNCH_K69',
    '@KOJO_LUNCH_EXERCISE_K69',
    '@KOJO_DECK_BATTLE_K69',
    '@COM310_K69'
]

for fn in functions_to_set_return_1:
    found = False
    for idx in range(len(lines)):
        if lines[idx].startswith(fn):
            next_at = idx + 1
            while next_at < len(lines) and not lines[next_at].startswith('@'):
                next_at += 1
            for k in range(next_at - 1, idx, -1):
                if lines[k].strip() == 'RETURN 0':
                    print(f'Changing {fn} trailing RETURN 0 to RETURN 1 at line {k+1}')
                    lines[k] = 'RETURN 1\r\n'
                    found = True
                    break
            break
    assert found, f'Function {fn} trailing return not found!'

# 5. @DATE_DATE_K69: fill date departure dialogue and RETURN 1
found_date = False
for idx in range(len(lines)):
    if lines[idx].startswith('@DATE_DATE_K69'):
        assert lines[idx+1].strip() == 'RETURN 0', f'Expected RETURN 0 after @DATE_DATE_K69, got: {lines[idx+1]}'
        date_block = '''IF TALENT:85\t; 恋慕
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「転校生くんとでぇと、だね♪ 街のことはよく分からないから、あなたの行きたいところへ連れていってほしいな」
\tELSEIF A == 1
\t\tPRINTFORMW 「ふふ、今日のためにちょっとおめかししてみたの。どうかな……変じゃない？ 転校生くんに可愛いって思ってもらえたら嬉しいな♪」
\tELSE
\t\tPRINTFORMW 「手を繋いでもいいかな？ 人混みには慣れていないから……迷子にならないように、ぎゅって握っていてね♪」
\tENDIF
ELSE\t; 通常
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「お出かけだね。普段は神社にこもりきりだから、外を歩くのは少し新鮮だな」
\tELSEIF A == 1
\t\tPRINTFORMW 「転校生くん、道案内をお願いできるかな？ わたし、あまり街のお店には詳しくなくて……」
\tELSE
\t\tPRINTFORMW 「お弁当、作ってきたよ。お昼になったら一緒に食べようね。お口に合うといいんだけど」
\tENDIF
ENDIF
RETURN 1
'''
        date_block_crlf = date_block.replace('\r\n', '\n').replace('\n', '\r\n')
        lines[idx+1] = date_block_crlf
        found_date = True
        print('Filled @DATE_DATE_K69 with 3-branch dialogues and RETURN 1')
        break
assert found_date, '@DATE_DATE_K69 not found!'

# Assemble and encode to CP932
new_text = ''.join(lines)
new_raw = new_text.encode('cp932')

with open(fpath, 'wb') as f:
    f.write(new_raw)

print('All trailing returns and date dialogue successfully updated!')
