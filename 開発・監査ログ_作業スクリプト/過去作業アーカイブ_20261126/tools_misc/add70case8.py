import io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','add70case8_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('soften', os.path.join(ROOT,'tools','soften.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
chardir = os.path.join(ROOT,'ERB','CHAR')
name = [f for f in os.listdir(chardir) if f.startswith('CHAR_70_') and f.endswith('_' + chr(0x65b0) + chr(0x8a2d) + '.ERB')][0]
p = os.path.join(chardir, name)
text = io.open(p,'rb').read().decode('cp932')
def dlgne(t):
    import hashlib
    ls = [l for l in t.split('\r\n') if 'PRINTFORM' in l and chr(0x300c) in l and chr(0x300c)+chr(0x300d) not in l]
    return hashlib.sha256('\n'.join(ls).encode('utf-8')).hexdigest()
b = dlgne(text)
lines = text.split('\r\n')
st = next(i for i,l in enumerate(lines) if l.startswith('@KOJO_CASINO_SACRIFICE'))
en = next((i for i in range(st+1,len(lines)) if lines[i].startswith('@')), len(lines))
assert not any(l.strip()=='CASE 8' for l in lines[st:en]), 'CASE 8 already exists'
es = next(i for i in range(st,en) if lines[i].strip()=='ENDSELECT')
def tier(cond, comment=''):
    return ['\tIF ' + cond + comment, '\t\tA = RAND:3', '\t\tIF A == 0', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tELSEIF A == 1', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tELSE', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tENDIF']
block = ['CASE 8',
 ';--- \u7cbe\u7b97\u30fb\u5e30\u9084\uff08\u7121\u4e8b\u3060\u3063\u305f\u5834\u5408\uff09 ---',
 '; \u25bc \u72b6\u6cc1: \u8eab\u4ee3\u308f\u308a\u304c\u57f7\u884c\u3055\u308c\u305a\u3001\u7121\u4e8b\u306b\u88cf\u30ab\u30b8\u30ce\u3092\u9000\u51fa\u3059\u308b\u5834\u9762\u3002\u305f\u3060\u3057\u5f7c\u5973\u306f\u540c\u4f34\u8005\u3068\u3057\u3066\u3001',
 ';   \u4e3b\u4eba\u516c\u304c\u6841\u9055\u3044\u306e\u91d1\u984d\u3092\u88cf\u30ec\u30fc\u30c8\u3067\u8ced\u3051\u308b\u69d8\u5b50\u3092\u9593\u8fd1\u3067\u76ee\u6483\u3057\u3066\u3044\u308b\u3002\u666e\u901a\u306e\u30ab\u30b8\u30ce\u3067\u306f',
 ';   \u306a\u3044\u5834\u6240\u306e\u7a7a\u6c17\u3001\u884c\u304d\u4ea4\u3046\u5927\u91d1\u3001\u652f\u914d\u4eba\u3084\u9ed2\u670d\u305f\u3061\u306e\u5b58\u5728\u3092\u76ee\u306e\u5f53\u305f\u308a\u306b\u3057\u305f\u5f8c\u306e\u5e30\u308a\u9053\u3002',
 '; \u25c6\u66f8\u304d\u65b9: \u751f\u8d04\u306e\u4e8b\u5f8c\uff08\u30b9\u30c6\u30fc\u30b87\uff09\u3068\u306f\u5207\u308a\u66ff\u3048\u3064\u3064\u3001\u4ed6\u611b\u306a\u3044\u65e5\u5e38\u306e\u6e29\u5ea6\u306b\u306f\u3057\u306a\u3044\u3053\u3068\u3002',
 ';   \u8ced\u3051\u306e\u91d1\u984d\u3078\u306e\u9a5a\u304d\u3084\u5446\u308c\u3001\u3053\u306e\u5834\u6240\u3078\u306e\u4e0d\u5b89\u3084\u7dca\u5f35\u306e\u6b8b\u308a\u9999\u3001\u7121\u4e8b\u306b\u5e30\u308c\u308b\u3053\u3068\u3078\u306e',
 ';   \u5b89\u5835\u3001\u4e3b\u4eba\u516c\u3092\u5fc3\u914d\u3059\u308b\u6c17\u6301\u3061\u3092\u8ef8\u306b\u66f8\u304f\u3002\u501f\u91d1\u304c\u6b8b\u3063\u3066\u3044\u308b\u5834\u5408\u306f\u7cbe\u7b97\u6642\u306b\u5f37\u5236\u57f7\u884c',
 ';   \u3055\u308c\u308b\u305f\u3081\u3001\u3053\u306e\u5834\u9762\u306f\u501f\u91d1\u306e\u5fc3\u914d\u304c\u306a\u3044\uff08\u307e\u305f\u306f\u8fd4\u6e08\u304c\u6e08\u3093\u3060\uff09\u9000\u51fa\u306b\u306a\u308b\u3002',
 '; \u203b\u672a\u57f7\u7b46\u306e\u9593\u306f\u4e0b\u306e RETURN 0 \u3067\u7121\u8a00\u306b\u3059\u308b\u3002\u57f7\u7b46\u3059\u308b\u6642\u306f RETURN 0 \u3092\u5916\u3059\u3053\u3068\u3002',
 '\t;--- \u30b9\u30c6\u30fc\u30b88: \u7cbe\u7b97\u30fb\u5e30\u9084\uff08\u7121\u4e8b\uff09 ---',
 '\tRETURN 0']
block += tier('TALENT:89 || TALENT:88')
for cond in ['TALENT:85', 'TALENT:76 || TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3\t; \u3010CAN_LUST\u3011']:
    t = tier(cond); t[0] = t[0].replace('\tIF ', '\tELSEIF ', 1); block += t
t = ['\tELSE', '\t\tA = RAND:3', '\t\tIF A == 0', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tELSEIF A == 1', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tELSE', '\t\t\tPRINTFORMW \u300c\u300d', '\t\tENDIF']
block += t + ['\tENDIF']
lines[es:es] = block
new_text = '\r\n'.join(lines)
a = dlgne(new_text)
assert a == b, 'dialogue changed'
log.write('inserted CASE 8 (%d lines) before ENDSELECT at %d\n' % (len(block), es))
io.open(p,'wb').write(new_text.encode('cp932'))
IF = sum(1 for l in lines if l.strip().startswith('IF ') or l.strip()=='IF')
EN = sum(1 for l in lines if l.strip()=='ENDIF')
log.write('IF=%d ENDIF=%d size=%d\n' % (IF, EN, os.path.getsize(p)))
out = sh(['git','add','--', os.path.relpath(p, ROOT)])
out = sh(['git','commit','-m','Add CASE 8 (safe-exit settlement) scaffold to CHAR_70 in its own format'])
log.write('commit: '+out+'\n')
log.write('HEAD: '+sh(['git','log','-1','--format=%h %s']))
log.close()
print('done')
