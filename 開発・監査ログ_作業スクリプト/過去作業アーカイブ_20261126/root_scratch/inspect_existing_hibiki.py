# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932') as fp:
    text = fp.read()

# Let's inspect some functions in CHAR_71
funcs = ['KOJO_HATED_REFUSAL_K71', 'KOJO_HATED_EVENTCOM_K71', 'KOJO_HATED_FAINT_K71', 'KOJO_HATED_COM_K71']
for fn in funcs:
    idx = text.find(f'@{fn}')
    if idx != -1:
        next_at = text.find('\n@', idx + 10)
        print(f'=== @{fn} ===')
        print(text[idx:next_at][:600])
