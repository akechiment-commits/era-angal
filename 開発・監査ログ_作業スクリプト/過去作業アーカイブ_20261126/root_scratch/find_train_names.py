# -*- coding: utf-8 -*-
with open('CSV/Train.csv', 'r', encoding='cp932') as f:
    train_csv = {}
    for l in f:
        parts = l.strip().split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            train_csv[int(parts[0])] = parts[1]

no_les_nums = [
    7, 53, 70, 74, 78, 79, 82, 83, 181, 182, 183, 184, 190, 198, 199, 204,
    280, 281, 282, 283, 284, 300, 301, 302, 304, 305, 306, 307, 309, 310,
    311, 312, 313, 314, 315, 316, 318, 320, 321, 322, 323, 325, 371, 390,
    391, 393, 399, 410, 411, 412, 413, 414, 500, 999
]

for num in no_les_nums:
    name = train_csv.get(num, "UNKNOWN")
    print(f"COM {num:3d}: {name}")
