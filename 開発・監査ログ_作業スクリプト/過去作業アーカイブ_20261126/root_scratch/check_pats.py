import glob

tmpl = glob.glob('ERB/KOUJO/*新設*.ERB')[0]
chars = glob.glob('ERB/CHAR/*新設*.ERB')
all_files = [tmpl] + chars

patterns = [
    '第1段階',
    '第5段階以降',
    '廃棄処分',
    '目覚め・処女喪失の発覚',
    '衰弱療養入り',
    '療養から復帰',
    '圧勝'
]

for pat in patterns:
    matches = 0
    for p in all_files:
        with open(p, 'r', encoding='cp932') as f:
            if pat in f.read():
                matches += 1
    print(f'Pattern "{pat}": found in {matches} / {len(all_files)} files')
