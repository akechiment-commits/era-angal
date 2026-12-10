# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'rb') as f:
    raw = f.read()

text = raw.decode('cp932', errors='replace')
lines = text.splitlines(keepends=True)

with open('scratch/new_assi_k71.txt', 'r', encoding='utf-8') as f:
    new_assi = f.read().splitlines(keepends=True)

# Find start of @KOJO_ASSI_COM_K71 and end
start_idx = None
end_idx = None
for idx, l in enumerate(lines):
    if l.startswith('@KOJO_ASSI_COM_K71'):
        start_idx = idx
    elif start_idx is not None and l.startswith('@'):
        end_idx = idx
        break

if start_idx is not None and end_idx is not None:
    lines[start_idx:end_idx] = new_assi
    print(f"Replaced lines {start_idx} to {end_idx} with new ASSI口上 ({len(new_assi)} lines)")
else:
    print("Could not find start/end of KOJO_ASSI_COM_K71")

out_text = ''.join(lines)
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'wb') as f:
    f.write(out_text.encode('cp932'))

print("Updated CHAR_71 successfully.")
