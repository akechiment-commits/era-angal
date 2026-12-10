# -*- coding: utf-8 -*-
import glob

targets = [
    glob.glob('tools/era_angal_work/misc/CHAR_71_*_設定.txt')[0],
    glob.glob('tools/v3prompt/prompt_*ひびき*.txt')[0],
    glob.glob('**/*CHAR_71_*照合.md', recursive=True)[0],
    glob.glob('CSV/Chara71_*.csv')[0],
]

for t in targets:
    print(f'=== FILE: {t} ===')
    try:
        with open(t, 'r', encoding='utf-8') as fp:
            content = fp.read()
    except:
        with open(t, 'r', encoding='cp932') as fp:
            content = fp.read()
    print(content[:1500])
    print('\n' + '='*50 + '\n')
