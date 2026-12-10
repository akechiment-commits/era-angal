# -*- coding: utf-8 -*-
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    tmpl = fp.read()

idx = tmpl.find('@KOJO_CLUB')
next_fn = tmpl.find('@', idx + len('@KOJO_CLUB'))
print(tmpl[next_fn-300:next_fn])
