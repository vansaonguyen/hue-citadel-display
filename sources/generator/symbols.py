"""& @ % $ and the signs of euro and dong. Preview of 2026-12-30, on top of 1.008. Both masters come from one function, so they match point for point.
b=0 Light, b=1 Bold. Side space is set in SIDE (from the outermost point, like spacing.py). AMP picks the ampersand: et, ets, s, classic."""
import os
from light_master import Pen
AMP=os.environ.get('AMP','six')
PCT=os.environ.get('PCT','open')
ATGAP=tuple(int(x) for x in os.environ.get('ATGAP','62,68').split(','))  # Light, Bold: the channel round the a of @
DOLLAR=os.environ.get('DOLLAR','flare')  # flare: the ends of its bar widen like the stem of I
EUROUP=tuple(int(x) for x in os.environ.get('EUROUP','11,23').split(','))  # Light, Bold: both bars of the euro above the middle (Sao, 2026-12-30)
DOLLARCORNER=os.environ.get('DOLLARCORNER','cut')
V=lambda b,l,B:B if b else l
def ring(g,x0,x1,y0,y1,R,S=0):
    "closed box, counter-clockwise; S>0 makes the stepped corner of the letters"
    if S:
        g.m(x0+R+S,y0); g.l((x1-R-S,y0)); g.q(x1-R,y0+S,True); g.q(x1,y0+S+R,True); g.l((x1,y1-S-R)); g.q(x1-R,y1-S,False); g.q(x1-R-S,y1,False)
        g.l((x0+R+S,y1)); g.q(x0+R,y1-S,True); g.q(x0,y1-S-R,True); g.l((x0,y0+S+R)); g.q(x0+R,y0+S,False); g.q(x0+R+S,y0,False)
    else:
        g.m(x0+R,y0); g.l((x1-R,y0)); g.q(x1,y0+R,True); g.l((x1,y1-R)); g.q(x1-R,y1,False); g.l((x0+R,y1)); g.q(x0,y1-R,True); g.l((x0,y0+R)); g.q(x0+R,y0,False)
def hole(g,x0,x1,y0,y1,r):
    g.m(x0,y0+r); g.l((x0,y1-r)); g.q(x0+r,y1,False); g.l((x1-r,y1)); g.q(x1,y1-r,True); g.l((x1,y0+r)); g.q(x1-r,y0,False); g.l((x0+r,y0)); g.q(x0,y0+r,True)
def dollar(b,S):
    """the S of the font, with a short bar on its roof and its foot. DOLLARCORNER: step = the stepped corners of S;
    cut = no small step, the bar rises straight from the shoulder; round = one large round corner instead of the two"""
    c=S[b][0]; w=V(b,72,104)/2; hi,lo=762,-62; f=V(b,14,15) if DOLLAR=='flare' else 0
    far=lambda y:y>690 or y<5; seq=[]; p=None  # 1. the corners
    for v,a in c:
        q=a[-1]; small=v=='curveTo' and abs(p[0]-q[0])<30 and abs(p[1]-q[1])<30 and (far(p[1]) or far(q[1]))
        seq.append([v,list(a),small]); p=q
    if DOLLARCORNER!='step':
        out=[]; k=.5523
        for n,(v,a,small) in enumerate(seq):
            if not small:
                if DOLLARCORNER=='round' and n+1<len(seq) and seq[n+1][2] and v=='curveTo':  # big curve, then the step up to the edge
                    P=out[-1][1][-1]; Q=seq[n+1][1][-1]; a=[(P[0],P[1]+k*(Q[1]-P[1])),(Q[0]-k*(Q[0]-P[0]),Q[1]),Q]
                elif DOLLARCORNER=='round' and n and seq[n-1][2] and v=='curveTo' and far(seq[n-2][1][-1][1]):  # the step down from the edge, then the big curve
                    P=out[-1][1][-1]; Q=a[-1]; a=[(P[0]+k*(Q[0]-P[0]),P[1]),(Q[0],Q[1]-k*(Q[1]-P[1])),Q]
                elif DOLLARCORNER=='cut' and v=='lineTo' and n and seq[n-1][2] and n+1<len(seq) and seq[n+1][2]:  # the roof drops to the shoulder
                    a=[seq[n+1][1][-1]]
                out.append((v,a))
        seq=[(v,a,0) for v,a in out]
    out=[]; p=None  # 2. the bar
    for v,a,_ in seq:
        q=a[-1]
        if v=='lineTo' and p and abs(p[1]-q[1])<1 and (q[1]>670 or q[1]<25):
            m=(p[0]+q[0])/2; d=1 if q[0]>p[0] else -1; e=hi if q[1]>300 else lo; n=e-(46 if e>300 else -46); L=lambda x,y:('lineTo',[(x,y)])
            out+=[L(m-d*w,q[1])]+([L(m-d*w,n)] if f else [])+[L(m-d*(w+f),e),L(m+d*(w+f),e)]+([L(m+d*w,n)] if f else [])+[L(m+d*w,q[1])]
        out.append((v,a)); p=q
    return [out]
def Euro(b,_=None):
    s,h=V(b,80,135),V(b,75,127); R,S=V(b,(64,21),(70,23)); w=V(b,304,350); t,gap=V(b,(48,52),(56,42)); up=V(b,*EUROUP); lo,hi=350+up-gap/2-t,350+up+gap/2+t
    y1,y2=V(b,212,202),V(b,488,498); k=.53*s; e=V(b,40,40); xr=w-V(b,58,88); r=V(b,(29,29),(40,27)); g=Pen(); a,z=s,w-s; u,T=h,700-h
    g.m(0,S+R); g.q(R,S,False); g.q(R+S,0,False); g.l((w-R-S,0)); g.q(w-R,S,True); g.q(w,S+R,True)
    g.l((w,y1+k),(z,y1),(z,u+r[1])); g.q(z-r[0],u,False); g.l((a+r[0],u)); g.q(a,u+r[1],True)
    g.l((a,lo),(xr,lo),(xr,lo+t),(a,lo+t),(a,hi-t),(xr,hi-t),(xr,hi),(a,hi),(a,T-r[1])); g.q(a+r[0],T,False); g.l((z-r[0],T)); g.q(z,T-r[1],True)
    g.l((z,y2),(w,y2+k),(w,700-S-R)); g.q(w-R,700-S,False); g.q(w-R-S,700,False); g.l((R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True)
    g.l((0,hi),(-e,hi),(-e,hi-t),(0,hi-t),(0,lo+t),(-e,lo+t),(-e,lo),(0,lo)); return g.d
def dong(b,_=None):
    "a small d with its bar, standing on a line; the d is the D of the font turned round. Bottom of the line and top of the stem = height of the figures"
    s,h=V(b,76,122),V(b,66,100); R,S=V(b,(52,18),(50,20)); c=V(b,104,84); ln,gap=V(b,(62,54),(88,46)); y0=ln+gap; yt=V(b,486,506); w=2*s+c; f,F=V(b,14,15),46
    bt=V(b,58,66); by=V(b,556,558); eR,eL=V(b,(40,64),(38,62)); r=V(b,(26,26),(32,25)); xs=w-s; g=Pen()
    g.m(0,y0+S+R); g.q(R,y0+S,False); g.q(R+S,y0,False); g.l((w+f,y0),(w,y0+F),(w,by),(w+eR,by),(w+eR,by+bt),(w,by+bt),(w,700-F),(w+f,700),(xs-f,700),(xs,700-F),(xs,by+bt),(xs-eL,by+bt),(xs-eL,by),(xs,by),(xs,yt),(R+S,yt)); g.q(R,yt-S,True); g.q(0,yt-S-R,True)
    hole(g,s,xs,y0+h,yt-h,r[1]); g.m(0,0); g.l((w+f,0),(w+f,ln),(0,ln)); return g.d
def percent(b,_=None):
    H,w=V(b,310,322),V(b,172,204); s,h=V(b,54,74),V(b,50,68); R,r=V(b,44,48),V(b,20,20); t=V(b,58,84); gap=V(b,30,26); k=.25
    if PCT=='mid': H,w,s,h,t=V(b,(316,184,62,57,65),(334,234,89,80,100))
    if PCT=='open': H,w,s,h,t=V(b,(328,204,62,57,65),(350,260,89,80,100)); r=V(b,22,24)
    if PCT=='full': H,w,s,h,t=V(b,(320,196,70,64,72),(344,262,103,92,116))
    a=w+gap-k*(700-H); x2=a+k*H+t+gap; g=Pen()
    ring(g,0,w,700-H,700,R); hole(g,s,w-s,700-H+h,700-h,r); g.m(a,0); g.l((a+t,0),(a+t+k*700,700),(a+k*700,700)); ring(g,x2,x2+w,0,H,R); hole(g,x2+s,x2+w-s,h,H-h,r); return g.d
def at(b,_=None):
    t,h=V(b,60,88),V(b,56,82); gap=V(b,*ATGAP); s,c,hh=V(b,66,96),V(b,92,76),V(b,60,84); R,S=V(b,(64,21),(70,23)); r=V(b,36,36); i=V(b,6,10); g=Pen()      # i: as in the registered sign (1.020)
    a0=t+gap; a1=a0+2*s+c; wi=a1+gap; W=wi+t; ya=h+gap; yb=700-h-gap; xe=W-V(b,30,30)
    g.m(xe,0); g.l((xe,h),(t+r,h)); 
    # written clockwise here, turned round at the end
    g.q(t,h+r,True); g.l((t,700-h-r)); g.q(t+r,700-h,False); g.l((wi-r,700-h)); g.q(wi,700-h-r,True); g.l((wi,ya+hh),(a1,ya+hh),(a1,yb),(a0+r,yb)); g.q(a0,yb-r,True); g.l((a0,ya+r)); g.q(a0+r,ya,False)
    g.l((W-R,ya)); g.q(W,ya+R,True); g.l((W,700-S-R)); g.q(W-R,700-S,False); g.q(W-R-S,700,False); g.l((R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); g.l((0,S+R)); g.q(R,S,False); g.q(R+S,0,False)
    hole(g,a0+s,a1-s,ya+hh,yb-hh,i); return g.d
def amp_et(b,_=None):
    "E and t in one sign: the open top of the S, the closed lower bowl of the B, and the bar of the D with stroke"
    s,h=V(b,80,135),V(b,75,127); R,S=V(b,(64,21),(70,23)); c=V(b,146,86); w=2*s+c; m0,m1=V(b,(306,376),(262,372)); e=V(b,54,50); top=V(b,470,456); r=V(b,(28,28),(36,26)); a,z=s,w-s; w2=w; z2=w2-s
    y2=V(b,528,520); g=Pen(); ym=(m0+m1)/2; v=V(b,9,12.5); nx,nr=V(b,(24,16),(34,21))
    g.m(0,S+R); g.q(R,S,False); g.q(R+S,0,False); g.l((w-R-S,0)); g.q(w-R,S,True); g.q(w,S+R,True); g.l((w,m0),(w+e,m0),(w+e,m1),(w,m1),(w,top),(z,top),(z,m1),(a,m1),(a,700-h-r[1])); g.q(a+r[0],700-h,False); g.l((z2-r[0],700-h)); g.q(z2,700-h-r[1],True)
    g.l((z2,y2),(w2,y2),(w2,700-S-R)); g.q(w2-R,700-S,False); g.q(w2-R-S,700,False); g.l((R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); g.l((0,ym+v+nr)); g.q(nr,ym+v,False); g.l((nx,ym+v),(nx,ym-v),(nr,ym-v)); g.q(0,ym-v-nr,True)
    hole(g,a,z,h,m0,r[1]); return g.d
def amp_ets(b,_=None):
    "E and T joined, with the slanted cuts of the S: the hook and the t are cut in parallel, so the opening is a slanted channel"
    s,h=V(b,80,135),V(b,75,127); R,S=V(b,(64,21),(70,23)); c=V(b,146,82); w=2*s+c; m0,m1=V(b,(296,368),(250,358)); e=V(b,60,58); r=V(b,(28,28),(36,26)); a,z=s,w-s; k=.53*s
    y2=V(b,556,542); y3=V(b,480,468); g=Pen(); ym=(m0+m1)/2; v=V(b,9,12.5); nx,nr=V(b,(24,16),(34,21))
    g.m(0,S+R); g.q(R,S,False); g.q(R+S,0,False); g.l((w-R-S,0)); g.q(w-R,S,True); g.q(w,S+R,True); g.l((w,m0),(w+e,m0),(w+e,m1),(w,m1),(w,y3-k),(z,y3),(z,m1),(a,m1),(a,700-h-r[1])); g.q(a+r[0],700-h,False); g.l((z-r[0],700-h)); g.q(z,700-h-r[1],True)
    g.l((z,y2),(w,y2-k),(w,700-S-R)); g.q(w-R,700-S,False); g.q(w-R-S,700,False); g.l((R+S,700)); g.q(R,700-S,True); g.q(0,700-S-R,True); g.l((0,ym+v+nr)); g.q(nr,ym+v,False); g.l((nx,ym+v),(nx,ym-v),(nr,ym-v)); g.q(0,ym-v-nr,True)
    hole(g,a,z,h,m0,r[1]); return g.d
def amp_s(b,_=None):
    "the S itself: its lower bowl is closed, and its spine runs on through the right wall as the bar of the t"
    if b: x0,s,w,bt,T,R,S,h,hi=44,135,350,-3,700,(70,71),23,126,574; u=(465,179); en,ar=62,118; ct=292; r=(40,27); y4,y5=501,430; nt=(426,86,362,330)
    else: x0,s,w,bt,T,R,S,h,hi=46,80,310,-3,700,(64,64),21,75,625; u=(436,126); en,ar=62,78; ct=330; r=(29,29); y4,y5=507,464; nt=(413,84,365,336)
    k=.541; x1=x0+w; a,z=x0+s,x1-s; up=lambda x:u[0]-k*(x-u[1]); g=Pen(); xe=x1+en
    g.m(x0,bt+S+R[1]); g.q(x0+R[0],bt+S,False); g.q(x0+R[0]+S,bt,False); g.l((x1-R[0]-S,bt)); g.q(x1-R[0],bt+S,True); g.q(x1,bt+S+R[1],True)
    g.l((x1,up(x1)-ar),(xe,up(xe)-ar),(xe,up(xe)),(a,u[0]),(a,hi-r[1])); g.q(a+r[0],hi,False); g.l((z-r[0],hi)); g.q(z,hi-r[1],True)
    g.l((z,y4),(x1,y5),(x1,T-S-R[1])); g.q(x1-R[0],T-S,False); g.q(x1-R[0]-S,T,False); g.l((x0+R[0]+S,T)); g.q(x0+R[0],T-S,True); g.q(x0,T-S-R[1],True); g.l((x0,nt[0]),(nt[1],nt[2]),(x0,nt[3]))
    lo=h if not b else 123; g.m(a,lo+r[1]); g.l((a,ct),(z,ct-k*(z-a)),(z,lo+r[1])); g.q(z-r[0],lo,False); g.l((a+r[0],lo)); g.q(a,lo+r[1],True); return g.d
def amp_steep(b,cut,over=None):
    """Sao's redraw for more legibility (2026-12-30): the diagonal is steeper. cut: the top stroke ends on the line of the
    lower edge of the left notch. One slope for all, k=.7886: in Bold that line then ends exactly where the round corner starts.
    over=(Light, Bold): the lower bowl rises that much above the diagonal, between its inner opening and its right wall (Sao's overshoot)."""
    if b: x0,s,w,bt,T,R,S,hi=44,135,350,-3,700,(70,71),23,574; u=(465,179); en,ar=62,141; ct=292; r=(40,27); y4,y5=501,430; nt=(426,86,363,330); lo=123
    else: x0,s,w,bt,T,R,S,hi=46,80,310,-3,700,(64,64),21,625; u=(436,126); en,ar=62,92; ct=330; r=(29,29); y4,y5=507,464; nt=(413,84,366,336); lo=75
    k=.7886; x1=x0+w; a,z=x0+s,x1-s; up=lambda x:u[0]-k*(x-u[1]); g=Pen(); xe=x1+en
    if cut: y4,y5=[round(nt[3]+k*(x-x0)) for x in(z,x1)]
    g.m(x0,bt+S+R[1]); g.q(x0+R[0],bt+S,False); g.q(x0+R[0]+S,bt,False); g.l((x1-R[0]-S,bt)); g.q(x1-R[0],bt+S,True); g.q(x1,bt+S+R[1],True)
    g.l((x1,up(x1)-ar),(xe,up(xe)-ar),(xe,up(xe)),*([(x1,up(x1)),(x1,up(x1)+V(b,*over)),(z,up(z)+V(b,*over)),(z,up(z))] if over else []),(a,u[0]),(a,hi-r[1])); g.q(a+r[0],hi,False); g.l((z-r[0],hi)); g.q(z,hi-r[1],True)
    g.l((z,y4),(x1,y5),(x1,T-S-R[1])); g.q(x1-R[0],T-S,False); g.q(x1-R[0]-S,T,False); g.l((x0+R[0]+S,T)); g.q(x0+R[0],T-S,True); g.q(x0,T-S-R[1],True); g.l((x0,nt[0]),(nt[1],nt[2]),(x0,nt[3]))
    g.m(a,lo+r[1]); g.l((a,ct),(z,ct-k*(z-a)),(z,lo+r[1])); g.q(z-r[0],lo,False); g.l((a+r[0],lo)); g.q(a,lo+r[1],True); return g.d
def amp_arm(b,full=0):
    """Sao's sketch of 2026-12-31: the top bowl is closed by a second diagonal that rises to the right; both have the slope .7886.
    full=0: the end leans out from the bowl as in the sketch. full=1: the arm ends upright and reaches as far as the leg"""
    if b: x0,s,w,bt,T,R,S,hi=44,135,350,-3,700,(70,71),23,574; u=465; en,ar=62,141; ct=292; r=(40,27); nt=(426,86,363,330); lo=123; v=159; o=25; tr=20
    else: x0,s,w,bt,T,R,S,hi=46,80,310,-3,700,(64,64),21,625; u=436; en,ar=62,92; ct=330; r=(29,29); nt=(413,84,366,336); lo=75; v=100; o=20; tr=16
    k=.7886; x1=x0+w; a,z=x0+s,x1-s; up=lambda x:u-k*(x-a); ro=lambda x:u+k*(x-a); g=Pen(); xe=x1+en; J=a+v/(2*k)
    if not b: up=lambda x:436-k*(x-126)
    g.m(x0,bt+S+R[1]); g.q(x0+R[0],bt+S,False); g.q(x0+R[0]+S,bt,False); g.l((x1-R[0]-S,bt)); g.q(x1-R[0],bt+S,True); g.q(x1,bt+S+R[1],True)
    top=T-S-R[1]; ye=top
    end=[(x1+o,ro(x1+o)-v),(x1,top)] if not full else [(xe,ro(xe)-v),(xe,ro(xe)-v+ar*V(b,1,.94)),(x1,ro(x1)-v+ar*V(b,1,.94))]
    g.l((x1,up(x1)-ar),(xe,up(xe)-ar),(xe,up(xe)),(J,up(J)),*end,*([(x1,top)] if full else []))
    g.q(x1-R[0],T-S,False); g.q(x1-R[0]-S,T,False); g.l((x0+R[0]+S,T)); g.q(x0+R[0],T-S,True); g.q(x0,T-S-R[1],True); g.l((x0,nt[0]),(nt[1],nt[2]),(x0,nt[3]))
    g.m(a,u); g.l((a,hi-r[1])); g.q(a+r[0],hi,False); g.l((z-r[0],hi)); g.q(z,hi-r[1],True); g.l((z,ro(z)))
    g.m(a,lo+r[1]); g.l((a,ct-2*k*tr),(a+tr,ct-k*tr),(z,ct-k*(z-a)),(z,lo+r[1])); g.q(z-r[0],lo,False); g.l((a+r[0],lo)); g.q(a,lo+r[1],True); return g.d
def amp_eight(b,_=None):
    "Sao's other idea: the 8 with its upper bowl opened by a straight channel"
    if b: x0,x1,a,z,R,S=46,396,181,261,(70,71),23; n,m=21,35; w0,w1=338,363; r=(40,26); h=127; uy,ly,sh=573,398,481; lt=302
    else: x0,x1,a,z,R,S=51,357,131,277,(64,64),21; n,m=16,24; w0,w1=343,361; r=(26,26); h=75; uy,ly,sh=625,390,508; lt=314
    g=Pen(); g.m(x0,S+R[1]); g.q(x0+R[0],S,False); g.q(x0+R[0]+S,0,False); g.l((x1-R[0]-S,0)); g.q(x1-R[0],S,True); g.q(x1,S+R[1],True)
    g.l((x1,w0-n)); g.q(x1-n,w0,False); g.l((x1-m,w0),(x1-m,w1),(x1-n,w1)); g.q(x1,w1+n,True)
    g.l((x1,sh),(z,sh),(z,ly+r[1])); g.q(z-r[0],ly,False); g.l((a+r[0],ly)); g.q(a,ly+r[1],True); g.l((a,uy-r[1])); g.q(a+r[0],uy,False)
    g.l((x1,uy),(x1,700-S-R[1])); g.q(x1-R[0],700-S,False); g.q(x1-R[0]-S,700,False); g.l((x0+R[0]+S,700)); g.q(x0+R[0],700-S,True); g.q(x0,700-S-R[1],True)
    g.l((x0,w1+n)); g.q(x0+n,w1,False); g.l((x0+m,w1),(x0+m,w0),(x0+n,w0)); g.q(x0,w0-n,True)
    g.m(a,h+r[1]); g.l((a,lt-r[1])); g.q(a+r[0],lt,False); g.l((z-r[0],lt)); g.q(z,lt-r[1],True); g.l((z,h+r[1])); g.q(z-r[0],h,False); g.l((a+r[0],h)); g.q(a,h+r[1],True); return g.d
def star(b,arm,n,top=700):
    "n equal arms round a centre; arm = right half of the upright arm as (kind, points), from the joint to the middle of its end"
    import math
    R=arm['R']; cy=top-R; out=[]; rot=lambda p,d:(p[0]*math.cos(d)-p[1]*math.sin(d),cy+p[0]*math.sin(d)+p[1]*math.cos(d))
    h=math.pi/n; rho=arm['rho']
    for i in range(n):
        d=2*math.pi*i/n; J=(rho*math.sin(h),rho*math.cos(h)); out.append(('moveTo' if i==0 else 'lineTo',[rot(J,d)]))
        half=arm['half']; out+=[(v,[rot(p,d) for p in a]) for v,a in half]
        # the other half, mirrored and backwards
        pts=[J]+[q for v,a in half for q in a]; m=[(-x,y) for x,y in reversed(pts)]; i0=1; out.append(('lineTo',[rot(m[0],d)]))
        for v,a in reversed(half):
            seg=m[i0:i0+len(a)]; i0+=len(a)
            if v=='curveTo' or a is not half[0][1]: out.append((v,[rot(q,d) for q in seg]))
    return [out]
def star_flare(b,_=None):
    "A: five arms with the even flare of I"
    import math
    t,R,f,F=V(b,50,82)/2,V(b,170,190),V(b,13,17),44
    return star(b,dict(R=R,rho=t/math.sin(math.pi/5),half=[('lineTo',[(t,R-F)]),('lineTo',[(t+f,R)])]),5)
def star_petal(b,_=None):
    "B: five petals, after the hoang mai, with round corners"
    w,R,rho,r=V(b,52,74),V(b,168,190),V(b,42,60),V(b,38,46)
    import math
    J=(rho*math.sin(math.pi/5),rho*math.cos(math.pi/5)); y=R-r; dx,dy=w-J[0],y-J[1]; q=math.hypot(dx,dy); c=.5523*r
    return star(b,dict(R=R,rho=rho,half=[('lineTo',[(w,y)]),('curveTo',[(w+dx/q*c,y+dy/q*c),(w-r+c,R),(w-r,R)])]),5)
def star_slant(b,_=None):
    "C: six arms: an upright bar and two diagonals of the S, cut upright at the ends"
    k=.541; t,X,Y=V(b,50,80)/2,V(b,152,176),V(b,172,190); v=V(b,50,80)*(1+k*k)**.5/2; cy=700-Y
    j=v+k*t; q=v/k; P=[(q,0),(X,k*X-v),(X,k*X+v),(t,j),(t,Y)]
    P=P+[(-x,y) for x,y in reversed(P)]; P=P+[(-x,-y) for x,y in P[1:-1]] if False else P
    top=[(X,k*X-v),(X,k*X+v),(t,j),(t,Y),(-t,Y),(-t,j),(-X,k*X+v),(-X,k*X-v),(-q,0)]
    low=[(-x,-y) for x,y in top]; pts=[(x,cy+y) for x,y in top+low]
    return [[('moveTo',[pts[0]])]+[('lineTo',[p]) for p in pts[1:]]]
def amp_classic(b,_=None):
    "the written &: upper bowl, the diagonal of the S down to a foot like that of K and R, and an arm that rises on the right"
    s,h=V(b,78,128),V(b,72,118); R,S=V(b,(60,20),(58,22)); g=Pen(); r=V(b,(26,26),(28,22))
    x0,x1=V(b,(24,268),(26,346)); W=V(b,392,478); d=V(b,98,166); ym=V(b,384,372); F=46
    # the leg: from the left of the upper bowl to the foot
    fo=W; fi=W-d; k=V(b,.60,.62); L=lambda y:fi-k*y; Rr=lambda y:fo-k*y
    ay=V(b,300,300); ax=V(b,318,376); aw=V(b,74,112); xb=V(b,250,290)
    g.m(0,S+R); g.q(R,S,False); g.q(R+S,0,False); g.l((L(V(b,34,34))-V(b,40,30),0),(L(34),34),(fi,0),(fo+V(b,8,8),0),(Rr(V(b,118,104)),V(b,118,104)))
    ar=W-V(b,14,14); g.l((ar,V(b,226,226)),(ar,ay),(ar-aw,ay),(ar-aw,V(b,226,226)),(Rr(V(b,196,196)),V(b,196,196)))
    g.l((V(b,196,246),V(b,330,338)),(x1,ym+V(b,40,40)+R*0),(x1,700-S-R)); g.q(x1-R,700-S,False); g.q(x1-R-S,700,False); g.l((x0+R+S,700)); g.q(x0+R,700-S,True); g.q(x0,700-S-R,True)
    g.l((x0,ym+30),(V(b,60,54),ym-V(b,34,30)),(0,V(b,270,280)))
    g.m(x0+s,V(b,470,480)); g.l((x0+s,700-h-r[1])); g.q(x0+s+r[0],700-h,False); g.l((x1-s-r[0],700-h)); g.q(x1-s,700-h-r[1],True); g.l((x1-s,V(b,452,474)),(V(b,144,168),V(b,392,430)))
    g.m(s,h+r[1]); g.l((s,V(b,240,232)),(V(b,122,150),V(b,290,262)),(L(h),h),(s+r[0],h)); g.q(s,h+r[1],True); return g.d
LEG=tuple(int(x) for x in os.environ.get('LEG','66,74').split(',')); NOTCH=tuple(int(x) for x in os.environ.get('NOTCH','32,48').split(','))
ARM=tuple(int(x) for x in os.environ.get('ARM','80,50,14,130,56,23').split(',') if x)      # width, height of the arm and lift of the top stroke: Light, Bold
NTIP=os.environ.get('NTIP','lips')      # the tip of the notch: sharp, tip (rounded inside), lips (rounded outside, like the waist of 8)
def amp_six(b,six):
    """Sao's redraw (2026-12-31), made from the 6 of the same weight. One slope for everything, the one of the lower counter of the 6:
    the band runs on past the right wall and ends upright, the cut under the top stroke mirrors it from the corner of the upper counter,
    and the notch at the left lies where the lower edge of the band meets its mirror line."""
    c,h=six; pts=[a[-1] for v,a in c]; x1,x0=pts[0][0],min(p[0] for p in pts); lo=[a[-1] for v,a in h]
    p,q=max((r for r in lo if r[0]==min(z[0] for z in lo)),key=lambda r:r[1]),max((r for r in lo if r[0]==max(z[0] for z in lo)),key=lambda r:r[1])
    k=(p[1]-q[1])/(q[0]-p[0]); low=lambda x:p[1]-k*(x-p[0]); top=next(i for i,(v,a) in enumerate(c) if v=='lineTo' and a[-1][0]==p[0] and c[i-1][0]=='curveTo'); up=lambda x:pts[top][1]-k*(x-pts[top][0]); xe=x1+LEG[b]
    L=lambda *q:('lineTo',[q]); y=round; out=[]; wall=next(i for i,(v,a) in enumerate(c) if v=='lineTo' and pts[i][0]==pts[i-1][0]==x0)
    end=max(i for i,(v,a) in enumerate(c) if v=='lineTo'); d=x0+NOTCH[b]; arm=[]; lift=0
    if ARM:      # a short arm that stands square on the band, its right side at the right wall (Sao's drawing); the top stroke gives way
        w,t,lift=V(b,ARM[:3],ARM[3:]); m=(1+k*k)**.5; e=x1+V(b,1,2); f=e-w/m; g=lambda x:(y(x+t*k/m),y(up(x)+t/m));
        if os.environ.get('ARMSIDE')=='upright': e=x1; f=e-w; g=lambda x:(y(x),y(up(x)+t))
        arm=[L(y(e),y(up(e))),L(*g(e)),L(*g(f)),L(y(f),y(up(f)))]
    for i,(v,a) in enumerate(c):
        if i==wall:
            A,T,Z=(x0,low(x0)),(d,low(d)),(x0,2*low(d)-low(x0)); R=lambda *q:tuple(y(z) for z in q)
            on=lambda p,q,r:(lambda m:(p[0]+(q[0]-p[0])*r/m,p[1]+(q[1]-p[1])*r/m))(((p[0]-q[0])**2+(p[1]-q[1])**2)**.5)
            bend=lambda p,c,q:('curveTo',[R(*(p[j]+(c[j]-p[j])*.62 for j in(0,1))),R(*(q[j]+(c[j]-q[j])*.62 for j in(0,1))),R(*q)])
            if NTIP=='tip': r=V(b,18,28); u,w=on(T,A,r),on(T,Z,r); out+=[L(*R(*A)),L(*R(*u)),bend(u,T,w),L(*R(*Z))]
            elif NTIP=='lips': r=V(b,14,19); u,w=(x0,A[1]+r),(x0,Z[1]-r); e,f=on(A,T,r),on(Z,T,r); out+=[L(*R(*u)),bend(u,A,e),L(*R(*T)),L(*R(*f)),bend(f,Z,w)]
            elif NTIP in('cut','cut8'):      # upright inside, as tall as the waist of 8: cut = Sao's, round over the whole depth; cut8 = depth and corners of the 8 itself
                D,r,G=(NOTCH[b],NOTCH[b],V(b,18,25)) if NTIP=='cut' else (V(b,30,34),V(b,16,20),V(b,18,25)); hi=T[1]; lw=hi-G; q=x0+D; Q=.5523; m=x0+r
                out+=[L(*R(x0,hi+r)),('curveTo',[R(x0,hi+r*(1-Q)),R(m-r*Q,hi),R(m,hi)])]+([L(*R(q,hi))] if D>r else [])+[L(*R(q,lw))]+([L(*R(m,lw))] if D>r else [])+[('curveTo',[R(m-r*Q,lw),R(x0,lw-r*(1-Q)),R(x0,lw-r)])]
            else: out+=[L(*R(*A)),L(*R(*T)),L(*R(*Z))]
        if i==top-2: out+=[L(x1,y(low(x1))),L(xe,y(low(xe))),L(xe,y(up(xe)))]+arm; continue
        if i==top-1: continue
        if i==end: out.append(L(x1,y(pts[end-1][1]+lift+k*(x1-pts[end-1][0])))); continue
        if i==end-1: out.append(L(pts[i][0],pts[i][1]+lift)); continue
        out.append((v,list(a)))
    return [out,h]
SYM=dict(ampersand=dict(six=lambda b,_=None:amp_six(b,_),et=amp_et,ets=amp_ets,s=amp_s,s2=lambda b,_=None:amp_steep(b,0),s3=lambda b,_=None:amp_steep(b,1),s4=lambda b,_=None:amp_steep(b,1,(16,22)),s5=lambda b,_=None:amp_steep(b,1,(30,44)),x1=lambda b,_=None:amp_arm(b,0),x2=lambda b,_=None:amp_arm(b,1),e8=amp_eight,classic=amp_classic)[AMP],at=at,percent=percent,dollar=dollar,Euro=Euro,dong=dong)
CODE=dict(ampersand=0x26,at=0x40,percent=0x25,dollar=0x24,Euro=0x20AC,dong=0x20AB)
SIDE=dict(ampersand=(48,26,44,24),at=(48,46,44,42),percent=(34,34,32,32),dollar=(46,44,44,42),Euro=(22,36,20,34),dong=(42,24,36,22))
import arrows as _A
SYM.update(_A.ARROWS); CODE.update(_A.CODES); SIDE.update(_A.SIDES)
STAR=os.environ.get('STAR','flare')   # flare (Sao's choice), petal or slant
if STAR: SYM['asterisk']=dict(flare=star_flare,petal=star_petal,slant=star_slant)[STAR]; CODE['asterisk']=0x2A; SIDE['asterisk']=(32,32,28,28)

if os.environ.get('SIGNS','1')=='1':
    import signs as _N
    SYM.update(_N.SYM); CODE.update(_N.CODE); SIDE.update(_N.SIDE)
