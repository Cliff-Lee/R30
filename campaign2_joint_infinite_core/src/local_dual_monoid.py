from itertools import product

def bits(z):return z>>1,z&1
def H(L,C,R):
 a,b=bits(L);c,d=bits(C);e,g=bits(R)
 return ((a^((d|e)&(b==c)))<<1)|(b^((e|g)&(c==d)))
def Lam(C,R,O):
 c,d=bits(C);e,g=bits(R);u,v=bits(O)
 b=v^((e|g)&(c==d));a=u^((d|e)&(b==c));return(a<<1)|b
def code(f):return ''.join(map(str,f))
def comp(f,g):return tuple(f[g[x]] for x in range(4)) # f after g
T={(L,C):tuple(H(L,C,R) for R in range(4)) for L in range(4) for C in range(4)}
P={(C,R):tuple(Lam(C,R,O) for O in range(4)) for C in range(4) for R in range(4)}
print('Right local transformations')
for k,v in T.items():print(k,code(v))
print('\nLeft local permutations')
for k,v in P.items():print(k,code(v))
print('unique T',sorted({code(x) for x in T.values()}))
print('unique P',sorted({code(x) for x in P.values()}))
# closure
M={tuple(range(4))};changed=True
gens=set(T.values())
while changed:
 changed=False
 for a in list(M|gens):
  for b in list(M|gens):
   c=comp(a,b)
   if c not in M:M.add(c);changed=True
print('T monoid',len(M),sorted(map(code,M)))
G={tuple(range(4))};gensP=set(P.values());changed=True
while changed:
 changed=False
 for a in list(G|gensP):
  for b in list(G|gensP):
   c=comp(a,b)
   if c not in G:G.add(c);changed=True
print('P group',len(G),sorted(map(code,G)))
# relation summaries
print('\nDual relation rows: for C,R,O -> L and T(L,C)(R)=O checks')
for C in range(4):
 for R in range(4):
  p=P[C,R]
  assert all(T[p[O],C][R]==O for O in range(4))
print('all dual identities hold')
