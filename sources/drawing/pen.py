"""Pen model: Hobby splines for the stroke centrelines, an elliptical marker nib for the ink."""
import math, cmath, numpy as np
from shapely.geometry import Polygon, MultiPoint, box
from shapely.ops import unary_union
from shapely import affinity
# ---- Hobby spline (METAFONT) : knots (x,y[,dir_deg]) ----
def _seg(z0,z1,th,ph):
    s,c=math.sin,math.cos
    def f(a,b): return (2+math.sqrt(2)*(s(a)-s(b)/16)*(s(b)-s(a)/16)*(c(a)-c(b)))/(3*(1+(math.sqrt(5)-1)/2*c(a)+(3-math.sqrt(5))/2*c(b)))
    d=z1-z0
    return z0+cmath.exp(1j*th)*d*f(th,ph), z1-cmath.exp(-1j*ph)*d*f(ph,th)
def _w(a): return (a+math.pi)%(2*math.pi)-math.pi
def _chain(z,d0,d1):
    n=len(z)-1; D=[z[i+1]-z[i] for i in range(n)]; L=[abs(d) for d in D]
    psi=[0]*(n+1)
    for i in range(1,n): psi[i]=_w(cmath.phase(D[i])-cmath.phase(D[i-1]))
    A=np.zeros((n+1,n+1)); b=np.zeros(n+1)
    if d0 is None: A[0,0]=1;A[0,1]=1;b[0]=-psi[1]
    else: A[0,0]=1;b[0]=_w(d0-cmath.phase(D[0]))
    for i in range(1,n):
        A[i,i-1]=1/L[i-1];A[i,i]=2/L[i-1]+2/L[i];A[i,i+1]=1/L[i]
        b[i]=-2*psi[i]/L[i-1]-(psi[i+1]/L[i])
    if d1 is None: A[n,n]=1;A[n,n-1]=1
    else: A[n,n]=1;b[n]=_w(d1-cmath.phase(D[-1]))
    if d1 is None: b[n]=0
    t=np.linalg.solve(A,b) if n>1 or (d0 is not None or d1 is not None) else np.zeros(n+1)
    out=[]
    for i in range(n):
        ph=-psi[i+1]-t[i+1] if i+1<n else -t[n]
        out.append((z[i],*_seg(z[i],z[i+1],t[i],ph),z[i+1]))
    return out
def curve(*k):
    segs=[];cur=[k[0]]
    for p in k[1:]:
        cur.append(p)
        if len(p)>2 or p is k[-1]:
            z=[complex(*q[:2]) for q in cur]
            d=lambda q: math.radians(q[2]) if len(q)>2 else None
            segs+=_chain(z,d(cur[0]),d(cur[-1])); cur=[p]
    pts=[]
    for a,b,c,e in segs:
        for t in np.linspace(0,1,64):
            u=1-t; q=u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*e; pts.append((q.real,q.imag))
    return pts
def line(*p): return [tuple(q) for q in p]
def ring(cx,cy,rx,ry,rot=0):
    t=np.radians(np.linspace(0,360,121)); r=math.radians(rot)
    return [(cx+rx*math.cos(a)*math.cos(r)-ry*math.sin(a)*math.sin(r),cy+rx*math.cos(a)*math.sin(r)+ry*math.sin(a)*math.cos(r)) for a in t]

def nib(a,b,rot=28,n=120):
    e=Polygon([(a*math.cos(t),b*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)])
    return affinity.rotate(e,rot,origin=(0,0))
def ink(path,pen):
    c=np.array(pen.exterior.coords)
    if len(path)==1: return Polygon(c+path[0])
    return unary_union([MultiPoint(np.vstack([c+p,c+q])).convex_hull for p,q in zip(path,path[1:]) if p!=q])
THICK=nib(68,57); THIN=nib(39,33); MID=nib(50,43)
J=62      # centre of the joining stroke
G={}
OV=10     # joined letters overlap slightly so no seam shows
def g(n,adv,*st,dots=(),r=False,l=False,pen=None,top=None,bot=None,ax=None):
    G[n]=dict(adv=adv,st=st,dots=dots,r=r,l=l,pen=pen,top=top,bot=bot,ax=ax)
def shape(n):
    q=G[n]; pen=q['pen'] or THICK
    s=[ink(p[1],p[0]) if isinstance(p,tuple) else ink(p,pen) for p in q['st']]
    if not s: return Polygon()
    u=unary_union(s)
    if q['l']: u=u.difference(box(-900,-90,-OV,215))
    if q['r']: u=u.difference(box(q['adv']+OV,-90,3000,215))
    return u
