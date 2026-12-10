# -*- coding: utf-8 -*-
# ASSI branch (Part 12) PC application — standalone (CASES baked in). Idempotent.
# 1) append @KOJO_ASSI_COM_K{n} scaffold to every CHAR_*_新設.ERB lacking it
# 2) insert ASSIPLAY interception into @KOJO_MESSAGE_COM (after HATED, before normal)
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
CASES = [(0, '愛撫'), (1, 'クンニ'), (2, 'アナル愛撫'), (3, '自慰'), (4, 'フェラする'), (5, '胸愛撫'), (6, 'キスする'), (8, '指挿入れ'), (9, 'アナル舐め'), (10, 'ローター'), (11, 'バイブ'), (12, ''), (13, 'アナルバイブ'), (14, 'クリキャップ'), (15, '二プルキャップ'), (16, '搾乳機'), (17, 'オナホール'), (18, 'シャワー'), (19, 'アナルビーズ'), (20, '正常位'), (21, '後背位'), (22, 'アナルセックス'), (23, '逆レイプ'), (24, '対面座位'), (25, '背面座位'), (26, '正常位アナル'), (27, '後背位アナル'), (28, '対面座位アナル'), (29, '背面座位アナル'), (30, '手淫'), (31, 'フェラチオ'), (32, 'パイズリ'), (33, '素股'), (34, '騎乗位'), (35, '泡踊り'), (36, '騎乗位アナル'), (37, '足扱き'), (38, '尻素股'), (39, 'オナホ手淫'), (40, 'スパンキング'), (41, '鞭'), (42, '針'), (43, 'アイマスク'), (44, '縄'), (45, 'ボールギャグ'), (46, '浣腸器＋プラグ'), (47, ''), (48, ''), (49, ''), (50, 'ローション'), (51, '媚薬'), (52, '利尿剤'), (53, 'ビデオカメラ'), (54, '野外プレイ'), (57, '羞恥プレイ'), (58, 'お風呂場プレイ'), (60, '助手にキスさせる'), (61, 'クンニ強制'), (62, 'ダブル素股'), (63, '貝あわせ'), (64, ''), (65, '助手を犯させる'), (66, 'Ｗフェラ'), (67, '足コキする'), (68, 'ダブルフェラ'), (69, 'シックスナイン'), (70, ''), (71, '秘貝開帳'), (72, ''), (73, ''), (74, ''), (75, '言葉責め'), (76, '双頭バイブ'), (77, ''), (78, '母乳飲み'), (79, '乳搾り'), (80, 'イラマチオ'), (81, ''), (82, ''), (83, ''), (84, 'Ｇスポット刺激'), (85, '放尿'), (86, '強制放尿'), (87, ''), (88, ''), (89, ''), (90, 'アナル愛撫させる'), (93, ''), (101, ''), (102, ''), (103, ''), (104, ''), (105, ''), (106, ''), (107, ''), (108, ''), (109, ''), (110, 'クスコ'), (111, ''), (112, ''), (113, ''), (114, ''), (115, ''), (120, 'キス正常位'), (121, 'キス後背位'), (122, 'キス対面座位'), (123, 'キス背面座位'), (124, 'キス騎乗位'), (160, '69クンニ'), (181, 'コンドーム'), (182, 'コンドーム精飲(P)'), (183, 'コンドーム精飲(A)'), (186, '排卵誘発剤'), (187, '緊急避妊薬'), (188, '相互挿入'), (189, '69フェラ'), (190, '優しくする'), (191, '手淫する'), (192, 'パイズリする'), (193, '正常位させる'), (194, '後背位させる'), (195, '騎乗位する'), (196, 'ペニバン挿入'), (197, 'お風呂を楽しむ'), (198, 'お外を楽しむ'), (199, 'お嫁さんで楽しむ'), (200, '乳の揉み合い'), (201, '指フェラ'), (202, '乳首合わせ'), (203, 'クスコされる'), (204, 'アナルに入れさせる'), (205, '自慰見せつけ'), (255, '挿入Ｇスポ責め'), (256, '挿入子宮口責め'), (257, '剃毛プレイ'), (300, '一緒に勉強する'), (301, '会話'), (302, 'プレゼント'), (303, 'スキンシップ'), (304, 'まったりする'), (305, '掃除当番'), (306, '髪梳き'), (307, '櫛で梳かす'), (309, '素材探し'), (310, '調合'), (312, '頭を撫でる'), (313, '願掛け'), (314, '炬燵にあたる'), (315, 'お散歩する'), (316, '髪を梳いて貰う'), (318, '頭を撫でてもらう'), (320, '学食に行く'), (321, '遊びに行く'), (323, 'デート'), (340, 'バードキス'), (341, 'ソフトキス'), (342, 'ディープキス'), (360, '胸愛撫'), (361, '愛撫'), (362, '指挿入れ'), (363, '着衣挿入'), (364, '着衣Ｇスポット刺激'), (365, '着衣後背位'), (366, '着衣騎乗位'), (367, '着衣ローター'), (370, '抱き合う'), (371, 'オムツ'), (372, '尻愛撫'), (381, 'セックスさせる'), (390, 'ゲームセンター'), (392, '衣装破り'), (393, '見つめあう')]

def rd(p): return open(p, 'rb').read().decode('cp932')
def wr(p, text): open(p, 'wb').write(text.replace('\r\n', '\n').replace('\n', '\r\n').encode('cp932'))

def scaffold_lines(num):
    L = ['', ';==================================================',
         ';Part12：助手実行時の口上（対象の反応。レズっ気2以下＝嫌そう／3以上＝乗り気）',
         ';助手が実行したコマンドで、対応する台詞がある場合に通常口上より優先される',
         ';==================================================',
         '@KOJO_ASSI_COM_K%d' % num, 'RETURN 0',
         'CALL AITE_YOBI, %d, ASSI' % num, "LOCALS '= @\"%RESULTS%\"", 'SELECTCASE SELECTCOM']
    for n, name in CASES:
        L.append('\tCASE %d\t;%s' % (n, name))
        L.append('\t\tIF ABL:9 <= 2')
        L.append('\t\t\tPRINTFORMW 「」')
        L.append('\t\t\tPRINTFORMW 「」')
        L.append('\t\tELSE')
        L.append('\t\t\tPRINTFORMW 「」')
        L.append('\t\t\tPRINTFORMW 「」')
        L.append('\t\tENDIF')
    L.append('\tCASEELSE')
    L.append('\t\tRETURN 0')
    L.append('ENDSELECT')
    L.append('RETURN 1')
    return L

def add_scaffolds():
    done = 0
    for f in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_*_*.ERB')):
        base = os.path.basename(f)
        if '_新設' not in base: continue
        m = re.search(r'CHAR_(\d+)', base)
        if not m: continue
        n = int(m.group(1))
        t = rd(f)
        if '@KOJO_ASSI_COM_K' in t: continue
        lines = t.replace('\r\n', '\n').split('\n')
        while lines and lines[-1] == '': lines.pop()
        lines += scaffold_lines(n)
        wr(f, '\r\n'.join(lines) + '\r\n')
        done += 1
    print('assi scaffolds appended:', done)

ROUTER_BLOCK = [
    ';助手実行時の口上分岐（新設ファイルPart12：対象の反応、レズっ気で分岐）',
    'IF ASSIPLAY',
    '\tTRYCALLFORM KOJO_ASSI_COM_K{NO:TARGET}',
    '\tSIF RESULT == 1',
    '\t\tRETURN 0',
    'ENDIF',
    '',
]
def fix_router():
    for f in glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB')):
        t = rd(f)
        if '@KOJO_MESSAGE_COM' not in t: continue
        if 'KOJO_ASSI_COM_K' in t: print('router already wired'); return
        lines = t.replace('\r\n', '\n').split('\n')
        for i, l in enumerate(lines):
            if l.startswith('TRYCCALLFORM KOJO_MESSAGE_COM_{NO:TARGET}'):
                j = i - 1
                while j >= 0 and lines[j].strip() == '': j -= 1
                ins = j if lines[j].strip().startswith(';') else i
                lines[ins:ins] = ROUTER_BLOCK
                wr(f, '\r\n'.join(lines) + '\r\n')
                print('assi router wired'); return
    print('ROUTER ANCHOR NOT FOUND')

if __name__ == '__main__':
    add_scaffolds(); fix_router()
    print('assi add applied')
