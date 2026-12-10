import glob, os
ROOT = r'C:\Users\guile\era-angal'
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', 'COMF391*'), recursive=True):
    print(f)
