# -*- coding: utf-8 -*-
import glob

f38 = glob.glob('ERB/CHAR/CHAR_38_*_新設.ERB')[0]
with open(f38, 'r', encoding='cp932') as fp:
    text38 = fp.read()

idx = text38.find('@KOJO_HATED_REFUSAL_K38')
print('=== CHAR_38 ===')
print(text38[idx:idx+1500])
