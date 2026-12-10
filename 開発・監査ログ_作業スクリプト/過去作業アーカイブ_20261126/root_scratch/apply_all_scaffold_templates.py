# -*- coding: utf-8 -*-
import glob, os, re

scaffold_ids = [
    '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
    '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37',
    '41', '42', '43', '44', '45', '46', '47', '48', '49', '50', '51', '52', '53', '54', '55', '56', '57',
    '58', '59', '60', '61', '62', '63', '64', '65', '66', '67', '68', '72'
]

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    tpl_text = f.read()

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

success_count = 0

for cid in scaffold_ids:
    files = [f for f in glob.glob(f'ERB/CHAR/CHAR_{cid}_*.ERB') if '新設' in f or 'V' in f]
    assert len(files) == 1, f'Expected 1 file for {cid}, found {files}'
    fpath = files[0]
    
    with open(fpath, 'r', encoding='cp932') as fp:
        orig_content = fp.read()
    
    # Extract header up to separator before KOJO_CASINO_SACRIFICE
    orig_cas_pos = orig_content.find('@KOJO_CASINO_SACRIFICE_')
    assert orig_cas_pos != -1, f'Casino func not found in {fpath}'
    orig_cas_sep = orig_content.rfind(';====', 0, orig_cas_pos)
    assert orig_cas_sep != -1, f'Casino sep not found in {fpath}'
    header = orig_content[:orig_cas_sep]
    
    # Transform template body for cid
    cnum = str(int(cid)) # '05' -> '5', '72' -> '72'
    char_body = template_body
    char_body = re.sub(r'@([A-Za-z0-9_]+)_K1', r'@_K' + cnum, char_body)
    char_body = re.sub(r'@([A-Za-z0-9_]+)_K0', r'@_K' + cnum, char_body)
    char_body = re.sub(r'@([A-Za-z0-9_]+)_1', r'@_' + cnum, char_body)
    
    full_content = header + char_body
    
    # Normalize CRLF
    full_content = full_content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    
    with open(fpath, 'wb') as fp:
        fp.write(full_content.encode('cp932'))
    
    success_count += 1

print(f'Successfully updated {success_count} scaffold files!')
