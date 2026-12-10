# -*- coding: utf-8 -*-
import glob
import subprocess

files = [
    glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1],
    [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
]

for fpath in files:
    # check git HEAD version of the file
    cmd = f'git show HEAD:"{fpath.replace(chr(92), "/")}"'
    res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE)
    head_bytes = res.stdout
    crlf_cnt = head_bytes.count(b'\r\n')
    lf_cnt = head_bytes.count(b'\n') - crlf_cnt
    print(f"HEAD {fpath}: CRLF={crlf_cnt}, LF={lf_cnt}")
