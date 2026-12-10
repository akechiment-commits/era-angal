# -*- coding: utf-8 -*-
with open('ERB/TRACHECK_調教チェック.ERB', 'rb') as f:
    text = f.read()

idx = text.find(b'EXP:40')
while idx != -1:
    start = max(0, idx - 200)
    end = min(len(text), idx + 400)
    try:
        print(text[start:end].decode('cp932'))
    except:
        print(text[start:end])
    print("="*40)
    idx = text.find(b'EXP:40', idx + 1)
