import re

with open('scratch/all_1680_dialogues_k66.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

extra_patterns = [
    r'下を吸われながら上をご奉仕するの',
    r'ブレザーのまま愛し合うなんて',
    r'お互いの胸を同時に揉み合っちゃうの',
    r'お互いの胸を可愛がり合うの',
    r'あたしも一生懸命お口を動かしちゃう',
    r'あたしも夢中でお口を動かしちゃう',
    r'外の新鮮な空気を吸いながらイチャイチャするの',
    r'完全に脱がないまま愛し合うの',
    r'ずっと抱きしめ合っていようね',
    r'繋がったままぎゅーって抱きしめ合って果てましょ',
    r'ふたりで太ももを寄せて挟み込んじゃう',
    r'ふたりでお口を揃えて吸い付いちゃう',
]

comb_extra = re.compile('|'.join(extra_patterns))

extra_hits = []
for line in lines:
    parts = line.strip().split('\t')
    if len(parts) == 3:
        l, c, d = parts
        if comb_extra.search(d):
            extra_hits.append((int(l), c, d))

print(f'Extra hits: {len(extra_hits)}')
for l, c, d in extra_hits:
    print(f'L{l}: {d}')
