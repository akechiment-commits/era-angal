import shutil, os
src1 = r'C:\Users\guile\era-angal\ERB\KOUJO\KOUJO_TEMPLATE_新設場面編.ERB'
src2 = r'C:\Users\guile\era-angal\ERB\CHAR\CHAR_72_あんず_新設.ERB'
shutil.copy(src1, r'C:\Users\guile\era-angal\tools\new_tpl_20261103.ERB')
shutil.copy(src2, r'C:\Users\guile\era-angal\tools\char72_new_20261103.ERB')
print('copied', os.path.getsize(src1), os.path.getsize(src2))
