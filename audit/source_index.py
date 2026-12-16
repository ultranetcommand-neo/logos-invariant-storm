"""Create an outcome-blind contextual index from pinned MorphGNT. No numerical scoring."""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
import json,hashlib,unicodedata as ud,csv,sys
ROOT=Path(__file__).resolve().parent
def norm(w):
    w=ud.normalize('NFD',w).lower().replace('\u0345','ι').replace('ς','σ')
    return ''.join(c for c in w if c in 'αβγδεζηθικλμνξοπρστυφχψω')
def write(name,header,body):
    with (ROOT/name).open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header)
        out.writerows(body)
def loc(n):
    return names[n//10000-1]+' '+str(n//100%100)+':'+str(n%100)
def span(a,b):
    return loc(a)+('–'+str(b%100) if b!=a else '')
names='Mt Mk Lk Jn Ac Ro 1Co 2Co Ga Ep Php Col 1Th 2Th 1Ti 2Ti Tit Phm Hb Jas 1Pe 2Pe 1Jn 2Jn 3Jn Jud Rev'.split()
rows=[];verses=defaultdict(list);lemmas=defaultdict(set)
source=json.loads((ROOT/'manifest.json').read_text(encoding='utf8'))
for b in source['books']:
    raw=(ROOT/'source'/b['path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()==b['sha'],b['path']
    for line in raw.decode().splitlines():
        ref,pos,tag,punct,word,normalized,lemma=line.split()
        r=int(ref)
        verses[r].append(punct)
        if pos=='N-' and len(w:=norm(word))==6:
            rows.append((r,word,lemma,w,tag))
            lemmas[lemma].add(word)
ids={w:str(i+1) for i,w in enumerate(sorted(lemmas,key=norm))}
pairs={}
for i,x in enumerate(rows):
    for j in range(i+1,len(rows)):
        y=rows[j]
        if x[0]//100!=y[0]//100 or y[0]-x[0]>2:break
        if x[3]==y[3]:continue
        pairs[len(pairs)+1]=(x,y)
def content(a,b,pad=0):
    return ' '.join(' '.join(verses.get(r,())) for r in range(a-pad,b+pad+1) if a//100==r//100)
def index():
    write('lexicon.tsv',['id','lemma','observed spellings'],[(ids[w],w,' '.join(sorted(lemmas[w]))) for w in ids])
    write('pairs.tsv',['id','verse','word1','word2','lemma1','lemma2'],[(p,span(x[0],y[0]),x[1],y[1],ids[x[2]],ids[y[2]]) for p,(x,y) in pairs.items()])
    write('verses.tsv',['ref','label','text'],((r,loc(r),' '.join(s)) for r,s in verses.items()))
    print('words, verses, nouns, lemmas, pairs, distinct pairs',sum(map(len,verses.values())),len(verses),len(rows),len(ids),len(pairs),len({tuple(sorted([x[3],y[3]])) for x,y in pairs.values()}))
if __name__=='__main__':index()
