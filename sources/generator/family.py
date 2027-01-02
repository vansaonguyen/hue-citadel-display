"""The letters of Hue Citadel Display as two compatible masters, Light and Bold: outlines, widths, spacing and features.
make_masters.py writes them to the UFO sources. Run that file, not this one."""
import math,os,re,unicodedata,copy
from fontTools.ttLib import TTFont
import latin as LT, roundness as RN, symbols as SY, wslant as WS, dash as DS, light_master as L, light_rest as LR, bold_master as B, joint
from spacing import SPACE; from quotes import quotes; import dots as DT, revise as RV; from crotch import crotch; from arms import arms
from tidy import tidy; from plain import plain as plain_corners; from shapes import NEW,QSPACE
SPACE['Q']=(SPACE['Q'][0],QSPACE[0],SPACE['Q'][2],QSPACE[1])
HERE=os.path.dirname(os.path.abspath(__file__)); P=L.BASE
F=TTFont(B.FONT); HM=F['hmtx']; ORDER=F.getGlyphOrder(); CMAP=dict(F.getBestCmap()); NEWG=[n for n in SY.SYM if os.environ.get('SYMBOLS','1')=='1' and n not in ORDER]; ORDER=ORDER+NEWG; CODES={n:SY.CODE[n] for n in NEWG}
if os.environ.get('LATIN','1')=='1': NEWG=NEWG+LT.ALL; ORDER=ORDER+LT.ALL; CODES.update(LT.CODE); SY.SYM.update(LT.SYM); SY.SIDE.update(LT.SIDE)
CMAP.update({u:n for n,u in CODES.items()}); SPACE.update({n:SY.SIDE[n] for n in NEWG if n in SY.SIDE}); SPACE['i']=SPACE['I']; LR.BTILDE=B.raw(F,'tildecomb')
CMAP.update({u:n+'comb' for u,n in {0x301:'acute',0x300:'grave',0x309:'hook',0x303:'tilde',0x323:'dotbelow',0x306:'breve',0x302:'circumflex'}.items() if n+'comb' in ORDER}); CMAP.update({u:n for u,n in LT.LOWER.items() if n in ORDER})
KERN0=open(os.path.join(HERE,'kerning.fea')).read()
TH=os.environ.get('TH','flat'); TUP=tuple(int(x) for x in os.environ.get('TUP','10,14').split(',')); SLASH=os.environ.get('SLASH','bold')
ACUTE=int(os.environ.get('ACUTE','16')); GRAVE=int(os.environ.get('GRAVE','16'))      # how far a single slanted tone sits off the centre of its letter (both 12 -> 16: Sao, 2026-12-31)
# HUẾ! : the tone reaches the exclamation mark. Opened in all three weights since 1.000 (the Bold needs more, its acute is wider).
# An accent that leans past its letter must not run into ! ? or ) : HUẾ! HUẾ? (HUẾ). At least CLEAR units stay free, in every weight.
CLEAR=22; MIN={('uni1EBE','exclam'):50,('uni1EC0','exclam'):50,('uni1EC2','exclam'):50}
def lean(t):
    out=[]
    for n in ORDER:
        if not n.startswith('uni') or n not in GL or max(y for c in lerp(*GL[n][:2],t) for v,a in c for x,y in a)<=735: continue
        l,b,al,ab=GL[n]; r=al+(ab-al)*t-ext(lerp(l,b,t))[2]
        for m in('exclam','question','parenright')+(('bracketright',) if 'bracketright' in GL else ()):
            L2,B2,_,_=GL[m]; g=r+ext(lerp(L2,B2,t))[0]; k=max(MIN.get((n,m),0),CLEAR-g)
            if k>=1: out.append((n,m,round(k)))
    return out
def widen(f):
    "the new letters join every rule of the letter they follow; a rule between two single letters stays one"
    cls={}; out=[]
    def names(t):
        r=[]
        for x in t.strip('[]').split(): r+=cls[x] if x[0]=='@' else [x]
        return r
    def more(t,i): N=names(t); return N+[n for n,k in LT.KERN.items() if k[i] in N and n in ORDER and n not in N]
    for ln in f.split('\n'):
        ln=re.sub('#.*','',ln); m=re.match(r'\s*(@\w+)\s*=\s*(\[.*?\]);',ln)
        if m: cls[m[1]]=names(m[2]); continue
        if 'pos ' not in ln: out.append(ln); continue
        for a,b,v in re.findall(r'pos\s+(\[.*?\]|\S+)\s+(\[.*?\]|\S+)\s+(-?\d+);',ln):
            A,B=more(a,0),more(b,1); single=a[0] not in '[@' and b[0] not in '[@'
            out.append('  pos %s %s %s;'%(a,b,v) if single and len(A)==len(B)==1 else '  %spos [%s] [%s] %s;'%('enum ' if single else '',' '.join(A),' '.join(B),v))
    return '\n'.join(out)
KERN0=widen(KERN0)
if os.environ.get('LATIN','1')!='0': KERN0=KERN0.replace('languagesystem latn dflt;','languagesystem latn dflt;\n'+'\n'.join('languagesystem latn %s;'%x for x in('TRK ','AZE ','CRT ','TAT ','KAZ ','ROM ','MOL ')))
KERN0=KERN0.replace('} kern;','''  # wide accents on I beside brackets and slashes
  pos [parenleft slash bracketleft braceleft] [uni00CE uni00CF uni012A] 22; pos [uni00CE uni00CF uni012A] [backslash braceright] 22;
} kern;''') if os.environ.get('LATIN','1')!='0' else KERN0
def kern0(t):
    pr=[lean(0),lean(1),lean(t)]; keys=sorted({q[:2] for p in pr[:2] for q in p}); d={q[:2]:q[2] for q in pr[2]}     # same pairs in every weight, so the masters stay compatible
    return KERN0.replace('feature kern {','feature kern {\n'+''.join('  pos %s %s %d;\n'%(*k,d.get(k,0)) for k in keys))
WALL=dict(Light=80,Regular=104,Bold=136); T=lambda w:(w-80)/56
# left and right space of the Light, measured from the stem (units)
ST,RD=66,52
SB=dict(A=(14,14),B=(ST,48),C=(RD,32),D=(ST,RD+2),Dcroat=(ST,RD+2),E=(ST,30),F=(ST,28),G=(RD,RD+2),H=(ST,ST),I=(ST,ST),J=(30,ST),K=(ST,30),L=(ST,18),M=(ST,ST),N=(ST,ST),O=(RD,RD),Q=(RD,RD),
 P=(ST,44),R=(ST,30),S=(48,48),T=(14,14),U=(ST,ST),V=(30,30),W=(30,30),X=(30,30),Y=(30,30),Z=(28,28),Ohorn=(RD,46),Uhorn=(ST,50),
 zero=(RD,RD),one=(18,ST),two=(48,46),three=(40,48),four=(16,46),five=(54,48),six=(RD,48),seven=(18,18),eight=(50,50),nine=(48,RD),
 period=(26,26),comma=(26,26),colon=(28,28),semicolon=(26,26),exclam=(34,34),question=(34,34),periodcentered=(34,34),hyphen=(28,28),endash=(20,20),emdash=(20,20),slash=(8,8),
 quotesingle=(26,26),quotedbl=(26,26),quoteright=(22,22),quoteleft=(22,22),quotedblright=(22,22),quotedblleft=(22,22),parenleft=(32,14),parenright=(14,32))
def ext(d): q=[z for c in d for v,a in c for z in a]; xs=[x for x,_ in q]; ys=[y for _,y in q]; return min(xs),min(ys),max(xs),max(ys)
def shift(d,dx,dy): return [[(v,[(x+dx,y+dy) for x,y in a]) for v,a in c] for c in d]
FIXED={'I':P['wall']}; 
def body(n):
    "width from the outside of the left stem to the outside of the right one, flares and bars not counted"
    if n in L.WD: return L.WD[n]*P['width'] if n!='I' else P['wall']
    x0,_,x1,_=ext(pair(n)[0]); f=P['flare']
    if n in('F','L','B'): return x1
    if n=='J': return x1-f
    if n in('K','V','W'): return x1-f-(3 if n=='K' else 0)
    if n in('R',): return x1-f
    if n in('X','Y'): return x1-f-3
    if n=='one' or n=='seven': return x1-(f if n=='one' else 0)
    if n=='exclam': return x1-x0
    return x1
COMB={0x301:'acute',0x300:'grave',0x309:'hook',0x303:'tilde',0x323:'dotbelow',0x306:'breve',0x302:'circumflex',**LT.COMB}
def deep(d,h,dep,sx):
    "Sao, 2026-12-30: the tilde as tall as the circumflex, with a deeper wave. The round ends keep their radius"
    x0,y0,x1,y1=ext(d); old=y1-y0; nb=max(y for c in d for v,a in c for x,y in a if abs(x)<x1*.5 and y<y0+old*.4)-y0; k=dep/nb
    def f(x,y):
        lo=y<(y0+y1)/2; e=y-y0 if lo else y1-y
        if abs(x)<x1*.5: e*=k
        return x*sx,(735+e if lo else 735+h-e)
    return [[(v,[f(x,y) for x,y in a]) for v,a in c] for c in d]
EVEN={'H':{(229,0):(221,0),(229,700):(221,700),(262,0):(270,0),(262,700):(270,700)},'U':{(229,700):(221,700),(262,700):(270,700)}}      # flares as wide inside as outside, as on I and J (Sao, 2026-12-30)
EVEN['Uhorn']=EVEN['U']
EVEN.update(P={(214,0):(205,0)},F={(243,0):(221,0)})      # and the feet of P and F
def even(n,b):
    m=EVEN.get(n,{}); b=[[(v,[m.get((round(x),round(y)),(x,y)) for x,y in a]) for v,a in c] for c in b]
    if n in('U','Uhorn'): b=[[(v,[(70,y) if round(x)==72 else (x,y) for x,y in a]) for v,a in c] for c in b]      # left wall upright, it leaned 2 units
    return b
CACHE={}
def thick(d,k):
    X=lambda x,y,m:x+(k if x>m[y] else 0)
    P=[q for c in d for v,a in c for q in a]; m={y:sum({x for x,Y in P if Y==y})/len({x for x,Y in P if Y==y}) for y in {y for _,y in P}}
    return [[(v,[(X(x,y,m),y) for x,y in a]) for v,a in c] for c in d]
if DT.MODE=='all':      # the space beside the smaller marks stays as it was
    SPACE.update(period=(26,26,23,24),comma=(26,26,23,24),exclam=(34,34,27,27),periodcentered=(34,34,31,31),quoteright=(22,22,20,19),quoteleft=(22,22,20,19),quotedblright=(22,22,20,19),quotedblleft=(22,22,20,19))
def pair(n):
    "both masters of a drawn shape, with the fewest points"
    if n in LT.MARKS: return LT.MARKS[n](0),LT.MARKS[n](1)
    if n not in CACHE:
        l,b=(NEW[n](0),NEW[n](1)) if n in NEW else (L.light(n,P),B.bold(F,n))
        if n in('O','Ohorn'): b=[[(v,[(366,20),(394,49),(394,83)] if tuple(a[-1])==(394,75) else [(331,690),*a[1:]] if tuple(a[0])==(330,690) else a) for v,a in c] for c in b]      # lower right corner as the other three
        if n=='tildecomb': l,b=deep(l,96,37,.98),deep(b,103,35,.97)
        if n=='W': b=joint.w(b)
        if n=='slash' and SLASH=='bold': l,b=[thick(z,k) for z,k in((l,10),(b,24))]
        b=even(n,b)
        CACHE[n]=tidy(l,b) if os.environ.get('TIDY','1')=='1' else (l,b)
        CACHE[n]=plain_corners(n,*CACHE[n])
        if n in('O','Ohorn','Q','C','G','S','two','five','six','nine','question'): CACHE[n]=(CACHE[n][0],RN.even(CACHE[n][1]))
        if n=='Ohorn': CACHE[n]=(CACHE[n][0],RN.roof(CACHE[n][1]))
        if n=='W': CACHE[n]=(CACHE[n][0],WS.bold(CACHE[n][1]))
        CACHE[n]=quotes(n,*CACHE[n])
        CACHE[n]=DT.dots(n,*CACHE[n])
        if n in RV.EDIT: CACHE[n]=(CACHE[n][0],RV.EDIT[n](CACHE[n][1]))
        if n=='four': CACHE[n]=tuple(RV.four(d,i) for i,d in enumerate(CACHE[n]))
        CACHE[n]=tuple(arms(n,crotch(n,d,i),i) for i,d in enumerate(CACHE[n]))
    return CACHE[n]
LT.PAIR=pair
def base(n):
    "(light contours, bold contours, light advance, bold advance)"
    if n=='ampersand' and SY.AMP=='six': return SY.SYM[n](0,pair('six')[0]),SY.SYM[n](1,pair('six')[1]),0,0
    if n in NEWG and not n.endswith('comb'): S=pair('S'); return SY.SYM[n](0,S),SY.SYM[n](1,S),0,0
    if n in DS.LEN and DS.MODE!='now': return DS.dash(n)
    l,b=pair(n)
    if n.endswith('comb'): return l,b,0,0
    lb,rb=SB[n]
    if n=='exclam': l=shift(l,-ext(l)[0],0)
    return shift(l,lb,0),b,round(lb+body(n)+rb),HM[n][0]
def centre(n):
    k={'Ohorn':'O','Uhorn':'U'}.get(n,n); l,b,_,_=base(k); el,eb=ext(l),ext(b)
    if k in 'OU': eb=ext(pair(k)[1])
    return (el[0]+el[2])/2,(eb[0]+eb[2])/2
def tilde_beside_horn(d,x0,narrow):
    w=ext(d); s=w[2]-w[0]
    if TH=='flat': k=(s-narrow)/s; return [[(v,[(w[0]+(x-w[0])*k,w[1]+(y-w[1])*.8) for x,y in a]) for v,a in c] for c in d]
    return [[(v,[(x-narrow*min(1,max(0,(x-w[0]-x0*s)/(.357*s))),y) for x,y in a]) for v,a in c] for c in d]
def compose(ch):
    nfd=[ord(c) for c in unicodedata.normalize('NFD',ch)]; bn=chr(nfd[0])+('horn' if 0x31b in nfd else ''); ms=[COMB[m] for m in nfd[1:] if m in COMB]
    ms.sort(key=lambda m:0 if m in('breve','circumflex') else 1); l,b,al,ab=base(bn); cl,cb=centre(bn); l,b=list(l),list(b)
    above=[m for m in ms if m!='dotbelow']
    if ch in 'ĢĶĻŅŖ': ms=['commaaccent']
    if ch=='Ľ': q=[LT.lcaron(0,l),LT.lcaron(1,b)]; l+=q[0]; b+=[[(v,[(x,y) for x,y in a]) for v,a in c] for c in q[1]]; return l,b,al+44,ab+52
    if ch=='Ĺ': cl,cb=ext(l)[0]+54,ext(b)[0]+84      # over the stem
    if ms and ms[0] in('cedilla','ogonek'): return LT.attach(ms[0],ch,l,0),LT.attach(ms[0],ch,b,1),al,ab
    for i,m in enumerate(ms):
        ml,mb=pair(m+'comb'); dl=db=(0,0)
        if m=='dotbelow': dl=db=(0,-3)
        if ch=='Ī': ml,mb=[[[(v,[(x*.78,y) for x,y in a]) for v,a in c] for c in q] for q in(ml,mb)]      # the bar is much wider than I
        if m=='acute': dl,db=(ACUTE,0),(ACUTE,0)
        if m=='grave': dl,db=(-GRAVE,0),(-GRAVE,0)
        if m=='tilde' and 'horn' in bn:
            hl=min(x for c in l for v,a in c for x,y in a if y>716); hb=min(x for c in b for v,a in c for x,y in a if y>730)
            ml,mb=tilde_beside_horn(ml,.32,40),tilde_beside_horn(mb,.32,50); dl=(hl-22-ext(ml)[2]-cl,0); db=(hb-24-ext(mb)[2]-cb,0)
            if TH=='flat': dl,db=(dl[0],TUP[0]),(db[0],TUP[1])
        elif len(above)>1 and m==above[1]:
            if above[0]=='circumflex':
                dl,db={'acute':((160,76),(179,84)),'grave':((100,76),(123,78)),'hook':((152,56),(181,60)),'tilde':((0,118),(0,129))}[m]
            else: dx={'acute':ACUTE,'grave':-GRAVE}.get(m,0); dl,db=(dx,118),(dx,129)
        if len(above)>1 and m==above[1] and RV.TONE: dl,db=[RV.lift(q,shift(mk,c+o[0],o[1]),o,above[0],m,i) for i,(q,mk,c,o) in enumerate(((l,ml,cl,dl),(b,mb,cb,db)))]
        l+=shift(ml,cl+dl[0],dl[1]); b+=shift(mb,cb+db[0],db[1])
    return l,b,al,ab
def glyph(n):
    if n.startswith('uni'): return compose(chr(int(n[3:],16)))
    return base(n)
def lerp(l,b,t): return [[(v,[(x+(X-x)*t,y+(Y-y)*t) for (x,y),(X,Y) in zip(a,A)]) for (v,a),(_,A) in zip(c,C)] for c,C in zip(l,b)]
def draw(d,pen,clean):
    for c in d:
        p=tuple(round(z) for z in c[0][1][0]); s=p; out=[]
        for v,a in c[1:]:
            a=[(round(x),round(y)) for x,y in a]
            if clean and all(q==p for q in a): continue
            out.append((v,a)); p=a[-1]
        if clean and out and out[-1][0]=='lineTo' and out[-1][1][-1]==s: out.pop()
        pen.moveTo(s)
        for v,a in out: getattr(pen,v)(*a)
        pen.closePath()
GL={n:glyph(n) for n in ORDER if n not in('.notdef','space')}
def plain(n):
    "the letter whose spacing a glyph follows"
    if not n.startswith('uni'): return n
    d=unicodedata.normalize('NFD',chr(int(n[3:],16))); return d[0]+('horn' if '\u031b' in d else '')
def respace(gl):
    out,sh={},{}
    for n,(l,b,al,ab) in gl.items():
        p=plain(n)
        if p not in SPACE: out[n]=gl[n]; continue
        L0,B0,wl,wb=gl[p]; el,eb=ext(L0),ext(B0); a,c,d,e=SPACE[p]; dl,db=a-round(el[0]),d-round(eb[0])
        out[n]=(shift(l,dl,0),shift(b,db,0),al+dl+c-(wl-round(el[2])),ab+db+e-(wb-round(eb[2]))); sh[n]=(dl,db)
    return out,sh
RAW=GL; GL,SH=respace(GL)
import tabular as TB
TF=TB.add(RAW,GL,SH,shift,ext) if os.environ.get('TNUM','1')=='1' else []
for n in('one','four') if TF else ():      # 1.016, Sao: the 1 with a foot and the 4 with the long terminal are the normal figures too
    for q in(RAW,GL,SH): q[n]=q[n+'.tf']
if TF: TF_=TF+['uni2007']; ORDER=ORDER+TF_; NEWG=NEWG+TF_; CMAP[0x2007]='uni2007'      # 2007: a blank as wide as a figure
COPY='Copyright 2026 The Hue Citadel Display Project Authors (https://github.com/vansaonguyen/hue-citadel-display)'
LIC='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'
BOX=[f(ext(lerp(*GL[n][:2],t))[k] for n in GL for t in(0,1)) for f,k in((max,3),(min,1))]      # highest and lowest point of the family
def features():
    "letters typed as base + accent (NFD) become the drawn letter; other pairs get the accent centred over the letter"
    G={u:n for u,n in CMAP.items()}; M={u:n+'comb' for u,n in COMB.items() if n+'comb' in ORDER}; L=[]
    for n in ORDER:
        if not n.startswith('uni'): continue
        c=chr(int(n[3:],16)); d=unicodedata.normalize('NFD',c)
        for i in range(len(d)-1,0,-1):
            h=unicodedata.normalize('NFC',d[:i]); r=[ord(x) for x in d[i:]]
            if len(h)==1 and G.get(ord(h)) and all(x in M for x in r):
                L.append((len(r),'  sub %s %s by %s;'%(G[ord(h)],' '.join(M[x] for x in r),n)))
                if len(r)==2: L.append((2,'  sub %s %s %s by %s;'%(G[ord(h)],M[r[1]],M[r[0]],n)))
        if len(d)==2 or 0x323 in map(ord,d):
            q=[x for x in d[1:] if ord(x)!=0x323]
            if len(q)==1 and len(d)==3:
                h=unicodedata.normalize('NFC',d[0]+q[0])
                if len(h)==1 and G.get(ord(h)) : L.append((1,'  sub %s %s by %s;'%(G[ord(h)],M[0x323],n)))
    L=[x for _,x in sorted(set(L),key=lambda z:(-z[0],z[1]))]
    pre=''
    if 'i' in ORDER: pre='feature locl {\n  script latn;\n'+''.join('  language %s;\n  sub i by uni0130;\n'%x for x in('TRK ','AZE ','CRT ','TAT ','KAZ '))+''.join('  language %s;\n  sub uni015E by uni0218;\n'%x for x in('ROM ','MOL '))+'} locl;\nfeature ccmp { lookup small_i { sub i by I; } small_i; } ccmp;\n'
    out=pre+'feature ccmp {\n'+'\n'.join(L)+'\n} ccmp;\n'
    return out
LOWMARKS='dotbelowcomb','cedillacomb','ogonekcomb','commaaccentcomb'
def anchors(n,i):
    "where a loose accent sits on a letter; the accents carry the other half of the pair"
    if n.endswith('comb'): return [('_bottom',0,-35)] if n in LOWMARKS else [('_top',0,735)]
    if len(n)==1 and n.isalpha(): e=ext(GL[n][i]); x=round((e[0]+e[2])/2); return [('top',x,735),('bottom',x,-35)]
    return []
def kerning(t):
    """{(left,right): value} from the rules of kerning.fea. A rule between two glyphs beats a rule between groups, and the first rule beats
    a later one. Worked out here, because compilers treat groups that overlap in different ways: fontTools before 4.67 or so lost 4037 pairs."""
    one,many={},{}
    for a,b,v in re.findall(r'pos\s+(\[.*?\]|\S+)\s+(\[.*?\]|\S+)\s+(-?\d+);',kern0(t)):
        d=many if a[0]=='[' or b[0]=='[' else one
        for l in a.strip('[]').split():
            for q in b.strip('[]').split(): d.setdefault((l,q),int(v))
    return {k:v for k,v in {**many,**one}.items() if v}
