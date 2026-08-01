from itertools import product
from collections import defaultdict

def bits(z):return z>>1,z&1
def inv(C,R,O):
 c,d=bits(C);e,g=bits(R);u,v=bits(O);b=v^((e|g)&(c==d));a=u^((d|e)&(b==c));return(a<<1)|b
def ib(ch):return 1 if ch=='0' else 2
def replay(w):
 p=();c=(3,)
 for ch in w:
  n=[3,ib(ch)]
  for j in range(2,len(c)+1):n.append(inv(c[j-1],p[j-2],n[j-1]))
  p,c=c,tuple(n)
 return p,c
def step(st):
 p,c=st;o=[]
 for ch in '01':
  n=[3,ib(ch)]
  for j in range(2,len(c)+1):n.append(inv(c[j-1],p[j-2],n[j-1]))
  if n[-1]==0:o.append((ch,(c,tuple(n))))
 return o
def tail(w,B=12):
 st=replay(w);f=''
 for _ in range(B):
  o=step(st)
  if not o:return f
  assert len(o)==1
  ch,st=o[0];f+=ch
 return f
S=defaultdict(set);records=[]
for K in range(1,19):
 maxh=0
 for x in range(1<<K):
  w=f'{x:0{K}b}';f=tail(w)
  maxh=max(maxh,len(f))
  for m in range(1,len(f)+1):S[m].add(f[:m])
 print(K,'max',maxh)
for m in sorted(S):print(m,len(S[m]),sorted(S[m]) if len(S[m])<=32 else '')
