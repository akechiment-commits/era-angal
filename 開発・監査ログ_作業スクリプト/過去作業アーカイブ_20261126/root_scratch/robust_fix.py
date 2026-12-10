# -*- coding: utf-8 -*-
import glob, os, re

def update_file_text(raw_text):
    text = raw_text

    # -------------------------------------------------------------
    # 1. KOJO_CASINO_SACRIFICE: insert CASE 1, CASE 5, CASE 6
    # -------------------------------------------------------------
    m_cas = re.search(r'(@KOJO_CASINO_SACRIFICE_K[0-9]+.*?)(?=\n@|\Z)', text, re.DOTALL)
    if m_cas:
        cas_block = m_cas.group(1)
        orig_cas = cas_block

        # Check CASE 1: between CASE 0 and CASE 2
        if 'CASE 1' not in cas_block:
            idx_c0 = cas_block.find('CASE 0')
            idx_c2 = cas_block.find('CASE 2')
            if idx_c0 != -1 and idx_c2 != -1:
                sub = cas_block[idx_c0:idx_c2]
                m_hdr = re.search(r'(\r?\n)(;---[^\r\n]+---)', sub)
                if m_hdr:
                    new_sub = sub[:m_hdr.start()] + m_hdr.group(1) + 'CASE 1' + m_hdr.group(1) + m_hdr.group(2) + sub[m_hdr.end():]
                    cas_block = cas_block[:idx_c0] + new_sub + cas_block[idx_c2:]

        # Check CASE 5 and CASE 6: between CASE 4 and CASEELSE
        if 'CASE 5' not in cas_block or 'CASE 6' not in cas_block:
            idx_c4 = cas_block.find('CASE 4')
            idx_celse = cas_block.find('CASEELSE')
            if idx_c4 != -1 and idx_celse != -1:
                sub = cas_block[idx_c4:idx_celse]
                hdrs = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                if len(hdrs) >= 3:
                    h3 = hdrs[2]
                    sub = sub[:h3.start()] + h3.group(1) + 'CASE 6' + h3.group(1) + h3.group(2) + sub[h3.end():]
                    hdrs2 = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                    h2 = hdrs2[1]
                    sub = sub[:h2.start()] + h2.group(1) + 'CASE 5' + h2.group(1) + h2.group(2) + sub[h2.end():]
                    cas_block = cas_block[:idx_c4] + sub + cas_block[idx_celse:]

        if cas_block != orig_cas:
            text = text[:m_cas.start()] + cas_block + text[m_cas.end():]

    # -------------------------------------------------------------
    # 2. KOJO_FAINT: insert CASE 1, CASE 5, CASE 6
    # -------------------------------------------------------------
    m_fnt = re.search(r'(@KOJO_FAINT_K[0-9]+.*?)(?=\n@|\Z)', text, re.DOTALL)
    if m_fnt:
        fnt_block = m_fnt.group(1)
        orig_fnt = fnt_block

        # Check CASE 1: between CASE 0 and CASE 2
        if 'CASE 1' not in fnt_block:
            idx_c0 = fnt_block.find('CASE 0')
            idx_c2 = fnt_block.find('CASE 2')
            if idx_c0 != -1 and idx_c2 != -1:
                sub = fnt_block[idx_c0:idx_c2]
                hdrs = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                if len(hdrs) >= 2:
                    h1 = hdrs[1]
                    new_sub = sub[:h1.start()] + h1.group(1) + 'CASE 1' + h1.group(1) + h1.group(2) + sub[h1.end():]
                    fnt_block = fnt_block[:idx_c0] + new_sub + fnt_block[idx_c2:]

        # Check CASE 5 and CASE 6: between CASE 4 and CASEELSE
        if 'CASE 5' not in fnt_block or 'CASE 6' not in fnt_block:
            idx_c4 = fnt_block.find('CASE 4')
            idx_celse = fnt_block.find('CASEELSE')
            if idx_c4 != -1 and idx_celse != -1:
                sub = fnt_block[idx_c4:idx_celse]
                hdrs = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                if len(hdrs) >= 3:
                    h2 = hdrs[2]
                    sub = sub[:h2.start()] + h2.group(1) + 'CASE 6' + h2.group(1) + h2.group(2) + sub[h2.end():]
                    hdrs2 = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                    h1 = hdrs2[1]
                    sub = sub[:h1.start()] + h1.group(1) + 'CASE 5' + h1.group(1) + h1.group(2) + sub[h1.end():]
                    fnt_block = fnt_block[:idx_c4] + sub + fnt_block[idx_celse:]

        if fnt_block != orig_fnt:
            text = text[:m_fnt.start()] + fnt_block + text[m_fnt.end():]

    # -------------------------------------------------------------
    # 3. KOJO_DECK_BATTLE: insert CASE 1
    # -------------------------------------------------------------
    m_dck = re.search(r'(@KOJO_DECK_BATTLE_K[0-9]+.*?)(?=\n@|\Z)', text, re.DOTALL)
    if m_dck:
        dck_block = m_dck.group(1)
        orig_dck = dck_block

        if 'CASE 1' not in dck_block:
            idx_c0 = dck_block.find('CASE 0')
            idx_c2 = dck_block.find('CASE 2')
            if idx_c0 != -1 and idx_c2 != -1:
                sub = dck_block[idx_c0:idx_c2]
                hdrs = list(re.finditer(r'(\r?\n)(;---[^\r\n]+---)', sub))
                if len(hdrs) >= 2:
                    h1 = hdrs[1]
                    new_sub = sub[:h1.start()] + h1.group(1) + 'CASE 1' + h1.group(1) + h1.group(2) + sub[h1.end():]
                    dck_block = dck_block[:idx_c0] + new_sub + dck_block[idx_c2:]

        if dck_block != orig_dck:
            text = text[:m_dck.start()] + dck_block + text[m_dck.end():]

    # -------------------------------------------------------------
    # 4. Remove dead blocks in SELF_KOJO (TFLAG:13 == 48 and 102)
    # -------------------------------------------------------------
    p48 = re.compile(r';---[^\n]*\(TFLAG:13 == 48\)[^\n]*\n.*?IF TFLAG:13 == 48\b.*?RETURN 0\s*\r?\n\s*ENDIF\s*\r?\n', re.DOTALL)
    text = p48.sub('', text)

    p102 = re.compile(r';---[^\n]*\(TFLAG:13 == 102\)[^\n]*\n.*?IF TFLAG:13 == 102\b.*?RETURN 0\s*\r?\n\s*ENDIF\s*\r?\n', re.DOTALL)
    text = p102.sub('', text)

    # In KOJO_HATED_SELF, if there is IF TFLAG:13 == 48, remove that block and leave RETURN 0
    m_hself = re.search(r'(@KOJO_HATED_SELF_K[0-9]+.*?)(?=\n@|\Z)', text, re.DOTALL)
    if m_hself and 'TFLAG:13 == 48' in m_hself.group(1):
        hself_block = m_hself.group(1)
        new_hself = re.sub(r'IF TFLAG:13 == 48\b.*?(?:ENDIF|RETURN 0\s*\r?\n\s*ENDIF)', 'RETURN 0', hself_block, flags=re.DOTALL)
        new_hself = re.sub(r'(RETURN 0\s*\r?\n)+', 'RETURN 0\n', new_hself)
        text = text[:m_hself.start()] + new_hself + text[m_hself.end():]

    # -------------------------------------------------------------
    # 5. Remove deprecated functions
    # -------------------------------------------------------------
    deprecated_funcs = [
        'KOJO_MESSAGE_PLAYERCHANGE',
        'KOJO_MESSAGE_PALAMCNG',
        'KOJO_MESSAGE_MARKCNG',
        'MAEKOJO_LUNCH_EXERCISE',
        'KOJO_USERCOM',
        'KOJO_HATED_PALAM',
        'KOJO_HATED_MARK'
    ]

    for fn in deprecated_funcs:
        pat = re.compile(
            r'(?:\r?\n;-[^\r\n]*|\r?\n;[^\r\n]*)*\r?\n@' + fn + r'(_K[0-9]+|_[0-9]+|_[0-9]+_[0-9]+)[^\r\n]*\r?\n.*?(?=\r?\n(?:;---|\r?\n;---|\r?\n@|\Z))',
            re.DOTALL
        )
        text = pat.sub('', text)

    return text
