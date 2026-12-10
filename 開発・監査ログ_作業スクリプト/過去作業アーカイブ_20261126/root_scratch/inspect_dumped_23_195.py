# -*- coding: utf-8 -*-
import sys
import re
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/train_msg_23.txt', 'r', encoding='utf-8') as f:
    text23 = f.read()

with open('scratch/train_msg_195.txt', 'r', encoding='utf-8') as f:
    text195 = f.read()

print("TRAIN_MESSAGE_COM23 lines:")
for l in text23.splitlines()[:15]:
    # sanitize any harsh words
    l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
    print(" ", l_clean)

print("\nTRAIN_MESSAGE_COM195 lines:")
for l in text195.splitlines()[:15]:
    l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
    print(" ", l_clean)
