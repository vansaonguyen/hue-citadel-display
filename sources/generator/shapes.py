"""1.004, Sao's review of 2026-12-30: J, K, P, Q, R drawn anew in both masters, point for point the same.
Light coordinates start at the outside of the stem (x 0); Bold ones are those of the 0.4 file."""
import os
from light_master import Pen,K as KA,TOP,BOT
QTAIL=os.environ.get('QTAIL','F'); RLEG=os.environ.get('RLEG','leg')
def arc(g,x,y,horiz): g.q(x,y,horiz)
def J(b):
    # hook and foot a little thinner than the stem, all four flares equal to those of I
    s=dict(L=dict(x0=0,hook=76,cl=80+2,cr=190,w=268+2,u=69,bot=-3,R=64,S=21,y=196,F=46,top=654,fl=14,r=26),
           B=dict(x0=49,hook=124,cl=173,cr=253,w=387,u=120,bot=-3,R=37,S=23,y=218,F=45,top=655,fl=15,r=0))['B' if b else 'L']
    if not b: s['x0']=s['cl']-s['hook']
    g=Pen(); x0,cl,cr,w,u,bo,R,S,F,fl=s['x0'],s['cl'],s['cr'],s['w'],s['u'],s['bot'],s['R'],s['S'],s['F'],s['fl']
    g.m(x0,s['y']); g.l((x0,bo+S+R)); arc(g,x0+R,bo+S,False); arc(g,x0+R+S,bo,False); g.l((w-R-S,bo)); arc(g,w-R,bo+S,True); arc(g,w,bo+S+R,True)
    g.l((w,s['top']),(w+fl,700),(cr-fl,700),(cr,s['top']))
    rx,ry=(40,27) if b else (28,28); g.l((cr,u+ry)); arc(g,cr-rx,u,False); g.l((cl+rx,u)); arc(g,cl,u+ry,True)
    g.l((cl,s['y']),(cl+fl,s['y']+F),(x0-fl,s['y']+F)); return g.d
def K(b):
    # Sao's drawing: the stem is one straight wall, a square bridge carries the arms
    if b: x0,s,f,F,br,y0,y1,ai,ae,ft,fo,v=55,191,15,46,241,250,451,278,416,274,440,337
    else: x0,s,f,F,br,y0,y1,ai,ae,ft,fo,v=0,80,14,46,98,275,425,220,308,217,325,143
    g=Pen(); T=700-F; g.m(x0-f,0); g.l((s+f,0),(s,F),(s,y0),(br,y0),(ai,F),(ft,0),(fo,0),(ae,F),(v,350),(ae,T),(fo,700),(ft,700),(ai,T),(br,y1),(s,y1),(s,T),(s+f,700),(x0-f,700),(x0,T),(x0,F)); return g.d
def bowl(g,b,s,r,u,t,rx,ry):
    "counter of P and R: straight on the stem, and the corner of D and O on the right"
    g.m(s,u); g.l((s,t),(r-rx,t)); arc(g,r,t-ry,True); g.l((r,u+ry)); arc(g,r-rx,u,False)
def P(b):
    g=Pen()
    if b: x0,s,f,F,yb,w,R,S,u,t,cr,rx,ry=55,190,15,46,192,405,58,26,322,570,270,36,25
    else: x0,s,f,F,yb,w,R,S,u,t,cr,rx,ry=0,80,14,46,246,302,58,20,321,625,222,28,28
    y=yb+S; T=700-(21 if b else 20)
    g.m(x0-f,0); g.l((s+(24 if b else f),0),(s,F),(s,yb),(w-R-S,yb)); arc(g,w-R,y,True); arc(g,w,y+R,True); g.l((w,T-R)); arc(g,w-R,T,False); arc(g,w-R-S,700,False); g.l((x0-f,700),(x0,700-F),(x0,F))
    bowl(g,b,s,cr,u,t,rx,ry); return g.d
def R(b):
    g=Pen(); leg=RLEG=='leg'
    if b:
        x0,s,f,F,yb,w,Ro,S,T,cr,u,t,rx,ry=55,190,15,46,244,405,62,17,683,270,322,570,36,25
        c,li,fi,fo,lo=(228,267,271,434,405) if leg else (214,254,258,421,393)
        if not leg: w,cr=385,266
        foot=12; jy=229
    else:
        x0,s,f,F,yb,w,Ro,S,T,cr,u,t,rx,ry=0,80,14,46,249,312,58,20,680,232,321,625,28,28
        c,li,fi,fo,lo=(172,233,236,336,318) if leg else (156,225,227,328,310)
        if not leg: w,cr=296,216
        foot=14; jy=232
    jx=w-Ro; yc=193 if b else 246
    g.m(x0-f,0); g.l((s+foot,0),(s,F),(s,yc),(c,yc),(li,F),(fi,0),(fo,0),(lo,F),(jx,jy),(jx,yb)); arc(g,w,yb+Ro,True); g.l((w,T-Ro)); arc(g,jx,T,False); arc(g,jx-S,700,False); g.l((x0-f,700),(x0,700-F),(x0,F))
    bowl(g,b,s,cr,u,t,rx,ry); return g.d
def cut(p0,a,t):
    from light_master import split
    return split((p0,*a),t)
def Q(b):
    if b: xl,w,Rl,Rr,S,h=46,396,70,63,23,dict(a=181,b=261,u=123,t=574,rx=40,ry=27)
    else: xl,w,Rl,Rr,S,h=0,315,64,64,21,dict(a=80,b=235,u=72,t=625,rx=29,ry=29)
    BT=-3; c=xl+Rl; d=w-Rr; y=20 if b else 18; T=677 if b else 679; g=Pen(); g.m(c,y); arc(g,c+S,BT,False)
    if QTAIL=='A':      # the wave of the tilde: it leaves the foot, dips and ends in a rounded lobe
        if b: x1,x2,xe,lo,hi,r=186,286,424,-84,-6,29
        else: x1,x2,xe,lo,hi,r=138,222,343,-72,-13,22
        g.l((x1,BT),(x1+5,BT-17),(x2-14,lo+9)); g.c((x2-6,lo+3),(x2+3,lo),(x2+13,lo)); g.l((xe-r,lo)); arc(g,xe,lo+r,True); g.l((xe,hi-r)); arc(g,xe-r,hi,False); g.l((d+5,hi),(d,y)); arc(g,w,y+Rr,True)
    if QTAIL=='B':      # the tail of the comma: the right wall runs down and turns in under the letter
        if b: tx,yy,lo,e,rr=319,-40,-92,(306,-92),24
        else: tx,yy,lo,e,rr=235+15,-28,-70,(236,-70),16
        g.l((tx,BT),(tx,yy+rr)); arc(g,tx-rr,yy,False); g.l((tx-rr,lo),(e[0],lo)); g.c((e[0]+(w-e[0])*.5523,lo),(w,(-2)-(-2-lo)*.5523),(w,-2)); 
    if QTAIL=='C':      # the slanted cut of the accents, set as a leg across the corner
        p=((d,y),(d+KA*Rr,y),(w,y+Rr-KA*Rr),(w,y+Rr)); from light_master import split
        t=.5; q=split(p,t)[1]; X,Yy=q[0]
        if b: x1,x2,x3,lo=242,298,424,-84
        else: x1,x2,x3,lo=210,255,343,-72
        g.l((x1,BT),(x2,lo),(x3,lo),(X,Yy)); g.c(*q[1:])
    if QTAIL=='D':      # the horn, turned over
        if b: xo,xi,lo=438,372,-84
        else: xo,xi,lo=349,285,-72
        g.l((d-S,BT)); arc(g,d,y,True); g.c((d+20,y),(xi,y-10),(xi,y-30)); g.l((xi,lo+11)); arc(g,xi+0+11,lo,False); g.l((xo-11,lo)); arc(g,xo,lo+11,True); g.l((xo,y+8)); g.c((xo,y+44),(w+18,y+70),(w,y+80))
    if QTAIL in('S1','S2'):      # Sao's two trials of 2026-12-30, traced from the picture; for comparison in the Bold only
        m=(lambda x,y:(x,y)) if b else (lambda x,y:(xl+(x-46)*.9,y))
        if QTAIL=='S1': g.l((m(223,0)[0],BT),m(223,-50)); arc(g,*m(244,-71),False); g.l(m(394,-71)); arc(g,*m(415,-50),True); g.l(m(415,-1)); arc(g,*m(394,20),False); g.l(m(344,20),(d,y))
        else:
            g.l((m(189,0)[0],BT),m(184,-46)); arc(g,*m(207,-67),False); g.l(m(256,-67)); arc(g,*m(279,-46),True); g.c(m(280,-37),m(288,-31),m(300,-35)); g.l(m(385,-69)); g.c(m(391,-71),m(397,-72),m(404,-72)); g.l(m(454,-72)); arc(g,*m(489,-48),True); g.l(m(496,6)); arc(g,*m(473,28),False)
            g.l(m(424,28)); arc(g,*m(401,6),True); g.c(m(400,-5),m(394,-12),m(381,-7)); g.l(m(334,14),(d,y))
        arc(g,w,y+Rr,True)
    if QTAIL=='F':      # Sao's third trial, 2026-12-30: a slanted stroke from the edge of the counter to the corner step of the bowl
        if b: g.l((213,BT),(296,-63),(417,-63),(d,y))
        else: g.l((180,BT),(255,-63),(336,-63),(d,y))
        arc(g,w,y+Rr,True)
    if QTAIL=='E':      # Sao's second trial made compact: one stroke out of the bowl, with the risen lobe of the tilde
        if b: x1,x2,xe,xi,lo,hi,r,v=186,290,440,374,-84,10,24,-26
        else: x1,x2,xe,xi,lo,hi,r,v=138,226,352,302,-74,2,18,-26
        g.l((x1,BT),(x1+5,BT-17),(x2-14,lo+9)); g.c((x2-6,lo+3),(x2+3,lo),(x2+13,lo)); g.l((xe-r,lo)); arc(g,xe,lo+r,True); g.l((xe,hi-r)); arc(g,xe-r,hi,False); g.l((xi+r-4,hi)); arc(g,xi,hi-r+4,True)
        g.l((xi,v+10)); g.c((xi-1,v+1),(xi-7,v-3),(xi-15,v+1)); g.l((d+4,v+(16 if b else 13)),(d,y)); arc(g,w,y+Rr,True)
    g.l((w,T-Rr)); arc(g,d,T,False); arc(g,d-S,TOP,False); g.l((c+S,TOP)); arc(g,c,T,True); arc(g,xl,T-Rl,True); g.l((xl,y+Rl)); arc(g,c,y,False)
    a,z,u,t,rx,ry=(h[k] for k in('a','b','u','t','rx','ry'))
    g.m(z,t-ry); g.l((z,u+ry)); arc(g,z-rx,u,False); g.l((a+rx,u)); arc(g,a,u+ry,True); g.l((a,t-ry)); arc(g,a+rx,t,False); g.l((z-rx,t)); arc(g,z,t-ry,True); return g.d
QSPACE=(51,46) if QTAIL=='B' else (14,10) if QTAIL=='E' else (30,25) if QTAIL=='F' else (23,18)          # the tail reaches 28 units past the bowl, so the bowl keeps the distance of an O
NEW=dict(J=J,K=K,P=P,Q=Q,R=R)
