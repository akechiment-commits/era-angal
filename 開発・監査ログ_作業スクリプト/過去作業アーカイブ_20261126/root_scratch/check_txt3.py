import glob, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('eraあんガル_仕様書兼取扱説明書_J差分完全攻略ガイド.txt', 'r', encoding='utf-8', errors='ignore') as fp:
    lines = fp.readlines()

for i in range(310, 360):
    print(f'{i+1}: {lines[i].strip()}')
