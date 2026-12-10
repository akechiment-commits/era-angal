# -*- coding: utf-8 -*-
import zipfile, os
ROOT=r'C:\Users\guile\era-angal'
FILES=['COMF20','COMF21','COMF22','COMF24','COMF25','COMF26','COMF27','COMF28','COMF29','COMF38','COMF39','COMF64','COMF88','COMF120','COMF121','COMF122','COMF123','COMF124','COMF255','COMF256','COMF363','COMF365','COMF368']
with zipfile.ZipFile(os.path.join(ROOT,'tools','fixB_backups23.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    for f in FILES:
        rel='ERB/COMF/%s.ERB'%f
        src=os.path.join(ROOT,'tools','fixB_backup_20261112', rel.replace('/', os.sep))
        z.write(src, rel)
print('ok')
