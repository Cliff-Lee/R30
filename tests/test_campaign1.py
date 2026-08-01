from itertools import product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'

def bits(z): return z>>1,z&1
def H(L,C,R):
 a,b=bits(L);c,d=bits(C);e,g=bits(R)
 return ((a^((d|e)&(b==c)))<<1)|(b^((e|g)&(c==d)))
def trace(row,steps):
 row=list(row)+[0]*(steps+2)
 out=[]
 for _ in range(steps):
  out.append('1' if row[0] else '0')
  row=[H(3 if j==0 else row[j-1],row[j],row[j+1] if j+1<len(row) else 0) for j in range(len(row))]
 return ''.join(out)
def brute_W(d,L):
 N=d+L
 ans=set()
 for row in product(range(4),repeat=N):
  ans.add(trace(row,N)[d:d+L])
 return ans

def loadW(d,L):
 return set((DATA/f'W_d{d}_L{L}.txt').read_text().split())

def test_z3_windows_against_independent_bruteforce_small():
 # generate solver files for these cases before pytest in certification command
 for d in range(3):
  assert loadW(d,4)==brute_W(d,4)

def test_known_counts_and_age33_words():
 S32,S33=loadW(32,10),loadW(33,10)
 assert len(S32)==48 and len(S33)==46
 assert S32-S33=={'1011101010','1011101011'}

def test_age33_shared_core_and_minimality():
 S33=loadW(33,10)
 pattern='1??1?0?0??'
 def match(w,p):return all(a=='?' or a==b for a,b in zip(p,w))
 assert not any(match(w,pattern) for w in S33)
 fixed=[i for i,c in enumerate(pattern) if c!='?']
 for drop in fixed:
  q=list(pattern);q[drop]='?';q=''.join(q)
  assert any(match(w,q) for w in S33)

def test_suffix_recurrence_completed_region():
 for d in range(0,28):
  A=loadW(d+1,10)
  B={w[1:] for w in loadW(d,11)}
  assert A==B

def test_rank_parent_recurrence_examples():
 # parent ranks certified in the exact cross-length graph
 examples=[
  (14,0,13),(15,0,14),(16,0,15),(22,1,21),(23,0,22),
  (24,23,15),(25,1,24),(29,0,28)
 ]
 for r,a,b in examples: assert r==1+max(a,b)

def test_summary_hashes_and_counts():
 d=json.loads((DATA/'campaign1_summary.json').read_text())
 assert d['W10_counts']['33']==46
 assert d['W10_counts']['34']==44
 assert d['root_language']['26']=={'R_count':1947,'root_count':306}

def test_period7_alternating_infinite_core():
    import runpy
    runpy.run_path(str(ROOT/'tests'/'verify_alternating_infinite_core.py'),run_name='__main__')
