"""New in 1.015: the rest of Google's Latin Core. b=0 Light, b=1 Bold, point for point the same.
MARKS: accents, centred on x=0. LETTERS and SIGNS: shapes of their own. The rest is composed in build_family.compose."""
from light_master import Pen
from symbols import ring,hole
V=lambda b,l,B:B if b else l
PAIR=None                      # build_family.pair, set there
def poly(*cs): return [[('moveTo',[c[0]])]+[('lineTo',[q]) for q in c[1:]] for c in cs]
def move(d,dx=0,dy=0,sx=1,sy=1): return [[(v,[(x*sx+dx,y*sy+dy) for x,y in a]) for v,a in c] for c in d]
def back(c):
    "the same path, walked the other way"
    P=[a[-1] for v,a in c]; out=[('moveTo',[P[-1]])]
    for i in range(len(c)-1,0,-1): v,a=c[i]; out.append((v,[a[1],a[0],P[i-1]] if v=='curveTo' else [P[i-1]]))
    return out
def ext(d): q=[z for c in d for v,a in c for z in a]; return min(x for x,_ in q),min(y for _,y in q),max(x for x,_ in q),max(y for _,y in q)
def turn(d): x0,_,x1,_=ext(d); return [[(v,[(x0+x1-x,700-y) for x,y in a]) for v,a in c] for c in d]
def mirror(d): x0,_,x1,_=ext(d); return [back([(v,[(x0+x1-x,y) for x,y in a]) for v,a in c]) for c in d]
def splice(d,sel,path):
    "put path into the straight side that sel(p,q) picks, so bar and letter are one outline. path runs left to right or bottom to top"
    out=[]; n=0
    for c in d:
        c=list(c); s=c[0][1][0]
        if c[-1][1][-1]!=s: c.append(('lineTo',[s]))
        r=[c[0]]; p=s
        for v,a in c[1:]:
            q=a[-1]
            if v=='lineTo' and sel(p,q):
                h=abs(p[1]-q[1])<1; w=path if (q[0]>p[0] if h else q[1]>p[1]) else back(path); r+=[('lineTo',w[0][1])]+w[1:]; n+=1
            r.append((v,a)); p=q
        if r[-1]==('lineTo',[s]): r.pop()
        out.append(r)
    assert n==1,('splice',n); return out
foot=lambda x:lambda p,q:abs(p[1]-q[1])<1 and max(p[1],q[1])<6 and min(p[0],q[0])<=x<=max(p[0],q[0])
def wall(X,y): return lambda p,q:abs(p[0]-q[0])<1.5 and abs(p[0]-X)<2 and min(p[1],q[1])<=y<=max(p[1],q[1])
# --- accents ---
Y0=735
def dot(b): W,H,R=V(b,(90,82,21),(130,104,29)); g=Pen(); ring(g,-W/2,W/2,Y0,Y0+H,R); return g.d
def dieresis(b):
    W,H,R,G=V(b,(84,84,21,50),(112,108,29,44)); g=Pen()
    for x in(-G/2-W,G/2): ring(g,x,x+W,Y0,Y0+H,R)
    return g.d
def ringabove(b): w,h,s,t,R,r=V(b,(152,142,46,42,46,20),(186,168,60,54,56,22)); g=Pen(); ring(g,-w/2,w/2,Y0,Y0+h,R); hole(g,-w/2+s,w/2-s,Y0+t,Y0+h-t,r); return g.d
def caron(b): w,t,f,H,k=V(b,(118,64,28,98,46),(136,84,36,103,56)); return poly([(-f,Y0),(f,Y0),(w,Y0+H),(w-t,Y0+H),(0,Y0+k),(t-w,Y0+H),(-w,Y0+H)])
def macron(b): w,h=V(b,(118,62),(131,86)); return poly([(-w,Y0),(w,Y0),(w,Y0+h),(-w,Y0+h)])
def hungarumlaut(b):
    a=PAIR('acutecomb')[b]; k,d=V(b,(.8,52),(.78,62)); return move(a,-d,0,k)+move(a,d,0,k)
def commaaccent(b): c=PAIR('comma')[b]; k=V(b,.86,.72); e=ext(c); return move(c,-k*(e[0]+e[2])/2,-42-k*e[3],k,k)
def _ced(b,y=0):
    t,g,h,s,w,D,r=V(b,(48,30,42,48,62,150,26),(72,26,50,66,86,162,34)); p=Pen(); p.m(-t/2,y); p.l((-t/2,-g-h),(w-s,-g-h),(w-s,h-D),(-w,h-D),(-w,-D),(w-r,-D)); p.q(w,r-D,True); p.l((w,-g-r)); p.q(w-r,-g,False); p.l((t/2,-g),(t/2,y)); return p.d[0]
def _ogo(b,y=0):
    s,w,h,D,r=V(b,(56,112,46,132,30),(80,150,56,146,40)); p=Pen(); p.m(-w,y); p.l((-w,r-D)); p.q(r-w,-D,False); p.l((0,-D),(0,h-D),(s-w,h-D),(s-w,y)); return p.d[0]
def cedilla(b): return [_ced(b)]
def ogonek(b): w=V(b,112,150); return move([_ogo(b)],w/2)
MARKS=dict(dieresiscomb=dieresis,ringcomb=ringabove,caroncomb=caron,macroncomb=macron,dotaccentcomb=dot,hungarumlautcomb=hungarumlaut,commaaccentcomb=commaaccent,cedillacomb=cedilla,ogonekcomb=ogonek)
def horn(b): q=PAIR('quoteright')[b]; k=V(b,.86,.8); e=ext(q); return move(q,V(b,120,170)-k*e[0],716-k*700,k,k)      # only seen with a letter that has no form with a horn
MARKS['horncomb']=horn
COMB={0x308:'dieresis',0x30A:'ring',0x30C:'caron',0x304:'macron',0x307:'dotaccent',0x30B:'hungarumlaut',0x326:'commaaccent',0x327:'cedilla',0x328:'ogonek'}
UPPER='ÄÅÇËÎÏÑÖÛÜŸĀĄĆĊČĎĒĖĘĚĞĠĢĪĮİĶĹĻĽŃŅŇŐŔŘŚŞŠŤŪŮŰŲŴŶŹŻŽȘȚẀẂẄŌŖ'
def attach(m,ch,d,b):
    "cedilla and ogonek grow out of the foot of the letter"
    if m=='cedilla':
        fx=max(((min(p,q),max(p,q)) for p,q in _feet(d)),key=lambda z:z[1]-z[0]); x=(fx[0]+fx[1])/2; y=_y(d,x); return splice(d,foot(x),move([_ced(b,y)],x)[0])
    f=max(_feet(d),key=lambda z:max(z)); x=max(f)-V(b,2,2); w=V(b,112,150)
    if ch in 'IĮ': x=(f[0]+f[1])/2+w*.62
    if ch in 'EĘ': x-=V(b,20,28)
    y=_y(d,x-w/2); return splice(d,foot(x-w/2),move([_ogo(b,y)],x)[0])
def _segs(d):
    for c in d:
        p=c[0][1][0]; s=p
        for v,a in c[1:]+[('lineTo',[s])]:
            if v=='lineTo' and abs(p[1]-a[-1][1])<1 and p[1]<6 and p!=a[-1]: yield p,a[-1]
            p=a[-1]
def _feet(d): return [(p[0],q[0]) for p,q in _segs(d)]
def _y(d,x): return next(p[1] for p,q in _segs(d) if min(p[0],q[0])<=x<=max(p[0],q[0]))
def lcaron(b,l):
    "beside the stem of L, at the top: an upright wedge, not an apostrophe, so L'A and ĽA stay apart"
    w,h,p,q=V(b,(62,164,12,30),(94,176,18,46)); x=ext(l)[0]+V(b,142,194); return poly([(x,700),(x+p,700-h),(x+p+q,700-h),(x+w,700)])
# --- letters ---
W_=lambda b:V(b,80,136); H_=lambda b:V(b,75,127); RS=lambda b:V(b,(64,21),(70,23)); IR=lambda b:V(b,29,34)
def AE(b,_=None):
    if b: X,r,h=262,136,127; o=[(17,0),(189,0),(180,46),(184,102),(X,102),(X,46),(X-15,0)]; d=X-70; ends=(158,655),(155,700); ho=[(194,252),(236,540),(X,540),(X,252)]; E=[(350,0),(350,152),(322,129),(206,129),(206,275),(283,275),(306,259),(306,441),(283,425),(206,425),(206,570),(322,570),(350,547),(350,700)]; low=(38,46)
    else: X=240; o=[(0,0),(108.4,0),(98.6,46),(122,164),(X,164),(X,46),(X-14,0)]; d=X; ends=(150,654),(147,700); ho=[(143,239),(214,560),(X,560),(X,239)]; E=[(258,0),(258,101),(234,75),(80,75),(80,312.5),(194,312.5),(212,300.5),(212,399.5),(194,387.5),(80,387.5),(80,625),(234,625),(258,599),(258,700)]; low=(14.6,46)
    return arms("AE",poly(o+[(x+d,y) for x,y in E]+[ends[1],ends[0],low],ho),b)
def _arms(b,X):
    s=W_(b); h=H_(b); E=[(350,0),(350,152),(322,129),(206,129),(206,275),(283,275),(306,259),(306,441),(283,425),(206,425),(206,570),(322,570),(350,547),(350,700)] if b else [(258,0),(258,101),(234,75),(80,75),(80,312.5),(194,312.5),(212,300.5),(212,399.5),(194,387.5),(80,387.5),(80,625),(234,625),(258,599),(258,700)]
    return [(x-V(b,0,70)+X,y) for x,y in E]
def OE(b,_=None):
    s,h=W_(b),H_(b); R,S=RS(b); X=s+V(b,128,80); r=IR(b); g=Pen(); g.m(0,S+R); g.q(R,S,False); g.q(R+S,0,False); g.l(*_arms(b,X)); g.l((R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); hole(g,s,X,h,700-h,r); return g.d
def Oslash(b,_=None):
    O=PAIR('O')[b]; x0,_,x1,_=ext(O[:1]); w=x1-x0; m=V(b,1.3,1.1); T=V(b,97,125); n=V(b,34,36); cx=(x0+x1)/2; y=lambda x:350+m*(x-cx); s,h=W_(b),H_(b); s=V(b,80,135); r=IR(b)
    d=splice(O[:1],wall(x0,y(x0)),poly([(x0,y(x0)-T/2),(x0-n,y(x0-n)-T/2),(x0-n,y(x0-n)+T/2),(x0,y(x0)+T/2)])[0])
    d=splice(d,wall(x1,y(x1)),poly([(x1,y(x1)-T/2),(x1+n,y(x1+n)-T/2),(x1+n,y(x1+n)+T/2),(x1,y(x1)+T/2)])[0])
    a,z=x0+s,x1-s; g=Pen(); t,u=700-h,h
    g.m(a,y(a)+T/2); g.l((a,t-r)); g.q(a+r,t,False); g.l((z-r,t)); g.q(z,t-r,True); g.l((z,y(z)+T/2))
    g.m(z,y(z)-T/2); g.l((z,u+r)); g.q(z-r,u,False); g.l((a+r,u)); g.q(a,u+r,True); g.l((a,y(a)-T/2)); return d+g.d
def Lslash(b,_=None):
    L=PAIR('L')[b]; l,r=V(b,(0,80),(70,206)); m=.53; T=V(b,72,112); n,e=V(b,(52,86),(46,80)); y=lambda x:V(b,372,384)+m*(x-(l+r)/2)
    d=splice(L,wall(l,y(l)),poly([(l,y(l)-T/2),(l-n,y(l-n)-T/2),(l-n,y(l-n)+T/2),(l,y(l)+T/2)])[0]); return splice(d,wall(r,y(r)),poly([(r,y(r)-T/2),(r+e,y(r+e)-T/2),(r+e,y(r+e)+T/2),(r,y(r)+T/2)])[0])
def Hbar(b,_=None):
    H=PAIR('H')[b]; x0,x1=V(b,(0,314),(70,420)); a,z=V(b,(80,234),(206,286)); top=V(b,387.5,425); n=V(b,46,38); y0,y1=V(b,(496,560),(510,598))
    d=[[(v,[(x,y1 if abs(y-top)<1 else y) for x,y in q]) for v,q in c] for c in H]
    d=splice(d,wall(x0,y0),poly([(x0,y0),(x0-n,y0),(x0-n,y1),(x0,y1)])[0]); d=splice(d,wall(x1,y0),poly([(x1,y0),(x1+n,y0),(x1+n,y1),(x1,y1)])[0])
    return d+poly([(a,top),(a,y0),(z,y0),(z,top)])
def Thorn(b,_=None):
    P=PAIR('P')[b]; dy=V(b,104,100); s,f,x=V(b,(80,14,0),(135,15,55)); o,h=P[0],P[1]; mid=[(v,a) for v,a in o]; i=next(k for k,(v,a) in enumerate(mid) if v=='lineTo' and abs(a[0][0]-(x+s))<2 and 150<a[0][1]<300)
    j=next(k for k in range(len(mid)-1,i,-1) if mid[k][0]=='curveTo'); m=[(v,[(X,Y-dy) for X,Y in a]) for v,a in mid[i:j+1]]
    c=poly([(x-f,0),(x+s+f,0),(x+s,46)])[0]+m+[('lineTo',[q]) for q in((x+s,700-dy),(x+s,654),(x+s+f,700),(x-f,700),(x,654),(x,46))]; return [c]+move([h],0,-dy)
def Germandbls(b,_=None):
    s,h=W_(b),H_(b); R,S=RS(b); r=IR(b); f=V(b,14,15); w=V(b,346,402); E=V(b,326,378); T=700-h
    ye,D,yb=V(b,(600,266,424),(552,346,440)); y3=yb-h; e1,Di=V(b,(246,150),(226,182)); tx=V(b,132,182); k=V(b,18,20); g=Pen()
    g.m(-f,0); g.l((s+f,0),(s,46),(s,T-r)); g.q(s+r,T,False); g.l((e1,T),(Di,y3),(w-s-r,y3)); g.q(w-s,y3-r,True); g.l((w-s,h+r)); g.q(w-s-r,h,False); g.l((tx,h),(tx,0),(w-R-S,0)); g.q(w-R,S,True); g.q(w,S+R,True)
    g.l((w,yb-R)); g.q(w-R,yb,False); g.l((D,yb),(E,ye),(E,700),(R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); g.l((0,46)); return g.d
# --- signs ---
def less(b,_=None):
    w,H,t=V(b,(300,160,82),(350,182,118)); a=t*.5; m=(H-a)/w; k=(t-a)/m; return poly([(0,350-a),(w,350-H),(w,350-H+t),(k,350),(w,350+H-t),(w,350+H),(0,350+a)])
def greater(b,_=None): return mirror(less(b))
def _chev(b,x=0,c=350): w,H,t=V(b,(132,132,74),(176,152,112)); return [(x,c),(x+w-t,c-H),(x+w,c-H),(x+t,c),(x+w,c+H),(x+w-t,c+H)]
STEP=lambda b:V(b,132,168)
def gl1(b,_=None): return poly(_chev(b))
def gr1(b,_=None): return mirror(gl1(b))
def gl2(b,_=None): return poly(_chev(b),_chev(b,STEP(b)))
def gr2(b,_=None): return mirror(gl2(b))
def asciicircum(b,_=None): w,t,H,k,f=V(b,(290,82,240,98,38),(350,126,262,136,56)); c=w/2; return poly([(0,700-H),(t,700-H),(c,700-k),(w-t,700-H),(w,700-H),(c+f,700),(c-f,700)])
def underscore(b,_=None): w,t=V(b,(420,64),(460,104)); return poly([(0,-70-t),(w,-70-t),(w,-70),(0,-70)])
def bar(b,_=None): t=V(b,72,112); return poly([(0,-62),(t,-62),(t,763),(0,763)])
def backslash(b,_=None): return mirror(PAIR('slash')[b])
def braceleft(b,_=None):
    s,h,n,a=V(b,(80,74,46,58),(109,110,50,62)); R,S=V(b,(50,18),(54,19)); x=n; W=n+s+a; q,p=V(b,(66,30),(86,42)); lo,hi=-62,763; g=Pen()
    g.m(x,lo+S+R); g.q(x+R,lo+S,False); g.q(x+R+S,lo,False); g.l((W,lo),(W,lo+h),(x+s,lo+h),(x+s,hi-h),(W,hi-h),(W,hi),(x+R+S,hi)); g.q(x+R,hi-S,True); g.q(x,hi-S-R,True); g.l((x,350+q),(0,350+p),(0,350-p),(x,350-q)); return g.d
def braceright(b,_=None): return mirror(braceleft(b))
def asciitilde(b,_=None): t=PAIR('tildecomb')[b]; e=ext(t); k=V(b,1.3,1.3); return move(t,0,350-k*(e[1]+e[3])/2,k,k)
def exclamdown(b,_=None): return turn(PAIR('exclam')[b])
def questiondown(b,_=None): return turn(PAIR('question')[b])
def cent(b,_=None):
    import symbols; return symbols.dollar(b,PAIR('C'))
def sterling(b,_=None):
    s,h=V(b,80,135),V(b,75,127); R,S=RS(b); r=IR(b); X=V(b,48,46); z=X+s+V(b,126,84); w=z+s; T=700-h; t=V(b,64,94); y=V(b,306,300); e=V(b,48,46); eR=V(b,96,84); yt,k=V(b,(470,42),(470,60)); g=Pen()
    g.m(0,0); g.l((w,0),(w,V(b,103,160)),(w-V(b,34,50),h),(X+s,h),(X+s,y),(X+s+eR,y),(X+s+eR,y+t),(X+s,y+t),(X+s,T-r)); g.q(X+s+r,T,False); g.l((z-r,T)); g.q(z,T-r,True); g.l((z,yt),(w,yt+k),(w,700-S-R)); g.q(w-R,700-S,False); g.q(w-R-S,700,False)
    g.l((X+R+S,700)); g.q(X+R,700-S,True); g.q(X,700-S-R,True); g.l((X,y+t),(X-e,y+t),(X-e,y),(X,y),(X,h),(0,h)); return g.d
def yen(b,_=None):
    d=PAIR('Y')[b]; l,r=V(b,(122,204),(145,291)); t,g=V(b,(48,46),(58,40)); y=V(b,82,72); e=V(b,74,72); p=lambda X,s:poly([(X,y),(X+s*e,y),(X+s*e,y+t),(X,y+t),(X,y+t+g),(X+s*e,y+t+g),(X+s*e,y+2*t+g),(X,y+2*t+g)])[0]
    return splice(splice(d,wall(l,y),p(l,-1)),wall(r,y),p(r,1))
def section(b,_=None):
    w,s,h,yt=V(b,(270,72,66,606),(330,112,98,598)); a,B=175,525; hi=763; R,S=V(b,(56,19),(62,21)); r=V(b,26,30); g=Pen(); Q=V(b,46,54)
    def half(g,f):
        L=lambda *p:g.l(*[f(*q) for q in p]); q=lambda x,y,h_:g.q(*f(x,y),h_)
        L((w,B-Q)); q(w-Q,B,False); L((s,B),(s,hi-h-r)); q(s+r,hi-h,False); L((w-s,hi-h),(w-s,yt),(w,yt),(w,hi-S-R)); q(w-R,hi-S,False); q(w-R-S,hi,False); L((R+S,hi)); q(R,hi-S,True); q(0,hi-S-R,True)
    g.m(w,350-0); half(g,lambda x,y:(x,y)); g.l((0,350)); half(g,lambda x,y:(w-x,700-y)); hole(g,s,w-s,a+h,B-h,V(b,20,20)); return g.d
def paragraph(b,_=None):
    a,t,c,h=V(b,(124,70,62,64),(140,100,50,90)); R,S=RS(b); w=a+2*t+c; y=V(b,316,300); g=Pen(); g.m(a,0); g.l((a+t,0),(a+t,700-h),(a+t+c,700-h),(a+t+c,0),(w,0),(w,700),(R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); g.l((0,y+S+R)); g.q(R,y+S,False); g.q(R+S,y,False); g.l((a,y)); return g.d
def _under(b,w): t=V(b,46,60); y=700-300-V(b,46,42); return poly([(0,y-t),(w,y-t),(w,y),(0,y)])
def ordfeminine(b,_=None):
    w,t,p,u,v=V(b,(214,54,42,48,46),(262,74,56,50,54)); y=400; c=w/2; q=V(b,9,9)
    return poly([(0,y),(t,y),(t+9,y+u),(w-t-9,y+u),(w-t,y),(w,y),(c+p,700),(c-p,700)],[(t+18,y+u+v),(c-q,y+V(b,226,214)),(c+q,y+V(b,226,214)),(w-t-18,y+u+v)])+_under(b,w)
def ordmasculine(b,_=None):
    w,s,t,R=V(b,(202,54,48,52),(244,74,62,62)); g=Pen(); ring(g,0,w,400,700,R); hole(g,s,w-s,400+t,700-t,V(b,22,24)); return g.d+_under(b,w)
def trademark(b,_=None):
    y=V(b,396,384); wt,t,h,gp=V(b,(176,50,48,36),(212,72,66,34)); w=V(b,232,308); j,a,B,c,k=V(b,(20,168,44,132,12),(28,176,50,150,10)); X=wt+gp; m=X+w/2; z=X+w
    return poly([((wt-t)/2,y),((wt+t)/2,y),((wt+t)/2,700-h),(wt,700-h),(wt,700),(0,700),(0,700-h),((wt-t)/2,700-h)],[(X,y),(X+t,y),(X+t,y+a),(m-j,y+B),(m+j,y+B),(z-t,y+a),(z-t,y),(z,y),(z,700),(z-t-k,700),(m,y+c),(X+t+k,700),(X,700)])
def registered(b,_=None):
    """1.017, 1.018: the notch of the R has the round shoulders and the short upright waist of the 8; both inner openings have the
    same small radius i, which @ and copyright share since 1.020"""
    t,h=V(b,(54,50),(80,74)); gx,gy=V(b,(62,62),(60,60)); s,hh,c=V(b,(64,60,78),(98,86,70)); R,S=V(b,(64,21),(70,23)); g=Pen(); a=t+gx; z=a+2*s+c; W=z+gx+t; y0,y1=h+gy,700-h-gy; r=V(b,42,44); i=V(b,6,10); yb=V(b,316,276); yh=yb+hh; yw=yb+hh/2
    n,w,o=V(b,(22,5,27),(28,7,34))      # notch: depth, half the waist, half the opening at the edge
    ring(g,0,W,0,700,R,S); hole(g,t,W-t,h,700-h,V(b,36,36))
    g.m(a,y0); g.l((a+s,y0),(a+s,yb-i)); g.q(a+s+i,yb,False); g.l((z-s-i,yb)); g.q(z-s,yb-i,True); g.l((z-s,y0),(z,y0),(z,yw-o)); g.q(z-n,yw-w,False); g.l((z-n,yw+w)); g.q(z,yw+o,True)
    g.l((z,y1-r)); g.q(z-r,y1,False); g.l((a,y1)); hole(g,a+s,z-s,yh,y1-hh,i); return g.d
def divide(b,_=None):
    w,h=V(b,(330,72),(372,116)); W,H,R,G=V(b,(92,82,21,46),(130,114,30,36)); g=Pen(); g.d=poly([(0,350-h/2),(w,350-h/2),(w,350+h/2),(0,350+h/2)])
    for y in(350+h/2+G,350-h/2-G-H): ring(g,w/2-W/2,w/2+W/2,y,y+H,R)
    return g.d
def _low(n):
    def f(b,_=None): q=PAIR(n)[b]; return move(q,0,-V(b,612,571))
    return f
def _mark(n): return lambda b,_=None:PAIR(n)[b]
SIGNS=[('less',0x3C,less,36,32),('greater',0x3E,greater,36,32),('backslash',0x5C,backslash,20,18),('asciicircum',0x5E,asciicircum,34,30),('underscore',0x5F,underscore,0,0),('braceleft',0x7B,braceleft,(22,19),(22,19)),('braceright',0x7D,braceright,(19,22),(19,22)),('bar',0x7C,bar,60,54),
 ('asciitilde',0x7E,asciitilde,38,34),('exclamdown',0xA1,exclamdown,34,30),('questiondown',0xBF,questiondown,(36,33),(38,34)),('cent',0xA2,cent,(48,40),(44,38)),('sterling',0xA3,sterling,(24,26),(22,24)),('yen',0xA5,yen,18,18),('section',0xA7,section,46,42),('paragraph',0xB6,paragraph,(46,45),(42,40)),
 ('ordfeminine',0xAA,ordfeminine,26,24),('ordmasculine',0xBA,ordmasculine,28,26),('trademark',0x2122,trademark,(26,34),(24,32)),('registered',0xAE,registered,48,44),('divide',0xF7,divide,38,34),
 ('guilsinglleft',0x2039,gl1,(30,34),(28,32)),('guilsinglright',0x203A,gr1,(34,30),(32,28)),('guillemotleft',0xAB,gl2,(30,34),(28,32)),('guillemotright',0xBB,gr2,(34,30),(32,28)),('quotesinglbase',0x201A,_low('quoteright'),22,20),('quotedblbase',0x201E,_low('quotedblright'),22,20)]
SIGNS+=[(n,u,_mark(m+'comb'),40,36) for n,u,m in(('grave',0x60,'grave'),('acute',0xB4,'acute'),('dieresis',0xA8,'dieresis'),('macron',0xAF,'macron'),('cedilla',0xB8,'cedilla'),('circumflex',0x2C6,'circumflex'),('caron',0x2C7,'caron'),('breve',0x2D8,'breve'),('dotaccent',0x2D9,'dotaccent'),('ring',0x2DA,'ring'),('ogonek',0x2DB,'ogonek'),('tilde',0x2DC,'tilde'),('hungarumlaut',0x2DD,'hungarumlaut'))]
LETTERS=[('AE',0xC6,AE,(17,38),(19,40)),('OE',0x152,OE,(51,38),(46,40)),('Oslash',0xD8,Oslash,24,20),('Lslash',0x141,Lslash,(14,24),(14,26)),('Hbar',0x126,Hbar,16,16),('Thorn',0xDE,Thorn,(45,46),(40,42)),('Germandbls',0x1E9E,Germandbls,(45,51),(40,46))]
SYM,CODE,SIDE={},{},{}
for n,u,f,l,B in SIGNS+LETTERS:
    l,B=[x if isinstance(x,tuple) else (x,x) for x in(l,B)]; SYM[n]=f; CODE[n]=u; SIDE[n]=(*l,*B)
NAME=lambda ch:'uni%04X'%ord(ch)
for ch in UPPER: CODE[NAME(ch)]=ord(ch)
for u,m in COMB.items(): CODE[m+'comb']=u
CODE['horncomb']=0x31B
ALL=[n for n,*_ in LETTERS]+[NAME(c) for c in UPPER]+[n for n,*_ in SIGNS]+[m+'comb' for m in COMB.values()]+['horncomb']
LOWER={ord(chr(u).lower()):n for n,u in CODE.items() if len(chr(u).lower())==1 and chr(u).lower()!=chr(u)}
LOWER.update({0xDF:'Germandbls',0xD0:'Dcroat',0xF0:'Dcroat',0x131:'I',0x237:'J',0x69:'i',0x162:'uni021A',0x163:'uni021A'})      # Ţ: Romanian texts from before 1999 use it for Ț
SYM['i']=lambda b,_=None:PAIR('I')[b]; ALL.append('i')      # i is the I once more: only so can Turkish turn it into İ
# which letter a new one follows in kerning: (as the left one of a pair, as the right one)
KERN={n:(b,a) for n,a,b in(('AE','A','E'),('OE','O','E'),('Oslash','O','O'),('Lslash',None,'L'),('uni013D','L',None),('Thorn',None,'D'))}
from arms import arms
import unicodedata as _u
for ch in UPPER: KERN.setdefault(NAME(ch),(_u.normalize('NFD',ch)[0],)*2)
