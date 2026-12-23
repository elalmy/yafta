"""Arabic skeletons. Every glyph is a list of marker strokes; dots are components (see DOTTED)."""
from pen import *
X=140
def base(a,b): return line((a,J),(b,J))
def tooth(x,h=325,run=105,b=12): return curve((x-4,h,-84),(x-b,165),(x-run,J,180))
def stem(x,h=720,run=0):
    return curve((x-42,h,-82),(x-8,380),(x,J+(110 if run else 0),-92),*([(x-run,J,180)] if run else []))
def bowl(x,top=305,d=0): return curve((x-6,top,-80),(x-24,20),(x-205,-142-d,180),(x-362,10),(x-332,205,58))
def boat(x): return line((x,J))+curve((225,J,180),(72,185),(112,335,58))
def eye(x0,x1,h=362):
    w=x1-x0
    return curve((x0,J),(x0+w*.34,J+(h-J)*.66),(x0+w*.68,h,4),(x1,J+(h-J)*.52,-94),(x0+w*.70,J,180))+line((x0,J))
def mring(x,y=183): return ring(x,y,130,120,18)

g('alef-ar',235,stem(140),ax=105)
g('alef-ar.fina',240,curve((66,722,-82),(100,380),(108,205,-88),(212,J,0))+line((240+X,J)),r=1,ax=75)
g('alefShort-ar',235,curve((108,590,-82),(132,300),(140,J,-92)),ax=112)
g('alefShort-ar.fina',240,curve((76,592,-82),(100,340),(108,205,-88),(212,J,0))+line((240+X,J)),r=1,ax=82)
# beh
g('behDotless-ar',705,curve((590,325,-84),(578,165),(470,J,180))+boat(470),ax=340)
g('behDotless-ar.fina',705,tooth(590),boat(705+X),r=1,ax=335)
g('behDotless-ar.init',265,tooth(160,335)+line((-X,J)),l=1,ax=140)
g('behDotless-ar.medi',280,tooth(158,325),base(-X,280+X),r=1,l=1,ax=140)
# hah
def head(d=0): return curve((58+d,292,74),(182+d,408,2),(330+d,285),(462+d,J,-46))
g('hah-ar',555,curve((62,312,66),(180,420,2),(330,345),(478,212,-32)),curve((478,212,188),(200,120),(92,-55,-90),(275,-245,0),(452,-206,24)),ax=265)
g('hah-ar.fina',560,head(),base(462,560+X),curve((462,J,186),(200,-20),(95,-172,-90),(285,-332,0),(488,-284,26)),r=1,ax=262)
g('hah-ar.init',545,head(),base(-X,462),l=1,ax=262)
g('hah-ar.medi',530,head(),base(-X,530+X),r=1,l=1,ax=262)
# dal, reh, waw
g('dal-ar',430,curve((172,436,-42),(338,205,-92),(222,J,180))+line((62,J)),ax=190)
g('dal-ar.fina',440,curve((178,446,-72),(236,215),(372,J,-22)),base(66,440+X),r=1,ax=180)
g('reh-ar',335,curve((240,290,-78),(208,38),(98,-120),(2,-146,170)),ax=215)
g('reh-ar.fina',350,curve((240,285,-80),(208,38),(98,-120),(2,-146,170)),base(226,350+X),r=1,ax=215)
W=curve((378,222,-92),(318,-10),(180,-128),(48,-140,164))
g('waw-ar',455,ring(248,215,130,120,18),W,ax=245)
g('waw-ar.fina',465,ring(248,215,130,120,18),W,base(355,465+X),r=1,ax=245)
# seen
g('seen-ar',985,tooth(885,350,125),tooth(670,300,125),bowl(445),base(474,765),ax=640)
g('seen-ar.fina',1005,tooth(885,350,125),tooth(670,300,125),bowl(445),base(474,1005+X),r=1,ax=640)
g('seen-ar.init',750,tooth(645,350,125),tooth(430,298,125),tooth(215,330,125),base(-X,520),l=1,ax=420)
g('seen-ar.medi',755,tooth(640,345,125),tooth(425,298,125),tooth(210,330,125),base(-X,755+X),r=1,l=1,ax=415)
# sad
g('sad-ar',1000,eye(455,908),bowl(446,325),ax=690)
g('sad-ar.fina',1010,eye(455,908),bowl(446,325),base(700,1010+X),r=1,ax=690)
g('sad-ar.init',705,eye(178,614),tooth(150,335),base(-X,400),l=1,ax=420)
g('sad-ar.medi',715,eye(178,614),tooth(150,335),base(-X,715+X),r=1,l=1,ax=420)
# tah
g('tah-ar',660,eye(178,568),stem(175,735),base(82,400),ax=400)
g('tah-ar.fina',670,eye(178,568),stem(175,735),base(82,670+X),r=1,ax=400)
g('tah-ar.init',650,eye(168,558),stem(165,735),base(-X,400),l=1,ax=390)
g('tah-ar.medi',660,eye(168,558),stem(165,735),base(-X,660+X),r=1,l=1,ax=390)
# ain
A2=lambda y0:curve((480,y0-298,206),(285,y0-345,180),(92,y0-165,90))
g('ain-ar',540,curve((398,428,128),(262,492,182),(128,378,-88),(236,262,-6),(372,272,14)),curve((300,256,186),(92,-15,-90),(275,-245,0),(452,-206,24)),ax=255)
T=lambda x:(curve((x,J,136),(x-128,232),(x-122,338,72)),curve((x-122,338,6),(x,354,0),(x+128,336,-8)),curve((x+128,336,-104),(x+122,225),(x,J,226)))
g('ain-ar.fina',545,*T(262),base(262,545+X),curve((262,J,190),(92,-150,-90),(285,-332,0),(485,-284,26)),r=1,ax=262)
g('ain-ar.init',515,curve((398,366,128),(265,434,182),(118,310,-88),(222,170),(435,J,-10)),base(-X,435),l=1,ax=260)
g('ain-ar.medi',510,*T(255),base(-X,510+X),r=1,l=1,ax=255)
# feh, qaf
g('fehDotless-ar',765,ring(545,318,130,120,18),curve((674,324,-90),(520,J,180))+boat(520),ax=540)
g('fehDotless-ar.fina',765,ring(545,290,130,120,18),curve((674,296,-90),(540,J,180))+boat(540),base(540,765+X),r=1,ax=540)
g('fehDotless-ar.init',410,ring(200,290,130,120,18),curve((329,296,-90),(208,J,180))+line((-X,J)),l=1,ax=195)
g('fehDotless-ar.medi',435,ring(220,232,130,120,18),base(-X,435+X),r=1,l=1,ax=215)
Q=curve((519,306,-90),(478,10),(285,-148,180),(98,5),(126,205,58))
g('qafDotless-ar',610,ring(390,300,130,120,18),Q,ax=385)
g('qafDotless-ar.fina',630,ring(390,290,130,120,18),curve((519,296,-90),(478,10),(285,-148,180),(98,5),(126,205,58)),base(500,630+X),r=1,ax=385)
for f in('init','medi'): G['qafDotless-ar.'+f]=dict(G['fehDotless-ar.'+f])
# kaf
ks=curve((388,440,150),(300,452,190),(318,352),(368,268),(262,238,188))
g('kaf-ar',690,curve((545,745,-82),(585,380),(580,175),(470,J,180))+boat(470),ax=330)
g('kaf-ar.fina',705,curve((545,745,-82),(585,380),(580,175),(470,J,180))+boat(470),base(470,705+X),r=1,ax=330)
arm=lambda d=0,e=J:curve((438+d,722,210),(150+d,505,-88),(300+d,318),(398+d,185,-86),(290+d,e,180))
g('kaf-ar.init',480,arm()+line((-X,J)),l=1,ax=270)
g('kaf-ar.medi',500,curve((438,722,210),(148,500,-86),(290,290),(436,J,-48)),base(-X,500+X),r=1,l=1,ax=270)
g('keheh-ar',790,arm(290)+boat(520),ax=430)
g('keheh-ar.fina',800,curve((728,722,210),(438,500,-86),(580,290),(726,J,-48)),boat(800+X),r=1,ax=430)
for f in('init','medi'): G['keheh-ar.'+f]=dict(G['kaf-ar.'+f])
# lam
Lm=curve((408,745,-82),(446,330),(438,40),(240,-142,180),(84,10),(114,205,58))
g('lam-ar',540,Lm,ax=390)
g('lam-ar.fina',555,Lm,base(474,555+X),r=1,ax=390)
g('lam-ar.init',255,stem(155,745,115)+line((-X,J)),l=1,ax=125)
g('lam-ar.medi',265,stem(155,745,115),base(-X,265+X),r=1,l=1,ax=125)
# meem
tail=curve((222,J,180),(118,-40),(28,-262,226))
g('meem-ar',420,mring(228),tail,ax=225)
g('meem-ar.fina',440,mring(228),base(440+X,222),tail,r=1,ax=225)
g('meem-ar.init',390,mring(202),base(-X,196),l=1,ax=200)
g('meem-ar.medi',430,ring(215,108,130,120,18),base(-X,92),base(338,430+X),r=1,l=1,ax=215)
# noon
g('noonghunna-ar',535,bowl(450),ax=272)
g('noonghunna-ar.fina',555,bowl(450),base(474,555+X),r=1,ax=272)
for f in('init','medi'): G['noonghunna-ar.'+f]=dict(G['behDotless-ar.'+f])
# heh
H0=curve((178,438,-24),(352,225,-90),(215,J,180),(80,205,90),(178,438,52))
HF=(curve((318,425,-84),(336,240),(336,J,-90)),curve((318,425,192),(94,215,-90),(258,J,0)))
HI=(curve((132,520,-42),(330,432),(545,228,-92),(405,J,180)),curve((338,428,196),(96,240,-92),(250,J,0)),curve((338,428,-84),(342,250),(300,J,-108)))
g('heh-ar',435,H0,ax=195)
g('heh-ar.fina',465,*HF,base(258,465+X),r=1,ax=215)
g('heh-ar.init',620,*HI,base(-X,405),l=1,ax=330)
g('heh-ar.medi',480,ring(238,212,136,150,8),ring(238,-88,122,150,8),base(-X,480+X),r=1,l=1,ax=238)
G['hehgoal-ar']=dict(G['heh-ar']); G['hehgoal-ar.fina']=dict(G['heh-ar.fina'])
g('hehgoal-ar.init',290,tooth(185,350)+line((-X,J)),curve((168,-100,-60),(190,-165),(120,-235,215)),l=1,ax=160)
g('hehgoal-ar.medi',400,curve((400+X,J),(330,J,180),(262,-20),(196,-170,236)),curve((262,310,-120),(170,150),(60,J,180))+line((-X,J)),curve((262,310,-70),(300,170),(345,J,-60)),r=1,l=1,ax=240)
g('hehDoachashmee-ar',630,*HI,base(250,405),ax=330)
g('hehDoachashmee-ar.fina',650,*HI,base(250,650+X),r=1,ax=330)
g('hehDoachashmee-ar.init',620,*HI,base(-X,405),l=1,ax=330)
g('hehDoachashmee-ar.medi',650,*HI,base(-X,650+X),r=1,l=1,ax=330)
# yeh
g('alefMaksura-ar',610,curve((520,318,122),(420,384,182),(312,275,-88),(405,150),(488,15,-92),(275,-150,180),(94,-5),(120,180,60)),ax=300)
g('alefMaksura-ar.fina',590,curve((590+X,J),(450,J,180),(322,8,-88),(395,-70),(455,-140,-92),(262,-248,180),(88,-125),(108,22,62)),r=1,ax=300)
for f in('init','medi'): G['alefMaksura-ar.'+f]=dict(G['behDotless-ar.'+f])
g('yehbarree-ar',760,curve((440,418,128),(312,478,184),(190,365,-92),(170,220),(82,70,-96),(235,-60,0))+line((690,-60)),ax=310)
g('yehbarree-ar.fina',740,line((740+X,J),(500,J))+curve((500,J,180),(300,J-2,181),(84,-65,-90),(235,-190,0))+line((670,-190)),r=1,ax=340)
g('hamza-ar',400,curve((318,362,128),(212,412,182),(108,320,-88),(205,226,-8),(330,240,14)),curve((330,236,202),(76,128,196)),ax=205)
# lam-alef
LA=curve((552,735,-104),(425,480),(170,228,-116),(172,J,0),(470,J,0),(484,228,116),(228,480),(82,685,112))
g('lam_alef-ar',645,LA,ax=95)
g('lam_alef-ar.fina',650,LA,base(470,650+X),r=1,ax=95)
LS=curve((552,735,-104),(425,480),(170,228,-116),(172,J,0),(470,J,0),(484,228,116),(228,460),(118,575,116))
g('lam_alefShort-ar',645,LS,ax=115)
g('lam_alefShort-ar.fina',650,LS,base(470,650+X),r=1,ax=115)
g('kashida-ar',300,base(-X,300+X),r=1,l=1)

# ---- marks (thin pen) drawn around x=0, resting on y=0
def m(n,*st,pen=THIN): g(n,0,*st,pen=pen)
dot=lambda x,y:[(x,y)]
m('dotabove-ar',dot(0,57),pen=THICK)
m('twodotshorizontalabove-ar',dot(-69,48),dot(69,76),pen=THICK)
m('threedotsupabove-ar',dot(-70,48),dot(68,74),dot(-12,190),pen=THICK)
m('threedotsdownabove-ar',dot(-70,176),dot(68,202),dot(12,62),pen=THICK)
hz=lambda x=0,y=0:(curve((62+x,205+y,130),(8+x,228+y,184),(-52+x,176+y,-88),(4+x,124+y,-6),(66+x,132+y,14)),curve((62+x,130+y,200),(-74+x,58+y,198)))
m('hamzaabove-ar',*hz())
m('madda-ar',curve((-122,58,66),(-46,98),(46,56),(128,96,62)))
m('fatha-ar',line((-82,36),(82,86)))
m('fathatan-ar',line((-82,36),(82,86)),line((-82,136),(82,186)))
def dm(x=0,y=0): return (curve((40+x,178+y,-90),(2+x,128+y,180),(-36+x,176+y,90),(4+x,214+y,0),(40+x,172+y,-88),(-10+x,64+y),(-88+x,38+y,190)),)
m('damma-ar',*dm())
m('dammatan-ar',*dm(-104,0),*dm(116,0))
m('shadda-ar',curve((108,158,-88),(62,46,180),(8,96,88)),curve((8,118,-88),(-46,42,180),(-106,120,88)))
m('sukun-ar',ring(0,92,58,54))
m('alefabove-ar',curve((-8,196,-86),(4,36,-88)))
m('gafsarkashabove-ar',curve((165,175,206),(-150,40,204)),pen=MID)
m('tahabove-ar',curve((-52,38),(-10,106),(52,134,0),(92,86,-90),(40,38,180))+line((-84,38)),line((-62,248),(-54,40)))
m('noonghunnaabove-ar',curve((72,150,-90),(0,46,180),(-72,150,90)))
m('wasla-ar',curve((-108,42),(20,42,0),(70,96,90),(26,136,180),(-14,92,-90),(20,42,0))+line((112,42)))
BELOW={'dotbelow-ar':'dotabove-ar','twodotshorizontalbelow-ar':'twodotshorizontalabove-ar','threedotsdownbelow-ar':'threedotsdownabove-ar','hamzabelow-ar':'hamzaabove-ar','kasra-ar':'fatha-ar','kasratan-ar':'fathatan-ar','alefbelow-ar':'alefabove-ar'}
CENTER={'dotcenter-ar':'dotabove-ar','threedotsdowncenter-ar':'threedotsdownabove-ar'}
# precomposed mark stacks: lower + upper
STACK={'shaddaFatha-ar':('shadda-ar','fatha-ar'),'shaddaFathatan-ar':('shadda-ar','fathatan-ar'),'shaddaDamma-ar':('shadda-ar','damma-ar'),'shaddaDammatan-ar':('shadda-ar','dammatan-ar'),'shaddaAlefabove-ar':('shadda-ar','alefabove-ar'),
 'shaddaKasra-ar':('fatha-ar','shadda-ar'),'shaddaKasratan-ar':('fathatan-ar','shadda-ar'),
 'hamzaaboveFatha-ar':('hamzaabove-ar','fatha-ar'),'hamzaaboveFathatan-ar':('hamzaabove-ar','fathatan-ar'),'hamzaaboveDamma-ar':('hamzaabove-ar','damma-ar'),'hamzaaboveDammatan-ar':('hamzaabove-ar','dammatan-ar'),'hamzaaboveSukun-ar':('hamzaabove-ar','sukun-ar')}
STACKB={'hamzabelowKasra-ar':('hamzabelow-ar','kasra-ar'),'hamzabelowKasratan-ar':('hamzabelow-ar','kasratan-ar')}

# ---- dotted letters: base, component, side
A,B,C='above','below','center'
FORMS=('','.fina','.init','.medi')
DOTTED={}
def dd(n,b,mark,side,forms=FORMS,**kw):
    for f in forms: DOTTED[n+f]=(b+f,mark,side,kw)
R=('','.fina'); I=('.init','.medi')
dd('beh-ar','behDotless-ar','dotbelow-ar',B); dd('peh-ar','behDotless-ar','threedotsdownbelow-ar',B)
dd('teh-ar','behDotless-ar','twodotshorizontalabove-ar',A); dd('theh-ar','behDotless-ar','threedotsupabove-ar',A); dd('tteh-ar','behDotless-ar','tahabove-ar',A)
dd('jeem-ar','hah-ar','dotcenter-ar',C,R); dd('jeem-ar','hah-ar','dotbelow-ar',B,I)
dd('tcheh-ar','hah-ar','threedotsdowncenter-ar',C,R); dd('tcheh-ar','hah-ar','threedotsdownbelow-ar',B,I)
dd('khah-ar','hah-ar','dotabove-ar',A)
dd('thal-ar','dal-ar','dotabove-ar',A,R); dd('ddal-ar','dal-ar','tahabove-ar',A,R)
dd('zain-ar','reh-ar','dotabove-ar',A,R); dd('jeh-ar','reh-ar','threedotsupabove-ar',A,R); dd('rreh-ar','reh-ar','tahabove-ar',A,R)
dd('sheen-ar','seen-ar','threedotsupabove-ar',A); dd('dad-ar','sad-ar','dotabove-ar',A); dd('zah-ar','tah-ar','dotabove-ar',A); dd('ghain-ar','ain-ar','dotabove-ar',A)
dd('feh-ar','fehDotless-ar','dotabove-ar',A); dd('veh-ar','fehDotless-ar','threedotsupabove-ar',A); dd('qaf-ar','qafDotless-ar','twodotshorizontalabove-ar',A)
dd('noon-ar','noonghunna-ar','dotabove-ar','noon',R); dd('noon-ar','noonghunna-ar','dotabove-ar',A,I)
dd('tehMarbuta-ar','heh-ar','twodotshorizontalabove-ar',A,R)
dd('yeh-ar','alefMaksura-ar','twodotshorizontalbelow-ar',B); dd('yehHamzaabove-ar','alefMaksura-ar','hamzaabove-ar',A)
dd('yehFarsi-ar','alefMaksura-ar',None,None,R); dd('yehFarsi-ar','behDotless-ar','twodotshorizontalbelow-ar',B,I)
dd('wawHamzaabove-ar','waw-ar','hamzaabove-ar',A,R)
dd('gaf-ar','keheh-ar','gafsarkashabove-ar',A); dd('kehehThreedotsabove-ar','keheh-ar','threedotsupabove-ar',A)
for l,mk,s in(('Hamzaabove','hamzaabove-ar',A),('Hamzabelow','hamzabelow-ar',B),('Madda','madda-ar',A),('Wasla','wasla-ar',A)):
    dd('alef'+l+'-ar','alef-ar' if s==B else 'alefShort-ar',mk,s,R)
    for f in R: DOTTED['lam_alef'+l+'-ar'+f]=(('lam_alef-ar' if s==B else 'lam_alefShort-ar')+f,mk,s,{'ax':250} if s==B else {})
g('kafmark-ar',0,ks,pen=MID)
KAFS=('kaf-ar','kaf-ar.fina')

# ---- figures and punctuation
T0=600
g('zero-ar',245,[(122,290)],pen=nib(74,64))
g('one-ar',250,curve((78,612,-70),(126,390),(148,J,-90)))
g('two-ar',440,curve((78,612,-68),(128,390),(150,J,-90)),curve((84,600,-60),(222,436,0),(358,618,72)))
g('three-ar',620,curve((78,612,-68),(128,390),(150,J,-90)),curve((84,600,-58),(204,440,0),(312,585,78)),curve((312,585,-76),(424,440,0),(540,618,74)))
g('four-ar',440,curve((338,612,200),(125,498,-90),(282,368,-8)),curve((282,368,188),(92,208,-90),(215,70),(355,96,24)))
g('five-ar',510,curve((285,592,208),(95,270,-90),(245,J,0),(412,262,92),(285,592,150)))
g('six-ar',440,curve((78,612,-72),(180,505,0),(300,545,28)),curve((290,622,-78),(342,330),(354,J,-88)))
g('seven-ar',500,curve((72,612,-60),(195,330),(262,J,-80)),curve((428,622,-118),(318,330),(262,J,-100)))
g('eight-ar',500,curve((74,J-4,62),(195,340),(238,620,80)),curve((430,J,118),(312,340),(238,620,100)))
g('nine-ar',430,ring(212,452,130,152,8),curve((341,462,-90),(346,260),(358,J,-86)))
g('fourFarsi-ar',500,curve((78,612,-68),(128,390),(150,J,-90)),curve((418,590,150),(305,612,196),(236,498,-88),(318,408),(428,432,16)),curve((330,410,180),(126,400,182)))
g('fiveFarsi-ar',560,curve((280,600,212),(92,240,-90),(178,J,0),(280,170,66)),curve((280,600,-32),(468,240,-90),(382,J,180),(280,170,114)))
g('sixFarsi-ar',450,curve((362,590,140),(248,622,188),(112,480,-88),(232,372),(366,392,12)),curve((300,376,196),(180,250),(158,J,-90)))
g('fourFarsi-ar.urdu',470,curve((85,600,-66),(205,372,-20),(372,352,8)),curve((362,600,-100),(300,330),(118,J,214)))
g('sevenFarsi-ar.urdu',480,ring(178,498,112,112,12),curve((288,498,-90),(318,250),(386,J,-56)))
g('percent-ar',520,line((405,T0),(118,J)),[(128,500)],[(398,160)])
g('perthousand-ar',690,line((405,T0),(118,J)),[(128,500)],[(398,160)],[(560,160)])
g('decimalseparator-ar',250,curve((158,120,-84),(140,-20),(70,-88,214)))
g('thousandseparator-ar',220,line((150,690),(95,540)),pen=MID)
g('dateseparator-ar',360,curve((290,300,-110),(200,40),(40,-110,214)))
g('asterisk-ar',430,*[line((215-130*math.cos(a),420-130*math.sin(a)),(215+130*math.cos(a),420+130*math.sin(a))) for a in np.radians([30,90,150])],pen=MID)
g('comma-ar',260,curve((178,262,190),(92,160,-90),(160,75,20)))
g('semicolon-ar',265,curve((180,380,190),(92,285,-90),(160,205,20)),[(128,J)])
g('question-ar',430,curve((345,520,90),(205,655,180),(80,520,-90),(180,370),(232,232,-88)),[(232,J)])
g('fullstop-ar',330,line((75,J),(255,J)))

PO=curve((235,735,218),(98,300,-90),(235,-135,-38)); PC=curve((65,735,-38),(202,300,-90),(65,-135,218))
g('parenleft-ar',400,PO,(MID,[(238,300)]),(MID,[(300,300)]) ); g('parenright-ar',400,[(x+100,y) for x,y in PC],(MID,[(162,300)]),(MID,[(100,300)]))
g('dottedCircle',620,*[[(310+225*math.cos(t),290+225*math.sin(t))] for t in np.linspace(0,2*math.pi,12,endpoint=False)],pen=nib(34,30))
