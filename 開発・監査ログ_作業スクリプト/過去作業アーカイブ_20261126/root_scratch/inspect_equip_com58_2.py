# -*- coding: utf-8 -*-
with open('ERB/COMF/COMF58.ERB', 'rb') as f:
    text = f.read()

idx = text.find(b'@EQUIP_COM58')
if idx != -1:
    print(text[idx+1000:idx+2500].decode('cp932', errors='replace'))
