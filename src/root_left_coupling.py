from pathlib import Path
from collections import Counter,defaultdict
import json
B=Path('/mnt/data/p2_campaign1_window_grammar/data')
def bits(z):return z>>1,z&1
def inv(C,R,O):
 c,d=bits(C);e,g=bits(R);u,v=bits(O);b=v^((e|g)&(c==d));a=u^((d|e)&(b==c));return (a<<1)|b
def ib(ch):return 1 if ch=='0' else 2
def state(w):
 dm1=();d=(3,)
 for ch in w:
  new=[3,ib(ch)]
  for j in range(2,len(d)+1):new.append(inv(d[j-1],dm1[j-2],new[j-1]))
  dm1,d=d,tuple(new)
 return dm1,d
def step(st):
 dm1,d=st;n=len(d)-1;out=[]
 for ch,start in [('0',1),('1',2)]:
  new=[3,start]
  for j in range(2,n+2):new.append(inv(d[j-1],dm1[j-2],new[j-1]))
  if new[-1]==0:out.append((ch,(d,tuple(new))))
 return out
R={n:set((B/f'R{n}.txt').read_text().split()) for n in range(1,28)}
G={n:{w for w in R[n] if '0'+w not in R[n+1] and '1'+w not in R[n+1]} for n in range(1,27)}
res={}
for K in range(6,26):
 rows=[]
 for w in R[K]:
  st=state(w);cur=w;surv=0;reason=None
  for t in range(12):
   opts=step(st)
   if not opts:reason='left';break
   ch,ns=opts[0];child=cur+ch
   if len(child) not in R or child not in R[len(child)]:reason='right';break
   cur,st=child,ns;surv+=1
  rows.append((w,w in G[K],surv,reason,cur))
 c=Counter((root,surv,reason) for _,root,surv,reason,_ in rows)
 maxs=max(x[2] for x in rows)
 maxrows=[x for x in rows if x[2]==maxs]
 print(K,'G',len(G[K]),'max',maxs,'max root',sum(x[1] for x in maxrows),'of',len(maxrows),'root max',max((x[2] for x in rows if x[1]),default=-1),'nonroot max',max((x[2] for x in rows if not x[1]),default=-1))
 res[K]={'G_count':len(G[K]),'max_survival':maxs,'max_records':[{'w':w,'root':r,'survival':s,'reason':q,'final':f} for w,r,s,q,f in maxrows], 'hist':{str(k):v for k,v in c.items()}}
(B/'root_left_coupling.json').write_text(json.dumps(res,indent=2))
