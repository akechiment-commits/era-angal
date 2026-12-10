from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP=ROOT/'tools/backups/CHAR35_newset_before_hated_misc_20261114'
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
 '@KOJO_HATED_REFUSAL_K1':[
  '唇を近づけないで！　あんたにだけは、もう触れてほしくないのよ',
  'やめてよ……前は同じ距離で笑ってたのに、今は顔を見るだけで息が詰まる',
  '今さら優しい顔しないで！　近づかないでって言ってるでしょ！',
  'だめ、入ってこないで！　あたしが嫌だって言ってるのよ！',
  'やめて！　あんたはあたしが信じてたのを知ってたくせに！',
  'いやっ、もうやだ……っ。聞こえてるなら、離れてよ……！',
  'そんなふうに命令しないで。あたしの気持ちは、もう無視していいものじゃないわ',
  'やめなさいよ！　頼ってた相手に、こんなことまで言われるなんて思わなかった！',
  'あんたの言うことなんか、もう聞かない。嫌だって、何度でも言うわ！',
  'そこはだめよ！　あたしが嫌がってるの、分からないふりしないで！',
  'やめて！　あたしを信じさせておいて、こんなことするなんて……！',
  'いやっ、触らないで！　もうあんたの手を見ても、安心なんてできないのよ！',
  'そんなの持って近づかないで！　あたしはもう、あんたの言うことを聞く気はないわ！',
  'やめて！　あたしが顔をそむけてるのに、続けるつもりなの!?',
  'あんたはあたしの「いや」を聞かないのね……。もう何を言っても無駄なの？',
  'こっちを見ないで。あんたを頼った昔のあたしまで、嫌いになりそうよ',
  'なんでこんなことするのよ！　あたしが信じた気持ちは、そんなに軽かったの？',
  'もうやめて！　少しでも大事に思ってたなら、これ以上近づかないでよ！',
 ],
 '@KOJO_HATED_CMDFAIL_K1':[
  'ほら、できないじゃない。あんたの思い通りにならないって分かった？',
  '止まって……このまま続かなくてよかった。あたし、少しも平気じゃないのよ',
  'もういい、触らないで。今のうちに離れて、あたしの顔も見ないでよ',
 ],
 '@KOJO_HATED_LEAVE_K1':[
  '交代？　そう、やっとあたしを解放してくれるのね',
  '行って。あんたが離れるなら、最後まで振り返らないでよ',
  'あたしを選んだのはあんたなのに、今度は外すの？　……本当に勝手な人',
 ],
 '@KOJO_HATED_APPOINT_K1':[
  'あたしを指名したの？　前は嬉しかったはずなのに、今は胸が悪くなるわ',
  '気安く呼ばないで。あんたの隣に立つ理由なんて、もうないでしょ',
  'またあたしに付き合えって？　……拒めないのを、分かってて言ってるのね',
 ],
 '@KOJO_HATED_MORNING_K1':[
  '朝になったからって、何もなかったことにはならないわ',
  'あんた、先に出て。顔を見ながら一日を始めるなんて無理よ',
  '……おはようなんて言わない。前は言えたのに、もう言えないの',
 ],
 '@KOJO_HATED_REST_K1':[
  '休ませて。あんたの声が届かない場所に行きたいの',
  '近づかないで。少しひとりにしてよ、お願いだから',
  '今日のことを考えたくないの。あんたも、あたしに話しかけないで',
 ],
 '@KOJO_HATED_TAIKI_K1':[
  '……何も言いたくないわ。あんたがいるだけで気が散るの',
  '帰ってくれないの？　あたしが黙ってるうちに離れてよ',
  'ふたりきりの沈黙が、こんなに怖いなんて……',
 ],
 '@KOJO_HATED_EVENTCOM_K1':[
  '終わった？　じゃあ離れて。続きなんていらないわ',
  '何も言わないで。謝られたって、もう同じには戻れないのよ',
  'あたしは平気じゃない。勝手にそう思わないで！',
 ],
 '@KOJO_HATED_COUNTER_K1':[
  'やっと動けなくなったのね。……でも、あんたに勝っても嬉しくないわ',
  'あたしを好きにしたつもり？　ふん、これで終わりだと思わないでよ',
  'あんたの顔を見たら、昔みたいに心配しそうになる……だから、早く目をそらして',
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
  raise SystemExit(f'{new} text mismatch')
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
 updated='\r\n'.join(lines);data=updated.encode('cp932')
 expected=raw.count('PRINTFORMW 「」'.encode('cp932'))-pending
 if data.count('PRINTFORMW 「」'.encode('cp932'))!=expected: raise SystemExit('empty count mismatch')
 if data.count(b'\n')!=data.count(b'\r\n'): raise SystemExit('CRLF mismatch')
 TARGET.write_bytes(data)
if __name__=='__main__': main()