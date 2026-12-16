"""Unscored candidate pooling and reader context viewer."""
import source_index as m
from collections import defaultdict
import json,sys
def read(i,step):
    return json.loads((m.ROOT/f'reader_{i}_{step}.json').read_text(encoding='utf-8-sig'))
screens=[read(i,'screen') for i in 'AB']
pools={k:set().union(*(set(s[k]) for s in screens)) for k in 'TPS'}
for v in pools.values():assert v <= set(map(int,m.ids.values()))
sets={'T':[],'P':[]}
for p,(x,y) in m.pairs.items():
    i,j=int(m.ids[x[2]]),int(m.ids[y[2]])
    if {i,j}&pools['T']: sets['T'].append(p)
    if (i in pools['P'] and j in pools['S']) or (j in pools['P'] and i in pools['S']):sets['P'].append(p)
def view(seq,pad=1):
    for p in seq:
        x,y=m.pairs[p]
        print(p,m.span(x[0],y[0]),x[1],y[1],m.content(x[0],y[0],pad))
def build():
    for k,ps in sets.items():
        groups=defaultdict(list)
        for p in ps:
            x,y=m.pairs[p]
            groups[m.span(x[0],y[0])].append(f"{p} {x[1]}/{y[1]}")
        (m.ROOT/f'{k}.txt').write_text('\n'.join(f"{ref} " + ' '.join(a) for ref,a in groups.items())+'\n',encoding='utf8')
        print(k,len(ps),len(groups))
    s={k:set(ps) for k,ps in sets.items()}
    m.write('candidates.tsv',['id','roles','reference','word1','word2'],((p,''.join(k for k in s if p in s[k]),m.span(x[0],y[0]),x[1],y[1]) for p,(x,y) in m.pairs.items() if p in s['T'] or p in s['P']))
if __name__=='__main__':
    if len(sys.argv)>1:view(map(int,sys.argv[1:]))
    else:build()
