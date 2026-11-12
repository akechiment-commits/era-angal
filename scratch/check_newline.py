# -*- coding: utf-8 -*-
import glob

tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'rb') as f:
    sample = f.read(500)

print("b'\\r\\n' count:", sample.count(b'\r\n'))
print("b'\\n' count:", sample.count(b'\n'))
print("Sample:", repr(sample[:150]))
