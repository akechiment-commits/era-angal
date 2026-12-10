# -*- coding: utf-8 -*-
import os

with open('scratch/names_utf8.txt', 'w', encoding='utf-8') as out:
    for f in os.listdir('ERB/CHAR'):
        if '_新設' in f:
            parts = f.split('_')
            cid = parts[1]
            if cid in ['68', '69', '70', '71', '72']:
                out.write(f'{cid}: {parts[2]}\n')
