import json
from pathlib import Path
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
def opts(st):
 p,c=st;o=[]
 for ch in '01':
  n=[3,ib(ch)]
  for j in range(2,len(c)+1):n.append(inv(c[j-1],p[j-2],n[j-1]))
  if n[-1]==0:o.append((ch,(c,tuple(n))))
 return o
def fmt(x):return ''.join(map(str,x))
examples=[
('K9','010111101','10110111'),
('K27','011011011011011011110111101','101101'),
('K33','011101110101111011101110101111010','111101'),
]
for name,w,f in examples:
 print('\n',name,'root',w)
 st=replay(w)
 for t in range(len(f)+1):
  p,c=st
  print('t',t,'bit',f[t:t+1] or '-', 'p_trim',fmt(p).rstrip('0'),'c_trim',fmt(c).rstrip('0'),'zeros',len(c)-len(fmt(c).rstrip('0')))
  if t<len(f):
   q=opts(st);assert q and q[0][0]==f[t];st=q[0][1]
