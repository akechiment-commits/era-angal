# -*- coding: utf-8 -*-
import glob, re

# Read template
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    tpl_text = fp.read()

s_idx = tpl_text.find('[SKIPSTART]')
e_idx = tpl_text.rfind('[SKIPEND]')
body_full = tpl_text[s_idx+len('[SKIPSTART]'):e_idx].strip()

# Drop opening story
p1 = body_full.find('@KOJO_PRE_OPENING_STORY_M1')
assert p1 != -1
h_start = body_full.rfind(';---------------------------------------------------------', 0, p1)
p2 = body_full.find('@KOJO_MESSAGE_COM_MASTER_1')
body_clean = body_full[:h_start] + body_full[p2:]

# Extract body from separator before KOJO_CASINO_SACRIFICE_K1
cas_pos = body_clean.find('@KOJO_CASINO_SACRIFICE_K1')
assert cas_pos != -1
cas_sep = body_clean.rfind(';====', 0, cas_pos)
assert cas_sep != -1
template_body = body_clean[cas_sep:]

# Transform template body for 38
char_body = template_body
char_body = re.sub(r'@([A-Za-z0-9_]+)_K1\b', r'@\1_K38', char_body)
char_body = re.sub(r'@([A-Za-z0-9_]+)_K0\b', r'@\1_K38', char_body)
char_body = re.sub(r'@([A-Za-z0-9_]+)_1\b', r'@\1_38', char_body)

# Read current CHAR_38
fpath38 = glob.glob('ERB/CHAR/CHAR_38_*_新設.ERB')[0]
with open(fpath38, 'r', encoding='cp932') as fp:
    orig_content = fp.read()

# Extract header
orig_cas_pos = orig_content.find('@KOJO_CASINO_SACRIFICE_')
assert orig_cas_pos != -1
orig_cas_sep = orig_content.rfind(';====', 0, orig_cas_pos)
assert orig_cas_sep != -1
header = orig_content[:orig_cas_sep]

# Extract written casino block from orig_content (from orig_cas_sep to before @SELF_KOJO_ADD_K38 separator)
self_pos = orig_content.find('@SELF_KOJO_ADD_K38')
assert self_pos != -1
self_sep = orig_content.rfind(';====', 0, self_pos)
assert self_sep != -1
written_casino_block = orig_content[orig_cas_sep:self_sep]

# Find casino block in transformed template
tmpl_self_pos = char_body.find('@SELF_KOJO_ADD_K38')
assert tmpl_self_pos != -1
tmpl_self_sep = char_body.rfind(';====', 0, tmpl_self_pos)
assert tmpl_self_sep != -1

# Replace template's casino block
full_char_body = written_casino_block + char_body[tmpl_self_sep:]

full_content = header + full_char_body
full_content = full_content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')

with open(fpath38, 'wb') as fp:
    fp.write(full_content.encode('cp932'))

print('Successfully upgraded CHAR_38!')
