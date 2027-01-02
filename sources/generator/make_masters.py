"""Writes the two UFO masters and the designspace from the drawing code.
Run: python3 make_masters.py [folder]      without a folder it writes to sources/"""
import math,os,sys,unicodedata,subprocess
from collections import Counter,defaultdict
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..'))
subprocess.run([sys.executable,os.path.join(HERE,'bold_drawing.py')],check=True)      # Sao's SVG drawings -> the first Bold
import family as F, tabular as TB
import ufoLib2
from ufoLib2.objects import Anchor,Component
from fontTools.designspaceLib import DesignSpaceDocument
VERSION=(1,24); NAME='Hue Citadel Display'; STYLES=(('Light',300,72),('Regular',400,88),('Medium',500,104),('SemiBold',600,120),('Bold',700,136))      # style, weight, wall of I in units: even steps of 16 (Sao, 2027-01-02)
DRAWN_LIGHT=80      # the Light is drawn with this wall; lighter() takes it on to 72 along the line from Bold to Light
# The last glyph must not be as wide as the one before it: compilers shorten the table of widths then, which OpenType does not allow for CFF fonts.
TAB=[n for n in F.ORDER if n.endswith('.tf')]+['uni2007']; ORDER=[n for n in F.ORDER if n not in TAB]; i=ORDER.index('nine')+1; ORDER=ORDER[:i]+TAB+ORDER[i:]
CODES=defaultdict(list)
for c,n in sorted(F.CMAP.items()): CODES[n].append(c)
def outline(n,i):
    "contours of a master in whole units, in place"
    return F.shift([[(v,[(round(x),round(y)) for x,y in a]) for v,a in c] for c in F.RAW[n][i]],F.SH.get(n,(0,0))[i],0)
DRAWN={n:tuple(outline(n,i) for i in(0,1)) for n in ORDER if n in F.RAW}
def offset(part,whole):
    "how far part has to move to lie on whole, or None"
    (x,y),(X,Y)=part[0][0][1][0],whole[0][0][1][0]; d=(X-x,Y-y)
    return d if F.shift(part,*d)==whole else None
def parts(n):
    """An accented letter as components, as long as that gives the very same outline in both masters. Accents that are adapted to their letter
    (the tilde beside the horn, the cedilla that grows out of the foot) stay drawn."""
    if n.endswith('.tf'): names=[n[:-3]]
    elif n.startswith('uni') and n in F.RAW:
        d=unicodedata.normalize('NFD',chr(int(n[3:],16))); horn='\u031b' in d; base=d[0]+('horn' if horn else ''); ms=[F.COMB[ord(c)]+'comb' for c in d[1:] if ord(c) in F.COMB]
        ms.sort(key=lambda m:0 if m in('brevecomb','circumflexcomb') else 1)
        if chr(int(n[3:],16)) in 'ĢĶĻŅŖ': ms=['commaaccentcomb']
        names=[base]+ms
    elif n=='i': names=['I']
    else: return None
    if any(m not in DRAWN for m in names) or n in('uni010E','uni0164'): return None      # Ď Ť: drawn, because ď ť share them and font tests reject a caron component there
    res=[]; at=0
    for m in names:
        k=len(DRAWN[m][0]); o=[offset(DRAWN[m][i],DRAWN[n][i][at:at+k]) if len(DRAWN[n][i])>=at+k else None for i in(0,1)]; at+=k
        if None in o: return None
        res.append((m,o))
    return res if at==len(DRAWN[n][0]) else None
# --- kerning: one left and one right group per plain letter, exceptions as pairs ---
def groups():
    K=[F.kerning(t) for t in(0,1)]; keys=set(K[0])|set(K[1]); val=lambda a,b:(K[0].get((a,b),0),K[1].get((a,b),0))
    side=[defaultdict(list),defaultdict(list)]
    for s in(0,1):
        used={k[s] for k in keys}
        for n in ORDER:
            if n in used: side[s][F.plain(n)].append(n)
    G=[{'public.kern%d.%s'%(s+1,k):v for k,v in side[s].items() if len(v)>1} for s in(0,1)]; of=[{n:k for k,v in g.items() for n in v} for g in G]
    cells=defaultdict(dict); L=[n for v in side[0].values() for n in v]; R=[n for v in side[1].values() for n in v]
    for a in L:
        for b in R: cells[of[0].get(a,a),of[1].get(b,b)][a,b]=val(a,b)
    kern={}
    for c,d in cells.items():
        most=Counter(d.values()).most_common(1)[0][0]
        if most!=(0,0): kern[c]=most
        for p,v in d.items():
            if v!=most: kern[p]=v
    look=lambda a,b:next((kern[k] for k in((a,b),(a,of[1].get(b)),(of[0].get(a),b),(of[0].get(a),of[1].get(b))) if k in kern),(0,0))
    assert all(look(a,b)==val(a,b) for a in ORDER for b in ORDER)
    return {**G[0],**G[1]},kern,len(keys)
GROUPS,KERN,PAIRS=groups()
def info(o,i,style,wt):
    o.familyName=NAME; o.styleName=style; o.versionMajor,o.versionMinor=VERSION; o.copyright=F.COPY; o.unitsPerEm=1000
    o.ascender,o.descender,o.capHeight,o.xHeight=1000,-300,700,700      # capitals only, so the small letters are as tall; 300 above and 300 below them, so they sit centred in the line (1.024)
    o.openTypeNameDesigner='Sao Nguyen'; o.openTypeNameLicense=F.LIC; o.openTypeNameLicenseURL='https://openfontlicense.org'; o.openTypeNameVersion='Version %d.%03d'%VERSION
    o.openTypeHheaAscender=o.openTypeOS2TypoAscender=1000; o.openTypeHheaDescender=o.openTypeOS2TypoDescender=-300; o.openTypeHheaLineGap=o.openTypeOS2TypoLineGap=0
    o.openTypeOS2WinAscent=math.ceil(F.BOX[0]); o.openTypeOS2WinDescent=math.ceil(-F.BOX[1]); o.openTypeOS2WeightClass=wt; o.openTypeOS2Type=[]; o.openTypeOS2VendorID='NONE'
    o.openTypeOS2Selection=[7]; o.openTypeOS2CodePageRanges=[0,1,4,7,8]
    # one thickness for the whole family, so underlined words in two weights share one line; it runs below the dot of the nang tone
    o.postscriptUnderlineThickness=63; o.postscriptUnderlinePosition=(-135,-175)[i]; o.openTypeOS2StrikeoutSize=63; o.openTypeOS2StrikeoutPosition=381
def master(i,style,wt):
    f=ufoLib2.Font(); info(f.info,i,style,wt); comps=0
    for n in ORDER:
        g=f.newGlyph(n); g.unicodes=CODES.get(n,[]); pen=g.getPen()
        if n=='.notdef': g.width=500; F.draw([[('moveTo',[(50,0)]),('lineTo',[(450,0)]),('lineTo',[(450,700)]),('lineTo',[(50,700)])]],pen,False); continue
        if n=='space': g.width=(236,260)[i]; continue
        if n=='uni2007': g.width=TB.W[i]; continue
        g.width=F.GL[n][2+i]; p=parts(n)
        if p:
            comps+=1
            for m,o in p: g.components.append(Component(m,(1,0,0,1,*o[i])))
        else: F.draw(DRAWN[n][i],pen,False)
        for name,x,y in F.anchors(n,i): g.anchors.append(Anchor(x,y,name))
    for k,v in GROUPS.items(): f.groups[k]=v
    for k,v in KERN.items(): f.kerning[k]=v[i]
    f.features.text='\n'.join(l for l in F.KERN0.split('\n') if l.startswith('languagesystem'))+'\n'+F.features()+TB.fea(F.TF)
    f.lib['public.glyphOrder']=list(ORDER); f.lib['public.openTypeCategories']={n:'mark' if n.endswith('comb') else 'base' for n in ORDER if n.endswith('comb') or (len(n)==1 and n.isalpha())}
    f.save(os.path.join(OUT,f'HueCitadelDisplay-{style}.ufo'),overwrite=True); return comps
def lighter():
    "The drawn Light, made thinner: every point, width and kerning value moves on by the same share of its way from Bold to Light."
    light,bold=(ufoLib2.Font.open(os.path.join(OUT,f'HueCitadelDisplay-{s}.ufo'),lazy=False) for s in('Light','Bold'))
    k=(STYLES[0][2]-DRAWN_LIGHT)/(STYLES[-1][2]-DRAWN_LIGHT); on=lambda a,b:round(a+(b-a)*k)
    for g in light:
        h=bold[g.name]; g.width=on(g.width,h.width)
        for c,d in zip(g.contours,h.contours,strict=True):
            for p,q in zip(c.points,d.points,strict=True): p.x,p.y=on(p.x,q.x),on(p.y,q.y)
        for c,d in zip(g.components,h.components,strict=True):
            a,b=c.transformation,d.transformation; c.transformation=(*a[:4],on(a[4],b[4]),on(a[5],b[5]))
        for a,b in zip(g.anchors,h.anchors,strict=True):
            assert a.name==b.name; a.x,a.y=on(a.x,b.x),on(a.y,b.y)
    for p in light.kerning: light.kerning[p]=on(light.kerning[p],bold.kerning[p])
    light.save(overwrite=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    c=[master(i,s,w) for i,(s,w) in enumerate((('Light',300),('Bold',700)))]
    lighter()
    doc=DesignSpaceDocument(); doc.addAxisDescriptor(tag='wght',name='Weight',minimum=300,default=300,maximum=700,map=[(w,x) for _,w,x in STYLES])
    for s,x in(('Light',STYLES[0][2]),('Bold',STYLES[-1][2])): doc.addSourceDescriptor(path=os.path.join(OUT,f'HueCitadelDisplay-{s}.ufo'),name=s,location={'Weight':x},familyName=NAME,styleName=s)
    for s,w,x in STYLES:
        m=dict(styleMapFamilyName=NAME+' '+s,styleMapStyleName='regular') if s not in('Regular','Bold') else dict(styleMapFamilyName=NAME,styleMapStyleName=s.lower())
        doc.addInstanceDescriptor(filename=f'instances/HueCitadelDisplay-{s}.ufo',name=s,familyName=NAME,styleName=s,postScriptFontName='HueCitadelDisplay-'+s,location={'Weight':x},**m)
    doc.write(os.path.join(OUT,'HueCitadelDisplay.designspace'))
    print(len(ORDER),'glyphs,',c[0],'of them made of components;',PAIRS,'kerning pairs in',len(KERN),'rules')
