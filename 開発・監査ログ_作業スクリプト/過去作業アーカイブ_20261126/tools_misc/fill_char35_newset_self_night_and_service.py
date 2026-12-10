from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_night_and_service_20261114'
BRANCHES = [
    (
        ';--- キス夜這い (TFLAG:13 == 76) ---',
        ';--- 添い寝 (TFLAG:13 == 80) ---',
        [
            'もう寝ちゃったの？　せっかく来たんだから、あたしのことくらいちゃんと覚えてなさいよ',
            'こんなに近くにいるのに起きないなんて……。ふふん、少しだけなら許してあげる',
            'おやすみ、転校生。……朝になったら、あたしのこと絶対に忘れないでよね',
            'ねえ、起きてる？　……寝てるの？　もう、せっかく勇気出して来たのに',
            '声は出さないでよ。こんな時間に会いに来るなんて、あたしだって恥ずかしいんだから',
            '……もう少しだけ。あんたの寝顔を見てるだけって決めたのに、ずるいわよね',
            'ふふん、こんなに近づいても起きないのね。寝ぼけたままじゃ、あたしの勝ちよ',
            '起きた？　……って、寝てるじゃない。もう、今度はちゃんとあたしを見なさいよ',
            'このまま何回でも……って、何言ってんのよ。あたしも早く寝なきゃ！',
            '転校生……起きてる？　……寝てるのね。じゃ、じゃあ少しだけ……',
            'あ、あたしが来たことは秘密よ！　……聞こえてないわよね？',
            '眠ってるあんたにキスするなんて……。今のは、あたしの勇気の練習だから！',
        ],
    ),
    (
        ';--- 添い寝 (TFLAG:13 == 80) ---',
        ';--- 奉仕事後 (TFLAG:13 == 97) ---',
        [
            'ん……あんたの隣、あったかいわね。もう少しだけ、このままでいなさいよ',
            '今夜はすぐ眠れそう。あんたのそばにいると落ち着くの……って、聞いてないわよね',
            'おやすみ。朝になったら、ちゃんとあたしを起こしてよ。約束だからね',
            'ねえ、あたしここにいていい？　……何よ、だめって言っても帰らないから',
            'そんなに近づかないで……っ。……うそ、もう少しだけこっちに来なさい',
            'あんたの寝息、安心するわね。……もう、見つめないで、寝なさいよ',
            'ふふん、今夜は添い寝してあげるわ。ちゃんと感謝しなさいよ',
            '寝返りを打つならあたしを潰さないでよね。……もう、ちゃんと気をつけなさい',
            'あんた、朝までここにいるんだから。逃げたら絶対に許さないわよ',
            'あの……隣、いい？　……返事がないなら、勝手に入っちゃうわよ',
            'ちょっと、そんなに近くにいたら眠れないじゃない……。離れなさいよ、あんたがね',
            'おやすみ、転校生。……ううん、何でもない。もう寝なさいっ',
        ],
    ),
    (
        ';--- 奉仕事後 (TFLAG:13 == 97) ---',
        '@KOJO_FAINT_K35, ARG',
        [
            'あんたのためにするのは嫌じゃないわ。……でも、終わったらあたしにも少し甘えさせなさい',
            'ちゃんと満足した？　ならいいわ。無理してるなら、次は最初に言いなさいよ',
            'あたしがしてあげたいことをしただけ。……だから、ありがとうくらい言いなさい',
            'もう、あたしばっかり頑張ってない？　……感想くらい、ちゃんと言いなさいよ',
            'あんたのために頑張ったんだから、あとでちゃんと褒めなさい。約束よ',
            '満足したならよかったわ。……な、何よ、そんなに照れた顔しないで！',
            'ふふん、あたしの奉仕はどうだった？　よかったなら次も呼びなさいよ',
            'あんた、遠慮しすぎ。ちゃんと欲しいって言いなさい、そうしないと分からないでしょ',
            'もう終わり？　物足りなかったら、次はもっと頑張ってあげるわ',
            'あんたのために頑張ったんだから、ちゃんと感想を聞かせなさいよ',
            '喜んでくれた？　……ならよかった。あたし、少しは役に立てたわよね',
            'べ、別に褒められたくてしたわけじゃないわ！　……でも、何か言いなさいよ',
        ],
    ),
]


def fill_branch(lines, start_header, end_header, texts):
    starts = [i for i, line in enumerate(lines) if line == start_header]
    ends = [i for i, line in enumerate(lines) if line == end_header]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit(f'分岐境界が一致しません: {start_header}')
    segment = lines[starts[0]:ends[0]]
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in segment for text in texts):
        return False
    if len(slots) != len(texts):
        raise SystemExit(f'{start_header}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
    for index, dialogue in zip(slots, texts):
        lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    return True


def main():
    for _, _, texts in BRANCHES:
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    changed = False
    for branch in BRANCHES:
        changed = fill_branch(lines, *branch) or changed
    if not changed:
        return
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
