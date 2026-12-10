# -*- coding: utf-8 -*-
"""Stage template-conformance copies for all CHAR files.
Scaffold files (no dialogue): regenerate body from the reconciled PC template,
keeping the file's own header block and function-name spellings.
Written files (03,04,70,71): surgical structural fixes only.
Nothing is installed by this script; outputs go to tools\conform_stage\.
"""
import glob, os, re, hashlib, json
from collections import Counter

root = r'C:\Users\guile\era-angal'
stage = os.path.join(root, 'tools', 'conform_stage')
os.makedirs(stage, exist_ok=True)
SURGICAL = {'03', '04', '70', '71'}

def load(path):
    raw = open(path, 'rb').read()
    return raw.decode('cp932'), hashlib.sha256(raw).hexdigest()

def norm(h):
    h = h.split(',')[0].strip().split('\t')[0].split(';')[0].strip()
    return re.sub(r'_(K|M)?\d+$', '', h)

def header_name(line):
    s = line.strip().split(',')[0].strip().split('\t')[0].strip()
    return s[1:] if s.startswith('@') else s

def parse_segments(lines):
    segs = []
    for i, l in enumerate(lines):
        if l.strip().startswith('@'):
            if segs: segs[-1]['end'] = i
            segs.append({'name': header_name(l), 'norm': norm(l), 'start': i, 'end': len(lines)})
    return segs

def dlg_lines(lines, a=0, b=None):
    out = []
    for l in lines[a:b]:
        s = l.strip()
        if s.startswith(';'): continue
        if s.startswith('PRINTFORM'):
            m = re.search(r'「(.+)」', l)
            if m and m.group(1).strip('…、。 　・'):
                out.append(m.group(1))
    return out

def payload_lines(lines, a=0, b=None):
    """Any PRINTFORM line carrying real content (dialogue or narration)."""
    out = []
    for l in lines[a:b]:
        s = l.strip()
        if s.startswith(';'): continue
        m = re.match(r'PRINTFORM\w*\s*(.*)$', s)
        if m:
            p = m.group(1).strip()
            if p and p != '「」':
                out.append(s)
    return out

def balance(lines):
    txt = '\n'.join(lines)
    return (len(re.findall(r'(?m)^\s*IF\s', txt)), len(re.findall(r'(?m)^\s*ENDIF', txt)),
            len(re.findall(r'(?m)^\s*SELECTCASE', txt)), len(re.findall(r'(?m)^\s*ENDSELECT', txt)))

# ---------- template ----------
tpl_path = [f for f in glob.glob(os.path.join(root, 'ERB', 'KOUJO', '*.ERB')) if os.path.getsize(f) > 100000][0]
tpl_text, tpl_sha = load(tpl_path)
tl = tpl_text.split('\r\n')
sak = next(i for i, l in enumerate(tl) if '【共通の作法】' in l)
body_start = sak - 1
assert tl[body_start].strip().startswith(';---'), tl[body_start]
tpl_body = [l for l in tl[body_start:] if l.strip() not in ('[SKIPSTART]', '[SKIPEND]')]
segs = parse_segments(tpl_body)
by_norm = {s['norm']: s for s in segs}
drop = [by_norm[nm] for nm in ('@KOJO_PRE_OPENING_STORY', '@KOJO_POST_OPENING_STORY') if nm in by_norm]
if drop:
    a = min(s['start'] for s in drop); b = max(s['end'] for s in drop)
    while a > 0 and (tpl_body[a-1].strip().startswith(';') or tpl_body[a-1].strip() == ''):
        if tpl_body[a-1].strip() == '' and not (a >= 2 and tpl_body[a-2].strip().startswith(';')):
            break
        a -= 1
    tpl_body = tpl_body[:a] + tpl_body[b:]
segs = parse_segments(tpl_body)
tpl_seg_norms = [s['norm'] for s in segs]
assert len(segs) == 53, len(segs)
tpl_header_of = {s['norm']: s['name'] for s in segs}

def assi_blocks(seg_lines):
    head, blocks, order, cur, caseelse, tail = [], {}, [], None, None, []
    state = 'head'
    for l in seg_lines:
        m = re.match(r'\s*CASE (\d+)', l)
        if state == 'head':
            if m:
                state = 'case'; cur = int(m.group(1)); blocks[cur] = [l]; order.append(cur)
            else: head.append(l)
        elif state == 'case':
            if m: cur = int(m.group(1)); blocks[cur] = [l]; order.append(cur)
            elif re.match(r'\s*CASEELSE', l): state = 'caseelse'; caseelse = [l]
            elif re.match(r'\s*ENDSELECT', l): state = 'tail'; tail.append(l)
            else: blocks[cur].append(l)
        elif state == 'caseelse':
            if re.match(r'\s*ENDSELECT', l): state = 'tail'; tail.append(l)
            else: caseelse.append(l)
        else: tail.append(l)
    return head, blocks, order, caseelse, tail

tpl_assi_seg = None
tpl_me_seg = None
for s in segs:
    if s['norm'] == '@KOJO_ASSI_COM': tpl_assi_seg = tpl_body[s['start']:s['end']]
    if s['norm'] == '@KOJO_MEMORY_ERASE': tpl_me_seg = tpl_body[s['start']:s['end']]
_, tpl_assi_blocks, tpl_assi_order, tpl_assi_else, _ = assi_blocks(tpl_assi_seg[1:])

report = {'base_sha': {}, 'files': {}}
char_files = sorted([c for c in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_*_*.ERB')) if '新設' in c])
for cf in char_files:
    num = os.path.basename(cf).split('_')[1]
    if num in ('01', '02'): continue
    text, sha = load(cf)
    report['base_sha'][num] = sha
    lines = text.split('\r\n')
    before_dlg = dlg_lines(lines)
    info = {'mode': None, 'removed_dlg': [], 'notes': []}
    if num not in SURGICAL:
        assert len(before_dlg) == 0, (num, before_dlg[:3])
        assert payload_lines(lines) == [], (num, 'PAYLOAD', payload_lines(lines)[:3])
        info['mode'] = 'regen'
        sak_i = next(i for i, l in enumerate(lines) if '【共通の作法】' in l)
        sep_i = sak_i - 1
        assert lines[sep_i].strip().startswith(';---')
        header_keep = lines[:sep_i]
        fsegs = parse_segments(lines)
        fmap = {s['norm']: s['name'] for s in fsegs}
        assert set(fmap) == set(tpl_seg_norms), (num, set(fmap) ^ set(tpl_seg_norms))
        body = list(tpl_body)
        bsegs = parse_segments(body)
        for s in reversed(bsegs):
            tpl_full = body[s['start']]
            rest = tpl_full[len('@' + s['name']):]
            body[s['start']] = '@' + fmap[s['norm']] + rest
        new_text = '\r\n'.join(header_keep + body)
        pairs = sorted(((tpl_header_of[n], fmap[n]) for n in tpl_seg_norms), key=lambda p: -len(p[0]))
        for old, new in pairs:
            if old != new:
                new_text = re.sub(re.escape(old) + r'(?![\w])', new, new_text)
        new_text = new_text.replace('VOICE_K1_A', 'VOICE_K%d_A' % int(num))
        assert '_K1' not in new_text.replace('_K' + str(int(num)), ''), num
        for plain in ('KOJO_PUSH_OVER_1', 'KOJO_EVENT_COM_1', 'KOJO_MESSAGE_COM_MASTER_1',
                      'KOJO_MESSAGE_COM_ASSI_1', 'CHAR_UNAWARE_VIRGIN_1', 'TRAIN_MESSAGE_UNAWARE_VIRGIN_1'):
            assert not re.search(re.escape(plain) + r'(?![\w])', new_text), (num, plain)
        out_lines = new_text.split('\r\n')
        assert dlg_lines(out_lines) == []
        assert [s['norm'] for s in parse_segments(out_lines)] == tpl_seg_norms
        bb = balance(out_lines)
        assert bb[0] == bb[1] and bb[2] == bb[3], (num, bb)
        data = new_text.encode('cp932')
        assert data.count(b'\n') - data.count(b'\r\n') == 0
        open(os.path.join(stage, os.path.basename(cf)), 'wb').write(data)
        info['sha'] = hashlib.sha256(data).hexdigest()
    else:
        info['mode'] = 'surgical'
        work = list(lines)
        def seg_span(normname, w=work):
            for s in parse_segments(w):
                if s['norm'] == normname: return s['start'], s['end']
            return None
        sp = seg_span('@KOJO_HATED_NINSIN')
        if sp:
            for i in range(sp[0], sp[1]):
                if work[i].strip().startswith(';') and '25=流産' in work[i]:
                    work[i] = work[i].replace('25=流産', '25=臨月')
                    info['notes'].append('ninsin-note')
            for i in range(sp[0], sp[1]):
                if not work[i].strip().startswith(';') and '流産' in work[i]:
                    info['notes'].append('WARN:ryuzan-in-dialogue')
        sp = seg_span('@KOJO_TAIKI')
        assert sp, num
        seg = work[sp[0]:sp[1]]
        if '療養中側は静かに' in '\n'.join(seg):
            seg = [l.replace('療養中側は静かに、無理のない範囲で', '疲労側は静かに、無理のない範囲で') for l in seg]
        if num == '70':
            ai = next(i for i, l in enumerate(seg) if l.strip() == 'A = RAND:3')
            ei = next(i for i in range(ai, len(seg)) if seg[i].strip() == 'ENDIF')
            tired = ['TFLAG:120 = 1\t; 【候補入り申告（SYSTEM の待機チェック用）: 執筆時も冒頭に残すこと】',
                     'IF BASE:0 * 4 <= MAXBASE:0\t; 【体力が尽きかけている時】',
                     'A = RAND:3', 'IF A == 0', 'PRINTFORMW 「」', 'ELSEIF A == 1', 'PRINTFORMW 「」',
                     'ELSE', 'PRINTFORMW 「」', 'ENDIF', 'ELSE']
            seg = seg[:ai] + tired + seg[ai:ei+1] + ['ENDIF'] + seg[ei+1:]
            info['notes'].append('taiki-wrapped')
        else:
            out = []
            for l in seg:
                if 'CFLAG:1200' in l:
                    out.append('IF BASE:0 * 4 <= MAXBASE:0\t; 【体力が尽きかけている時】')
                    info['notes'].append('taiki-cond')
                else: out.append(l)
            seg = out
            if 'TFLAG:120 = 1' not in '\n'.join(seg):
                ins = 1
                while ins < len(seg) and (seg[ins].strip().startswith(';') or seg[ins].strip() == ''):
                    ins += 1
                seg = seg[:ins] + ['TFLAG:120 = 1\t; 【候補入り申告（SYSTEM の待機チェック用）: 執筆時も冒頭に残すこと】'] + seg[ins:]
                info['notes'].append('taiki-flag')
        work[sp[0]:sp[1]] = seg
        sp = seg_span('@KOJO_MEMORY_ERASE')
        assert sp, num
        seg = work[sp[0]:sp[1]]
        if num == '70':
            assert payload_lines(seg) == []
            fmap_name = header_name(seg[0])
            newseg = list(tpl_me_seg)
            rest = newseg[0][len('@' + tpl_header_of['@KOJO_MEMORY_ERASE']):]
            newseg[0] = '@' + fmap_name + rest
            newseg = [re.sub(re.escape(tpl_header_of['@KOJO_MEMORY_ERASE']) + r'(?![\w])', fmap_name, l) for l in newseg]
            work[sp[0]:sp[1]] = newseg
            info['notes'].append('memerase-replaced-scaffold')
        else:
            ti = None
            for i, l in enumerate(seg):
                if re.search(r'ELSEIF\s+TALENT:(TARGET:)?74', l): ti = i; break
            if ti is not None:
                a = ti
                if a > 0 and seg[a-1].strip().startswith(';---'): a -= 1
                b = ti
                while b < len(seg) and 'RETURN 1' not in seg[b]: b += 1
                assert b < len(seg)
                removed = seg[a:b+1]
                info['removed_dlg'] += dlg_lines(removed)
                seg = seg[:a] + seg[b+1:]
                info['notes'].append('memerase-7475-deleted')
            work[sp[0]:sp[1]] = seg
        if num in ('70', '71'):
            sp = seg_span('@KOJO_ASSI_COM')
            seg = work[sp[0]:sp[1]]
            head, blocks, order, caseelse, tail = assi_blocks(seg[1:])
            for c in tpl_assi_order:
                if c not in blocks: blocks[c] = tpl_assi_blocks[c]
            if caseelse is None and tpl_assi_else is not None: caseelse = tpl_assi_else
            merged = [seg[0]] + head
            for c in tpl_assi_order: merged += blocks[c]
            if caseelse: merged += caseelse
            merged += tail
            work[sp[0]:sp[1]] = merged
            info['notes'].append('assi-filled-%d' % len(tpl_assi_order))
        after_dlg = dlg_lines(work)
        pa, pb = Counter(payload_lines(lines)), Counter(payload_lines(work))
        p_added = list((pb - pa).elements()); p_lost = list((pa - pb).elements())
        assert p_added == [], (num, 'PAYLOAD-ADDED', p_added[:3])
        assert len(p_lost) == len(info['removed_dlg']), (num, 'PAYLOAD-LOST', p_lost)
        ca, cb = Counter(before_dlg), Counter(after_dlg)
        added = list((cb - ca).elements()); lost = list((ca - cb).elements())
        assert added == [], (num, 'ADDED', added[:3])
        assert sorted(lost) == sorted(info['removed_dlg']), (num, 'LOST-MISMATCH', lost, info['removed_dlg'])
        b1 = balance(work)
        assert b1[0] == b1[1] and b1[2] == b1[3], (num, b1)
        data = '\r\n'.join(work).encode('cp932')
        assert data.count(b'\n') - data.count(b'\r\n') == 0
        open(os.path.join(stage, os.path.basename(cf)), 'wb').write(data)
        info['sha'] = hashlib.sha256(data).hexdigest()
        info['balance_after'] = b1
    report['files'][num] = info
    print(num, info['mode'], info['notes'], 'removed_dlg:', len(info['removed_dlg']))
json.dump(report, open(os.path.join(stage, 'report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('STAGED OK')
