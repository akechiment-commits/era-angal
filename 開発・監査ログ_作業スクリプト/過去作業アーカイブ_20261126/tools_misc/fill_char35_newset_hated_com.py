from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_hated_com_20261114'
OLD='@KOJO_HATED_COM_K1'; NEW='@KOJO_HATED_COM_K35'
TEXTS=[
 # COM0: response to caresses; body accepts / body rejects
 'やめてよ……体が勝手に反応しても、あたしが許したことにはならないわ',
 'んっ、ちがう……こんなふうに震えるのは、嬉しいからじゃないのよ',
 'その手をどけて！　助けてもらった頃のことまで、思い出させないで',
 '触らないで！　前はあんたの手を頼りにしてたのに、今はぞっとするのよ',
 '痛いって言ってるでしょ、力を抜きなさい！　あたしの言葉くらい聞いてよ！',
 'あたしが黙って耐えると思わないで。もう、あんたに気を許す気はないわ',
 # COM301: conversation
 '何を話すことがあるのよ。あんたが謝ったって、あの日のことは戻らないわ',
 'あたしが何も言わないからって、前みたいに頼ってると思わないで',
 'うるさいわね、何度も呼ばないで。あんたとはもう話したくないの',
 # COM303: physical contact
 '触らないで！　優しくされると、助けてもらった時のことまで思い出すのよ',
 '近づかないでって言ってるでしょ！　その手を、もうあたしに伸ばさないで！',
 'やめて……前みたいに、その手を信じることはできないのよ',
 # COM311: sweet words
 'そんな言葉で安心できると思ってるの？　あんたの言うことなんか、もう信じない',
 'あたしに優しくしないで。受け取ったら、また信じそうで怖いのよ',
 'その声で呼ばないで……あの頃の気持ちまで、勝手に利用しないでよ',
 # COM1: bodily response / refusal
 'いやっ、体が動いてるだけよ！　やめて、あたしはそんなふうに許してない！',
 'んっ、勝手に声が出ただけ……。聞こえたからって、続けていいわけじゃないのよ！',
 'だめ……っ、体が熱くても嫌なものは嫌なの！　あたしの声を聞きなさい！',
 '痛いの、あたしの体をそんなふうに扱わないで！',
 '何をしてるのよ！　離れて、あんたに触られるのは嫌なの！',
 'あっ、ちがう、怖い……っ。前みたいに助けを求めたくないのに！',
 # COM5: chest contact
 '胸が勝手に敏感になってる……だからって、あんたを許したわけじゃないわ',
 'ん……もう、触らないでよ！　あたし、まだあんたを信じてたかったのに',
 'だめ、身体が熱いのに心は冷たいままなの。何をしても埋まらないわ',
 'そこに触らないで！　あんたが近づくと胸が苦しくなるのよ',
 'そんなに強く握らないで、あたしのことを物みたいに扱わないで',
 'やめなさいよ！　あたしの「いや」が、そんなに聞こえないの？',
 # COM8: finger insertion
 'あっ……その刺激に反応したって、あたしがあんたを受け入れてるわけじゃない',
 'いや、そこはだめ……っ。体が勝手に締まるの、気持ちなんか追いついてない！',
 'やめて……体が覚えてる感覚まで、あんたに使われたくないのよ',
 'やめて！　あたしが嫌だって言ってるのよ、無理に開かないで！',
 'あたしは望んでない。こんなふうにされるくらいなら、何も感じなくていい！',
 'ああっ、痛い……もうやめて！　あんたに助けを求められた頃には戻れないのに',
 # COM4: player services the target; target is the receiving speaker
 'んっ……声が漏れたからって、いいと思わないで。あたしの気持ちは違うのよ',
 'やめて、あんたに触れられるのが気持ちいいなんて思いたくない！',
 'だめ……っ、体が勝手に反応しても、許したことにはならないわ',
 '口を離して！　あたしが嫌だって言ってるの、聞こえないの？',
 '見ないで、そんな顔であたしを見ないでよ……！',
 'もうやめて！　あんたに触られたくない、どんな姿になってもよ！',
 # COM191: player services the target; target is the receiving speaker
 'あっ……その手、止めて！　あたしの体が反応したって、心は戻らないわ',
 'ううっ、あんたに触れられるたび、前のあたしを思い出すのが嫌なのよ',
 '気持ちいいなんて言わない！　あたしがどれだけあんたを恨んでるか、忘れないで',
 'そんな手で触らないでよ……あたしのものみたいに扱わないで',
 'いやっ、離して！　あんたの手を、もう信じてないの！',
 'やめなさい、痛い！　あんたに従うくらいなら、ここで声を枯らすわ！',
 # Other reflex/response commands
 'こっちを見ないで。あんたを頼った昔のあたしまで、嫌いになりそうよ',
 'なんでこんなことするのよ！　あたしが信じた気持ちは、そんなに軽かったの？',
 'もうやめて！　少しでも大事に思ってたなら、これ以上近づかないでよ！',
]

def run():
 BACKUP.mkdir(parents=True,exist_ok=True)
 saved=BACKUP/TARGET.name
 if not saved.exists(): shutil.copy2(TARGET,saved)
 raw=TARGET.read_bytes(); text=raw.decode('cp932')
 if raw.count(b'\n')!=raw.count(b'\r\n'): raise SystemExit('bare LF')
 lines=text.split('\r\n')
 starts=[i for i,l in enumerate(lines) if l.startswith(OLD)]
 if starts:
  if len(starts)!=1 or any(l.startswith(NEW) for l in lines): raise SystemExit('HATED_COM labels ambiguous')
  a=starts[0]; b=next(i for i in range(a+1,len(lines)) if lines[i].startswith('@'))
  slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
  if len(slots)!=48 or len(TEXTS)!=48: raise SystemExit(f'leaves: {len(slots)} / {len(TEXTS)}')
  for t in TEXTS: t.encode('cp932')
  lines[a]=lines[a].replace(OLD,NEW,1)
  for i,t in zip(slots,TEXTS): lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{t}」',1)
 else:
  starts=[i for i,l in enumerate(lines) if l.startswith(NEW)]
  if len(starts)!=1: raise SystemExit('HATED_COM K35 label missing')
  a=starts[0];b=next(i for i in range(a+1,len(lines)) if lines[i].startswith('@'))
  got=[l.strip() for l in lines[a:b] if l.strip().startswith('PRINTFORMW 「')]
  if got != [f'PRINTFORMW 「{t}」' for t in TEXTS]: raise SystemExit('HATED_COM text mismatch')
 updated='\r\n'.join(lines);data=updated.encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932')) != raw.count('PRINTFORMW 「」'.encode('cp932'))- (48 if starts and lines[a].startswith(NEW) and data != raw else 0):
  # On first application the old label exists; on an idempotent rerun no slots should change.
  if data.count('PRINTFORMW 「」'.encode('cp932')) not in (raw.count('PRINTFORMW 「」'.encode('cp932')), raw.count('PRINTFORMW 「」'.encode('cp932'))-48):
   raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'): raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__': run()