"""Hyphen, en dash, em dash. DASH=now (as in 1.006: 204 x 132 in Bold), bar (longer, thinner bar), flare (Sao's drawing with flared ends)."""
import os
MODE=os.environ.get('DASH','now')
#        length Light, Bold ; side space Light, Bold
LEN=dict(hyphen=(220,250,28,26),endash=(300,350,28,26),emdash=(640,700,28,26))
THICK=dict(bar=(64,112),flare=(72,130)); FL=(9,13)      # height of the bar; how far a flare opens
def _box(x,w,t):
    y=350-t/2; p=[(x,y),(x+w,y),(x+w,y+t),(x,y+t)]; return [[('moveTo',[p[0]])]+[('lineTo',[q]) for q in p[1:]]]
def _flare(x,w,t,f,d=46):
    a,b=350-t/2,350+t/2; X=x+w
    p=[(x,a-f),(x+d,a),(X-d,a),(X,a-f),(X,b+f),(X-d,b),(x+d,b),(x,b+f)]; return [[('moveTo',[p[0]])]+[('lineTo',[q]) for q in p[1:]]]
def dash(n):
    "(light contours, bold contours, light advance, bold advance)"
    wl,wb,sl,sb=LEN[n]; tl,tb=THICK[MODE]
    l,b=(_box(sl,wl,tl),_box(sb,wb,tb)) if MODE=='bar' else (_flare(sl,wl,tl,FL[0]),_flare(sb,wb,tb,FL[1]))
    return l,b,wl+2*sl,wb+2*sb
