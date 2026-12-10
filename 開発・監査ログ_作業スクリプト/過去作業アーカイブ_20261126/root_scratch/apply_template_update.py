# -*- coding: utf-8 -*-
import re

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

# 1. Casino
# remove leading RETURN 0
for i in range(60, 80):
    if lines[i].strip() == '@KOJO_CASINO_SACRIFICE_K1, ARG':
        for j in range(i+1, i+6):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        break

# remove middle RETURN 0 and comment
for i in range(400, 430):
    if lines[i].strip() == 'RETURN 0' and 'TALENT:89' in lines[i+1]:
        # check if prev line is comment
        if lines[i-1].startswith(';'):
            del lines[i-1:i+1]
        else:
            del lines[i]
        break

# update tail RETURN 0 to RETURN 1
for i in range(430, 460):
    if '第3節' in lines[i]:
        ret_idx = i - 1
        while lines[ret_idx].strip() == '':
            ret_idx -= 1
        assert lines[ret_idx].strip() == 'RETURN 0'
        lines[ret_idx] = 'RETURN 1\n'
        break

# 2. KOJO_FAINT
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_FAINT_K1, ARG':
        for j in range(i, i + 220):
            if '第5節' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                assert lines[ret_idx].strip() == 'RETURN 0'
                lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 3. KOJO_CLUB
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_CLUB_K1':
        # delete leading return
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        # process club blocks
        for j in range(i, i + 150):
            if '第6節' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                assert lines[ret_idx].strip() == 'RETURN 0'
                lines[ret_idx] = 'RETURN 1\n'
                break
            elif lines[j].strip() == 'RETURN 0' and 'ENDIF' in lines[j+1]:
                lines[j] = ''
        break

lines = [l for l in lines if l != '']

# 4. KOJO_TAIKI
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_TAIKI_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 40):
            if '押し倒され口上' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 5. KOJO_PUSH_OVER_1
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_PUSH_OVER_1':
        for j in range(i, i + 60):
            if 'コマンドイベント口上' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 6. COUNTER_KOJO_K1
for i, l in enumerate(lines):
    if l.strip() == '@COUNTER_KOJO_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 40):
            if '撮影ビデオを一緒に鑑賞' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 7. LOOK_VIDEO_KOJO_K1
for i, l in enumerate(lines):
    if l.strip() == '@LOOK_VIDEO_KOJO_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 40):
            if '昼食系の空枠パス' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 8. KOJO_LUNCH_K1
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_LUNCH_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 40):
            if '@KOJO_LUNCH_EXERCISE_K1' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 9. KOJO_LUNCH_EXERCISE_K1
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_LUNCH_EXERCISE_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 40):
            if 'デートの相槌枠' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 10. DATE_DATE_K1
for i, l in enumerate(lines):
    if l.strip() == '@DATE_DATE_K1':
        date_block = [
            '; デート出発口上\n',
            'IF TALENT:85\n',
            '\tA = RAND:3\n',
            '\tIF A == 0\n',
            '\t\tPRINTFORMW 「」\n',
            '\tELSEIF A == 1\n',
            '\t\tPRINTFORMW 「」\n',
            '\tELSE\n',
            '\t\tPRINTFORMW 「」\n',
            '\tENDIF\n',
            'ELSE\n',
            '\tA = RAND:3\n',
            '\tIF A == 0\n',
            '\t\tPRINTFORMW 「」\n',
            '\tELSEIF A == 1\n',
            '\t\tPRINTFORMW 「」\n',
            '\tELSE\n',
            '\t\tPRINTFORMW 「」\n',
            '\tENDIF\n',
            'ENDIF\n',
            'RETURN 1\n'
        ]
        lines[i+1:i+2] = date_block
        break

# 11. COSTUME_SHOW_K1
for i, l in enumerate(lines):
    if l.strip() == '@COSTUME_SHOW_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 10):
            if lines[j].strip() == 'PRINTFORML':
                lines[j] = 'PRINTFORMW 「」\n'
                break
        break

# 12. COSTUME_PLAY_SHOW_K1
for i, l in enumerate(lines):
    if l.strip() == '@COSTUME_PLAY_SHOW_K1':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 10):
            if lines[j].strip() == 'PRINTFORML':
                lines[j] = 'PRINTFORMW 「」\n'
                break
        break

# 13. KOJO_DECK_BATTLE_K1
for i, l in enumerate(lines):
    if l.strip() == '@KOJO_DECK_BATTLE_K1, ARG':
        for j in range(i, i + 10):
            if lines[j].strip() == 'RETURN 0':
                del lines[j]
                break
        for j in range(i, i + 250):
            if '第8節' in lines[j]:
                ret_idx = j - 1
                while lines[ret_idx].strip() == '':
                    ret_idx -= 1
                if lines[ret_idx].strip() == 'RETURN 0':
                    lines[ret_idx] = 'RETURN 1\n'
                break
        break

# 14. Part 13
with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'r', encoding='cp932') as f:
    k69_text = f.read()

p13_start = k69_text.find(';=========================================================\n; Part 13:')
p13_k69 = k69_text[p13_start:]

# Transform to K1 template
p13_tpl = p13_k69.replace('_K69', '_K1')
p13_tpl = re.sub(r'PRINTFORMW\s+「[^」]*」', 'PRINTFORMW 「」', p13_tpl)
p13_tpl = re.sub(r'PRINTFORML\s+「[^」]*」', 'PRINTFORML 「」', p13_tpl)
p13_tpl_lines = [l + '\n' for l in p13_tpl.splitlines()]

p13_tpl_idx = None
for i, l in enumerate(lines):
    if 'Part 13:' in l:
        sep_idx = i - 1
        while sep_idx >= 0 and '====' not in lines[sep_idx]:
            sep_idx -= 1
        p13_tpl_idx = sep_idx if sep_idx >= 0 else i
        break

assert p13_tpl_idx is not None

skipend_idx = None
for i in range(len(lines) - 1, -1, -1):
    if '[SKIPEND]' in lines[i]:
        skipend_idx = i
        break
assert skipend_idx is not None

lines[p13_tpl_idx:skipend_idx] = p13_tpl_lines

result_text = ''.join(lines)
result_text = result_text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'wb') as f:
    f.write(result_text.encode('cp932'))

print('Template update complete!')
