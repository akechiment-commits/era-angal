# -*- coding: utf-8 -*-
import glob
import sys
sys.stdout.reconfigure(encoding='utf-8')

for fpath in ['ERB/CHAR/CHAR_TEMPLATE.ERB', 'ERB/CHAR/CHAR_TEMPLATE_COM.ERB', 'ERB/KOUJO/KOUJO_TEMPLATE.ERB', 'ERB/KOUJO/KOUJO_TEMPLATE_新設口上用.ERB']:
    try:
        with open(fpath, 'r', encoding='cp932') as f:
            content = f.read()
        has_assi = '@KOJO_ASSI_COM' in content
        print(f'{fpath}: has @KOJO_ASSI_COM = {has_assi}')
    except Exception as e:
        print(f'{fpath}: Error {e}')
