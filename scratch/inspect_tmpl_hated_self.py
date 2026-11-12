# -*- coding: utf-8 -*-
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    text = fp.read()

idx = text.find('@KOJO_HATED_SELF')
print(text[idx:idx+600])
