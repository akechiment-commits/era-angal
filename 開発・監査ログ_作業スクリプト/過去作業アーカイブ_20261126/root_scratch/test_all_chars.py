import glob
from test_fix import fix_content

chars = glob.glob('ERB/CHAR/*新設*.ERB')
print(f'Testing on {len(chars)} char files...')

success = 0
for p in chars:
    with open(p, 'r', encoding='cp932') as f:
        orig = f.read()
    fixed = fix_content(orig)
    assert len(fixed) < len(orig), f'No change in {p}'
    # verify no target remains
    for fn in ['KOJO_MESSAGE_PLAYERCHANGE', 'KOJO_MESSAGE_PALAMCNG', 'KOJO_MESSAGE_MARKCNG', 'MAEKOJO_LUNCH_EXERCISE', 'KOJO_USERCOM', 'KOJO_HATED_PALAM', 'KOJO_HATED_MARK']:
        assert f'@{fn}' not in fixed, f'@{fn} still in {p}'
    assert 'TFLAG:13 == 48' not in fixed, f'TFLAG:13 == 48 still in {p}'
    assert 'TFLAG:13 == 102' not in fixed, f'TFLAG:13 == 102 still in {p}'
    success += 1

print(f'Successfully tested {success} / {len(chars)} char files!')
