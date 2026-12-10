import glob, re

# Find places where TARGET = 0 or TARGET = MASTER, or where BASE:0 is used
base0_pattern = re.compile(r'\bBASE:0\b|\bMAXBASE:0\b')

for fn in glob.glob('ERB/**/*.ERB', recursive=True):
    with open(fn, 'rb') as fp:
        lines = fp.readlines()
    for i, line in enumerate(lines):
        try:
            t = line.decode('cp932')
        except:
            t = line.decode('utf-8', errors='ignore')
        if base0_pattern.search(t):
            print(f'{fn}:{i+1}: {t.strip()}')
