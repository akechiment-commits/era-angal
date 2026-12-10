from test_fix import fix_content

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    orig = f.read()

fixed = fix_content(orig)

# List all functions in fixed
funcs_fixed = [l.strip() for l in fixed.splitlines() if l.startswith('@')]
print(f'Functions in fixed: {len(funcs_fixed)}')
for fn in funcs_fixed:
    print(' ', fn)
