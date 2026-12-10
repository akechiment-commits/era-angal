import glob, io, os, shutil
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','stage39_log.txt'),'w',encoding='utf-8')
bp = glob.glob(os.path.join(ROOT,'tools','backups','char39_before_completion_20261105','*.ERB'))[0]
shutil.copyfile(bp, os.path.join(ROOT,'tools','char39_backup_copy.ERB'))
log.write('backup copied %d\n' % os.path.getsize(bp))
sess = r'C:\Users\guile\.codex\sessions\2026\11\05\rollout-2026-11-05T01-12-23-01a1a243-d3d4-7c00-b6d5-3b82a5bc190d_01a1a755-3d8f-7872-9bb2-43d9abf04892.jsonl'
shutil.copyfile(sess, os.path.join(ROOT,'tools','session1105_copy.jsonl'))
log.write('session copied %d\n' % os.path.getsize(sess))
man = os.path.join(ROOT,'tools','annot_manifest.json')
log.write('manifest exists=%s size=%s\n' % (os.path.exists(man), os.path.getsize(man) if os.path.exists(man) else -1))
# also list 11/04 sessions
for p in sorted(glob.glob(r'C:\Users\guile\.codex\sessions\2026\11\04\*.jsonl')):
    log.write('sess1104 %d %s\n' % (os.path.getsize(p), os.path.basename(p)))
log.close()
print('done')
