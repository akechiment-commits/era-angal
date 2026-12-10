# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

# Replace header/comments referring to 01/三善かなえ with 67/日滝ましろ
text = text.replace('CHAR_01_三善かなえ_新設', 'CHAR_67_日滝ましろ_新設')
text = text.replace('CHAR_01_三善かなえ', 'CHAR_67_日滝ましろ')
text = text.replace('三善かなえ', '日滝ましろ')
text = text.replace('NO: 1', 'NO: 67')
text = text.replace('NO:1', 'NO:67')

# Function name replacements
# Be careful with @KOJO_ASSI_COM_K0
text = text.replace('@KOJO_ASSI_COM_K0', '@KOJO_ASSI_COM_K67')

# Replace _K1 with _K67
import re
text = re.sub(r'(@[A-Z0-9_]+)_K1\b', r'\1_K67', text)
text = re.sub(r'(@[A-Z0-9_]+)_1\b', r'\1_67', text)

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'wb') as f:
    f.write(text.encode('cp932'))

print("Function names and header in CHAR_67_新設 updated to 67.")
