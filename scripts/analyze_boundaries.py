#!/usr/bin/env python3
"""Reproduce the descriptive density and change-point results from deposited flags.
No third-party packages or textual source files required. All rates use CATSS coordinates.
"""
import csv, math, hashlib, argparse
from pathlib import Path
from collections import defaultdict, Counter
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
METRICS=['strict4','relax4','screen4','screen3']
CANDIDATES={(9,1),(9,7),(10,1),(10,6),(11,2)}

def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def write(path, fields, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def ratio(k,n):return k/n if n else None
def ll(k,n):
    return 0.0 if not n or k in (0,n) else k*math.log(k/n)+(n-k)*math.log1p(-k/n)
def scan(rows,metric,denominator='all',minimum_fraction=.05):
    groups=defaultdict(lambda:[0,0])
    for r in rows:
        g=groups[r['chapter'],r['verse']];g[0]+=1 if denominator=='all' else r[denominator];g[1]+=r[metric]
    N=sum(x[0] for x in groups.values());K=sum(x[1] for x in groups.values());n=k=0
    out=[]
    for (c,v),(nn,kk) in sorted(groups.items()):
        if n>=minimum_fraction*N and N-n>=minimum_fraction*N and n and N-n:
            p1=k/n;p2=(K-k)/(N-n)
            out.append(dict(boundary_chapter=c,boundary_verse=v,N_before=n,K_before=k,N_after=N-n,K_after=K-k,
                            rate_before=p1,rate_after=p2,absolute_difference_pp=100*abs(p2-p1),
                            weighted_score=n*(N-n)/N*(p2-p1)**2,log_likelihood_score=2*(ll(k,n)+ll(K-k,N-n)-ll(K,N))))
        n+=nn;k+=kk
    return out

def summarize(rows,label):
    n=len(rows);m=sum(r['full5'] for r in rows);k=sum(r['strict4'] for r in rows)
    s=dict(section=label,N=n,full5=m,full5_coverage=ratio(m,n),conditional_strict4=ratio(k,m))
    for metric in METRICS+['strict5','relax5','B_ref','B4','B3','conflict','complex','rell','move4','add_any','add5']:
        v=sum(r[metric] for r in rows);s[metric]=v;s[metric+'_per_position']=ratio(v,n)
    return s

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=ROOT/'results');args=ap.parse_args();out=args.output
    raw=[{k:int(v) for k,v in r.items()} for r in read(DATA/'position_flags.csv')]
    rows=[r for r in raw if 1<=r['chapter']<=24]
    assert len(raw)==17911 and len(rows)==17904 and len({(r['chapter'],r['verse']) for r in rows})==695
    assert sum(r['name_exclusion_flag'] for r in rows)==8
    assert all(0<=r['screen4']<=r['strict4']<=r['full5']<=1 and r['strict4']<=r['relax4'] and r['strict4']==r['strict5'] for r in rows)
    assert tuple(sum(r[k] for r in rows) for k in METRICS[:3])==(2559,3053,823)
    groups=[('1-9',lambda c,v:c<=9),('9:1-6',lambda c,v:c==9 and v<=6),('9:7-13',lambda c,v:c==9 and v>=7),('10',lambda c,v:c==10),('10:1-5',lambda c,v:c==10 and v<=5),('10:6-19',lambda c,v:c==10 and v>=6),('11-24',lambda c,v:c>=11),('11-21',lambda c,v:11<=c<=21),('1-24',lambda c,v:True)]
    seg=[summarize([r for r in rows if pred(r['chapter'],r['verse'])],label) for label,pred in groups]
    write(out/'segment_statistics.csv',list(seg[0]),seg)
    for mode in ['chapter','verse']:
        d=defaultdict(list)
        for r in rows:d[(r['chapter'],) if mode=='chapter' else (r['chapter'],r['verse'])].append(r)
        stats=[summarize(v,':'.join(map(str,k))) for k,v in sorted(d.items())]
        write(out/f'{mode}_statistics.csv',list(stats[0]),stats)
    tests=[]
    for scope,subset in [('1-24',rows),('1-21',[r for r in rows if r['chapter']<=21]),('9-11',[r for r in rows if 9<=r['chapter']<=11])]:
        for metric in METRICS:tests.append((scope,metric,'all','none',subset))
    tests.extend([('1-24','strict4','full5','none',rows),('1-24','strict4','all','eight_ch9_name_positions',[r for r in rows if not r['name_exclusion_flag']])])
    all_scores=[];maxima=[];candidates=[]
    for scope,metric,den,excl,subset in tests:
        res=[dict(scope=scope,metric=metric,denominator=den,exclusion=excl,**r) for r in scan(subset,metric,den)]
        all_scores.extend(res);candidates.extend(r for r in res if (r['boundary_chapter'],r['boundary_verse']) in CANDIDATES)
        for score in ['weighted_score','log_likelihood_score','absolute_difference_pp']:
            best=max(r[score] for r in res)
            for r in res:
                if math.isclose(r[score],best,rel_tol=1e-12,abs_tol=1e-12):maxima.append(dict(score_type=score,**r))
    write(out/'all_change_points.csv',list(all_scores[0]),all_scores)
    write(out/'candidate_comparison.csv',list(candidates[0]),candidates)
    write(out/'change_point_maxima.csv',list(maxima[0]),maxima)
    # Full fixed-width windows; overlapping windows are descriptive only. No truncated final window.
    windows=[]
    for width in [100,200,400]:
        for i in range(0,len(rows)-width+1,50):
            a=rows[i:i+width];s=summarize(a,f'{i+1}-{i+width}')
            windows.append(dict(width=width,step=50,start_position=i+1,end_position=i+width,start_reference=f"{a[0]['chapter']}:{a[0]['verse']}:{a[0]['position_in_verse']}",end_reference=f"{a[-1]['chapter']}:{a[-1]['verse']}:{a[-1]['position_in_verse']}",**s))
    write(out/'moving_windows.csv',list(windows[0]),windows)
    # Check published reference-comparison totals separately from the extraction algorithm.
    v=read(ROOT/'validation'/'reference_comparisons.csv');vsum=[]
    for group in ['chapters_9_11','chapters_8_12','all']:
        a=[r for r in v if group=='all' or r['sample']==group];d=Counter(r['explicit_result'] for r in a);n=len(a);m=d['match'];e=d['mismatch']
        vsum.append(dict(sample=group,cases=n,match=m,mismatch=e,no_output=n-m-e,coverage=ratio(m+e,n),agreement_among_outputs=ratio(m,m+e),overall_agreement=ratio(m,n)))
    assert (vsum[-1]['cases'],vsum[-1]['match'],vsum[-1]['mismatch'])==(320,101,18)
    write(out/'validation_summary.csv',list(vsum[0]),vsum)
    bracket=read(ROOT/'validation'/'bracket_candidates.csv');assert len(bracket)==78 and sum(r['reference_result']=='match' for r in bracket)==73
    bracket_totals=[]
    for key in ['8','9','11','12','all']:
        a=[r for r in bracket if key=='all' or r['catss_position_id'].split(':')[0]==key];m=sum(r['reference_result']=='match' for r in a)
        bracket_totals.append(dict(chapter=key,loci=len({r['catss_position_id'] for r in a}),cases=len(a),matches=m,mismatches=len(a)-m,agreement=ratio(m,len(a))))
    write(out/'bracket_summary.csv',list(bracket_totals[0]),bracket_totals)
    lex=read(DATA/'lexical_candidates.csv');assert len(lex)==175 and sum(r['classification']=='aligned' for r in lex)==140
    ls=[]
    for feature in ['עבד','צבא','כאשר','לפני']:
        for name,pred in [('1-9',lambda c,v:c<=9),('10:1-5',lambda c,v:c==10 and v<=5),('10:6-19',lambda c,v:c==10 and v>=6),('11-21',lambda c,v:11<=c<=21),('22-24',lambda c,v:c>=22),('all',lambda c,v:True)]:
            a=[r for r in lex if r['feature']==feature and pred(int(r['chapter']),int(r['verse']))];d=Counter(r['classification'] for r in a);n=d['aligned'];k=sum(int(r['target_hit']) for r in a)
            ls.append(dict(feature=feature,section=name,search_candidates=len(a),classified=n,target_hits=k,target_rate=ratio(k,n),proper_name_excluded=d['proper_name_excluded'],verse_alignment_deferred=d['verse_alignment_deferred'],unclassified_or_complex=d['unclassified_or_complex']))
    write(out/'lexical_summary.csv',list(ls[0]),ls)
    align=read(DATA/'alignment_audit.csv');assert len(align)==695 and sum(r['status']=='exact' for r in align)==630
    # Verify key maxima, rather than silently forcing agreement with an earlier method.
    print('PASS: position counts, validation counts, lexical counts and alignment checks.')
    print('Position flags SHA-256:',hashlib.sha256((DATA/'position_flags.csv').read_bytes()).hexdigest())
    print('Full-book change-point maxima:')
    for r in maxima:
        if r['scope']=='1-24' and r['score_type'] in ('weighted_score','log_likelihood_score'):
            print(r['metric'],r['denominator'],r['exclusion'],r['score_type'],f"{r['boundary_chapter']}:{r['boundary_verse']}",f"{r[r['score_type']]:.6f}")
if __name__=='__main__':main()
