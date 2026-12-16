"""Arithmetic on fixed texts, natural controls, and joint windows. Python 3.10+."""
import source_index as m
from itertools import combinations,product
from collections import Counter,defaultdict
from statistics import mean
import json,hashlib
ALPHA=dict(zip('αβγδεζηθικλμνξοπρστυφχψω',[1,2,3,4,5,7,8,9,10,20,30,40,50,60,70,80,100,200,300,400,500,600,700,800]))
def score(word):
    return sum(ALPHA[c] for c in m.norm(word))
def key(i):
    return tuple(sorted(t[3] for t in m.pairs[i]))
keys={i:key(i) for i in m.pairs}
counts=Counter(t[3] for t in m.rows)
points={w:score(w) for w in counts}
def outcome(k,pr):
    a,b=map(points.get,pr)
    return abs(a-b)==672 if k=='T' else a+b==988
def refs(i):
    a,b=m.pairs[i];return a[0],b[0]
def ref(i):
    return m.span(*refs(i))
def forms(i):
    return ' / '.join(t[1] for t in m.pairs[i])
def info(i):
    x,y=m.pairs[i]
    a,b=points[x[3]],points[y[3]]
    return [i,ref(i),x[1],y[1],x[4],y[4],counts[x[3]],counts[y[3]],a,b,abs(a-b),(a+b)/2]
header=['ID','Reference','First','Second','Morph1','Morph2','Freq1','Freq2','Value1','Value2','Gap','Midpoint']
cycles=[(10823,10827),(20435,20441),(30822,30825),(11422,11433),(20645,20652),(40616,40621)]
excluded={n for lo,hi in cycles for n in range(lo,hi+1)}
discoveries={tuple(sorted(map(m.norm,s.split()))) for s in ('λαῖλαψ γαλήνη','ἄνεμον Ἰησοῦς','λίμνην πίστις')}
def eligible(i,gospels,omit):
    a,b=refs(i)
    return (not gospels or a<50000) and (not omit or (a not in excluded and b not in excluded and keys[i] not in discoveries))
def family(i):
    a,b=refs(i)
    for j,(lo,hi) in enumerate(cycles):
        if lo<=a<=hi or lo<=b<=hi:return ['calming','walking'][j//3]
    return ''
def first(ps):
    out={}
    for i in sorted(ps):out.setdefault(keys[i],i)
    return out
def rate(k,d):
    return [sum(outcome(k,p) for p in d),len(d)]
def freq(w):
    f=counts[w]
    return 1 if f==1 else 2 if f<=5 else 3 if f<=20 else 4
def profile(i,n):
    x,y=m.pairs[i]
    return (x[0]<50000,y[0]-x[0],*sorted((z[4][4],z[4][5],freq(z[3]))[:n] for z in (x,y)))
def match(k,yes,neg):
    ind=defaultdict(list)
    for i in neg.values():
        for n in (3,2,1):ind[profile(i,n)].append(i)
    records=[]
    for p,i in yes.items():
        for n in (3,2,1):
            candidates=ind.get(profile(i,n),[])
            if candidates:break
        level=['unsupported','case','case_number','case_number_frequency'][n if candidates else 0]
        records.append((i,int(outcome(k,p)),level,sum(outcome(k,keys[j]) for j in candidates),len(candidates),','.join(map(str,candidates))))
    ok=[r for r in records if r[4]]
    return records,{'matched_positives':[sum(r[1] for r in ok),len(ok)],'mean_control_fraction':mean(r[3]/r[4] for r in ok) if ok else None,'levels':dict(Counter(r[2] for r in records))}
def windows(gospels=False):
    win=defaultdict(set)
    for r,word,l,w,t in m.rows:
        if gospels and r>=50000:continue
        for i in range(min(3,r%100)):win[r-i].add(w)
    out={}
    for r,f in sorted(win.items()):
        if len(f)<4: continue
        pairings=list(combinations(sorted(f),2))
        gaps=[p for p in pairings if outcome('T',p)]
        axes=[p for p in pairings if outcome('P',p)]
        out[r]=[(g,h) for g,h in product(gaps,axes) if len(set(g+h))==4]
    return out
def joint(tids,pids,qids):
    found=[]
    for i,j in product(sorted(tids),sorted(pids)):
        seq=[*refs(i),*refs(j)]
        a,b=min(seq),max(seq)
        if b//100!=a//100 or b-a>2 or len(set(keys[i]+keys[j]))<4:continue
        found.append([m.span(a,b),i,forms(i),j,forms(j),int(j in qids),int(outcome('T',keys[i])),int(outcome('P',keys[j]))])
    return found
def cross(tids):
    selected=[i for p,i in first(tids).items() if outcome('T',p)]
    records=[]
    for i,j in combinations(selected,2):
        a,b=sorted(map(points.get,keys[i]));c,d=sorted(map(points.get,keys[j]))
        records.append([i,forms(i),j,forms(j),a+d,b+c,int(a+d==b+c==988)])
    return records
def base():
    raw=[(r,w) for r,word,l,w,t in m.rows if r<50000]
    assert hashlib.sha256('\n'.join(f'{r} {w}' for r,w in raw).encode()).hexdigest()=='a5a129ab209ba0bd97040ead9d11c7bd8267c1036e83f6b797f796dd3ded6bdd'
    assert len(m.pairs)==13505
    assert len(m.rows)==6489 and len(m.ids)==565
    assert [score(s) for s in 'λαῖλαψ γαλήνη ἄνεμον Ἰησοῦς λίμνην πίστις'.split()]==[772,100,216,888,188,800]
    for g in [True,False]:
        pool=first(i for i in m.pairs if eligible(i,g,False))
        assert rate('T',pool)==([2,2572] if g else [9,7274])
        win=windows(g)
        if g:assert rate('P',pool)==[1,2572] and len(win)==516 and [r for r in win if win[r]]==[30823]
        print('Gospel' if g else 'NT',rate('T',pool),rate('P',pool),'window starts',len(win),[m.loc(r) for r in win if win[r]])
    for i,p in keys.items():
        if outcome('T',p) or outcome('P',p):print(i,ref(i),forms(i),info(i)[-4:])
if __name__=='__main__':base()
