from pathlib import Path
from itertools import combinations
from collections import Counter
import hashlib,json
B=Path('/mnt/data/p2_campaign1_window_grammar/data')

def load(d,L):
 p=B/f'W_d{d}_L{L}.txt'
 return set(p.read_text().split()) if p.exists() and p.stat().st_size else None

def sha_words(S):return hashlib.sha256(('\n'.join(sorted(S))+'\n').encode()).hexdigest()
def mincores(w,A):
 n=len(w)
 for k in range(1,n+1):
  out=[]
  for I in combinations(range(n),k):
   if not any(all(v[i]==w[i] for i in I) for v in A):
    p=['?']*n
    for i in I:p[i]=w[i]
    out.append(''.join(p))
  if out:return out
W10={d:load(d,10) for d in range(37)}
assert all(W10.values())
counts={d:len(S) for d,S in W10.items()}
rem=[]
for d in range(1,37):
 for w in sorted(W10[d-1]-W10[d]):
  cs=mincores(w,W10[d])
  rem.append({'delay':d,'word':w,'minimum_core_size':sum(c!='?' for c in cs[0]),'minimum_cores':cs})
# ancestry contexts
ances=[]
for f in sorted((B/'ancestry').glob('*.tsv')):
 if not f.stat().st_size:continue
 nodes={};edges=[]
 for line in f.read_text().splitlines():
  p=line.split('\t')
  if p[0]=='EDGE': edges.append((int(p[1]),p[2],p[3],int(p[4]),p[5]))
  else:nodes.setdefault(int(p[0]),[]).append(p[1])
 r=max(nodes);start=nodes[r][0];w=start;high=[];ok=True
 while r>1:
  opts=[(a,p) for rr,ww,a,pr,p in edges if rr==r and ww==w and pr==r-1]
  if len(opts)!=1:ok=False;break
  a,w=opts[0];high.append(a);r-=1
 opts=[a for rr,ww,a,pr,p in edges if rr==1 and ww==w and pr==0] if ok else []
 contexts=[''.join([a]+list(reversed(high))) for a in opts]
 ances.append({'id':f.stem,'start_rank':max(nodes),'start_word':start,'unique_active_chain_to_rank1':ok,'rank0_contexts':contexts,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
# root language stats
R={n:set((B/f'R{n}.txt').read_text().split()) for n in range(1,28)}
root={}
for n in range(1,27):
 G={w for w in R[n] if '0'+w not in R[n+1] and '1'+w not in R[n+1]}
 edges=sum(w+b in ({v for v in R[n+1] if '0'+v not in R.get(n+2,set()) and '1'+v not in R.get(n+2,set())} if n+2 in R else set()) for w in G for b in '01') if n<26 else None
 root[n]={'R_count':len(R[n]),'root_count':len(G)}
summary={'status':'FINITE-EXHAUSTIVE where bounded; analytic rank theorem separate','W10_counts':counts,'W10_hashes':{d:sha_words(S) for d,S in W10.items()},'removals':rem,'active_ancestries':ances,'root_language':root}
(B/'campaign1_summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print(json.dumps({'W10_counts':counts,'removals':len(rem),'ancestries':len(ances),'root_n26':root[26]},indent=2))
