# -*- coding: utf-8 -*-
import sys

with open('ERB/COMF/COMF23.ERB', 'r', encoding='cp932') as f:
    text23 = f.read()

with open('ERB/COMF/COMF195.ERB', 'r', encoding='cp932') as f:
    text195 = f.read()

with open('scratch/comf23_raw.txt', 'w', encoding='utf-8') as f:
    f.write(text23)

with open('scratch/comf195_raw.txt', 'w', encoding='utf-8') as f:
    f.write(text195)

# Also check EVENT_M for COM23 and COM195
with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932') as f:
    m_lines = f.readlines()

def get_train_message(com_id):
    capture = False
    lines = []
    for l in m_lines:
        if f'@TRAIN_MESSAGE_COM{com_id}' in l:
            capture = True
            lines.append(l)
        elif capture and l.startswith('@'):
            break
        elif capture:
            lines.append(l)
    return ''.join(lines)

with open('scratch/train_msg_23.txt', 'w', encoding='utf-8') as f:
    f.write(get_train_message(23))

with open('scratch/train_msg_195.txt', 'w', encoding='utf-8') as f:
    f.write(get_train_message(195))

print("Dumped COMF23, COMF195 and TRAIN_MESSAGE to scratch/*.txt")
