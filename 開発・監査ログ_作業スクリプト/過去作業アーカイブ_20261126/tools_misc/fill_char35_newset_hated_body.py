from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_hated_body_20261114'
TEXTS={
 '@KOJO_HATED_ORGASM_K1':[
  'あっ……っ、もう嫌！　こんな声をあんたに聞かれたくないのよ！',
  'いや、やめて……体が勝手に震えてるのに、心は少しもあんたを許してない！',
  'あんたにだけは、こんな顔を見られたくなかった……っ',
  'ひっ……あたしの体、止まってよ！　あんたの前でなんか崩れたくないのに！',
  'あぁっ、もう……っ。反応したからって、これで終わりにしないでよ！',
  'いや……！　あたしは嫌って言ったのに、どうして……っ',
 ],
 '@KOJO_HATED_SHOOT_K1':[
  'あっ……っ、何であたしの体まで……！　見ないでよ、そんな目で！',
  'だめ、止められない……っ。あんたにこんなところまで見られるなんて……！',
  'あたしの中で何かが切れたみたい……でも、許したわけじゃないわ！',
  'あっ、熱い……っ。やめて、あたしは受け入れてないのよ！',
  'お腹が重い……いや、誰のせいだと思ってるのよ。放して！',
  '……何も言わないで。あんたの声を聞きたくないの',
  'やめて……見ないでって、言ってるじゃない……っ',
  'んっ、もういいでしょ……あたしをそんなに、見ないで……',
  'あんたに見られながら、こんな思いするなんて……っ',
  '冷たいのが頬に当たった……っ。あんた、どこまであたしを傷つけるのよ',
  '顔を背けても、まだ見られてる……もうやめて、お願いだから',
  'あたしの体に何をかけたか、ちゃんと分かってるの？　……返事しないで',
 ],
 '@KOJO_HATED_MILK_K1':[
  'あっ……胸が勝手に張って……。こんな時まで、あんたに体を見られるなんて嫌よ',
  '出ちゃった……っ。拭かないで、あんたに触られたくないの！',
  'こんなの見て優しくされても、受け入れられないわ。近づかないで！',
 ],
}
def fill(lines,old,new,vals):
 starts=[i for i,l in enumerate(lines) if l.startswith(old)]
 if not starts:
  starts=[i for i,l in enumerate(lines) if l.startswith(new)]
  if len(starts)!=1: raise SystemExit(f'{new} label missing/duplicate')
  a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  got=[l.strip() for l in lines[a:b] if l.strip().startswith('PRINTFORMW 「')]
  if got==[f'PRINTFORMW 「{v}」' for v in vals]: return
  raise SystemExit(f'{new} content mismatch')
 if len(starts)!=1: raise SystemExit(f'{old} duplicate')
 a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
 slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
 if len(slots)!=len(vals): raise SystemExit(f'{old} blanks {len(slots)} != {len(vals)}')
 for v in vals: v.encode('cp932')
 lines[a]=lines[a].replace(old,new,1)
 for i,v in zip(slots,vals): lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{v}」',1)
def main():
 BACKUP.mkdir(parents=True,exist_ok=True)
 dest=BACKUP/TARGET.name
 if not dest.exists(): shutil.copy2(TARGET,dest)
 raw=TARGET.read_bytes();text=raw.decode('cp932')
 if raw.count(b'\n')!=raw.count(b'\r\n'): raise SystemExit('bare LF')
 lines=text.split('\r\n')
 pending=sum(len(TEXTS[k]) for k in TEXTS if any(line.startswith(k) for line in lines))
 for old,vals in TEXTS.items(): fill(lines,old,old.replace('_K1','_K35'),vals)
 data='\r\n'.join(lines).encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932'))!=raw.count('PRINTFORMW 「」'.encode('cp932'))-pending: raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'): raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__': main()