"""The test builds balanced reversible decision functions by explicit binomial counts and checks separation of the two detector response intervals."""
from math import comb, sqrt

def mean(k, z, threshold):
    result = 0.
    for j in range(k+1):
        x = (2*j-k)/k
        c = comb(k,j)
        votes = c if abs(x) >= threshold else c%2
        result += (votes if x > 0 else -votes)*((1+z)/2)**j*((1-z)/2)**(k-j)
    return result

b, k, t = .8, 201, .5
h = 4/sqrt(k)
assert abs(mean(k,0,t)) < 1e-10
low = max(mean(k,j/100,t) for j in range(-100,101) if j/100 <= t-h)
high = min(mean(k,j/100,t) for j in range(-100,101) if j/100 >= t+h)
assert 1-b+b*low < b*high-(1-b)
assert (2/3)*.5 <= 1-2/3
print("OK")
