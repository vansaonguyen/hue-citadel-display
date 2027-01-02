"""The rest of the Light: letters, figures, punctuation, grave, tilde, breve. Same rules as light_master.py."""
import math
import light_master as L
from light_master import Pen,inner,iend,K,TOP,BOT,O_,ring
M_=.5425; CUT=.53                               # slope of the spines; rise of the cut ends (Sao's S)
def dims(p): return p['wall'],p['hor'],p['flare'],p['fh'],p['R'],p['st']
def rel(p,v): return round(v*p['width']/.95)
def one(g,x,y,dx,dy,r,vert):
    "a plain inside corner as one curve"
    if vert: g.q(x+dx*r,y,False)
    else: g.q(x,y+dy*r,True)
def box(g,a,b,u,t,r):
    "counter with one curve per corner, start bottom left, clockwise"
    g.m(a,u+r); g.l((a,t-r)); g.q(a+r,t,False); g.l((b-r,t)); g.q(b,t-r,True); g.l((b,u+r)); g.q(b-r,u,False); g.l((a+r,u)); g.q(a,u+r,True)

def C_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,312); a,b=s,w-s; t=TOP-h; u=BOT+h; y1,y2=296,476
    g.m(0,BOT+st+R); g.q(R,BOT+st,False); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True)
    g.l((w,y1),(b,y1-CUT*s),iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l(iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2); g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2)
    g.l((b,y2-CUT*s),(w,y2),(w,TOP-st-R)); g.q(w-R,TOP-st,False); g.q(w-R-st,TOP,False); g.l((R+st,TOP)); g.q(R,TOP-st,True); g.q(0,TOP-st-R,True); return g
def F_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,256); mw=w-44; y0,y1=350-h/2,350+h/2
    g.m(-f,0); g.l((s+f,0),(s,F),(s,y0),(mw-18,y0),(mw,y0-12),(mw,y1+12),(mw-18,y1),(s,y1),(s,700-h),(w-24,700-h),(w,700-h-26),(w,700),(-f,700),(0,700-F),(0,F)); return g
def J_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,284); a,b=s,w-s; u=BOT+h; y=196
    g.m(0,y); g.l((0,BOT+st+R+2),(0,BOT+st+R)); g.q(R,BOT+st,False); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True)
    g.l((w,700-F),(w+f,700),(b-f,700),(b,700-F)); g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l((a,y),(a+f,y+F),(-f,y+F)); return g
def L_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,256)
    g.m(-f,0); g.l((w,0),(w,h+28),(w-34,h),(s,h),(s,700-F),(s+f,700),(-f,700),(0,700-F),(0,F)); return g
def Q_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=round(332*p['width']); r=w-10; l=r-s*1.18
    g.m(R,BOT+st); g.q(R+st,BOT,False); g.l((l,BOT),(l,-62),(r,-62),(r,BOT+st),(w-R,BOT+st)); g.q(w,BOT+st+R,True); g.line_c(w,TOP-st-R)
    g.q(w-R,TOP-st,False); g.q(w-R-st,TOP,False); g.l((R+st,TOP)); g.q(R,TOP-st,True); g.q(0,TOP-st-R,True); g.l((0,BOT+st+R)); g.q(R,BOT+st,False)
    ring(g,s,w-s,TOP-h,BOT+h,p); return g
def R_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,312); R,st=R*.9,st*.95; yb=246; q=dict(p,R=p['R']*.86); d=s*1.06
    xo=w-2; jx=w-R+4; yj=yb-14; k=(xo-jx)/(yj-F); xi=xo-d
    g.m(-f,0); g.l((s+f,0),(s,F),(s,yb),(xi-(yb-F)*k,yb),(xi,F),(xi+2,0),(w+f+2,0),(xo,F),(jx,yj),(jx,yb+3)); g.c((w-R*.45,yb+3),(w,yb+R*.45),(w,yb+R+2)); g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((-f,700),(0,700-F),(0,F))
    t=700-h; u=yb+h; b=w-s
    g.m(s,u); g.l((s,t),iend(b,t,-1,-1,q,False)); inner(g,b,t,-1,-1,q,False,2); g.l(iend(b,u,-1,1,q,True)); inner(g,b,u,-1,1,q,True,2); return g
def V_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,326); m=w/2; ft=s*1.5; d=s*1.06; fl=6; x1=m-ft/2; k=x1/(700-2*F); ox=lambda y:x1-(y-F)*k
    ix=lambda y:ox(y)+d; yn=F+(x1+d-(m-fl))/k; r=lambda *q:[(w-x,y) for x,y in q]
    l=[(ox(700-F),700-F),(x1,F),(x1,0)]; n=[(ix(700-F)+8,700),(ix(700-F),700-F),(m-fl,yn)]
    g.m(*l[0]); g.l(*l[1:],*r(*l[::-1]),(w+f,700),*r(*n),*n[::-1],(-f,700)); return g
def X_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,326); m=w/2; d=s*1.1; fl=6; H=700-2*F; k=(w-d)/H; xw=m-d*.56; yn=F+(m-fl-d)/k
    k2=xw/304
    g.m(-f-3,0); g.l((d+4,0),(d,F),(m-fl,yn),(m+fl,yn),(w-d,F),(w-d-4,0),(w+f+3,0),(w,F),(w-xw,350),(w,700-F),(w+f+3,700),(w-d-4,700),(w-d,700-F),(m+fl,700-yn),(m-fl,700-yn),(d,700-F),(d+4,700),(-f-3,700),(0,700-F),(xw,350),(0,F)); return g
def Y_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,326); m=w/2; d=s*1.08; fl=6; a=m-s/2; b=m+s/2; yj=292; k=a/(700-F-yj); yn=700-F-(m-fl-d)/k
    g.m(a-f,0); g.l((b+f,0),(b,F),(b,yj),(w,700-F),(w+f+3,700),(w-d-4,700),(w-d,700-F),(m+fl,yn),(m-fl,yn),(d,700-F),(d+4,700),(-f-3,700),(0,700-F),(a,yj),(a,F)); return g
def Z_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,300); yr=648; yl=52; k=(w-1.16*s)/(yr-yl); xa=k*(700-h-yl); xb=w-k*(yr-h)
    g.m(w,yr); g.l((w,700),(0,700),(0,700-h-26),(26,700-h),(xa,700-h),(0,yl),(0,0),(40,0),(w,0),(w,h+26),(w-26,h),(xb,h)); return g
def T_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,298); a=(w-s)/2; b=a+s
    g.m(a-f,0); g.l((b+f,0),(b,F),(b,700-h),(w-26,700-h),(w,700-h-26),(w,700),(0,700),(0,700-h-26),(26,700-h),(a,700-h),(a,F)); return g
def K_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); d=s*1.1; fl=9; e=0; xr=s+d*.72; k=(w-xr)/304; y2=700-F-(w-d-s-e-fl)/k; y1=700-y2
    g.m(-f,0); g.l((s+f,0),(s+4,30),(s,F),(s+e,y1),(s+e+fl,y1),(w-d,F),(w-d-3,0),(w+f+3,0),(w,F),(xr,350),(w,700-F),(w+f+3,700),(w-d-3,700),(w-d,700-F),(s+e+fl,y2),(s+e,y2),(s,700-F),(s+3,666),(s+f,700),(-f,700),(0,700-F),(0,F)); return g
def B_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,316); w2=w-16; R,st=R*.86,st*.95; r=24; e=9; ny,nY=349,367; r1,r2=24,40; kk=.5523   # notch at the waist, centred on the middle bar (Sao, 2026-12-30)
    g.m(-f,0); g.l((w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True); g.l((w,ny-r2)); g.c((w,ny-r2+kk*r2),(w-r2+kk*r2,ny),(w-r2,ny)); g.l((w2-r1,nY)); g.c((w2-r1+kk*r1,nY),(w2,nY+r1-kk*r1),(w2,nY+r1)); g.l((w2,700-st-R)); g.q(w2-R,700-st,False); g.q(w2-R-st,700,False); g.l((-f,700),(0,700-F),(0,F))
    ym=358
    for y0,y1,b in ((ym+h/2,700-h,w2-s),(h,ym-h/2,w-s)):
        g.m(s,y0+e); g.l((s,y1-e)); g.q(s+e,y1,False); g.l((b-r,y1)); g.q(b,y1-r,True); g.l((b,y0+r)); g.q(b-r,y0,False); g.l((s+e,y0)); g.q(s,y0+e,True)
    return g
def W_(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,540); m=w/2; d=s*1.02; ft=s*1.36; ap=s*1.06; fl=6; F=38; H=700-2*F
    x1=(m-ap/2+d-ft)/2; k1=x1/H; x2=x1+ft; k2=(m-ap/2+d-x2)/H
    yu=700-F-(m-ap/2-d-2*fl)/(k1+k2); xu=d+(700-F-yu)*k1; yn=F+(m-fl-x2)/k2; r=lambda *q:[(w-x,y) for x,y in q]
    lo=[(-f,700),(0,700-F),(x1,F),(x1-3,0),(x2,0),(x2,F),(m-fl,yn)]
    hi=[(m-ap/2-1,700),(m-ap/2,700-F),(xu+2*fl,yu),(xu,yu),(d,700-F),(d+5,700)]
    g.m(*lo[0]); g.l(*lo[1:],*r(*lo[::-1]),*r(*hi[::-1]),*hi); return g

# ---- figures
def shell(g,w,p):
    "closed round body from the lower left wall round to the upper left wall"
    s,h,f,F,R,st=dims(p)
    g.m(0,st+R); g.q(R,st,False); g.q(R+st,0,False); g.l((w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True)
def shelltop(g,w,p):
    s,h,f,F,R,st=dims(p)
    g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((R+st,700)); g.q(R,700-st,True); g.q(0,700-st-R,True)
def zero(p):
    g=Pen(); s,h,*_=dims(p); w=rel(p,294); shell(g,w,p); shelltop(g,w,p); box(g,s,w-s,h,700-h,28); return g
def fig1(p):
    g=Pen(); s,h,f,F,R,st=dims(p); x=rel(p,86); v=104
    g.m(x-f,0); g.l((x+s+f,0),(x+s,F),(x+s,700-F),(x+s+f,700),(x,700),(0,622),(0,622-v),(x,700-v-6),(x,F)); return g
RND=46
def fig2(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); a,b=s,w-s; cx=w/2; cy=302; v=s*1.02*math.hypot(1,M_)/2; t=700-h; yt=452
    dn=lambda x:cy-v+M_*(x-cx); up=lambda x:cy+v+M_*(x-cx); x=w-RND; y=up(RND)
    g.m(a,dn(a)-2); g.l((a,dn(a)),(x,dn(x))); g.c((x+RND*.6,dn(x)+M_*RND*.6),(w,dn(x)+RND*.53),(w,dn(x)+RND*1.15)); g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((R+st,700)); g.q(R,700-st,True); g.q(0,700-st-R,True)
    g.l((0,yt),(a,yt+CUT*s),iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2); g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2)
    g.l((b,up(b)),(RND,y)); g.c((RND*.4,y-M_*RND*.6),(0,y-RND*.53),(0,y-RND*1.15)); g.l((0,156),(0,0),(w,0),(w,h+28),(w-34,h),(a,h),(a,dn(a)-2)); return g
def fig3(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); a,b=s,w-s; r=28; yo=412; yc=yo-h; xj=w-90; yk=588; k=(yk-yo)/(w-xj); d=s*1.12; x1=xj-d-6; yl=yo-6*k; x2=xj-d+(700-h-yo)/k; yt=214
    g.m(0,700); g.l((0,700-h-26),(26,700-h),(x2,700-h),(x1,yl),(x1,yc),(b-r,yc)); g.q(b,yc-r,True); g.l((b,h+r)); g.q(b-r,h,False); g.l((a+r,h)); g.q(a,h+r,True); g.l((a,yt),(0,yt-CUT*s),(0,st+R)); g.q(R,st,False); g.q(R+st,0,False); g.l((w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True)
    g.l((w,yo-80)); g.c((w,yo-34),(w-38,yo),(xj,yo)); g.l((w,yk),(w,700)); return g
def fig4(p):
    g=Pen(); s,h,f,F,R,st=dims(p); x0=rel(p,212); w=x0+s; y1=158; y2=y1+h; yb=y2-4; k=(700-yb)/x0; dx=s*1.1; fx=x0+(0)
    g.m(x0-f,0); g.l((w+f,0),(w,F),(w,y1),(w+30,y1-6),(w+30,y2+6),(w,y2),(w,700-F),(w+f,700),(x0,700),(0,yb),(0,y1),(x0,y1),(x0,F))
    g.m(dx,y2); g.l((x0,y2+(x0-dx)*k),(x0,y2)); return g
def fig5(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); a,b=s,w-s; cx=w/2; cy=372; v=s*1.02*math.hypot(1,M_)/2; u=h; yt=248
    up=lambda x:cy+v-M_*(x-cx); dn=lambda x:cy-v-M_*(x-cx); x=w-RND; y=dn(RND)
    g.m(a,up(a)); g.l((a,700-h),(w-34,700-h),(w,700-h-28),(w,700),(0,700),(0,y+RND*1.15)); g.c((0,y+RND*.53),(RND*.4,y+M_*RND*.6),(RND,y)); g.l((b,dn(b)),iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l((a,yt-CUT*s),(0,yt),(0,st+R)); g.q(R,st,False); g.q(R+st,0,False); g.l((w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True); g.l((w,up(x)-RND*1.15)); g.c((w,up(x)-RND*.53),(x+RND*.6,up(x)-M_*RND*.6),(x,up(x))); return g
def fig6(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); a,b=s,w-s; cx=w/2; cy=345; v=s*1.02*math.hypot(1,M_)/2; u=h; t=700-h; yt=462
    up=lambda x:cy+v-M_*(x-cx); dn=lambda x:cy-v-M_*(x-cx); x=w-RND
    g.m(w,700-st-R); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((R+st,700)); g.q(R,700-st,True); g.q(0,700-st-R,True); g.l((0,st+R)); g.q(R,st,False); g.q(R+st,0,False); g.l((w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True)
    g.l((w,up(x)-RND*1.15)); g.c((w,up(x)-RND*.53),(x+RND*.6,up(x)-M_*RND*.6),(x,up(x))); g.l((a,up(a)),iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2); g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2); g.l((b,yt+CUT*s),(w,yt))
    g.m(b,dn(b)); g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2); g.l((a,dn(a))); return g
def turn(g,w,y=700):
    g.d=[[(v,[(w-x,y-z) for x,z in a]) for v,a in c] for c in g.d]; return g
def fig9(p): return turn(fig6(p),rel(p,308))
def fig7(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,296); xs=rel(p,84); xr=xs+s; ya=262; yk=506; k=(yk-ya)/(w-xr); d=s*1.08; yl=ya+(d-s)*k; xi=w-s; yi=yl+(xi-xs)*k
    g.m(0,700); g.l((0,700-h-26),(26,700-h),(xi,700-h),(xi,yi),(xs,yl),(xs,F),(xs-f,0),(xr+f,0),(xr,F),(xr,ya),(w,yk),(w,700)); return g
def fig8(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,306); r=26; e=16; dp=24; y=352; a=y-9; b=y+9
    shell(g,w,p); g.l((w,a-e)); g.q(w-e,a,False); g.l((w-dp,a),(w-dp,b),(w-e,b)); g.q(w,b+e,True); shelltop(g,w,p); g.l((0,b+e)); g.q(e,b,False); g.l((dp,b),(dp,a),(e,a)); g.q(0,a-e,True)
    box(g,s,w-s,y+h/2,700-h,r); box(g,s,w-s,h,y-h/2,r); return g

# ---- punctuation
def rosette(g,x0,y0,W,H,a=10,b=11):
    x1=x0+W; y1=y0+H
    g.m(x1-b,y1-a); g.q(x1-b-a,y1,False); g.l((x0+b+a,y1)); g.q(x0+b,y1-a,True); g.q(x0,y1-a-b,True); g.l((x0,y0+a+b)); g.q(x0+b,y0+a,False); g.q(x0+b+a,y0,False); g.l((x1-b-a,y0)); g.q(x1-b,y0+a,True); g.q(x1,y0+a+b,True); g.l((x1,y1-a-b)); g.q(x1-b,y1-a,False)
def dw(p): return round(24+p['wall']*.95),round(24+p['wall']*.8)      # dot, a little wider than the wall
def period(p): g=Pen(); W,H=dw(p); rosette(g,0,0,W,H); return g
def comma(p,g=None):
    g=g or Pen(); W,H=dw(p); a,b=10,11; t=W-p['wall']*.62; T=-68; r=62
    g.m(W-b,H-a); g.q(W-b-a,H,False); g.l((b+a,H)); g.q(b,H-a,True); g.q(0,H-a-b,True); g.l((0,a+b)); g.q(b,a,False); g.q(b+a,0,False); g.l((t,0),(t,-9)); g.q(t-15,-24,False); g.l((t-15,T),(t-9,T)); g.c((t+18,T),(W,T+32),(W,-2)); g.l((W,H-a-b-22),(W,H-a-b)); g.q(W-b,H-a,False); return g
def colon(p):
    g=Pen(); W,H=dw(p); rosette(g,0,350+62,W,H); rosette(g,0,350-62-H,W,H); return g
def semicolon(p): g=comma(p); W,H=dw(p); rosette(g,0,124+H,W,H); return g
def exclam(p):
    g=Pen(); s=p['wall']; W,H=dw(p); m=W/2; T=s*.62+16; B=s*.3+11
    g.m(m-T-10,700); g.l((m-T,654),(m-B,H+68),(m+B,H+68),(m+T,654),(m+T+10,700)); rosette(g,0,0,W,H); return g
def question(p):
    g=Pen(); s,h,f,F,R,st=dims(p); w=rel(p,308); a,b=s,w-s; cx=w/2; cy=322; v=s*1.02*math.hypot(1,M_)/2; t=700-h; yt=456; W,H=dw(p); l=cx-s/2; r=cx+s/2
    dn=lambda x:cy-v+M_*(x-cx); up=lambda x:cy+v+M_*(x-cx); x=w-RND
    g.m(l,up(l)); g.l((l,H+68),(r,H+68),(r,dn(r)),(x,dn(x))); g.c((x+RND*.6,dn(x)+M_*RND*.6),(w,dn(x)+RND*.53),(w,dn(x)+RND*1.15)); g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((R+st,700)); g.q(R,700-st,True); g.q(0,700-st-R,True)
    g.l((0,yt),(a,yt+CUT*s),iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2); g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2); g.l((b,up(b))); rosette(g,cx-W/2,0,W,H); return g
def middot(p): g=Pen(); W,H=dw(p); rosette(g,0,350-H/2,W,H); return g
def dash(n):
    def f(p): g=Pen(); h=p['hor']*.96; g.m(0,350-h/2); g.l((n,350-h/2),(n,350+h/2),(0,350+h/2)); return g
    return f
def slash(p): g=Pen(); d=p['wall']*.8; g.m(0,-47); g.l((d,-47),(168+d,747),(168,747)); return g
def tick(g,x,p): s=p['wall']*.4+26; g.m(x,700); g.l((x+11,505),(x+s-11,505),(x+s,700)); return s
def qsingle(p): g=Pen(); tick(g,0,p); return g
def qdouble(p): g=Pen(); s=tick(g,0,p); tick(g,s+32,p); return g
def move(d,dx,dy): return [[(v,[(x+dx,y+dy) for x,y in a]) for v,a in c] for c in d]
def ext(d): xs=[q for c in d for v,a in c for q in a]; return min(x for x,_ in xs),min(y for _,y in xs),max(x for x,_ in xs),max(y for _,y in xs)
def qr(p): g=Pen(); W,H=dw(p); g.d=move(comma(p).d,0,700-H); return g
def ql(p):
    g=qr(p); x0,y0,x1,y1=ext(g.d); g.d=[[(v,[(x0+x1-x,y0+y1-y) for x,y in a]) for v,a in c] for c in g.d]; return g
def qqr(p): g=qr(p); W=dw(p)[0]; g.d=move(g.d,W+30,0)+g.d; return g
def qql(p): g=ql(p); W=dw(p)[0]; g.d=g.d+move(g.d,W+30,0); return g
def pl(p):
    g=Pen(); s,h=p['wall'],p['hor']*.98; w=138; r,e=50,18; y0,y1=-62,763
    g.m(0,y0+e+r); g.q(r,y0+e,False); g.q(r+e,y0,False); g.l((w,y0),(w,y0+h),(s,y0+h),(s,y1-h),(w,y1-h),(w,y1),(r+e,y1)); g.q(r,y1-e,True); g.q(0,y1-e-r,True); return g
def pr(p): g=pl(p); g.d=[[(v,[(138-x,y) for x,y in a]) for v,a in c] for c in g.d]; return g_reverse(g)
def g_reverse(g):
    "mirroring turns the contour round; walk it backwards so it runs like the Bold"
    out=[]
    for c in g.d:
        pts=[c[0][1][0]]; segs=[]
        for v,a in c[1:]: segs.append((v,[pts[-1]]+a)); pts.append(a[-1])
        n=[('moveTo',[c[0][1][0]])]
        n.append(('lineTo',[pts[-1]]))
        for v,a in reversed(segs): n.append((v,a[::-1][1:]))
        out.append(n)
    g.d=out; return g

# ---- marks
def grave(p):
    g=Pen(); n=p['wall']/52; b,t=18*n,25*n; g.m(34-b,735); g.l((34+b,735),(-28+t,835),(-28-t,835),(34-b,735)); return g
def breve(p):
    c=L.circumflex(p).d[0]; P=[a for _,a in c]; Y=lambda q:(q[0],735+96-(q[1]-735)); g=Pen(); W=-c[0][1][0][0]
    ux=-c[1][1][0][0]; s1=c[2][1][0]; x1,x2,xe=c[3][1]; g.m(-W,831); g.l((-W,813),(57-W,735),(69-W,735),(88-W,749),(W-88,749),(W-69,735),(W-57,735),(W,813),(W,831),(ux,831),Y((-s1[0],s1[1])))
    g.c(Y((-x1[0],x1[1])),Y((-x2[0],x2[1])),Y((-xe[0],xe[1]))); g.l(Y(xe)); g.c(Y(x2),Y(x1),Y(s1)); g.l((-ux,831)); return g
BTILDE=None
def tilde(p):
    g=Pen(); n=(p['wall']-80)/56; sx=.86+.14*n; sy=.82+.18*n
    g.d=[[(v,[(x*sx,735+(y-735)*sy) for x,y in a]) for v,a in c] for c in BTILDE]; return g

REST=dict(C=C_,F=F_,J=J_,L=L_,Q=Q_,R=R_,V=V_,X=X_,Y=Y_,Z=Z_,T=T_,K=K_,B=B_,W=W_,zero=zero,one=fig1,two=fig2,three=fig3,four=fig4,five=fig5,six=fig6,seven=fig7,eight=fig8,nine=fig9,
 period=period,comma=comma,colon=colon,semicolon=semicolon,exclam=exclam,question=question,periodcentered=middot,hyphen=dash(180),endash=dash(300),emdash=dash(640),slash=slash,quotesingle=qsingle,quotedbl=qdouble,
 quoteright=qr,quoteleft=ql,quotedblright=qqr,quotedblleft=qql,parenleft=pl,parenright=pr,gravecomb=grave,brevecomb=breve,tildecomb=tilde)
import joint
def fuller(n,f):
    def g(p): r=f(p); r.d=joint.apply(n,r.d,'light'); return r
    return g
REST.update(V=fuller('V',V_),Y=fuller('Y',Y_))
L.DRAW.update(REST)
