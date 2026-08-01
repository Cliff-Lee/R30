from pathlib import Path
from collections import defaultdict,Counter
import json
B=Path('/mnt/data/p2_campaign1_window_grammar/data')
W10={d:set((B/f'W_d{d}_L10.txt').read_text().split()) for d in range(37) if (B/f'W_d{d}_L10.txt').exists()}
W={}
for d,S in W10.items():
 for L in range(1,11):W[d,L]={w[:L] for w in S}
def rank(u):
 L=len(u)
 if u not in W[0,L]:return 0
 for d in range(1,37):
  if (d,L) in W and u not in W[d,L]:return d
 return 37
# use previous joint data
D=json.loads((B/'joint_rank_analysis.json').read_text())
for K,levels in D.items():
 print('\nK',K)
 for t,records in enumerate(levels):
  hist=Counter(); examples=[]
  for rec in records:
   w=rec['word']; vals=[]
   for L in range(1,min(10,len(w))+1):
    u=w[-L:]; d=len(w)-L; r=rank(u); vals.append((r-d,L,u,r,d))
   m=min(vals)
   hist[m[0]]+=1
   if m[0]<=2:examples.append((w,m))
  print(' t',t,'n',len(records),'margin hist',dict(sorted(hist.items())),'examples',examples[:2])
