import glob, io, os, time, datetime
log = io.open(r'C:\Users\guile\era-angal\tools\deepsearch39_log.txt','w',encoding='utf-8')
t0 = datetime.datetime(2026,11,5,1,20).timestamp()
t1 = datetime.datetime(2026,11,5,3,5).timestamp()
# A: files modified in window anywhere in era-angal (excluding .git and my own tool scripts)
skip_dirs = {'.git'}
mine = {'annotate.py','snapshot.py','coverage.py','commit_annotate.py','commit2.py','restore39.py','find39.py','find39b.py','find39c.py','find39d.py','deepsearch39.py','run_annotate.py','inspect7071.py','inspect7071b.py','patch7071.py','casino_probe.py','probe2.py','probe3.py','probe4.py','annot_manifest.json','restore39_log.txt','commit2_log.txt','inspect7071.txt','deepsearch39_log.txt'}
for base in [r'C:\Users\guile\era-angal']:
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for f in files:
            if f in mine: continue
            p = os.path.join(root, f)
            try: mt = os.path.getmtime(p)
            except: continue
            if t0 <= mt <= t1:
                log.write(f'WINDOW {time.strftime("%H:%M:%S", time.localtime(mt))} {os.path.getsize(p)} {p}\n')
log.write('--- A done\n')
# B: agent/editor state dirs
home = r'C:\Users\guile'
for cand in ['.codex', '.grok', '.claude', os.path.join('AppData','Roaming','Code','User','History'), os.path.join('AppData','Roaming','Code - Insiders','User','History')]:
    p = os.path.join(home, cand)
    log.write(f'DIR {cand}: exists={os.path.isdir(p)}\n')
# C: search session/history files for the char39 function marker, modified today
marker = 'KOJO_CASINO_SACRIFICE_K39'
hits = 0
for cand in ['.codex', '.grok', '.claude', os.path.join('AppData','Roaming','Code','User','History')]:
    base = os.path.join(home, cand)
    if not os.path.isdir(base): continue
    for root, dirs, files in os.walk(base):
        for f in files:
            p = os.path.join(root, f)
            try:
                if os.path.getsize(p) > 60_000_000: continue
                d = io.open(p,'rb').read()
            except: continue
            if marker.encode() in d:
                hits += 1
                log.write(f'MARKER HIT {p} size={len(d)} mtime={time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(p)))}\n')
log.write(f'--- marker hits: {hits}\n')
log.close()
print('done')
