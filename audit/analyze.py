"""Join frozen judgments to fixed Greek forms. Run python -B analyze.py."""
import measure as q, screen as s, source_index as m
from collections import Counter,defaultdict
import json,hashlib
from itertools import combinations
from pathlib import Path
def dump(name,x):
    # Match the archived results.json on every platform, including Linux.
    with (m.ROOT / name).open("w", encoding="utf8", newline="\r\n") as output:
        output.write(json.dumps(x, ensure_ascii=False, indent=2) + "\n")
def digest(path):
    return hashlib.sha256((m.ROOT/path).read_bytes()).hexdigest()
data=[s.read(w,'labels') for w in 'AB']
read=[{k:set(v) for k,v in reader.items() if k!='notes'} for reader in data]
cand={k:set(v) for k,v in s.sets.items()}
def decision(r,k,i):
    return 'yes' if i in r[k] else 'uncertain' if i in r[k+'_uncertain'] else 'no' if i in cand[k] else 'outside'
def adjud(k,rule):
    a,b=read
    if rule=='both':return a[k]&b[k]
    if rule=='either' or k=='Q':return a[k]|b[k]
    return a[k]|b[k]|a[k+'_uncertain']|b[k+'_uncertain']
def all_decisions():
    names=[f'{k}_{who}' for k in 'TPQ' for who in 'AB']
    output=[]
    for i in m.pairs:
        labels=[decision(r,k,i) for k in 'TP' for r in read]+[int(i in r['Q']) for r in read]
        numerics=[int(q.outcome(k,q.keys[i])) for k in 'TP']
        notes=[d.get('notes',{}).get(str(i),'') for d in data]
        output.append([*q.info(i),q.family(i),int(not q.eligible(i,False,True)),*labels,*numerics,*notes])
    h=q.header+['Cycle','ExcludedSensitivity']+names+['Gap672','Mid494','ReaderA','ReaderB']
    m.write('occurrences.tsv',h,output)
    chosen=[row for row in output if any(row[0] in adjud(k,'broad') for k in 'TP') or any(q.outcome(k,q.keys[row[0]]) for k in 'TP')]
    m.write('review.tsv',h,chosen)
    m.write('disagreements.tsv',h,[r for r in output if any(r[h.index(f'{k}_A')]!=r[h.index(f'{k}_B')] for k in 'TPQ')])
    m.write('numerical_hits.tsv',h,[r for r in output if any(q.outcome(k,q.keys[r[0]]) for k in 'TP')])
def analysis():
    out={'provenance':{p:digest(p) for p in ['PROTOCOL.md','manifest.json','reader_A_screen.json','reader_B_screen.json','reader_A_labels.json','reader_B_labels.json']},
         'screen':{},'windows':{},'samples':{}}
    for d,r in zip(data,read):
        assert r['Q']<=r['P']
        for k in 'TP':
            assert not (r[k]&r[k+'_uncertain'])
            assert (r[k]|r[k+'_uncertain'])<=cand[k]
            for a in (k,k+'_uncertain'):assert len(d[a])==len(r[a])
    for k in 'TP':
        table=Counter((decision(read[0],k,i),decision(read[1],k,i)) for i in cand[k])
        out['screen'][k]={'pooled_occurrences':len(cand[k]),'both':len(adjud(k,'both')),'either':len(adjud(k,'either')),'broad':len(adjud(k,'broad')),'decisions_A_B':{'/'.join(a):n for a,n in sorted(table.items())}}
    out['screen']['unique_candidates']=len(cand['T']|cand['P'])
    all_decisions()
    matches=[];results=[];joint=[];cross=[];cases=[]
    for region in ['NT','Gospels']:
        g=region=='Gospels'
        win=q.windows(g)
        out['windows'][region]={'starts':len(win),'hits':[m.loc(r) for r,a in win.items() if a]}
        if not g:
            m.write('windows.tsv',['Start','End_available','Region','Arithmetic_witnesses','Gap_pair_and_midpoint_pair'],([m.loc(r),m.loc(max(v for v in range(r,r+3) if v in m.verses and v//100==r//100)),'Gospels' if r<50000 else 'other',len(z),' | '.join('/'.join(a)+' + '+'/'.join(b) for a,b in z)] for r,z in win.items()))
        for omit in (False,True):
            tag=region+('_excluded' if omit else '_all')
            pool={i for i in m.pairs if q.eligible(i,g,omit)}
            d=q.first(pool)
            summary=out['samples'][tag]={'occurrences':len(pool),'distinct':len(d)}
            for k in 'TP':
                pos=q.first(pool&adjud(k,'both'))
                marked=q.first(pool&adjud(k,'broad'))
                ctr={p:i for p,i in d.items() if p not in marked}
                screened=q.first(cand[k]&pool)
                checked={p:i for p,i in ctr.items() if p in screened}
                outside={p:i for p,i in ctr.items() if p not in screened}
                assert len(checked)+len(outside)+len(marked)==len(d)
                rows,matched=q.match(k,pos,ctr)
                matched['distinct_controls']=len({j for row in rows for j in row[-1].split(',') if j})
                matched['distinct_control_hits']=len({j for row in rows for j in row[-1].split(',') if j and q.outcome(k,q.keys[int(j)])})
                matches.extend([[tag,k,i,q.ref(i),q.forms(i),*rest] for i,*rest in rows])
                summary[k]={'matched':matched}
                for lbl,subset in [('all',d),('both',pos),('either',q.first(pool&adjud(k,'either'))),('broad',marked),('controls',ctr),('screened_negative',checked),('outside_screen',outside)]:
                    v=q.rate(k,subset)
                    summary[k][lbl]=v
                    results.append([tag,k,lbl,*v])
                for p,i in pos.items():
                    cases.append([tag,k,*q.info(i),int(q.outcome(k,p)),','.join(str(j) for j in sorted(pool&adjud(k,'both')) if q.keys[j]==p)])
            for rule in ['both','either','broad']:
                t,p,h=(adjud(k,rule)&pool for k in 'TPQ')
                j=q.joint(t,p,h)
                joint.extend([[tag,rule,*r] for r in j])
                c=q.cross(t)
                cross.extend([[tag,rule,*r] for r in c])
                summary[rule]={'questions':q.rate('P',q.first(h)),'joint_occurrences':[sum(r[-1]*r[-2] for r in j),len(j)],
                               'joint_spans':[len({r[0] for r in j if r[-1]*r[-2]}),len({r[0] for r in j})],
                               'joint_with_question_spans':[len({r[0] for r in j if r[-1]*r[-2]*r[-3]}),len({r[0] for r in j if r[-3]})],
                               'cross_reflections':[sum(r[-1] for r in c),len(c)]}
    m.write('pair_rates.tsv',['Scope','Role','Filter','Successes','Distinct_pairs'],results)
    m.write('accepted_types.tsv',['Scope','Role',*q.header,'Success','All_agreed_IDs'],cases)
    m.write('matching.tsv',['Scope','Role','AcceptedID','Reference','Forms','Success','Tier','ControlHits','ControlCount','Control_IDs'],matches)
    m.write('joint.tsv',['Scope','Rule','Span','ThreatID','Threat_pair','PlaceID','Place_pair','Question','Gap672','Mid494'],joint)
    m.write('reflections.tsv',['Scope','Rule','FirstID','FirstPair','SecondID','SecondPair','CrossSum1','CrossSum2','Reflect494'],cross)
    dump('results.json',out)
    return out
if __name__=='__main__':
    q.base()
    summary=analysis()
    print(summary['screen'])
    for tag,d in summary['samples'].items():print(tag,d['T']['both'],d['P']['both'],d['both'])
