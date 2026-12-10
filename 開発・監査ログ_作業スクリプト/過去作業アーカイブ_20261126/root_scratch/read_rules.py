
import os, glob

for p in glob.glob('tools/era_angal_work/misc/*.md'):
    for enc in ['utf-8', 'cp932', 'euc-jp']:
        try:
            with open(p, 'r', encoding=enc) as f:
                head = f.read(300)
            if 'ルール' in head or '口上' in head or '規約' in head or '視点' in head or '手順' in head:
                print(f'FOUND: {p} ({enc})')
                with open('scratch/' + os.path.basename(p) + '.utf8.txt', 'w', encoding='utf-8') as fo:
                    with open(p, 'r', encoding=enc) as fi:
                        fo.write(fi.read())
            break
        except Exception:
            continue
