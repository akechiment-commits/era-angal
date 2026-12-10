import glob
for fn in glob.glob('*.txt'):
    with open(fn, 'rb') as fp:
        raw = fp.read()
    for enc in ['cp932', 'utf-8', 'euc-jp']:
        try:
            t = raw.decode(enc)
            print(f'{fn} successfully decoded with {enc}, len={len(t)}')
            break
        except Exception as e:
            pass
