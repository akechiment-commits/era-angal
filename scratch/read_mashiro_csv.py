# -*- coding: utf-8 -*-
import sys

def read_file_safe(fpath):
    print(f"=== {fpath} ===")
    with open(fpath, 'rb') as f:
        raw = f.read()
    for enc in ['cp932', 'utf-8']:
        try:
            t = raw.decode(enc)
            print(f"Decoded with {enc}:")
            for l in t.splitlines()[:25]:
                print(" ", l)
            return
        except:
            pass

read_file_safe('CSV/Chara67_日滝ましろ.csv')
read_file_safe('ERB/CHAR/CHAR_67_日滝ましろ.ERB')
