# -*- coding: utf-8 -*-
import os, re

def fix_content(raw_text):
    text = raw_text

    # 1. Fix missing CASE in KOJO_CASINO_SACRIFICE
    # Patterns for CASE 1, 5, 6
    # Pattern 1: before ;--- 生贄ステージ 第1段階 --- (or 辱めステージ)
    p_c1 = re.compile(r'(\r?\n)(;--- [^\r\n]*第1段階[^\r\n]* ---)')
    if p_c1.search(text) and 'CASE 1' not in text[text.find('KOJO_CASINO_SACRIFICE'):text.find('CASE 2')]:
        text = p_c1.sub(r'\1CASE 1\1\2', text, count=1)

    # Pattern 5: before ;--- 生贄ステージ 第5段階以降
    p_c5 = re.compile(r'(\r?\n)(;--- [^\r\n]*第5段階以降[^\r\n]* ---)')
    if p_c5.search(text):
        idx_cas = text.find('KOJO_CASINO_SACRIFICE')
        idx_c5 = text.find('第5段階以降')
        if idx_cas != -1 and idx_c5 != -1 and 'CASE 5' not in text[idx_cas:idx_c5]:
            text = p_c5.sub(r'\1CASE 5\1\2', text, count=1)

    # Pattern 6: before ;--- 廃棄処分・生贄執行
    p_c6 = re.compile(r'(\r?\n)(;--- [^\r\n]*廃棄処分[^\r\n]* ---)')
    if p_c6.search(text):
        idx_cas = text.find('KOJO_CASINO_SACRIFICE')
        idx_c6 = text.find('廃棄処分')
        if idx_cas != -1 and idx_c6 != -1 and 'CASE 6' not in text[idx_cas:idx_c6]:
            text = p_c6.sub(r'\1CASE 6\1\2', text, count=1)

    # 2. Fix missing CASE in KOJO_FAINT
    # Pattern faint 1: before ;--- 目覚め・処女喪失の発覚 ---
    p_f1 = re.compile(r'(\r?\n)(;--- [^\r\n]*目覚め・処女喪失の発覚[^\r\n]* ---)')
    if p_f1.search(text):
        idx_f = text.find('KOJO_FAINT')
        idx_f1 = text.find('目覚め・処女喪失の発覚')
        if idx_f != -1 and idx_f1 != -1 and 'CASE 1' not in text[idx_f:idx_f1]:
            text = p_f1.sub(r'\1CASE 1\1\2', text, count=1)

    # Pattern faint 5: before ;--- 衰弱療養入り ---
    p_f5 = re.compile(r'(\r?\n)(;--- [^\r\n]*衰弱療養入り[^\r\n]* ---)')
    if p_f5.search(text):
        idx_f = text.find('KOJO_FAINT')
        idx_f5 = text.find('衰弱療養入り')
        if idx_f != -1 and idx_f5 != -1 and 'CASE 5' not in text[idx_f:idx_f5]:
            text = p_f5.sub(r'\1CASE 5\1\2', text, count=1)

    # Pattern faint 6: before ;--- 療養から復帰 ---
    p_f6 = re.compile(r'(\r?\n)(;--- [^\r\n]*療養から復帰[^\r\n]* ---)')
    if p_f6.search(text):
        idx_f = text.find('KOJO_FAINT')
        idx_f6 = text.find('療養から復帰')
        if idx_f != -1 and idx_f6 != -1 and 'CASE 6' not in text[idx_f:idx_f6]:
            text = p_f6.sub(r'\1CASE 6\1\2', text, count=1)

    # 3. Fix missing CASE in KOJO_DECK_BATTLE
    # Pattern deck 1: before ;--- 圧勝 ---
    p_d1 = re.compile(r'(\r?\n)(;--- [^\r\n]*圧勝[^\r\n]* ---)')
    if p_d1.search(text):
        idx_d = text.find('KOJO_DECK_BATTLE')
        idx_d1 = text.find('圧勝')
        if idx_d != -1 and idx_d1 != -1 and 'CASE 1' not in text[idx_d:idx_d1]:
            text = p_d1.sub(r'\1CASE 1\1\2', text, count=1)

    # 4. Remove dead blocks in SELF_KOJO
    # Remove TFLAG:13 == 48 block
    # From ;--- ふたなり発生 (TFLAG:13 == 48) --- to RETURN 0\r?\nENDIF
    p_tf48 = re.compile(r';--- [^\r\n]*ふたなり発生 \(TFLAG:13 == 48\)[^\r\n]* ---.*?\r?\nIF TFLAG:13 == 48\r?\n.*?RETURN 0\r?\nENDIF\r?\n', re.DOTALL)
    text = p_tf48.sub('', text)

    # Remove TFLAG:13 == 102 block
    # From ;--- 主人公出産時の、父親キャラの立ち会い (TFLAG:13 == 102) --- to RETURN 0\r?\nENDIF\r?\n
    p_tf102 = re.compile(r';--- [^\r\n]*主人公出産時の、父親キャラの立ち会い \(TFLAG:13 == 102\)[^\r\n]* ---.*?\r?\nIF TFLAG:13 == 102\r?\n.*?RETURN 0\r?\nENDIF\r?\n', re.DOTALL)
    text = p_tf102.sub('', text)

    # 5. Remove deprecated functions
    # Function names:
    # KOJO_MESSAGE_PLAYERCHANGE_
    # KOJO_MESSAGE_PALAMCNG_
    # KOJO_MESSAGE_MARKCNG_
    # MAEKOJO_LUNCH_EXERCISE_
    # KOJO_USERCOM_
    # KOJO_HATED_PALAM_
    # KOJO_HATED_MARK_

    # For each, we remove from the preceding header comments (if any) up to next function '@'
    # Pattern to match:
    # (?:;---+\r?\n|;[^\r\n]*\r?\n)*@FUNC_NAME[^\r\n]*\r?\n.*?(?=\r?\n(?:;---+\r?\n|@[A-Za-z0-9_]|$))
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
        # Regex to remove comment header + @FN + body up to next header or @
        pat = re.compile(
            r'(?:\r?\n;-[^\r\n]*|\r?\n;[^\r\n]*)*\r?\n@' + fn + r'(_K[0-9]+|_[0-9]+|_[0-9]+_[0-9]+)[^\r\n]*\r?\n.*?(?=\r?\n(?:;---|\r?\n;---|\r?\n@|\Z))',
            re.DOTALL
        )
        text = pat.sub('', text)

    return text

print('Test loading template...')
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    orig = f.read()

fixed = fix_content(orig)
print('Original length:', len(orig), 'Fixed length:', len(fixed))
