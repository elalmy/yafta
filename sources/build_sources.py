#!/usr/bin/env python3
"""Draws every glyph with the marker pen and writes sources/Yafta-Regular.ufo."""
import sys,os,shutil,unicodedata,math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/drawing')
import arabic as AR, latin as LA
from pen import *; from fit import contours
from shapely.ops import unary_union
from shapely.affinity import translate
from ufoLib2 import Font
from ufoLib2.objects import Component,Anchor,Contour,Point
from glyphsLib.glyphdata import get_glyph
VERSION=(1,0)
URL="https://github.com/elalmy/yafta"
CORE=[l.strip() for f in('GF_Latin_Core','GF_Arabic_Core') for l in open(f'{H}/glyphsets/{f}.txt') if l.strip() and l[0]!='#']
CORE=list(dict.fromkeys(CORE))
EXTRA={'eng':0x14B,'Eng':0x14A,'Tbar':0x166,'tbar':0x167,'macronbelowcomb':0x331,'apostrophemod':0x2BC}   # beyond GF Core, used by language samples
f=Font(); geo={}; info={}         # geo: composite geometry for spacing; info: ax etc.
def cp(n):
    if n=='nbspace': return [0xA0]
    if n in EXTRA: return [EXTRA[n]]
    u=get_glyph(n).unicode; return [int(u,16)] if u and '.' not in n[1:] else []
def new(n,adv):
    if n in f: raise KeyError(n)
    G_=f.newGlyph(n); G_.width=adv; G_.unicodes=cp(n); return G_
def outline(n,shp,adv):
    gl=new(n,adv)
    for st,segs in contours(shp):
        c=Contour(); pts=[]
        for s in segs:
            if s[0]=='line': pts.append(Point(*s[1],type='line'))
            else: pts+= [Point(*s[1]),Point(*s[2]),Point(*s[3],type='curve')]
        if len(segs)>1: c.points=pts; gl.contours.append(c)
    geo[n]=shp; return gl
def comp(n,parts,adv):
    gl=new(n,adv); gs=[]
    for b,x,y in parts:
        x,y=int(round(x)),int(round(y)); gl.components.append(Component(b,(1,0,0,1,x,y))); gs.append(translate(geo[b],x,y))
    geo[n]=unary_union([s for s in gs if not s.is_empty]) if gs else Polygon(); return gl
SOLID={}
def solid(n,adv):            # overlapping parts become one clean outline
    SOLID[n]=f[n].components[0].baseGlyph; s=geo[n]; keep=list(f[n].anchors); del f[n]; outline(n,s,adv); f[n].anchors[:]=keep
def anc(n,name,x,y): f[n].anchors.append(Anchor(int(round(x)),int(round(y)),name))
def band(s,x0,x1):
    c=s.intersection(box(x0,-2000,x1,3000)); return c.bounds if not c.is_empty else s.bounds
hgt=lambda n:geo[n].bounds[3]
GAP=36
# ------------------------------------------------ Arabic
drawn=[n for n in G]
ar_names=set(n for n in drawn if n.split('.')[0].endswith('-ar'))|{'dottedCircle'}
for n in drawn:
    if n in ar_names: outline(n,shape(n),G[n]['adv'])
MARKS_T=['dotabove-ar','twodotshorizontalabove-ar','threedotsupabove-ar','threedotsdownabove-ar','hamzaabove-ar','madda-ar','fatha-ar','fathatan-ar','damma-ar','dammatan-ar','shadda-ar','sukun-ar','alefabove-ar','gafsarkashabove-ar','tahabove-ar','noonghunnaabove-ar','wasla-ar']
MARKS_B=[];MK=36
for n,b in AR.BELOW.items(): comp(n,[(b,0,-hgt(b))],0); MARKS_B.append(n)
for n,b in AR.CENTER.items(): comp(n,[(b,0,-hgt(b)/2)],0)
for n,(lo,up) in AR.STACK.items(): comp(n,[(lo,0,0),(up,0,hgt(lo)+MK)],0); MARKS_T.append(n)
for n,(up,lo) in AR.STACKB.items(): comp(n,[(up,0,0),(lo,0,geo[up].bounds[1]-MK)],0); MARKS_B.append(n)
for n in MARKS_T: anc(n,'_top',0,0); anc(n,'top',0,hgt(n)+MK)
for n in MARKS_B: anc(n,'_bottom',0,0); anc(n,'bottom',0,geo[n].bounds[1]-MK)
for n in AR.CENTER: anc(n,'_center',0,0)
if 'threedotsabove-ar' in CORE: comp('threedotsabove-ar',[('threedotsupabove-ar',0,0)],0); MARKS_T.append('threedotsabove-ar'); anc('threedotsabove-ar','_top',0,0); anc('threedotsabove-ar','top',0,hgt('threedotsabove-ar')+MK)
def axis(b): return G[b]['ax'] if G[b]['ax'] is not None else G[b]['adv']/2
info={n:axis(n) for n in ar_names if G[n]['adv']}
for n in('kaf-ar','kaf-ar.fina'):       # inner s-mark
    b=n.replace('kaf-ar','kafbody-ar')
    f.renameGlyph(n,b) if hasattr(f,'renameGlyph') else None
    f[b].unicodes=[]; geo[b]=geo.pop(n); comp(n,[(b,0,0),('kafmark-ar',0,0)],G[n]['adv']); info[n]=330
for n,(b,mk,side,kw) in AR.DOTTED.items():
    if mk is None: comp(n,[(b,0,0)],G[b]['adv']); info[n]=info[b]; continue
    ax=kw.get('ax',info[b]); s=geo[b]; w=geo[mk].bounds
    if side=='above':
        if mk=='gafsarkashabove-ar': pos=(ax+(18 if 'init' in b or 'medi' in b else 145),728-48)
        else: pos=(ax,band(s,ax-95,ax+95)[3]+GAP)
        if b.startswith('kaf') or b.startswith('keheh') and mk[0]=='t': pos=(ax+40,band(s,ax-80,ax+140)[3]+GAP)
    elif side=='below': pos=(ax,band(s,ax-110,ax+110)[1]-GAP)
    elif side=='center': pos=(312,-18 if b=='hah-ar' else -136)
    elif side=='noon': pos=(272,292-57)
    if mk=='threedotsdowncenter-ar':     # fits inside the bowl at reduced size
        gl=new(n,G[b]['adv']); gl.components+=[Component(b),Component(mk,(.74,0,0,.74,pos[0]+4,pos[1]))]
        geo[n]=unary_union([s,translate(affinity.scale(geo[mk],.74,.74,origin=(0,0)),pos[0]+4,pos[1])])
    else: comp(n,[(b,0,0),(mk,*pos)],G[b]['adv'])
    info[n]=ax if side!='center' else info[b]
for n,b in {'zeroFarsi-ar':'zero-ar','oneFarsi-ar':'one-ar','twoFarsi-ar':'two-ar','threeFarsi-ar':'three-ar','sevenFarsi-ar':'seven-ar','eightFarsi-ar':'eight-ar','nineFarsi-ar':'nine-ar'}.items(): comp(n,[(b,0,0)],G[b]['adv'])
letters=[n for n in info if n not in('dottedCircle',) and not n.startswith('kafbody')]
isdig=lambda n:any(k in n for k in('zero','one-','oneF','two-','twoF','three-','threeF','four','five','six','seven','eight','nine','percent','thousand','separator','asterisk','comma','semicolon','question','fullstop','paren'))
letters=[n for n in letters if not isdig(n) and n!='kashida-ar']
for n in letters+['kashida-ar']:
    ax=info.get(n,150); s=geo[n]
    if n.startswith('lam_alef'):
        for i,x in((1,530),(2,110)):
            b=band(s,x-80,x+80); anc(n,f'top_{i}',x,b[3]+GAP); anc(n,f'bottom_{i}',x-(60 if i==1 else -60),band(s,x-140,x+140)[1]-GAP)
        anc(n,'caret_1',310,0); continue
    t=band(s,ax-90,ax+90); q=n
    if q in AR.DOTTED: q=AR.DOTTED[q][0]
    if q in('behDotless-ar','behDotless-ar.fina','noonghunna-ar','noonghunna-ar.fina'): t=(t[0],t[1],t[2],max(t[3],s.bounds[3]))   # vowels clear both ends of the bowl
    dx,dy=(72,0) if q.startswith('tah-ar') else (-58,0) if n in('kaf-ar','kaf-ar.fina') else (30,45) if q=='heh-ar.init' else (0,0)
    anc(n,'top',ax+dx,t[3]+GAP+dy); anc(n,'bottom',ax,t[1]-GAP)
    if n in('hah-ar','hah-ar.fina'): anc(n,'center',312,-18 if n=='hah-ar' else -136)
anc('dottedCircle','top',310,290+225+30+GAP); anc('dottedCircle','bottom',310,290-255-GAP); anc('dottedCircle','center',310,290); anc('dottedCircle','cedilla',310,5); anc('dottedCircle','ogonek',310,18); anc('dottedCircle','topright',590,560)
# ------------------------------------------------ Latin
LT=['gravecomb','acutecomb','hungarumlautcomb','circumflexcomb','caroncomb','brevecomb','tildecomb','macroncomb','dotaccentcomb','dieresiscomb','ringcomb','commaturnedabovecomb']
for n in drawn:
    if n not in ar_names and n not in f: outline(n,shape(n),G[n]['adv'])
for n in LT: anc(n,'_top',0,0); anc(n,'top',0,hgt(n)+30)
anc('caroncomb.alt','_topright',0,0); anc('commaaccentcomb','_bottom',0,0); anc('macronbelowcomb','_bottom',0,0); anc('cedillacomb','_cedilla',0,0); anc('ogonekcomb','_ogonek',20,20)
TOPX=dict(b=105,d=375,h=105,k=108,l=106,idotless=107,jdotless=117,f=215,t=150,g=235,a=235,q=235,r=215,y=230,L=112,E=245,F=245,B=240,D=250,P=235,R=235,T=250,J=325)
for n in list('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghklmnopqrstuvwxyz')+['idotless','jdotless','AE','ae','OE','oe','Oslash','oslash']:
    b=geo[n].bounds; x=TOPX.get(n,(b[0]+b[2])/2); up=(n[0].isupper() or n in 'bdhklft'); 
    anc(n,'top',x,(712 if n[0].isupper() else (band(geo[n],x-60,x+60)[3] if n in 'bdhklft' else 485))+30)
    xb={'h':238,'k':240,'l':140,'r':105,'t':215,'g':225,'P':105,'F':105,'T':252,'Y':255}.get(n,(b[0]+b[2])/2)
    anc(n,'bottom',xb,band(geo[n],xb-50,xb+50)[1]-14); anc(n,'cedilla',xb,geo[n].bounds[1]+30 if n not in 'gjpqy' else b[1])
for n,x in dict(A=478,E=360,I=112,U=300,a=378,e=300,idotless=110,i=110,u=374,O=310,o=245).items():
    if n in f: anc(n,'ogonek',x,18)
for n,x,y in(('L',300,560),('l',235,560),('d',505,560),('t',275,560)): anc(n,'topright',x,y)
A=lambda n,k:next((a.x,a.y) for a in f[n].anchors if a.name==k)
COMB={0x300:'gravecomb',0x301:'acutecomb',0x302:'circumflexcomb',0x303:'tildecomb',0x304:'macroncomb',0x306:'brevecomb',0x307:'dotaccentcomb',0x308:'dieresiscomb',0x30A:'ringcomb',0x30B:'hungarumlautcomb',0x30C:'caroncomb',0x326:'commaaccentcomb',0x327:'cedillacomb',0x328:'ogonekcomb'}
name={chr(cp(n)[0]):n for n in f.keys() if f[n].unicodes}
def accent(n,b,m):
    adv=G[b]['adv']
    if m=='caroncomb' and b in('d','l','L','t'): m='caroncomb.alt'
    if b=='g' and m in('commaaccentcomb','cedillacomb'): m='commaturnedabovecomb'
    if m=='cedillacomb' and n.endswith('commaaccent'): m='commaaccentcomb'
    if b in('i','j') and m!='ogonekcomb': b+='dotless'
    k={'caroncomb.alt':'topright','commaaccentcomb':'bottom','cedillacomb':'cedilla','ogonekcomb':'ogonek'}.get(m,'top')
    x,y=A(b,k); mx,my=A(m,'_'+k)
    if m=='caroncomb.alt' and b!='L': adv+=80
    comp(n,[(b,0,0),(m,x-mx,y-my)],adv)
    if geo[b].intersection(translate(geo[m],int(round(x-mx)),int(round(y-my)))).area>0: solid(n,adv)
    for q in f[b].anchors:
        if q.name=='top' and k=='top': anc(n,'top',x,y+A(m,'top')[1])
        elif q.name in('top','bottom'): anc(n,q.name,q.x,q.y)
for n,b in(('i','idotless'),('j','jdotless')):
    x,y=A(b,'top'); comp(n,[(b,0,0),('dotaccentcomb',x,y)],G[b]['adv']); anc(n,'top',x,y+A('dotaccentcomb','top')[1]); G[n]=dict(G[b])
    if n=='i': anc('i','bottom',110,-10); anc('i','ogonek',110,18)
comp('idotaccent',[('i',0,0)],G['i']['adv'])
for n in CORE:
    if n in f: continue
    if n in LA.SP:
        m=LA.SP[n]; b=geo[m].bounds; w=b[2]-b[0]+80; dy={'cedilla':0,'ogonek':0}.get(n,515); comp(n,[(m,40-b[0],dy)],int(w)); continue
    u=cp(n); d=unicodedata.decomposition(chr(u[0])).split() if u else []
    if len(d)==2 and int(d[1],16) in COMB and int(d[0],16)<0x250: accent(n,chr(int(d[0],16)),COMB[int(d[1],16)])
for u_,n_ in((0x2028,'lineseparator'),(0x2029,'paragraphseparator')): new(n_,0).unicodes=[u_]; geo[n_]=Polygon()
for u_,n_ in((0x200C,'zwnj'),(0x200D,'zwj'),(0x200E,'lrm'),(0x200F,'rlm')): new(n_,0).unicodes=[u_]; geo[n_]=Polygon()
for n_,u_,pr in(('IJ',0x132,'IJ'),('ij',0x133,'ij')): comp(n_,[(pr[0],0,0),(pr[1],G[pr[0]]['adv'],0)],G[pr[0]]['adv']+G[pr[1]]['adv']); f[n_].unicodes=[u_]
for n_,u_,b_ in(('Tcedilla',0x162,'T'),('tcedilla',0x163,'t')): accent(n_,b_,'cedillacomb'); f[n_].unicodes=[u_]
new('space',240); new('nbspace',240)
comp('periodcentered.loclCAT',[('periodcentered',-40,25)],140); comp('periodcentered.loclCAT.case',[('periodcentered',-20,55)],180)
for n in('space','nbspace'): geo[n]=Polygon()
miss=[n for n in CORE if n not in f]; print('missing from GF Core sets:',miss)
# ------------------------------------------------ kerning from real distances between inks
simp={n:s.simplify(1.5) for n,s in geo.items()}
def need(left,right,goal,lo,hi,mn,mx):
    """kern so that the ink gap of left|right (visual order) lands on goal"""
    a=simp[left]; b=simp[right]; w=f[left].width
    d=a.distance(translate(b,w,0))
    if lo<=d<=hi: return 0
    x0,x1=mn,mx
    for _ in range(9):
        k=(x0+x1)/2
        if a.distance(translate(b,w+k,0))<goal: x0=k
        else: x1=k
    return (x0+x1)/2
def rnd(k): return int(round(k/5)*5)
groups={};kern={}
def side_group(names,pref):
    out={}
    for n in names: out.setdefault(names[n],[]).append(n)
    return out
def lbase(n):
    if n in SOLID: return SOLID[n]
    d=f[n].components
    return d[0].baseGlyph if d and n not in('i','j') else n
Lat=[n for n in CORE if n in f and f[n].unicodes and unicodedata.category(chr(f[n].unicodes[0]))[0]=='L' and f[n].unicodes[0]<0x250]
kl={}
for n in Lat: kl.setdefault({'idotless':'i','jdotless':'j'}.get(lbase(n),lbase(n)),[]).append(n)
SOLO=['period','comma','hyphen','quoteright','quoteleft','quotedblright','quotedblleft','slash','parenleft','parenright','question','exclam','colon','semicolon']
kl={**kl,**{s:[s] for s in SOLO}}
for k,v in kl.items():
    groups['public.kern1.'+k]=v; groups['public.kern2.'+k]=v
for a in kl:
    for b in kl:
        if a in SOLO and b in SOLO: continue
        k=rnd(need(a,b,56,26,72,-95,60))
        if abs(k)>=10: kern['public.kern1.'+a,'public.kern2.'+b]=k
# Arabic: first (logical, on the right) never joins forward; second starts a new letter block
def skel(n):
    c=f[n].components; b=c[0].baseGlyph if c else n
    ups=set()
    for q in c[1:]:
        ups.add('t' if q.transformation[5]>150 else 'b')
    return b+('.'+''.join(sorted(ups)) if ups else '')
isj=lambda n:G.get(lbase(n) if lbase(n) in G else n,G.get(n,{}))
def props(n):
    b=n
    while b not in G: b=f[b].components[0].baseGlyph
    if b.startswith('kafbody'): b=b.replace('kafbody','kaf')
    return G[b]
F1={};F2={}
for n in letters+['lam_alef-ar']*0:
    p=props(n)
    if not p['l'] and n.split('-')[0] in('alef','alefHamzaabove','alefHamzabelow','alefMadda','alefWasla','dal','thal','ddal','reh','zain','jeh','rreh','waw','wawHamzaabove','lam_alef','lam_alefHamzaabove','lam_alefHamzabelow','lam_alefMadda','lam_alefWasla','hamza','tehMarbuta'): F1.setdefault(skel(n),[]).append(n)
    if not p['r']: F2.setdefault(skel(n),[]).append(n)
F2['stop']=['period']; F2['comma-ar']=['comma-ar']
for k,v in F1.items(): groups['public.kern1.'+k.replace('.','_')]=v
for k,v in F2.items():
    g2='public.kern2.'+k.replace('.','_')
    if k!='stop': groups[g2]=v
for a,va in F1.items():
    for b,vb in F2.items():
        if b=='stop': continue
        goal=76 if a[:3] in('reh','waw') and b.startswith('alef') and 'Maksura' not in b else 58
        k=rnd(max(need(y,x,goal,goal-20,goal+16,-130,170) for x in va for y in vb))
        if abs(k)>=10: kern['public.kern1.'+a.replace('.','_'),'public.kern2.'+b.replace('.','_')]=k
f.groups.update(groups); f.kerning.update(kern); print('kerning pairs',len(kern))
# ------------------------------------------------ features
bases=lambda s:[n for n in f.keys() if n.endswith('-ar.'+s) and not n.startswith(('kafbody','lam_alef','alefShort'))]
def sub(tag,s):
    L=sorted(bases(s)); return f"feature {tag} {{\n"+''.join(f"  sub {n[:-5]} by {n};\n" for n in L)+f"}} {tag};\n"
LAL=[('',''),('Hamzaabove',)*2,('Hamzabelow',)*2,('Madda',)*2,('Wasla',)*2]
fea="languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem latn CAT;\nlanguagesystem latn TRK;\nlanguagesystem latn AZE;\nlanguagesystem latn CRT;\nlanguagesystem latn KAZ;\nlanguagesystem latn TAT;\nlanguagesystem arab dflt;\nlanguagesystem arab URD;\nlanguagesystem arab FAR;\n"
fea+="@TOPM=["+' '.join(LT)+"];\n"
fea+="feature ccmp {\n  lookup dotless { sub [i j]' @TOPM by [idotless jdotless]; sub [i j]' [commaaccentcomb cedillacomb ogonekcomb] @TOPM by [idotless jdotless]; } dotless;\n  lookup iog { sub iogonek by idotless ogonekcomb; } iog;\n  lookup iogctx { sub iogonek' lookup iog @TOPM; } iogctx;\n  lookup stacks {\n    lookupflag RightToLeft;\n"
for n,(lo,up) in {**AR.STACK,**AR.STACKB}.items():
    parts={'shaddaKasra-ar':('shadda-ar','kasra-ar'),'shaddaKasratan-ar':('shadda-ar','kasratan-ar')}.get(n,(lo,up))
    fea+=f"    sub {parts[0]} {parts[1]} by {n};\n    sub {parts[1]} {parts[0]} by {n};\n"
fea+="  } stacks;\n} ccmp;\n"
fea+="feature locl {\n"+"".join(f"  script latn; language {l};\n    sub i by idotaccent;\n" for l in("TRK","AZE","CRT","KAZ","TAT"))+"  script latn; language CAT;\n    sub l periodcentered' l by periodcentered.loclCAT;\n    sub L periodcentered' L by periodcentered.loclCAT.case;\n  script arab; language URD;\n    sub fourFarsi-ar by fourFarsi-ar.urdu;\n    sub sevenFarsi-ar by sevenFarsi-ar.urdu;\n} locl;\n"
fea+=sub('init','init')+sub('medi','medi')+sub('fina','fina')
fea+="feature rlig {\n  lookup lamalef {\n    lookupflag RightToLeft IgnoreMarks;\n"
for a,_ in LAL: fea+=f"    sub lam-ar.init alef{a}-ar.fina by lam_alef{a}-ar;\n    sub lam-ar.medi alef{a}-ar.fina by lam_alef{a}-ar.fina;\n"
fea+="  } lamalef;\n} rlig;\n"
f.features.text=fea
marks=set(MARKS_T+MARKS_B+list(AR.CENTER)+LT+['caroncomb.alt','commaaccentcomb','cedillacomb','ogonekcomb','macronbelowcomb'])
cat={n:'mark' for n in marks}; cat.update({n:'ligature' for n in f.keys() if n.startswith('lam_alef')}); cat.update({n:'base' for n in f.keys() if n not in cat and f[n].width})
f.lib['public.openTypeCategories']=cat
# ------------------------------------------------ order, names, metrics
order=['.notdef','space','nbspace']+[n for n in CORE if n in f and n not in('.notdef','space','nbspace')]; order+=sorted(n for n in f.keys() if n not in order)
f.lib['public.glyphOrder']=order
ps={}
for n in order:
    p=get_glyph(n).production_name if n not in('kafbody-ar','kafbody-ar.fina','kafmark-ar') else None
    ps[n]=p or n.replace('-ar','ar')
seen=set()
for n in order:
    if ps[n] in seen: ps[n]=n.replace('-ar','ar').replace('-','')
    seen.add(ps[n])
f.lib['public.postscriptNames']=ps
ys=[b.bounds for b in geo.values() if not b.is_empty]; top=max(b[3] for b in ys); bot=min(b[1] for b in ys); print('ink',bot,top)
i=f.info; i.familyName='Yafta'; i.styleName='Regular'; i.versionMajor,i.versionMinor=VERSION; i.unitsPerEm=1000
i.copyright=f'Copyright 2026 The Yafta Project Authors ({URL})'; i.openTypeNameDesigner='Ahmed Abdelhamed'; i.openTypeNameDesignerURL='https://ahmed-abdelhamed.com'; i.openTypeNameManufacturer='Ahmed Abdelhamed'; i.openTypeNameManufacturerURL='https://ahmed-abdelhamed.com'
i.openTypeNameLicense='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'; i.openTypeNameLicenseURL='https://openfontlicense.org'
i.ascender=1000; i.descender=-480; i.capHeight=712; i.xHeight=485; i.openTypeHheaAscender=i.openTypeOS2TypoAscender=1000; i.openTypeHheaDescender=i.openTypeOS2TypoDescender=-480; i.openTypeHheaLineGap=i.openTypeOS2TypoLineGap=0
i.openTypeOS2WinAscent=math.ceil(max(top,1000)); i.openTypeOS2WinDescent=math.ceil(max(-bot,480)); i.openTypeOS2Type=[]; i.openTypeOS2Selection=[7,8]; i.openTypeOS2WeightClass=400; i.openTypeOS2VendorID='NONE'
i.postscriptUnderlinePosition=-110; i.postscriptUnderlineThickness=100; i.italicAngle=0
i.openTypeOS2Panose=[2,0,5,3,0,0,0,0,0,0]
i.openTypeGaspRangeRecords=[{'rangeMaxPPEM':65535,'rangeGaspBehavior':[0,1,2,3]}]
out=H+'/Yafta-Regular.ufo'; shutil.rmtree(out,ignore_errors=True); f.save(out); print('glyphs',len(f))
