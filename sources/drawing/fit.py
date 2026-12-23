"""Turns the dense ink polygon into clean cubic contours with points at extrema."""
import numpy as np, math
from shapely.geometry.polygon import orient
def unit(v):
    n=math.hypot(*v); return np.array(v)/n if n else np.array([1.,0.])
def bez(c,t): t=t[:,None];u=1-t; return u**3*c[0]+3*u*u*t*c[1]+3*u*t*t*c[2]+t**3*c[3]
def fit(p,t0,t1,tol,depth=0):
    p=np.asarray(p,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; L=d[-1]
    if L<2 or len(p)<3: return [(p[0],p[0]+(p[-1]-p[0])/3,p[0]+(p[-1]-p[0])*2/3,p[-1])]
    q=np.linspace(0,L,max(12,int(L/4))); P=np.c_[np.interp(q,d,p[:,0]),np.interp(q,d,p[:,1])]; t=q/L; best=None
    for _ in range(14):
        u=1-t;b0,b1,b2,b3=u**3,3*u*u*t,3*u*t*t,t**3
        A1,A2=b1[:,None]*t0,b2[:,None]*t1; R=P-(b0+b1)[:,None]*P[0]-(b2+b3)[:,None]*P[-1]
        M=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]]);r=np.array([np.sum(A1*R),np.sum(A2*R)])
        try:a,b=np.linalg.solve(M,r)
        except np.linalg.LinAlgError:a=b=L/3
        if not(.02*L<a<1.2*L): a=L/3
        if not(.02*L<b<1.2*L): b=L/3
        c=np.array([P[0],P[0]+a*t0,P[-1]+b*t1,P[-1]]); B=bez(c,t); e=np.hypot(*(B-P).T); m=e.max()
        if best is None or m<best[0]: best=(m,c,int(e.argmax()))
        d1=3*(u*u)[:,None]*(c[1]-c[0])+6*(u*t)[:,None]*(c[2]-c[1])+3*(t*t)[:,None]*(c[3]-c[2])
        d2=6*u[:,None]*(c[2]-2*c[1]+c[0])+6*t[:,None]*(c[3]-2*c[2]+c[1])
        num=np.sum((B-P)*d1,1);den=np.sum(d1*d1,1)+np.sum((B-P)*d2,1); den[abs(den)<1e-9]=1e-9
        t=np.clip(t-num/den,0,1);t[0]=0;t[-1]=1
    if best[0]<=tol or depth>5: return [tuple(best[1])]
    k=min(max(best[2],3),len(P)-4); T=unit(P[min(k+2,len(P)-1)]-P[max(k-2,0)])
    return fit(P[:k+1],t0,-T,tol,depth+1)+fit(P[k:],T,t1,tol,depth+1)
def ringfit(co,tol):
    p=np.array(co[:-1]); keep=np.hypot(*(p-np.roll(p,1,0)).T)>.3; p=p[keep]; n=len(p)
    e=np.roll(p,-1,0)-p; el=np.hypot(*e.T); longe=el>38
    s=np.r_[0,np.cumsum(el)]; per=s[-1]; X=np.r_[p,p[:1]]
    at=lambda x:(lambda v:np.array([np.interp(v,s,X[:,0]),np.interp(v,s,X[:,1])]))(x%per)
    corner=np.zeros(n)
    for i in range(n):
        a=unit(p[i]-at(s[i]-5)); b=unit(at(s[i]+5)-p[i]); corner[i]=math.degrees(math.acos(max(-1,min(1,a@b))))
    C=set()
    for i in range(n):
        if corner[i]>27:
            near=[j for j in range(n) if min(abs(s[i]-s[j]),per-abs(s[i]-s[j]))<6]
            if corner[i]>=max(corner[j] for j in near) and not any(j in C for j in near): C.add(i)
    B={i:'c' for i in C}
    for i in range(n):
        if longe[i]: B.setdefault(i,'l'); B.setdefault((i+1)%n,'l')
    for i in range(n):          # axis extrema on the curved parts
        if i in B: continue
        for ax in(0,1):
            w=[at(s[i]+k)[ax]-p[i][ax] for k in(-9,-4,4,9)]
            if all(v<=1e-6 for v in w) or all(v>=-1e-6 for v in w):
                if not any(min(abs(s[i]-s[j]),per-abs(s[i]-s[j]))<12 for j in B): B[i]='xy'[1-ax]
    if not B: B[0]='c'
    ks=sorted(B); out=[]
    def tan(i,fwd):
        k=B[i]; j=i if fwd else (i-1)%n
        if longe[j]: return unit(e[j])*(1 if fwd else -1)
        if k=='l' and i not in C:
            o=(i-1)%n if fwd else i
            if longe[o]: return unit(e[o])*(1 if fwd else -1)
        if k in'xy':
            v=at(s[i]+4)-at(s[i]-4); v=np.array([np.sign(v[0]),0.]) if k=='x' else np.array([0.,np.sign(v[1])])
            return v if fwd else -v
        return unit(at(s[i]+(4 if fwd else -4))-p[i])
    for a,b in zip(ks,ks[1:]+ks[:1]):
        idx=[a]
        while idx[-1]!=b or len(idx)==1: idx.append((idx[-1]+1)%n)
        if len(idx)==2 and longe[a]: out.append(('line',p[b])); continue
        for c in fit(p[idx],tan(a,1),tan(b,0),tol): out.append(('curve',c[1],c[2],c[3]))
    m=[]                        # merge straight runs that continue in the same direction
    for q in out:
        if q[0]=='line' and m and m[-1][0]=='line':
            a=m[-2][-1] if len(m)>1 else p[ks[0]]; u=unit(np.array(m[-1][-1])-a); v=unit(np.array(q[-1])-m[-1][-1])
            if u@v>.9995: m[-1]=q; continue
        m.append(q)
    return p[ks[0]],m
def contours(geo,tol=.8):
    R=lambda v:(int(round(v[0])),int(round(v[1])))
    res=[]
    for poly in getattr(geo,'geoms',[geo]):
        poly=poly.simplify(.008)
        if poly.is_empty or poly.area<60: continue
        poly=orient(poly,1)
        for r in[poly.exterior,*poly.interiors]:
            co=list(r.coords)
            if abs(__import__('shapely').Polygon(co).area)<90: continue
            st,seg=ringfit(co,tol); cur=R(st); o=[]
            for q in seg:
                q=(q[0],)+tuple(R(v) for v in q[1:])
                if q[-1]==cur: continue
                if q[0]=='curve' and (q[1]==cur and q[2]==q[3]): q=('line',q[3])
                o.append(q); cur=q[-1]
            res.append((R(st),o))
    return res
