# -*- coding: utf-8 -*-
"""
Build verified canonical headers for KOJO_ASSI_COM (157 cases).
Ensures:
1. Exact command name from CSV/TRAIN.CSV or COMF.
2. Verified action description.
3. Verified role/perspective relation (target-passive, target-active, mutual, etc.).
"""
import glob
import re

# Load active commands from CSV/TRAIN.CSV
active_names = {}
commented_names = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        is_comm = line.startswith(';')
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            cid = int(parts[0])
            cname = parts[1].strip()
            if is_comm:
                if cid not in commented_names:
                    commented_names[cid] = cname
            else:
                active_names[cid] = cname

canonical_names = {}
canonical_names.update(commented_names)
canonical_names.update(active_names)

# Unlisted in CSV
canonical_names[64] = "３Ｐ"
canonical_names[87] = "岩清水"
canonical_names[88] = "乱れ牡丹"

# Read existing headers from K67 as reference
k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
with open(k67_file, 'r', encoding='cp932') as f:
    k67_lines = f.readlines()

in_assi = False
k67_headers = {}
current_cid = None
buf = []
for line in k67_lines:
    if '@KOJO_ASSI_COM' in line:
        in_assi = True
        continue
    elif in_assi and line.strip().startswith('@KOJO_'):
        break
    if not in_assi:
        continue
    m = re.match(r'^\s*CASE\s+(\d+)', line)
    if m:
        if current_cid is not None:
            k67_headers[current_cid] = buf
        current_cid = int(m.group(1))
        buf = []
    elif current_cid is not None:
        if line.strip().startswith(';'):
            buf.append(line.rstrip())
        elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
            k67_headers[current_cid] = buf
            current_cid = None
            buf = []

# Construct canonical headers dictionary: {cid: [line1, line2, ...]}
canonical_full_headers = {}

# Role definitions for special cases
role_overrides = {
    4: ("フェラする", "助手がふたなりキャラの男根を口で愛撫する", "【キャラ受け】助手にフェラされる側（通常フェラ31・逆フェラ38と混同注意）"),
    20: ("正常位", "助手がふたなりキャラに正常位で挿入される、または助手がキャラに挿入する", "【キャラ受け／キャラ攻め】体位：正常位"),
    21: ("後背位", "助手が後背位で挿入する、またはされる", "【体位：後背位】"),
    22: ("アナルセックス", "助手がキャラのアナルに挿入する", "【キャラ受け】"),
    23: ("逆レイプ", "キャラが助手を押し倒して挿入する", "【キャラ攻め】キャラが能動的に助手を犯す側"),
    24: ("対面座位", "助手がキャラと対面座位で交わる", "【キャラ受け】体位：対面座位"),
    25: ("背面座位", "助手がキャラと背面座位で交わる", "【キャラ受け】体位：背面座位"),
    26: ("正常位アナル", "助手がキャラのアナルに正常位で挿入する", "【キャラ受け】"),
    27: ("後背位アナル", "助手がキャラのアナルに後背位で挿入する", "【キャラ受け】"),
    28: ("対面座位アナル", "助手がキャラのアナルに対面座位で挿入する", "【キャラ受け】"),
    29: ("背面座位アナル", "助手がキャラのアナルに背面座位で挿入する", "【キャラ受け】"),
    30: ("手淫", "キャラが助手の男根を手で愛撫する", "【キャラ奉仕】キャラが助手に奉仕する側"),
    31: ("フェラチオ", "キャラが助手の男根を口で愛撫する", "【キャラ奉仕】キャラが助手に奉仕する側（4・38と混同注意）"),
    32: ("パイズリ", "キャラが助手の男根を胸で愛撫する", "【キャラ奉仕】キャラが助手に奉仕する側"),
    33: ("素股", "キャラが助手の男根を股間で挟んで愛撫する", "【キャラ奉仕】キャラが助手に奉仕する側"),
    34: ("騎乗位", "キャラが助手の上に跨がって挿入される、または跨がって助手に挿入する", "【体位：騎乗位】"),
    35: ("泡踊り", "キャラが自らの体に泡をつけて助手に密着奉仕する", "【キャラ奉仕】"),
    36: ("騎乗位アナル", "キャラが助手の上に跨がってアナルに挿入される", "【キャラ受け】"),
    37: ("足扱き", "キャラが足を使って助手の男根を愛撫する", "【キャラ奉仕】キャラが助手に足で奉仕する側（67と混同注意）"),
    38: ("尻素股", "キャラが臀部を使って助手の男根を愛撫する", "【キャラ奉仕】"),
    39: ("オナホ手淫", "オナホールを使って助手の男根を愛撫する", "【キャラ奉仕】"),
    62: ("ダブル素股", "キャラと助手の二人で主人の男根を股間で挟んで奉仕する", "【協力奉仕】助手と協力してマスターに奉仕"),
    64: ("３Ｐ", "助手とキャラ、主人の三人で交わる", "【複数調教】三人での行為"),
    66: ("Ｗフェラ", "キャラ一人が主人と助手の二本の男根に交互・同時に奉仕する", "【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）"),
    67: ("足コキする", "助手がキャラの男根を足で愛撫する", "【キャラ受け】助手に足でされる側（37足扱きと混同注意）"),
    68: ("ダブルフェラ", "キャラと助手の二人で主人の男根を同時に口で愛撫する", "【協力奉仕】助手とキャラの二人でマスターに奉仕（66Ｗフェラと混同注意）"),
    69: ("シックスナイン", "助手とキャラが互いの秘所を同時に愛撫し合う", "【相互奉仕】お互いに愛撫し合う関係"),
    78: ("母乳飲み", "助手がキャラの胸から分泌される母乳を吸い飲む", "【キャラ受け】母乳を飲まれる側（分泌状態前提）"),
    79: ("乳搾り", "助手がキャラの胸を手で搾って母乳を出す", "【キャラ受け】母乳を搾られる側（分泌状態前提）"),
    87: ("岩清水", "助手がキャラを岩清水の体位で愛撫・結合する", "【特殊体位】"),
    88: ("乱れ牡丹", "助手がキャラを背面座位から展開して責め立てる", "【特殊体位】"),
    89: ("女体盛り", "キャラの体を器に見立てて盛り付ける", "【キャラ受け】羞恥・特殊"),
    191: ("手淫する", "キャラが助手の男根を手で愛撫する", "【キャラ奉仕】"),
    192: ("パイズリする", "キャラが助手の男根を胸で愛撫する", "【キャラ奉仕】"),
    193: ("正常位させる", "助手がキャラに正常位で挿入させる", "【キャラ攻め／能動】"),
    194: ("後背位させる", "助手がキャラに後背位で挿入させる", "【キャラ攻め／能動】"),
    195: ("騎乗位する", "キャラが跨がって助手に挿入する", "【キャラ攻め／能動】"),
    203: ("クスコされる", "助手にクスコを挿入されて内部を観察される", "【キャラ受け】観察・羞恥"),
    204: ("アナルクスコされる", "助手にアナルクスコを挿入されて内部を観察される", "【キャラ受け】観察・羞恥"),
    205: ("放尿される", "助手に放尿を浴びせられる", "【キャラ受け】被汚辱・羞恥"),
    381: ("お見舞いする", "療養中の相手をお見舞いして気遣う", "【日常・気遣い】")
}

for cid in sorted(canonical_names.keys()):
    if cid not in k67_headers:
        continue
    cname = canonical_names[cid]
    
    if cid in role_overrides:
        r_name, r_act, r_role = role_overrides[cid]
        lines = [
            f"\tCASE {cid}\t;{r_name}",
            f"\t\t; ※【コマンド】{r_act}",
            f"\t\t; ※{r_role}"
        ]
    else:
        # Use existing comments from K67 if good, ensuring canonical name
        old_cmts = k67_headers[cid]
        new_cmts = []
        for c in old_cmts:
            c_str = c.strip()
            if c_str:
                new_cmts.append(f"\t\t{c_str}")
        if not new_cmts:
            new_cmts.append(f"\t\t; ※【コマンド】{cname}を実行")
        lines = [f"\tCASE {cid}\t;{cname}"] + new_cmts
    
    canonical_full_headers[cid] = lines

print(f"Generated {len(canonical_full_headers)} canonical headers.")
# Verify 0 missing names
missing = [cid for cid, lines in canonical_full_headers.items() if ';' not in lines[0] or not lines[0].split(';')[1].strip()]
print(f"Headers with missing names: {len(missing)}")

# Save to scratch/canonical_headers.json
import json
with open('scratch/canonical_headers.json', 'w', encoding='utf-8') as f:
    json.dump(canonical_full_headers, f, ensure_ascii=False, indent=2)

print("Saved to scratch/canonical_headers.json")
