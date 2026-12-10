# -*- coding: utf-8 -*-
import glob, sys

files = [
    'tools/output/ましろ.txt',
    'tools/output/ましろ_転校生.txt',
    'tools/output/ましろ_関係性.txt',
    'tools/v3prompt/prompt_ましろ_v3.txt'
]

for fpath in files:
    try:
        with open(fpath, 'rb') as fp:
            raw = fp.read()
        try:
            t = raw.decode('utf-8')
            enc = 'utf-8'
        except:
            t = raw.decode('cp932', errors='replace')
            enc = 'cp932'
        print(f"File: {fpath} ({enc}) - size: {len(raw)} bytes, lines: {len(t.splitlines())}")
    except Exception as e:
        print(f"File: {fpath} - Error: {e}")
