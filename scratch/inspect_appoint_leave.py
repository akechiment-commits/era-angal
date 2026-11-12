# -*- coding: utf-8 -*-
with open('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 'rb') as f:
    lines = f.read().decode('cp932', errors='replace').splitlines()

for i in range(305, 340):
    print(f"{i+1}: {lines[i]}")
