"""Independent exact certificate for the 12-vertex zero Big Peg family.
Python 3 standard library only. Integers are unbounded. All polynomial signs
are eventual signs at t -> 0+. Square systems use supporting-line equations
in the variables (q0.x,q0.y,side.x,side.y), not the older edge-parameter system.
"""
from itertools import product, combinations, permutations
from functools import lru_cache
from fractions import Fraction

A=((0,0),(0,4),(-8,4),(-8,0),(0,0),(-4,0),(-4,-4),(0,-4),(0,0),(0,-8),(4,-8),(4,0))
B=((13,0),(0,0),(0,-15),(-8,0),(-36,13),(0,0),(0,0),(-2,0),(0,-14),(1,0),(0,0),(0,0))
N=len(A)
Z=(0,);ONE=(1,)
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return tuple(a)
def add(a,b):return trim((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b))))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return trim(out)
def summ(xs):
    ans=Z
    for x in xs:ans=add(ans,x)
    return ans
def order(a):return next((i for i,x in enumerate(a) if x),float('inf'))
def sign(a):
    for x in a:
        if x:return 1 if x>0 else -1
    return 0
def vvsub(a,b):return tuple(sub(x,y) for x,y in zip(a,b))
def vvadd(a,b):return tuple(add(x,y) for x,y in zip(a,b))
def cross(a,b):return sub(mul(a[0],b[1]),mul(a[1],b[0]))
def dot(a,b):return summ(mul(x,y) for x,y in zip(a,b))
@lru_cache(None)
def perms(r):return [(p,(-1)**sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))) for p in permutations(range(r))]
def det(M):
    r=len(M);ans=Z
    for p,s in perms(r):
        z=ONE if s==1 else (-1,)
        for i,j in enumerate(p):
            z=mul(z,M[i][j])
            if z==Z:break
        ans=add(ans,z)
    return ans

def cramer(M,b,den):
    return tuple(det(tuple(tuple(b[i] if j==k else M[i][j] for j in range(4)) for i in range(4))) for k in range(4))

P=tuple(tuple(trim((a,b)) for a,b in zip(x,y)) for x,y in zip(A,B));D=tuple(vvsub(P[(i+1)%N],P[i]) for i in range(N))
# q_j = L_j * (x,y,a,b). Rows below are constant integer matrices.
L=(((1,0,0,0),(0,1,0,0)),((1,0,1,0),(0,1,0,1)),((1,0,1,-1),(0,1,1,1)),((1,0,0,-1),(0,1,1,0)))
def lc(x,y,j):
    return tuple(add(mul(x,(L[j][0][k],)),mul(y,(L[j][1][k],))) for k in range(4))
def coords(num,j):return tuple(summ(mul((v,),q) for v,q in zip(row,num)) for row in L[j])

def verify_solution(es,num,den):
    # u_j = dot(D_j,q_j-P_j)/dot(D_j,D_j). Compare exactly to 0 and 1.
    for j,e in enumerate(es):
        dif=vvsub(coords(num,j),tuple(mul(x,den) for x in P[e]))
        if cross(D[e],dif)!=Z:return False
        un=dot(D[e],dif);ud=mul(dot(D[e],D[e]),den)
        if sign(un)*sign(ud)<0 or sign(sub(ud,un))*sign(ud)<0:return False
    return True

def equations(es):
    M=tuple(lc(neg(D[e][1]),D[e][0],j) for j,e in enumerate(es))
    rhs=tuple(cross(D[e],P[e]) for e in es)
    return M,rhs

def singular_extremes(es,M,h):
    # The feasible square set is bounded, so at an extreme point there
    # exist enough independent active endpoint constraints to get rank 4.
    # First find a maximal independent subset of the four line equations.
    rows=None
    for r in range(3,0,-1):
        for ids in combinations(range(4),r):
            if any(det(tuple(tuple(M[i][j] for j in cols) for i in ids))!=Z for cols in combinations(range(4),r)):
                rows=ids;break
        if rows is not None:break
    if rows is None:rows=()
    r=len(rows);seen=set()
    for ids in combinations(range(4),4-r):
        for bits in product((0,1),repeat=4-r):
            extra=tuple(lc(*D[es[j]],j) for j in ids)
            rhs=tuple(dot(D[es[j]],P[es[j]] if b==0 else vvadd(P[es[j]],D[es[j]])) for j,b in zip(ids,bits))
            m=tuple(M[i] for i in rows)+extra;hh=tuple(h[i] for i in rows)+rhs
            den=det(m)
            if den==Z:continue
            num=cramer(m,hh,den)
            if not verify_solution(es,num,den):continue
            # No need to deduplicate the feasible extreme points for the
            # upper bound, but distinct rational representations can occur.
            yield num,den

def check_squares():
    total=rank4=singular=large=feasible=0;nonzero=[]
    for es in product(range(N),repeat=4):
        if es!=min(es[k:]+es[:k] for k in range(4)) or max(es.count(e) for e in set(es))>2:continue
        total+=1;M,h=equations(es);den=det(M)
        if den!=Z:
            rank4+=1;num=cramer(M,h,den)
            solutions=((num,den),) if verify_solution(es,num,den) else ()
        else:
            singular+=1;solutions=singular_extremes(es,M,h)
        for num,d in solutions:
            feasible+=1
            k=min(order(num[2]),order(num[3]));m=order(d)
            if k==float('inf'):continue
            assert k>=m
            if k==m:large+=1
            lead=tuple(Fraction(a[k] if k<len(a) else 0,d[m]) for a in num[2:])
            nonzero.append((tuple(e+1 for e in es),k-m,lead))
    print('Assignments:',total,'nonsingular:',rank4,'singular:',singular)
    print('Feasible solutions/extreme-point tests:',feasible,'positive-limit squares:',large)
    print('Nonzero square solutions:',nonzero)
    assert total==5082 and rank4==5044 and singular==38 and large==0
    assert nonzero==[((1,5,8,12),1,(Fraction(-691,2),Fraction(-665,2)))]

def check_simple():
    for i in range(N):
        assert dot(D[i],D[i])!=Z
        assert cross(D[i-1],D[i])!=Z # 12 genuine corners eventually
    pairs=0
    for i,j in combinations(range(N),2):
        if (j-i)%N in (1,N-1):continue
        pairs+=1;a,b=P[i],P[(i+1)%N];c,d=P[j],P[(j+1)%N]
        z=(sign(cross(vvsub(b,a),vvsub(c,a))),sign(cross(vvsub(b,a),vvsub(d,a))),sign(cross(vvsub(d,c),vvsub(a,c))),sign(cross(vvsub(d,c),vvsub(b,c))))
        assert z[0]*z[1]>0 or z[2]*z[3]>0 or any(abs(sum(sign(sub(p[k],q[k])) for p in (a,b) for q in (c,d)))==4 for k in (0,1)),(i,j,z)
    print('Simple polygon, genuine corners:',N,'nonadjacent pairs:',pairs)

def check_disk():
    # Exact distance >=2 from (2,-2) to every limiting edge; winding +1.
    O=(2,-2);wind=0
    for a,b in zip(A,A[1:]+A[:1]):
        a=(a[0]-O[0],a[1]-O[1]);b=(b[0]-O[0],b[1]-O[1]);d=(b[0]-a[0],b[1]-a[1]);dd=sum(x*x for x in d);ad=sum(x*y for x,y in zip(a,d));aa=sum(x*x for x in a)
        if dd==0 or ad>=0:assert aa>=4
        elif ad<=-dd:assert sum(x*x for x in b)>=4
        else:assert aa*dd-ad*ad>=4*dd
        c=a[0]*b[1]-a[1]*b[0]
        if a[1]<=0<b[1] and c>0:wind+=1
        elif b[1]<=0<a[1] and c<0:wind-=1
    assert wind==1
    print('Limiting distance >= 2, winding number +1; eventual fixed disk of radius 8/5.')
if __name__=='__main__':
    check_simple();check_disk();check_squares();print('CERTIFICATE PASSED')
