import glob, os, io
ROOT = r'C:\Users\guile\era-angal\ERB'
want = []
for pat in ['PARTNER_TURN_*.ERB','PASSIVE_*.ERB','REVMODE_*.ERB','COUNTERSYSTEM_*.ERB','EVENT_K_*.ERB','LUNCH_EX_*.ERB','LUNCH_EAT_*.ERB']:
    want += glob.glob(os.path.join(ROOT, pat))
for p in want:
    print(p.encode('unicode_escape').decode(), os.path.getsize(p))
