import re
from test_fix import fix_content

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    orig = f.read()

fixed = fix_content(orig)

# Check CASE additions
print('CASE 1 in CASINO?', 'CASE 1\n;--- 生贄ステージ 第1段階' in fixed.replace('\r\n', '\n'))
print('CASE 5 in CASINO?', 'CASE 5\n;--- 生贄ステージ 第5段階以降' in fixed.replace('\r\n', '\n'))
print('CASE 6 in CASINO?', 'CASE 6\n;--- 廃棄処分・生贄執行' in fixed.replace('\r\n', '\n'))
print('CASE 1 in FAINT?', 'CASE 1\n;--- 目覚め・処女喪失の発覚' in fixed.replace('\r\n', '\n'))
print('CASE 5 in FAINT?', 'CASE 5\n;--- 衰弱療養入り' in fixed.replace('\r\n', '\n'))
print('CASE 6 in FAINT?', 'CASE 6\n;--- 療養から復帰' in fixed.replace('\r\n', '\n'))
print('CASE 1 in DECK?', 'CASE 1\n;--- 圧勝' in fixed.replace('\r\n', '\n'))

# Check TFLAG 48 and 102 removal
print('TFLAG:13 == 48 in fixed?', 'TFLAG:13 == 48' in fixed)
print('TFLAG:13 == 102 in fixed?', 'TFLAG:13 == 102' in fixed)

# Check functions removal
deprecated_funcs = [
    'KOJO_MESSAGE_PLAYERCHANGE',
    'KOJO_MESSAGE_PALAMCNG',
    'KOJO_MESSAGE_MARKCNG',
    'MAEKOJO_LUNCH_EXERCISE',
    'KOJO_USERCOM',
    'KOJO_HATED_PALAM',
    'KOJO_HATED_MARK'
]

for fn in deprecated_funcs:
    print(f'@{fn} in fixed?', f'@{fn}' in fixed)
