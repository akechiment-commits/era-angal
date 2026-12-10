import glob, os, subprocess, sys
ROOT = r'C:\Users\guile\era-angal'
paths = [os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_\u65b0\u8a2d\u5834\u9762\u7de8.ERB')]
paths += sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
print('targets:', len(paths))
r = subprocess.run([sys.executable, os.path.join(ROOT,'tools','annotate.py')] + paths, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.stdout)
print(r.stderr[-2000:] if r.stderr else '')
