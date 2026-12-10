# -*- coding: utf-8 -*-
with open('tools/era_angal_work/misc/CHAR_67_日滝ましろ_設定.txt', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

with open('scratch/mashiro_settings_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(text)

print("Saved mashiro settings in utf-8")
