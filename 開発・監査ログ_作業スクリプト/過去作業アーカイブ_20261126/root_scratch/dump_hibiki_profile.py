# -*- coding: utf-8 -*-
import glob

targets = [
    ('SETTING', glob.glob('tools/era_angal_work/misc/CHAR_71_*_設定.txt')[0]),
    ('PROMPT', glob.glob('tools/v3prompt/prompt_*ひびき*.txt')[0]),
    ('SHOUGOU', glob.glob('**/*CHAR_71_*照合.md', recursive=True)[0]),
    ('CSV', glob.glob('CSV/Chara71_*.csv')[0]),
]

with open('scratch/hibiki_profile_full.txt', 'w', encoding='utf-8') as out:
    for tag, t in targets:
        out.write(f'{"="*30} {tag}: {t} {"="*30}\n')
        try:
            with open(t, 'r', encoding='utf-8') as fp:
                c = fp.read()
        except:
            with open(t, 'r', encoding='cp932') as fp:
                c = fp.read()
        out.write(c + '\n\n')

print('Dumped successfully')
