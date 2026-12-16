"""Separate implementation for numerical, role and control accounting checks."""
import json,csv,hashlib,unicodedata
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
root=Path(__file__).resolve().parent
def read(name):
    return json.loads((root/name).read_text(encoding='utf-8-sig'))
def rows(name):
    with (root/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
manifest=read('manifest.json')
values={c:10**j*(i+1) for j,d in enumerate(['αβγδεϛζηθ','ικλμνξοπϟ','ρστυφχψωϡ']) for i,c in enumerate(d)}
def form(w):
    return ''.join(c for c in unicodedata.normalize('NFKD',w).casefold() if c in values)
def score(w):return sum(values[c] for c in form(w))
tokens=[]
for b in manifest['books']:
    bb=(root/'source'/b['path']).read_bytes()
    assert len(bb)==b['size'] and hashlib.sha1(('blob %d\0'%len(bb)).encode()+bb).hexdigest()==b['sha']
    for line in bb.decode().splitlines():
        r,pos,t,p,w,canon,lemma=line.split()
        if pos=='N-' and len(form(w))==6:tokens.append((int(r),form(w)))
windows=defaultdict(set)
for n,w in tokens:
    for st in range(max(n-2,100*(n//100)+1),n+1):windows[st].add(w)
hits=[]
for r,fs in windows.items():
    if len(fs)<4:continue
    gaps=[];axes=[]
    for a,b in combinations(fs,2):
        if abs(score(a)-score(b))==672:gaps.append({a,b})
        if score(a)+score(b)==988:axes.append({a,b})
    if any(i.isdisjoint(j) for i in gaps for j in axes):hits.append(r)
assert hits==[30823] and sum(len(f)>=4 for f in windows.values())==1479
unique={frozenset(p) for f in windows.values() for p in combinations(f,2)}
occ=rows('occurrences.tsv')
k={r['ID']:frozenset([form(r['First']),form(r['Second'])]) for r in occ}
assert unique==set(k.values()) and len(unique)==7274
for r in occ:
    x,y=score(r['First']),score(r['Second'])
    assert x==int(r['Value1']) and y==int(r['Value2'])
    assert abs(x-y)==int(r['Gap']) and x+y==2*float(r['Midpoint'])
    assert int(r['Gap672'])==(abs(x-y)==672) and int(r['Mid494'])==(x+y==988)
labels=[read('reader_'+who+'_labels.json') for who in 'AB']
results=read('results.json')
for name,digest in results['provenance'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest
for role,target in [('T','Gap672'),('P','Mid494')]:
    agreed=set(labels[0][role])&set(labels[1][role])
    assert agreed=={int(r['ID']) for r in occ if r[role+'_A']==r[role+'_B']=='yes'}
    for scope in results['samples']:
        a=[r for r in occ if int(r['ID']) in agreed and (scope.startswith('NT') or r['Reference'].split()[0] in ('Mt','Mk','Lk','Jn')) and (scope.endswith('all') or r['ExcludedSensitivity']=='0')]
        assert results['samples'][scope][role]['both']==[len({k[r['ID']] for r in a if r[target]=='1'}),len({k[r['ID']] for r in a})]
        ctls=set()
        for r in rows('matching.tsv'):
            if r['Scope']!=scope or r['Role']!=role:continue
            ids=r['Control_IDs'].split(',') if r['Control_IDs'] else []
            assert int(r['ControlCount'])==len(ids)
            assert int(r['ControlHits'])==sum(int(occ[int(i)-1][target]) for i in ids)
            ctls.update(ids)
        assert len({k[i] for i in ctls})==results['samples'][scope][role]['matched']['distinct_controls']
assert len(rows('disagreements.tsv'))==9
assert len(rows('occurrences.tsv'))==13505
assert [r['Span'] for r in rows('joint.tsv') if r['Scope']=='NT_all' and r['Rule']=='both' and r['Gap672']==r['Mid494']=='1']==['Lk 8:23–25']
print('PASS. Text fingerprints, second arithmetic implementation, role counts, windows and control totals agree.')
