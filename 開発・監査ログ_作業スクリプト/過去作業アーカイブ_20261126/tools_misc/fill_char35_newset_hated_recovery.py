from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_hated_recovery_20261114'
DEAD='; 記録用・到達不能: 現行の呼び出し元が渡すARGは0,1,2,3,4,5,6のみ。'
TEXTS={
 '@KOJO_HATED_FAINT_K1':[
  'あ……もう、力が入らない……。誰か、あたしを一人にして',
  'やだ……声が遠くなる……あんた、そこにいるの？　……答えないで',
  'もう頑張れない……あたしのこと、放っておいて……',
  '何があったの……？　何も覚えてないのに、初めてだったことだけ戻らないなんて',
  'あたしの純潔が……？　うそ、そんなの……今は何も考えられないわ',
  '記憶がないのに、体だけが知ってるなんて……嫌よ、こんなの！',
  'この熱は何……？　あたしの知らない間に、何があったのよ！',
  '体の奥に残ってる……。あたしが許したことじゃないのに、どうして……',
  '知らないうちに何かされたの？　あんた、何を知ってるのよ……！',
  '何されたの……？　覚えてないのに、体じゅうが痛い……',
  '見ないで……あたし自身も、何が起きたのか分からないのよ',
  'あんたは知ってるんでしょ。答えて……でも、嘘はつかないで！',
  'お腹が張る……っ、やだ、今は倒れるわけにいかないのに……',
  '赤ちゃん……大丈夫よ。あたしが、ちゃんと……はぁ……',
  'あんたに頼りたくない……でも今だけは、誰か、助けて……',
  '目が覚めたわ……。少しずつなら動けるから、今日は無理をさせないでよ',
  '体力が戻ったからって、あたしが平気になったと思わないで',
  'もう立てるわ。あんたのそばに戻るのは怖いけど、あたしは逃げないから',
 ],
 '@KOJO_HATED_NINSIN_K1':[
  '妊娠した……？　そんなの、今すぐ受け入れられるわけないでしょ',
  'あたし、何を感じればいいのよ。嬉しいとか怖いとか、まだ分からないわ',
  'この先どうするか、急かさないで。少しだけ考える時間をちょうだい',
  'あんたが妊娠したの……？　あたし、何て言えばいいのか分からないわ',
  '嬉しい知らせのはずなのに、素直に笑えない……ごめん、気持ちを整理させて',
  'まずは体を大事にして。ここで誰かを責めても、何も変わらないでしょ',
  'う、うう……お腹が重い……あたし、立って……いられない……',
  'やだ、もう力が……誰か、手を……っ',
  '……痛い……っ、あたし、まだ……',
  '痛いっ……っ、もう嫌！　こんなに痛いなんて、聞いてないわよ！',
  'はぁっ、息が……！　あたしが産むんだから、余計な声で急かさないで！',
  'もう無理……いや、やるしかないわ。あたし、最後までちゃんと……！',
  'この子にはあたしがついてるわ。泣いてもいいのよ、我慢しなくていいからね',
  'ほら、抱っこするわよ。あたしが守るから、心配しないで',
  'あたしのことを何と言ってもいい。でも、この子には近づかないで',
  '体が痛い……。今日は少しだけ、誰にも何も言われずに休ませて',
  '子どもの声は聞こえるわ……。あたしが起きられるまで、静かにしてて',
  'これで終わりだと思わないで。心も体も、まだ戻ってないのよ',
 ],
}

def span(lines,label):
 starts=[i for i,l in enumerate(lines) if l.startswith(label)]
 if len(starts)!=1: raise SystemExit(f'{label} labels={len(starts)}')
 a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
 return a,b

def main():
 BACKUP.mkdir(parents=True,exist_ok=True)
 saved=BACKUP/TARGET.name
 if not saved.exists(): shutil.copy2(TARGET,saved)
 raw=TARGET.read_bytes();text=raw.decode('cp932')
 if raw.count(b'\n')!=raw.count(b'\r\n'): raise SystemExit('bare LF')
 lines=text.split('\r\n')
 pending=sum(len(TEXTS[k]) for k in TEXTS if any(line.startswith(k) for line in lines))
 # Faint: 18 active arguments; CASEELSE has no current caller.
 old='@KOJO_HATED_FAINT_K1';new='@KOJO_HATED_FAINT_K35'
 a,b=span(lines,old if any(l.startswith(old) for l in lines) else new)
 label=old if lines[a].startswith(old) else new
 slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
 if label==old:
  if len(slots)!=21 or len(TEXTS[old])!=18: raise SystemExit('faint branch count mismatch')
  for t in TEXTS[old]: t.encode('cp932')
  lines[a]=lines[a].replace(old,new,1)
  for i,t in zip(slots[:18],TEXTS[old]): lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{t}」',1)
  caseelse=next(i for i in range(a+1,b) if lines[i].strip()=='CASEELSE')
  lines.insert(caseelse,DEAD)
 else:
  if len(slots)!=3 or DEAD not in lines[a:b]: raise SystemExit('faint unreachable branch note/slots missing')
 # Pregnancy: all six TFLAG:13 situations have three leaves each.
 old='@KOJO_HATED_NINSIN_K1';new='@KOJO_HATED_NINSIN_K35'
 a,b=span(lines,old if any(l.startswith(old) for l in lines) else new)
 label=old if lines[a].startswith(old) else new
 slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
 if label==old:
  if len(slots)!=18 or len(TEXTS[old])!=18: raise SystemExit('pregnancy branch count mismatch')
  for t in TEXTS[old]: t.encode('cp932')
  lines[a]=lines[a].replace(old,new,1)
  for i,t in zip(slots,TEXTS[old]): lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{t}」',1)
 else:
  if len(slots)!=0: raise SystemExit('pregnancy script rerun found blanks')
 updated='\r\n'.join(lines);data=updated.encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932')) != raw.count('PRINTFORMW 「」'.encode('cp932'))-pending: raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'): raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__': main()