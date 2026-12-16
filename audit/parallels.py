"""Textual checks and supplementary natural inflection comparison. No synthetic words."""
import source_index as m
from collections import defaultdict, Counter
import measure as q
from itertools import combinations
def run():
    full=defaultdict(list)
    for b in m.source['books']:
        for line in (m.ROOT/'source'/b['path']).read_text(encoding='utf8').splitlines():
            ref,pos,tag,punct,word,normalized,lemma=line.split()
            full[int(ref)].append((pos,tag,punct,word,lemma))
    assert sum(map(len,full.values()))==137554
    counts=Counter()
    raw=[]
    for r,verse in full.items():
        for p,tag,punct,w,l in verse:
            if l in ('λαῖλαψ','γαλήνη','λίμνη','πίστις','ἄνεμος','Ἰησοῦς','σεισμός') and p=='N-':
                counts[l]+=1
                raw.append((r,l,w,tag))
    calm=[m.loc(r) for r,l,w,t in raw if l=='γαλήνη']
    assert calm==['Mt 8:26','Mk 4:39','Lk 8:24']
    print('All lengths, lemma totals',counts)
    print('Calm',calm)
    combos={frozenset(a.split()) for a in ('λαῖλαψ γαλήνη','σεισμός γαλήνη','ἄνεμος Ἰησοῦς','λίμνη πίστις','ἄνεμος γαλήνη')}
    results=[]
    for j,(n,l,w,t) in enumerate(raw):
        for r,a,b,c in raw[j+1:]:
            if r//100!=n//100 or r-n>2:break
            if frozenset([l,a]) not in combos:continue
            u,v=q.score(w),q.score(b)
            results.append([m.span(n,r),w,b,l,a,t,c,len(m.norm(w)),len(m.norm(b)),u,v,abs(u-v),(u+v)/2,int(len(m.norm(w))==len(m.norm(b))==6)])
    m.write('natural_forms.tsv',['Reference','Form1','Form2','Lemma1','Lemma2','Morph1','Morph2','Len1','Len2','Value1','Value2','Gap','Midpoint','Eligible_length'],results)
    # Audit a looser question, including any punctuation-delimited question using a faith noun.
    # Review each one manually because a question can be indirect or have multiple clauses.
    questions=[];where=[]
    for r,verse in full.items():
        if r>=50000:continue
        faith=[w for pos,tag,punct,w,l in verse if l=='πίστις' and pos=='N-']
        if not faith:continue
        if any(';' in punct or ';' in punct for _,_,punct,_,_ in verse):questions.append(m.loc(r))
        if any(l=='ποῦ' for _,_,_,_,l in verse):where.append(m.loc(r))
    print('Gospel verses with faith noun plus Greek question punctuation',questions)
    print('Gospel verses with faith noun and interrogative where',where)
    assert questions==['Mk 4:40','Lk 8:25','Lk 18:8'] and where==['Lk 8:25']
    nr=[]
    for setting,place,ask in [(20439,'θάλασσα',20440),(20441,'θάλασσα',20440),(30823,'λίμνη',30825),(31808,'γῆ',31808)]:
        x=next(w for pos,t,p,w,l in full[setting] if l==place)
        y=next(w for pos,t,p,w,l in full[ask] if l=='πίστις')
        nr.append([m.loc(ask),y,q.score(y),m.loc(setting),x,q.score(x),len(m.norm(x)),(q.score(x)+q.score(y))/2])
    m.write('faith_questions.tsv',['Question','Faith_form','Faith_value','Setting_reference','Geographic_form','Geographic_value','Geographic_length','Midpoint'],nr)
    grid=[(10824,'σεισμός',10826,'γαλήνη'),(20437,'λαῖλαψ',20439,'γαλήνη'),(30823,'λαῖλαψ',30824,'γαλήνη')]
    for r,l,rr,ll in grid:
        w=next(w for n,u,w,t in raw if n==r and u==l)
        b=next(w for n,u,w,t in raw if n==rr and u==ll)
        print(m.span(r,rr),w,b,q.score(w)-q.score(b))
    return questions,where
if __name__=='__main__':run()
