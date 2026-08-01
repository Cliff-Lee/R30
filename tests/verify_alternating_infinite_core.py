#!/usr/bin/env python3
from itertools import product

def r30(l,c,r): return l ^ (c | r)
def step_ring(w):
    n=len(w)
    return ''.join(str(r30(int(w[(i-1)%n]),int(w[i]),int(w[(i+1)%n]))) for i in range(n))
def bits(z): return ((z>>1)&1,z&1)
def code(a,b): return 2*a+b
def H(L,C,R):
    a,b=bits(L); c,d=bits(C); e,g=bits(R)
    return code(a ^ ((d|e)&(b==c)), b ^ ((e|g)&(c==d)))
def inv(C,R,O):
    c,d=bits(C); e,g=bits(R); u,v=bits(O)
    b=v ^ ((e|g)&(c==d))
    a=u ^ ((d|e)&(b==c))
    return code(a,b)
def block(row,j):
    n=len(row)
    return code(int(row[(2*j-1)%n]),int(row[(2*j)%n]))

rows=['1111101','0000001','1000011','0100110']
for i,row in enumerate(rows):
    assert step_ring(row)==rows[(i+1)%4]
# Macrotime rows under H are rows 0 and 2.
for t,row in enumerate((rows[0],rows[2])):
    assert block(row,0)==3
    expected=(rows[2],rows[0])[t]
    for j in range(7):
        assert H(block(row,j-1),block(row,j),block(row,j+1))==block(expected,j)
# Interface is 1,0,1,0,...
assert int(block(rows[0],1)!=0)==1
assert int(block(rows[2],1)!=0)==0
# The inverse fibre agrees with the ring's left side and is unique locally.
for phase,row in enumerate((rows[0],rows[2])):
    nextrow=(rows[2],rows[0])[phase]
    for j in range(1,15):
        # C_j is block -j; inverse reconstructs it from C_{j-1}, its right-time neighbour,
        # and the output at the next macrotime.
        C=block(row,-(j-1))
        R=block(row,-(j-2)) if j>=2 else block(row,1)
        O=block(nextrow,-(j-1))
        # Direct general inverse identity is checked instead of relying on orientation shorthand.
        L=block(row,-j)
        assert inv(C,R,H(L,C,R))==L
# Both phase rows have a spatially 7-periodic left block sequence with infinitely many nonzero blocks.
for row in (rows[0],rows[2]):
    seq=[block(row,-j) for j in range(1,15)]
    assert seq[:7]==seq[7:14]
    assert any(z!=0 for z in seq[:7])
    assert not all(z==0 for z in seq[7:14])
print('PASS: period-7 orbit gives both alternating infinite-rank phases; unique left completion is not eventually zero')
