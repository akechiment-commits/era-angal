import glob, io, os
ROOT = r'C:\Users\guile\era-angal'
paths = [os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_\u65b0\u8a2d\u5834\u9762\u7de8.ERB')]
paths += sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
MARKS = ['\u25a0\u30ab\u30b8\u30ce\u751f\u8d04\u306e\u5168\u4f53\u50cf', 'Phase 1 ', 'Phase 5 ', '\u5f7c\u5973\u306e\u8a98\u3044\u5185\u5bb9', '\u5f7c\u5973\u306e\u884c\u52d5\u7a2e\u5225', '\u9006\u8abf\u6559\u30a4\u30d9\u30f3\u30c8\u3068\u3057\u3066\u547c\u3070\u308c\u308b', '\u8eab\u4ee3\u308f\u308a\u7d2f\u8a08\u56de\u6570', '\u901a\u5e38\u6642\uff08\u4f53\u529b\u304c\u5341\u5206\u306a\u6642\uff09', '\u73fe\u884c\u30b3\u30fc\u30c9\u306b\u547c\u3073\u51fa\u3057\u5143\u306f\u306a\u3044']
full = 0
for p in paths:
    d = io.open(p,'rb').read().decode('cp932')
    missing = [i for i,m in enumerate(MARKS) if m not in d]
    name = os.path.basename(p).encode('unicode_escape').decode()
    if not missing: full += 1
    else: print(name, 'missing marks:', missing)
print('full coverage:', full, '/', len(paths))
