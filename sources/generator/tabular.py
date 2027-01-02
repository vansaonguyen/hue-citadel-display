"""Figures of equal width (feature tnum), as wide as + − × =: 406 Light, 440 Bold. The outlines are those of the normal figures, set in the middle of the width.
Only two are drawn anew: 1 gets a foot (ONETF=narrow keeps the normal 1, with space around it), and the body of the 4 is narrower in Bold.
The currency signs get the same width, so a price column can mix them. . , : keep their own width: they stand alone in their column, and : is already in the middle of the height."""
import os
W=(406,440)
FIG='zero one two three four five six seven eight nine'.split(); CUR='dollar Euro dong sterling yen cent'.split()
FOOT=tuple(int(x) for x in os.environ.get('FOOT','280,364').split(','))      # width of the foot of the 1 (Light, Bold)
RIGHT=tuple(int(x) for x in os.environ.get('RIGHT','48,24').split(','))      # space at the right of the 1
SLANT=tuple(int(x) for x in os.environ.get('SLANT','15,28').split(','))      # how much the ends of the foot lean, Bold after Sao's second drawing ("less slanted")
def one(b):
    """Foot after Sao's drawing: a plain bar whose ends lean a little, no points upward. Sao: "reduce the spaces on the right side":
    the column cannot get narrower, so the foot is wider and the 1 stands further right (RIGHT). The flag reaches as far left as the foot."""
    x,s,f,h=((86,80,14,75),(114,149,16,127))[b]; c=x+s/2; w=FOOT[b]/2; v=SLANT[b]; L=round(c-w); R=round(c+w); n=x-L
    o,a,k=((78/86,72/86,590),(86/94,70/94,559))[b]      # slopes of the flag of the normal 1
    return [[('moveTo',[(L,0)])]+[('lineTo',[q]) for q in((R,0),(R-v,h),(x+s,h),(x+s,654),(x+s+f,700),(x,700),(L,round(700-o*n)),(L,round(k-a*n)),(x,k),(x,h),(L+v,h))]]
def four(l,b):
    """Bold: the body is 24 units narrower, so that the long terminal has room beside the next figure (44). The diagonal gets steeper and keeps its thickness."""
    n=24; tip=[p for c in b for v,a in c for p in a]; x0=min(x for x,y in tip); (ax,ay),(bx,by)=(x0,297),(250,700)
    c0,ct=(155,297),(260,478); k0=(bx-ax)/(by-ay); k1=(bx-ax-n)/(by-ay); w=(c0[0]-ax)*((1+k1*k1)/(1+k0*k0))**.5; cx=round(ax+n+w); top=round(297+(260-cx)/k1)
    return l,[[(v,[(x+n,y) if abs(x-x0)<1 else (cx,y) if (x,y)==c0 else (x,top) if (x,y)==ct else (x,y) for x,y in a]) for v,a in c] for c in b]
def add(raw,gl,sh,shift,ext):
    out=[]
    for n in FIG+[c for c in CUR if c in raw]:
        l,b=raw[n][:2]; m=n+'.tf'
        if n=='one' and os.environ.get('ONETF','foot')=='foot': l,b=one(0),one(1)
        if n=='four': l,b=four(l,b)
        if n in('one','four'): d=[round((W[i]-(ext(z)[2]-ext(z)[0]))/2-ext(z)[0]) for i,z in enumerate((l,b))]      # ink in the middle
        if n=='one' and os.environ.get('ONETF','foot')=='foot': d=[W[i]-RIGHT[i]-ext(z)[2] for i,z in enumerate((l,b))]
        elif n not in('one','four'): d=[sh.get(n,(0,0))[i]+round((W[i]-gl[n][2+i])/2) for i in(0,1)]                       # keeps the balance of the normal figure
        raw[m]=(l,b,0,0); sh[m]=tuple(d); gl[m]=(shift(l,d[0],0),shift(b,d[1],0),*W); out.append(m)
    return out
def fea(names): return 'feature tnum {\n'+''.join('  sub %s by %s;\n'%(n[:-3],n) for n in names)+'} tnum;\n'
