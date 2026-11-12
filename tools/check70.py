import io, os
log = io.open(r'C:\Users\guile\era-angal\tools\check70_log.txt','w',encoding='utf-8')
chardir = r'C:\Users\guile\era-angal\ERB\CHAR'
name = [f for f in os.listdir(chardir) if f.startswith('CHAR_70_') and f.endswith('_' + chr(0x65b0) + chr(0x8a2d) + '.ERB')][0]
L = io.open(os.path.join(chardir, name),'rb').read().decode('cp932').split('\r\n')
starts = [i for i,l in enumerate(L) if l.startswith('@')]
log.write('functions: %d\n' % len(starts))
for k,s in enumerate(starts):
    e = starts[k+1] if k+1 < len(starts) else len(L)
    body = L[s:e]
    first_code = next((l.strip() for l in body[1:] if l.strip() and not l.lstrip().startswith(';')), '')
    ndlg = sum(1 for l in body if 'PRINTFORM' in l and '\u300c' in l and '\u300c\u300d' not in l)
    locked = 'LOCKED' if first_code.startswith('RETURN 0') else 'open'
    if ndlg or 'CASINO' in body[0] or 'ASSI' in body[0]:
        log.write('%s dlg=%d %s\n' % (body[0][:44], ndlg, locked))
IF = sum(1 for l in L if l.strip().startswith('IF ') or l.strip()=='IF')
EN = sum(1 for l in L if l.strip()=='ENDIF')
SC = sum(1 for l in L if l.strip().startswith('SELECTCASE'))
ES = sum(1 for l in L if l.strip()=='ENDSELECT')
log.write('IF=%d ENDIF=%d SELECTCASE=%d ENDSELECT=%d\n' % (IF, EN, SC, ES))
log.close()
print('done')
