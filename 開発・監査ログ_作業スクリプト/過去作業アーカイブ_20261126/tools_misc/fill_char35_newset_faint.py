from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_faint_20261114'
OLD='@KOJO_FAINT_K1';NEW='@KOJO_FAINT_K35'
TEXTS=[
 'あんた、もう少し……そばにいて……',
 'ごめん、少し目が回って……あたし、まだ……',
 '大丈夫……だから、そんな顔しないで……っ',
 'まだ……できる、から……倒れてないわよ……',
 'ちょっと、目が……あんた、そこにいるの……？',
 'あと少しだけ……あたしは、平気……',

 '何も覚えてないのに……あたしの初めてが、もう……？',
 'あんたに捧げたいと思ってたのに……あたしの気持ちは、どこにも聞かれなかったの？',
 '知らない誰かに……？　あたし、そんなの、受け入れられない……',
 'うそ……あたしの初めてが、意識のない間に……？',
 '触られた記憶がないのに、痛い……！　あたしに何があったのよ！',
 '知らない誰かに……？　あたし、こんなこと認めないわ！',

 'お腹の奥が変……あたし、何も覚えてないのに……',
 'こんなに熱が残ってるの……？　誰が、いつ……あんた、何か知ってるの？',
 'あたし、あんたにだけは隠しごとされたくなかったのに……',
 '気持ち悪い……どうしてこんなものが、あたしの中にあるのよ！',
 '記憶がないのに、体に残ってるなんて……あたし、嫌よ！',
 'あんたが知らないなら、誰に聞けばいいの……？　怖いわよ！',

 '服が乱れてる……？　あたし、何をされたのか知らないわ……',
 '体が痛い……あんたが何かしたの？　それとも……？',
 'あたし、前みたいに何も知らずにあんたを信じられない……',
 'この跡……どうして？　あたし、何も覚えてない……',
 '汚れてる……。見ないで、今は話しかけないで',
 'あんたはここにいたの？　ちゃんと答えて！　あたしを不安なままにしないで！',

 'お腹が……熱い……っ。何、今の……？　あたし、まだ……',
 'あんたの声……聞こえるのに、目が開かない……',
 '待って、まだ、あたし……っ。どうしてこんなに重いの……',
 'うう……お腹が重い……あたし、何をされたの……っ',
 'やめて……っ、触らないで……まだ目が……',
 'いや……その声、聞きたくない……体が、動かない……',
 'お腹が……知らない熱が……っ、やだ……',
 '誰の声……？　あたし、分からない……',
 'あたしの体なのに……どうして……っ',

 'ごめん……今日は、これ以上動けないわ。少しだけ休ませて',
 '心配かけてごめんね。回復したら、またちゃんと動けるから',
 'あんたがいてくれたから、無理しすぎちゃった……。少し眠るわね',
 'もう歩けない……。今日は休むから、心配しないで',
 'あたしのことは大丈夫だから、先に帰ってもいいわよ',
 '無理してたのを隠せなかったわね……。ちゃんと休んで戻るから',

 'お待たせ。もう動けるわよ、でも今日は無茶させないでね',
 '久しぶりに顔を見た気がするわ。……心配してくれてありがと',
 '体は戻ったけど、前より疲れやすいみたい。あんたの歩幅に合わせてくれる？',
 'やっと復帰できたわ。休んでる間の分まで、取り戻さないとね',
 '体が戻ったのはいいけど、少し弱くなった気がするわ……くやしい',
 'あたしを待たせたんだから、今日は付き合いなさいよ。別に、寂しかったわけじゃないけど',
]

def main():
 if len(TEXTS)!=45:raise SystemExit(f'text count {len(TEXTS)}')
 for t in TEXTS:t.encode('cp932')
 BACKUP.mkdir(parents=True,exist_ok=True)
 saved=BACKUP/TARGET.name
 if not saved.exists():shutil.copy2(TARGET,saved)
 raw=TARGET.read_bytes();text=raw.decode('cp932')
 if raw.count(b'\n')!=raw.count(b'\r\n'):raise SystemExit('bare LF')
 lines=text.split('\r\n');pending=raw.count('PRINTFORMW 「」'.encode('cp932'))
 starts=[i for i,l in enumerate(lines) if l.startswith(OLD)]
 if starts:
  if len(starts)!=1:raise SystemExit('duplicate faint label')
  a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
  if len(slots)!=45:raise SystemExit(f'faint blanks {len(slots)}')
  guard=next((i for i in range(a+1,b) if lines[i].strip()=='RETURN 0'),None)
  if guard is None:raise SystemExit('initial RETURN 0 not found')
  del lines[guard]
  # Re-find after removing the dormant guard.
  a=next(i for i,l in enumerate(lines) if l.startswith(OLD));b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
  lines[a]=lines[a].replace(OLD,NEW,1)
  for i,t in zip(slots,TEXTS):lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{t}」',1)
 else:
  a=next((i for i,l in enumerate(lines) if l.startswith(NEW)),None)
  if a is None:raise SystemExit('faint label missing')
  b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  got=[l.strip() for l in lines[a:b] if l.strip().startswith('PRINTFORMW 「')]
  if got!=[f'PRINTFORMW 「{t}」' for t in TEXTS]:raise SystemExit('faint text mismatch')
 updated='\r\n'.join(lines);data=updated.encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932'))!=pending-45:raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'):raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__':main()