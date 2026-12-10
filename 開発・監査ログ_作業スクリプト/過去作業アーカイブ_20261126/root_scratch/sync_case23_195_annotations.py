# -*- coding: utf-8 -*-
import glob
import re

c23_target_header = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側"""

c195_target_header = """\tCASE 195\t;騎乗位する
\t\t; ※【コマンド】助手がキャラの上に跨がって挿入する
\t\t; ※【キャラ受け】助手が上に跨がり動く側（キャラは下で支えて受ける側）"""

# Pattern to match CASE 23 and its annotation comments in KOJO_ASSI_COM
c23_header_pat = re.compile(r'(\tCASE 23\t;[^\r\n]*\r?\n)(?:\t\t;[^\r\n]*\r?\n)*')
c195_header_pat = re.compile(r'(\tCASE 195\t;[^\r\n]*\r?\n)(?:\t\t;[^\r\n]*\r?\n)*')

def update_file_headers(fp):
    with open(fp, 'r', encoding='cp932') as f:
        text = f.read()
    
    assi_idx = text.find('@KOJO_ASSI_COM_')
    if assi_idx == -1:
        return 0
    
    head = text[:assi_idx]
    assi = text[assi_idx:]
    
    # In assi block, update CASE 23 header comments
    def sub_c23(m):
        return c23_target_header + '\r\n'
    
    def sub_c195(m):
        return c195_target_header + '\r\n'
    
    assi_new, cnt23 = c23_header_pat.subn(sub_c23, assi, count=1)
    assi_new, cnt195 = c195_header_pat.subn(sub_c195, assi_new, count=1)
    
    new_text = head + assi_new
    lines = new_text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    with open(fp, 'wb') as f:
        f.write('\r\n'.join(lines).encode('cp932'))
    return cnt23 + cnt195

files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB') + glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')
total_updated = 0
for fp in files:
    res = update_file_headers(fp)
    total_updated += 1

print(f'Sync complete. Processed {total_updated} files.')
