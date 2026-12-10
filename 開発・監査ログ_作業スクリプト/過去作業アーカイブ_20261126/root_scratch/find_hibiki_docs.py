# -*- coding: utf-8 -*-
import glob

# Search for setting files of char 71
fpaths = glob.glob('**/*71*設定*', recursive=True) + glob.glob('**/*71*照合*', recursive=True) + glob.glob('**/*ひびき*v3*', recursive=True) + glob.glob('CSV/Chara71*.csv')
for fp in fpaths:
    print('Found:', fp)
