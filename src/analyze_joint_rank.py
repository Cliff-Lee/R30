from pathlib import Path
from collections import Counter, defaultdict
import json
BASE=Path('/mnt/data/p2_campaign1_window_grammar/data')

def bits(z):return z>>1,z&1
def code(a,b):return (a<<1)|b
def inv(C,R,O):
 c,d=bits(C);e,g=bits(R);u,v=bits(O)
 b=v^((e|g)&(c==d));a=u^((d|e)&(b==c));return code(a,b)
def ib(ch):return 1 if ch=='0' else 2

def replay(word):
 dm1=();d=(3,)
 for ch in word:
  new=[3,ib(ch)]
  for j in range(2,len(d)+1):new.append(inv(d[j-1],dm1[j-2],new[j-1]))
  dm1,d=d,tuple(new)
 return dm1,d

def step(state):
 dm1,d=state;n=len(d)-1
 vals=[]
 for bit,start in [('0',1),('1',2)]:
  new=[3,start]
  for j in range(2,n+2):new.append(inv(d[j-1],dm1[j-2],new[j-1]))
  if new[-1]==0:vals.append((bit,(d,tuple(new))))
 return vals
R={n:set((BASE/f'R{n}.txt').read_text().split()) for n in range(1,28) if (BASE/f'R{n}.txt').exists()}
W={d:set((BASE/f'W_d{d}_L10.txt').read_text().split()) for d in range(37) if (BASE/f'W_d{d}_L10.txt').exists()}
def rank10(u):
 if u not in W[0]:return 0
 for d in range(1,37):
  if u not in W[d]:return d
 return 37 # lower bound >36
out={}
for K in range(17,25):
 current=[]
 for w in R[K]:current.append((w,replay(w)))
 levels=[]
 for tail in range(0,10):
  rec=[]
  for w,st in current:
   u=w[-10:]
   rec.append({'word':w,'suffix10':u,'rank10':rank10(u),'age':len(w)-10,'slack_lb':rank10(u)-(len(w)-10)})
  levels.append(rec)
  nxt=[]
  for w,st in current:
   opts=step(st)
   for b,ns in opts:
    ww=w+b
    if len(ww) in R and ww in R[len(ww)]:nxt.append((ww,ns))
  if not nxt:break
  current=nxt
 out[K]=levels
 print(K,[len(x) for x in levels], 'minslacks',[min((r['slack_lb'] for r in x),default=None) for x in levels])
(BASE/'joint_rank_analysis.json').write_text(json.dumps(out))
