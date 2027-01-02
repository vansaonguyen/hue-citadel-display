"""W with the slant of A (Sao, 2026-12-30). WSLANT=now (1.007), sao (Sao's redraw, cleaned and made even), slim (chosen by Sao, the default: same outer slant, slimmer middle, every edge at one angle).
Bold only: the Light already leans like A (9.1 against 9.6 degrees)."""
import os,math
MODE=os.environ.get('WSLANT','slim')
def _half_sao():
    "right half, x from the centre, from the middle top round to the middle foot"
    return dict(mt=(82,700),mk=(71.5,654),f1=(106,410),f2=(141,410),ik=(164,654),it=(154,700),ot=(317,700),ok=(298,654),fk=(211,45),ft=(216,0),gt=(53,0),gk=(58,45),lo=(10,278))
def _half_slim(ang=8.1,mid=53,arm=132,floor=36,up=394,low=284,lf=18):
    t=math.tan(math.radians(ang)); f1=mid+(654-up)*t; ik=f1+floor+(654-up)*t; ok=ik+arm; fk=ok-(654-45)*t; gk=lf+(low-45)*t
    return dict(mt=(mid+3,700),mk=(mid,654),f1=(f1,up),f2=(f1+floor,up),ik=(ik,654),it=(ik-10,700),ot=(ok+20,700),ok=(ok,654),fk=(fk,45),ft=(fk+4,0),gt=(gk-4,0),gk=(gk,45),lo=(lf,low))
R=['ot','ok','fk','ft','gt','gk','lo']; U=['it','ik','f2','f1','mk','mt']      # the outline runs: left tip, down the left outside, feet, up the right outside, then the top edge back
def bold(d):
    if MODE=='now': return d
    h=_half_sao() if MODE=='sao' else _half_slim(); c=d[0]; P=[a[-1] for v,a in c]; assert len(P)==26 and P[0][1]>690 and P[0][0]==min(x for x,y in P),P
    x0=P[0][0]+h['ot'][0]; l=lambda k:(x0-h[k][0],h[k][1]); r=lambda k:(x0+h[k][0],h[k][1])
    q=[l(k) for k in R]+[r(k) for k in R[::-1]]+[r(k) for k in U]+[l(k) for k in U[::-1]]
    assert len(q)==26; return [[(v,[p]) for (v,a),p in zip(c,q)]]
