# -*- coding: utf-8 -*-
with open('ERB/COMF/COMF58.ERB', 'rb') as f:
    text = f.read()

idx = text.find(b'@EQUIP_COM58')
if idx != -1:
    print(text[idx:idx+1500].decode('cp932', errors='replace'))
else:
    print("NOT FOUND @EQUIP_COM58")
