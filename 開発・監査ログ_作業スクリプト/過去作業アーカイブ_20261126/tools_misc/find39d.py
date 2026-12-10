import glob, io, os, time
now = time.time()
for base in [r'C:\Users\guile\era-angal\tools\era_angal_work', r'C:\Users\guile\era-angal\tools']:
    for p in glob.glob(os.path.join(base,'**','*'), recursive=True):
        b = os.path.basename(p)
        if os.path.isdir(p) and ('39' in b or '\u3082\u3082' in b):
            print('DIR', p.encode('unicode_escape').decode())
# recent files in era_angal_work (last 36h)
for p in glob.glob(r'C:\Users\guile\era-angal\tools\era_angal_work\**\*', recursive=True):
    if os.path.isfile(p) and now - os.path.getmtime(p) < 36*3600:
        print('RECENT', time.strftime('%m-%d %H:%M', time.localtime(os.path.getmtime(p))), os.path.getsize(p), p.encode('unicode_escape').decode())
