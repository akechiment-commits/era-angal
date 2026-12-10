import glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')

# We want to find ANY place that modifies BASE:MASTER or BASE:0 or BASE:COUNT or similar
# specifically for stamina (0) or energy (1) or all bases
pattern = re.compile(r'\bBASE:(?:MASTER|COUNT|LOCAL|0|PLAYER|ARG)(?::0)?\s*(\+?=|=)\s*(.+)', re.IGNORECASE)

for fn in glob.glob('ERB/**/*.ERB', recursive=True):
    with open(fn, 'rb') as fp:
        lines = fp.readlines()
    for i, line in enumerate(lines):
        try:
            t = line.decode('cp932')
        except:
            t = line.decode('utf-8', errors='ignore')
        m = pattern.search(t)
        if m:
            op, rhs = m.group(1), m.group(2)
            # filter out simple loop/sound or irrelevant
            if 'MAXBASE' in rhs or 'BASE' in rhs or rhs.strip().isdigit() and int(rhs.strip()) > 500:
                print(f'{fn}:{i+1}: {t.strip()}')
