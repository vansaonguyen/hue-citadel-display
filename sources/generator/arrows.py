"""Arrows for signs, new in 1.010. Sao's choice (2026-12-30): the slant of the S, with the wings cut flat and shorter.
One arrow, pointing right, turned for the other directions; middle at half the figure height."""
import math
V=lambda b,l,B:B if b else l
def right(b):
    "tail at x=0, middle at y=0"
    t,L,H=V(b,75,127),V(b,450,500),V(b,410,460); m=.6; p=V(b,24,40); f,F=V(b,14,15),46; h,th=H/2,t/2; a=t*math.hypot(1,m); xb=L-m*(h-p)
    up=[(L,p),(xb,h),(xb-a,h),(xb-a+m*(h-th),th),(F,th),(0,th+f)]
    return up+[(x,-y) for x,y in reversed(up)]
def turned(deg):
    def f(b,_=None):
        L=V(b,450,500); c,s=round(math.cos(math.radians(deg)),9),round(math.sin(math.radians(deg)),9)
        P=[((x-L/2)*c-y*s,350+(x-L/2)*s+y*c) for x,y in right(b)]
        return [[('moveTo',[P[0]])]+[('lineTo',[q]) for q in P[1:]]]
    return f
DIR=dict(arrowright=(0,0x2192),arrowup=(90,0x2191),arrowleft=(180,0x2190),arrowdown=(270,0x2193),arrowupright=(45,0x2197),arrowupleft=(135,0x2196),arrowdnleft=(225,0x2199),arrowdnright=(315,0x2198))
ARROWS={n:turned(d) for n,(d,_) in DIR.items()}
CODES={n:c for n,(_,c) in DIR.items()}
SIDES={n:(44,44,40,40) for n in DIR}
