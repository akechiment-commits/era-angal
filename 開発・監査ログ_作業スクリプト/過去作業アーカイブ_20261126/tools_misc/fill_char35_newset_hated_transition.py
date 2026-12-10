from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_hated_transitions_20261114'
TEXTS={
 '@KOJO_HATED_PARTNER_K1':[
  'またあんたを選べっていうの？　あたしが信じてた気持ちまで、こんなふうに利用するなんて……最低ね',
  '転校生、あたしの隣に立たないで。前は隣にいるだけで安心できたのに、今は息が詰まるのよ',
  'あんたと一緒に過ごすくらいならひとりでいいわ。あたしを頼れる相手だと思わないで',
 ],
 '@KOJO_HATED_START_K1':[
  '何も言わないで。あんたの声を聞いても、もう安心できないのよ',
  'あたしは前にあんたを信じてた……そのことを、あんたがいちばん分かってたはずでしょ',
  'やめてよ！　あたしが黙ってるからって、何もかも許したみたいに扱わないで！',
 ],
 '@KOJO_HATED_END_K1':[
  '終わったなら離れて。終わったから許すなんて、あたしは言ってないわ',
  '顔を見るたびに、何も知らなかった頃まで壊されるのよ……あんたには分からないでしょうね',
  'あんたに助けを求めてたころのあたしを思い出すの。だから今も、こんなに悔しいのよ',
 ],
}

def fill(lines,old,new,vals):
 starts=[i for i,l in enumerate(lines) if l.startswith(old)]
 if not starts:
  starts=[i for i,l in enumerate(lines) if l.startswith(new)]
  if len(starts)!=1: raise SystemExit(f'{new} not found')
  a=starts[0];b=next((i for i in range(a+1,len(lines)) if lines[i].startswith('@')),len(lines))
  got=[l.strip() for l in lines[a:b] if l.strip().startswith('PRINTFORMW 「')]
  if got==[f'PRINTFORMW 「{x}」' for x in vals]: return
  raise SystemExit(f'{new} content differs')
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
 empty_before=raw.count('PRINTFORMW 「」'.encode('cp932'))
 for old,vals in TEXTS.items(): fill(lines,old,old.replace('_K1','_K35'),vals)
 updated='\r\n'.join(lines);data=updated.encode('cp932')
 if data.count('PRINTFORMW 「」'.encode('cp932'))!=empty_before-9: raise SystemExit('unexpected remaining empty count')
 if data.count(b'\n')!=data.count(b'\r\n'): raise SystemExit('CRLF error')
 TARGET.write_bytes(data)
if __name__=='__main__': main()