"""Standard library. Compare direct payoffs with the expressions in section 4.1."""
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("Enable assertions")
def grid(*a):return [F(i,20) for i in a]
def outcomes(v,e,d,q):
    # Average the four possible pairs. A guess of zero is optimal without the missing bit.
    guess=sum(v*(missing==0) for own,missing in product((0,1), repeat=2))/4
    solo=max(guess,v-e)
    g=min(v/2,e)
    assert v-solo==g
    early=q*v+(1-q)*solo-d-solo
    late=q*v+(1-q)*guess-d-solo
    assert early==q*g-d and late==g-d-(1-q)*v/2
    assert early-late == (1-q)*max(0,v/2-e)
    assert late<=early
    return early,late
n=0
for vh,eh,dh,q in product(grid(10,20,40),grid(0,3,6,10,12,25),grid(1,4,8),grid(*range(21))):
    early,late=outcomes(vh,eh,dh,q)
    for va,ea,da,c in product(grid(10,20),grid(0,4,10,12),grid(1,4),grid(0,1,6)):
        base=max(va/2,va-ea)
        gain=va-da-c-base
        assert gain==min(va/2,ea)-da-c
        # H withholds if A sends unconditionally. A withholds after receipt if free to revoke.
        assert vh>vh-dh and va-c>va-da-c
        for margin in (early,late):
            # H declines ties, A declines ties. Only count strictly beneficial exchanges.
            offer=(gain if margin>0 else -c)>0
            assert offer==(margin>0 and gain>0)
        n+=1
print(n,"parameter combinations, both fallback regimes checked")
for e,q in [(12,18),(6,15)]:
    a,b=outcomes(*grid(20,e,4,q))
    print("e_H",F(e,20),"q",F(q,20),"H early",a,"H late",b)
assert outcomes(*grid(20,6,4,15))==(F(1,40),-F(1,40))
assert outcomes(*grid(20,12,4,18))==(F(1,4),F(1,4))
