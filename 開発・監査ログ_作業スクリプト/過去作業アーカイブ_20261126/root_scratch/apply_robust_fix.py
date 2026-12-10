# -*- coding: utf-8 -*-
import glob, os
from robust_fix import update_file_text

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
chars = glob.glob('ERB/CHAR/*新設*.ERB')
all_files = [tmpl] + chars

print(f'Applying updates to {len(all_files)} files...')

updated_count = 0
for p in all_files:
    with open(p, 'rb') as f:
        raw_bytes = f.read()
    orig_text = raw_bytes.decode('cp932')
    
    # detect line ending
    crlf = '\r\n' in orig_text
    
    new_text = update_file_text(orig_text)
    
    if crlf:
        # normalize to CRLF
        new_text = new_text.replace('\r\n', '\n').replace('\n', '\r\n')
    else:
        new_text = new_text.replace('\r\n', '\n')
        
    out_bytes = new_text.encode('cp932')
    with open(p, 'wb') as f:
        f.write(out_bytes)
        
    updated_count += 1

print(f'Successfully updated {updated_count} files in CP932!')
