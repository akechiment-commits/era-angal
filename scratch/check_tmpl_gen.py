# -*- coding: utf-8 -*-
import glob, re

# Read template
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    tmpl = fp.read()

# Extract written KOJO_CASINO_SACRIFICE_K38 from CHAR_38
fpath38 = glob.glob('ERB/CHAR/CHAR_38_*_新設.ERB')[0]
with open(fpath38, 'r', encoding='cp932') as fp:
    content38 = fp.read()

m = re.search(r'(?ms)(^@KOJO_CASINO_SACRIFICE_K38\b.*?)(?=^@|\Z)', content38)
assert m, 'KOJO_CASINO_SACRIFICE_K38 not found in CHAR_38'
written_casino_38 = m.group(1).rstrip() + '\n\n'

# Generate fresh template for K38
# Replace K1 -> K38, _1 -> _38
tmpl_38 = tmpl
# Notice template replacements:
# @KOJO_..._K1 -> @KOJO_..._K38
# @..._1 -> @..._38
# CFLAG:1 / TALENT:1 etc are NOT replaced, only identifier suffix K1 and _1
# In apply_all_scaffold_templates.py, how was it done? Let's check!
