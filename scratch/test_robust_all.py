import glob
from robust_fix import update_file_text

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
chars = glob.glob('ERB/CHAR/*新設*.ERB')
all_files = [tmpl] + chars

print(f'Testing robust_fix on {len(all_files)} files...')

for idx, p in enumerate(all_files):
    with open(p, 'r', encoding='cp932') as f:
        orig = f.read()
    new_txt = update_file_text(orig)
    
    # Check 1: length decreased because functions & blocks removed
    assert len(new_txt) < len(orig), f'Length did not decrease in {p}'
    
    # Check 2: deprecated functions completely gone
    for fn in ['KOJO_MESSAGE_PLAYERCHANGE', 'KOJO_MESSAGE_PALAMCNG', 'KOJO_MESSAGE_MARKCNG', 'MAEKOJO_LUNCH_EXERCISE', 'KOJO_USERCOM', 'KOJO_HATED_PALAM', 'KOJO_HATED_MARK']:
        assert f'@{fn}' not in new_txt, f'@{fn} still in {p}'
        
    # Check 3: dead TFLAGs gone
    assert 'TFLAG:13 == 48' not in new_txt, f'TFLAG:13 == 48 still in {p}'
    assert 'TFLAG:13 == 102' not in new_txt, f'TFLAG:13 == 102 still in {p}'
    
    # Check 4: CASINO has CASE 1, 5, 6
    if '@KOJO_CASINO_SACRIFICE' in new_txt:
        idx_cas = new_txt.find('@KOJO_CASINO_SACRIFICE')
        end_cas = new_txt.find('\n@', idx_cas + 1)
        cas_b = new_txt[idx_cas:end_cas] if end_cas != -1 else new_txt[idx_cas:]
        assert 'CASE 1' in cas_b, f'CASE 1 not in CASINO of {p}'
        assert 'CASE 5' in cas_b, f'CASE 5 not in CASINO of {p}'
        assert 'CASE 6' in cas_b, f'CASE 6 not in CASINO of {p}'
        
    # Check 5: FAINT has CASE 1, 5, 6
    if '@KOJO_FAINT' in new_txt:
        idx_fnt = new_txt.find('@KOJO_FAINT')
        end_fnt = new_txt.find('\n@', idx_fnt + 1)
        fnt_b = new_txt[idx_fnt:end_fnt] if end_fnt != -1 else new_txt[idx_fnt:]
        assert 'CASE 1' in fnt_b, f'CASE 1 not in FAINT of {p}'
        assert 'CASE 5' in fnt_b, f'CASE 5 not in FAINT of {p}'
        assert 'CASE 6' in fnt_b, f'CASE 6 not in FAINT of {p}'
        
    # Check 6: DECK has CASE 1
    if '@KOJO_DECK_BATTLE' in new_txt:
        idx_dck = new_txt.find('@KOJO_DECK_BATTLE')
        end_dck = new_txt.find('\n@', idx_dck + 1)
        dck_b = new_txt[idx_dck:end_dck] if end_dck != -1 else new_txt[idx_dck:]
        assert 'CASE 1' in dck_b, f'CASE 1 not in DECK of {p}'

print('ALL 73 FILES PASSED ALL ASSERTIONS!')
