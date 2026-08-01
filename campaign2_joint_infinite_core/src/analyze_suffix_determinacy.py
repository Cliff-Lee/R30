from pathlib import Path
from collections import defaultdict
B=Path(__file__).resolve().parents[1]/'data'/'R_to36'
R={n:set((B/f'R{n}.txt').read_text().split()) for n in range(1,37)}
def bits(z):return z>>1,z&1
def inv(C,R,O):
 c,d=bits(C);e,g=bits(R);u,v=bits(O)
 b=v^((e|g)&(c==d));a=u^((d|e)&(b==c));return(a<<1)|b
def ib(ch):return 1 if ch=='0' else 2
def replay(w):
 p=();c=(3,)
 for ch in w:
  n=[3,ib(ch)]
  for j in range(2,len(c)+1):n.append(inv(c[j-1],p[j-2],n[j-1]))
  p,c=c,tuple(n)
 return p,c
def step(st):
 p,c=st;n=len(c)-1;o=[]
 for ch in '01':
  x=[3,ib(ch)]
  for j in range(2,n+2):x.append(inv(c[j-1],p[j-2],x[j-1]))
  if x[-1]==0:o.append((ch,(c,tuple(x))))
 return o
def h(w,maxb=6):
 st=replay(w);cur=w
 for t in range(maxb):
  o=step(st)
  if not o:return t,'L'
  assert len(o)==1
  ch,st=o[0];cur+=ch
  if len(cur)>36 or cur not in R[len(cur)]:return t,'R'
 return maxb,'C'
records=[]
for K in range(1,31):
 for w in R[K]:records.append((K,w,*h(w,6)))
for target in [1,2,3,4,5,6]:
 print('\nTARGET survival >=',target)
 for M in range(1,25):
  groups=defaultdict(set)
  for K,w,v,r in records:
   if len(w)>=M:groups[w[-M:]].add(v>=target)
  bad=sum(len(x)>1 for x in groups.values())
  if bad==0:
   print('minimal suffix M',M,'groups',len(groups));break
 else:print('none <=24')
# exact h/reason determinacy
for M in [6,8,10,12,16,20,24]:
 g=defaultdict(set)
 for K,w,v,r in records:
  if len(w)>=M:g[w[-M:]].add((v,r))
 bad=[(s,x) for s,x in g.items() if len(x)>1]
 print('M',M,'ambiguous exact',len(bad),'of',len(g),'max variants',max((len(x) for _,x in bad),default=1))
 if bad:print(' example',bad[0])
