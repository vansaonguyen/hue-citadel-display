"""The approved Bold with a few extra points, so the Light can interpolate with it. The shape does not change by a single unit.
Reads the finished 0.4 font; never writes to it."""
import os,joint
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from light_master import split
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','build','bold-drawing','HueCitadelDisplay-Bold.otf')
def raw(font,n):
    q=RecordingPen(); font.getGlyphSet()[n].draw(q); out=[]
    for v,a in q.value:
        if v=='moveTo': out.append([])
        if v!='closePath': out[-1].append((v,list(a)))
    return out
def edit(cs,pt,what,arg=None,nth=0):
    "act on the nth segment that ends at pt"
    for c in cs:
        for i,(v,a) in enumerate(c):
            if v!='moveTo' and a[-1]==pt:
                if nth: nth-=1; continue
                p0=c[i-1][1][-1]
                if what=='zero': c.insert(i+1,('lineTo',[pt]))                    # a point that opens into a flat
                if what=='split': s,t=split((p0,*a),.5); r=lambda z:[tuple(q) for q in z[1:]]; c[i:i+1]=[('curveTo',r(s)),('curveTo',r(t))]
                if what=='curve': b=pt; c[i]=('curveTo',[(p0[0]+(b[0]-p0[0])/3,p0[1]+(b[1]-p0[1])/3),(p0[0]+2*(b[0]-p0[0])/3,p0[1]+2*(b[1]-p0[1])/3),b])
                if what=='on': c[i:i]=[('lineTo',[q]) for q in arg]                # points on the straight line that ends at pt
                return
    raise KeyError(pt)
# Sao's redraw of N, 2026-12-30, two screenshots. 1: heads and feet of the diagonal upright, narrower notches.
# 2: the stems widen inward to meet those ends, so stem edge and diagonal end are one vertical line (211 and 307).
# 3, option A: the free stem ends keep a small inner flare of 12 units (foot of the left stem, head of the right one).
MOVES={'N':{(313,0):(307,0),(306,46):(307,46),(236,275):(229,275),(282,425):(289,425),(205,700):(211,700),
 (209,0):(223,0),(194,46):(211,46),(194,275):(211,275),(308,700):(295,700),(324,655):(307,655),(324,425):(307,425)}}
DBAR=int(os.environ.get('DBAR','26'))
EDITS={'O':[((218,123),'zero'),((218,574),'zero')],
 'Ohorn':[((218,123),'zero'),((218,574),'zero'),((331,677),'curve')],
 'S':[((218,574),'zero'),((218,123),'zero')],
 'U':[((245,129),'zero')],'Uhorn':[((245,129),'zero')],
 'G':[((223,123),'split'),((223,123),'zero'),((179,152),'split'),((223,573),'split'),((223,573),'zero'),((267,545),'split')],
 'C':[((218,123),'zero'),((218,574),'zero')],'Q':[((218,123),'zero'),((218,574),'zero')],'J':[((209,129),'zero')],
 'B':[((246,570),'zero'),((246,409),'zero'),((246,284),'zero'),((246,130),'zero')],
 'zero':[((207,573),'zero'),((207,127),'zero')],'two':[((219,574),'zero')],'three':[((219,127),'zero')],'five':[((230,126),'zero')],
 'six':[((219,574),'zero'),((219,126),'zero')],'nine':[((219,126),'zero'),((219,574),'zero')],
 'eight':[((219,573),'zero'),((219,398),'zero'),((219,302),'zero'),((219,127),'zero')],'question':[((219,574),'zero')],
 'Dcroat':[((205,570),'on',[(205,275),(205+DBAR,275),(205+DBAR,275),(205+DBAR,425),(205+DBAR,425),(205,425)])]}
def bold(font,n):
    cs=raw(font,n); mv=MOVES.get(n,{})
    cs=[[(v,[mv.get(tuple(q),tuple(q)) for q in a]) for v,a in c] for c in cs]
    if n=='B':   # refined notch at the waist, same height as the 8 (Sao, 2026-12-30): x 366, y 334-359, round corners 54 and 31
        c=cs[0]; i=next(i for i,(v,a) in enumerate(c) if tuple(a[-1])==(420,302)); k=.5523
        c[i:i+3]=[('lineTo',[(420,280)]),('curveTo',[(420,280+k*54),(366+k*54,334),(366,334)]),('lineTo',[(366,359)]),('curveTo',[(366+k*31,359),(397,390-k*31),(397,390)])]
    if n in ('V','Y'): cs=joint.apply(n,cs,'bold')
    for e in EDITS.get(n,[]): edit(cs,*e)
    return cs
