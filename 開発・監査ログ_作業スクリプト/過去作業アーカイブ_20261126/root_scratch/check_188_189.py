# -*- coding: utf-8 -*-
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/canonical_headers.json', 'r', encoding='utf-8') as f:
    headers = json.load(f)

for cid in ['186', '187', '188', '189', '190']:
    print(f"CASE {cid}:")
    for l in headers.get(cid, []):
        print(" ", l)
