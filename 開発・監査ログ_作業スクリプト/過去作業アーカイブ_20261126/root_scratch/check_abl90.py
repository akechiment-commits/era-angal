import glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')

pattern = re.compile(r'ABL(?::[^:]+)?:90')

for fn in glob.glob('ERB/**/*.ERB', recursive=True):
    with open(fn, 'rb') as fp:
        lines = fp.readlines()
    for i, line in enumerate(lines):
        try:
            t = line.decode('cp932')
        except:
            t = line.decode('utf-8', errors='ignore')
        if pattern.search(t):
            if any(k in t for k in ['回復', 'BASE', 'MAXBASE', 'A =', 'B =', '*=']):
                print(f'{fn}:{i+1}: {t.strip()}')
