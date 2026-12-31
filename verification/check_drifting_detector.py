"""Enumerate adaptive two-report drift with direct and parity circuits."""
from fractions import Fraction as Q
from itertools import product
z=Q(1,4)
def kernel(a,b):
    for x1,x2,flip,y in product([-1,1],repeat=4):
        source=(1+x1*z)*(1+x2*z)/4
        for j,sign in enumerate([x1,x1*x2]):
            prob=source*(1+y*(a+b*sign*flip))/8
            yield prob,j,flip,y
totals=[Q(0),Q(0)]
egain=Q(0)
for p,j,f,y in kernel(Q(1,5),Q(3,5)):
    # The second gain and offset depend on a previous public setting and report.
    b=Q(3,4) if y*f==1 else Q(1,3)
    a=Q((-1)**j,6)
    egain+=p*b
    for q,h,g,w in kernel(a,b):
        totals[h]+=p*q*2*g*w
assert totals==[egain*z,egain*z*z]
# A known current setting allows a physical offset that cancels the signal.
for v,flip,j in product([z,-z],[1,-1],[1,2]):
    b=Q(3,4)
    a=-b*flip*v**j
    assert abs(a)+b<=1
    prob=sum((1+x*v)*(1+y*v)*(1+a+b*flip*(x if j==1 else x*y))/8
             for x,y in product([-1,1],repeat=2))
    assert prob==Q(1,2)
print('gain',egain,'second scores',*totals)
