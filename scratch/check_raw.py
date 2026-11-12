# -*- coding: utf-8 -*-
with open('CSV/Tequip.csv', 'rb') as f:
    raw = f.read()

for line in raw.splitlines():
    if b'92,' in line or b'58,' in line:
        print(line)
        try:
            print("cp932:", line.decode('cp932'))
        except Exception as e:
            print("cp932 err:", e)
        try:
            print("utf-8:", line.decode('utf-8'))
        except Exception as e:
            print("utf-8 err:", e)
        try:
            print("euc-jp:", line.decode('euc-jp'))
        except Exception as e:
            print("euc-jp err:", e)
