from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_consent_20261114'
TEXTS={
 '@KOJO_HATED_SELF_K1':[
  '何をされたって、あんたを許す理由にはならないわ',
  'こんなことをされても、あたしの気持ちまであんたのものにはならない！',
  'もう嫌……これ以上、あたしの気持ちを踏みにじらないで',
 ],
 '@KOJO_HATED_UNDRESS_K1':[
  '何をしてるのよ！　あたしが信じてたからって、何をしてもいいわけじゃない！',
  'やめて……見ないでよ。あんたの前で、こんなふうになりたくなかった',
  '近づかないで！　あたしを、もうあんたの知ってる子みたいに扱わないで',
  'また脱がせるの？　あたしが嫌がってるのに、まだ足りないっていうの！',
  'もう慣れたと思ってる？　何度目でも、あんたを許したわけじゃないわ',
  '見ないでってば！　あたしの声を聞こえないふりしないでよ！',
 ],
 '@KOJO_NOCONSENT_UNDRESS_K1':[
  'ちょっと、何してるのよ！　あたしまだいいとも言ってないでしょ！',
  'やめて、転校生！　嫌がってるの、ちゃんと分かるでしょ？',
  'な、何でこんなことするのよ……。あたしの話を聞いてくれると思ってたのに',
  'またなの？　前にも嫌だって言ったでしょ、聞こえなかったわけ？',
  'もう笑って済ませられないわ。あたしが同意したような顔しないで',
  '転校生、今すぐやめて。あたしの言葉くらい聞いてよ！',
 ],
}
def fill(lines,old,new,vals):
 starts=[i for i,l in enumerate(lines) if l.startswith(old)]
 if not starts:
  starts=[i for i,l in enumerate(lines) if l.startswith(new)]
  if len(starts)!=1: raise SystemExit(f'{new} label missing')
  a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  got=[l.strip() for l in lines[a:b] if l.strip().startswith('PRINTFORMW 「')]
  if got==[f'PRINTFORMW 「{v}」' for v in vals]: return
  raise SystemExit(f'{new} text mismatch')
 if len(starts)!=1: raise SystemExit(f'{old} duplicate')
 a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
 slots=[i for i in range(a+1,b) if 'PRINTFORMW 「」' in lines[i]]
 if len(slots)!=len(vals): raise SystemExit(f'{old} blanks {len(slots)} != {len(vals)}')
 for v in vals: v.encode('cp932')
 lines[a]=lines[a].replace(old,new,1)
 for i,v in zip(slots,vals):lines[i]=lines[i].replace('PRINTFORMW 「」',f'PRINTFORMW 「{v}」',1)
def main():
 BACKUP.mkdir(parents=True,exist_ok=True)
 saved=BACKUP/TARGET.name
 if not saved.exists(): shutil.copy2(TARGET,saved)
 raw=TARGET.read_bytes();text=raw.decode('cp932')
 if raw.count(b'\n')!=raw.count(b'\r\n'): raise SystemExit('bare LF')
 lines=text.split('\r\n')
 pending=sum(len(TEXTS[k]) for k in TEXTS if any(l.startswith(k) for l in lines))
 for old,vals in TEXTS.items():fill(lines,old,old.replace('_K1','_K35'),vals)
 data='\r\n'.join(lines).encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932'))!=raw.count('PRINTFORMW 「」'.encode('cp932'))-pending:raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'):raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__':main()