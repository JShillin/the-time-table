# Writes board/index.html. Static output: no scripts on the page.
import math, sys
sys.path.insert(0,'/home/user/cosmic-casino/teams/a/src')
RIFF=[0,0,2,2,1,3,3,0,0,1,1,4,2,2,1,0]
def riff(levels,sw,lh,r0,off=0,x0=0,y0=0,close=True):
    """sixteen-step bassline as an SVG path with concentric rounded corners (y grows downward)"""
    v=[(x0,levels[0]*lh)]
    for i in range(1,len(levels)):
        if levels[i]!=levels[i-1]: v+=[(x0+i*sw,levels[i-1]*lh),(x0+i*sw,levels[i]*lh)]
    v.append((x0+len(levels)*sw,levels[-1]*lh)); d=f'M{v[0][0]:.1f} {y0-(v[0][1]+off):.1f}'
    for a,b,c in zip(v,v[1:],v[2:]):
        s=lambda p,q:((q[0]>p[0])-(q[0]<p[0]),(q[1]>p[1])-(q[1]<p[1])); d1,d2=s(a,b),s(b,c); n1,n2=(-d1[1],d1[0]),(-d2[1],d2[0]); t=d1[0]*d2[1]-d1[1]*d2[0]
        q=(b[0]+(n1[0]+n2[0])*off,b[1]+(n1[1]+n2[1])*off); jog=max(abs(a[1]-b[1]),abs(b[1]-c[1])); rj=min(r0,jog/2); r=min(max(rj-off*t,.1),jog-.1)
        d+=f'L{q[0]-d1[0]*r:.1f} {y0-(q[1]-d1[1]*r):.1f}Q{q[0]:.1f} {y0-q[1]:.1f} {q[0]+d2[0]*r:.1f} {y0-(q[1]+d2[1]*r):.1f}'
    return d+f'L{v[-1][0]:.1f} {y0-(v[-1][1]+off):.1f}'
def channel(d,col,w=9,cls=''):
    """a neon tube sunk in a cut channel: lip light, dark cut, glow on the walls, tube, hot core"""
    return (f'<g class="ch {cls}" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="#fff" stroke-opacity=".16" stroke-width="{w}" transform="translate(0 1.4)"/>'
      f'<path d="{d}" stroke="#050205" stroke-width="{w}"/><path d="{d}" stroke="{col}" stroke-opacity=".34" stroke-width="{w*.82:.1f}"/><path class="tube" d="{d}" stroke="{col}" stroke-width="{w*.42:.1f}"/><path class="core" d="{d}" stroke="#fff" stroke-opacity=".62" stroke-width="{max(w*.12,.7):.1f}"/></g>')
P,A,O,B='var(--per)','var(--abs)','var(--orc)','var(--brass)'
def sign(cat,extra=''):
    b={'film':'<circle cx="12" cy="12" r="9.3"/>'+''.join(f'<circle cx="{12+5.3*math.cos(-math.pi/2+i*2*math.pi/5):.2f}" cy="{12+5.3*math.sin(-math.pi/2+i*2*math.pi/5):.2f}" r="1.9"/>' for i in range(5)),
       'product':'<path d="M12 2.2 20.5 7.1V16.9L12 21.8 3.5 16.9V7.1Z"/><path d="M12 12V21.4M12 12 3.9 7.3M12 12 20.1 7.3"/>',
       'pop':'<path d="M12 1.6 14.7 9.3 22.4 12 14.7 14.7 12 22.4 9.3 14.7 1.6 12 9.3 9.3Z"/>'}[cat]
    return f'<svg class="sign {cat}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" {extra}>{b}</svg>'
PLAY='<svg class="tri" viewBox="0 0 24 24"><path d="M6.5 3.6c0-1 1.1-1.6 2-1.1l12 7.9c.8.5.8 1.7 0 2.2l-12 7.9c-.9.6-2 0-2-1z" fill="currentColor"/></svg>'
def yc(y,n,cat,cls=''): return f'<li class="yc {cls}"><b>{y}</b><span>{n}</span>{sign(cat)}</li>'
def chip(cls,s=''): 
    ed=''.join(f'<path d="M47 8 A39.5 39.5 0 0 1 60 10.6" transform="rotate({i*45} 50 50)"/>' for i in range(8))
    return f'<svg class="chip {cls}" viewBox="0 0 100 104" {s}><defs><radialGradient id="cg" cx=".35" cy=".25"><stop offset="0" stop-color="#4b2a40"/><stop offset=".5" stop-color="#1c0d1a"/><stop offset="1" stop-color="#0b050b"/></radialGradient></defs><ellipse cx="50" cy="56" rx="46" ry="46" fill="#050205"/><circle cx="50" cy="54" r="46" fill="currentColor" opacity=".45"/><circle cx="50" cy="50" r="46" fill="url(#cg)" stroke="#000" stroke-width="1"/><g stroke="currentColor" stroke-width="11" fill="none">{ed}</g><circle cx="50" cy="50" r="31" fill="none" stroke="#050205" stroke-width="5"/><circle cx="50" cy="50" r="31" fill="none" stroke="#e0b071" stroke-width="1.6"/><path d="M50 27 55 45 73 50 55 55 50 73 45 55 27 50 45 45Z" fill="#e0b071" stroke="#fff2d8" stroke-width=".8"/><path d="M12 34A42 42 0 0 1 62 7" stroke="#fff" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'
def mystery(cat,title,sub='Slide me',cls=''): return f'<div class="my {cat} {cls}"><i class="q">?</i><div><b>{title}</b><small>{sub}</small></div></div>'
def tag(t,cls=''): return f'<span class="tag {cls}">{t}</span>'
def pin(): return '<i class="pin"></i>'
phone=f'''<div class="phone"><div class="scr">
 <div class="teams"><div class="team on"><em>Team 1</em><b>4/10</b><span>{chip('p')}3</span></div><div class="team"><em>Team 2</em><b>1/10</b><span>{chip('a')}3</span></div></div>
 <div class="hero"><h4>When did it come out?</h4></div>
 <div class="tl"><p class="lab"><span>Earlier</span><span>Team 1’s timeline</span></p>
 <ol>{yc(1964,'Mary Poppins','film')}{yc(1984,'Apple Macintosh','product')}<li class="slot">{mystery('film','Mystery film')}</li>{yc(2020,'PlayStation 5','product')}{yc(2023,'Barbie','film','last')}</ol></div>
 <div class="ctl"><button class="play">{PLAY}<span>Play the clip</span></button><div class="row"><button class="key sq" aria-label="Move earlier"><svg viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button><button class="key sq" aria-label="Move later"><svg viewBox="0 0 24 24"><path d="M12 5v14M6 13l6 6 6-6"/></svg></button><button class="key">Swap · 1 chip</button><button class="key lock">Lock it in</button></div></div>
</div></div>'''
def wide_riff(col1,col2,w=1920,reps=2,h=150,sw=None,lh=24,cw=11,gap=16,cls=''):
    sw=w/(16*reps); ds=[(riff(RIFF*reps,sw,lh,22,(k-1)*gap,0,h-gap-14),c) for k,c in enumerate((col2,col1,col1))]
    return f'<svg class="run {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'+''.join(channel(d,c,cw) for d,c in ds)+'</svg>'
def walk():
    out=''
    for i in range(5):
        ds=[riff(RIFF,20,11,9,(k-1)*7,0,66) for k in range(3)]; L=360
        g=''.join(f'<path d="{d}" stroke="#050205" stroke-width="6"/><path d="{d}" stroke="{c}" stroke-opacity=".28" stroke-width="2.4"/><path class="bead" d="{d}" pathLength="100" stroke="{c}" stroke-width="3" stroke-dasharray="16 200" stroke-dashoffset="{-(i*21+(2-k)*1.5):.1f}"/><path d="{d}" pathLength="100" stroke="#fff" stroke-opacity=".75" stroke-width="1" stroke-dasharray="10 200" stroke-dashoffset="{-(i*21+4+(2-k)*1.5):.1f}"/>' for k,(d,c) in enumerate(zip(ds,(A,P,P))))
        out+=f'<div><svg viewBox="0 0 320 84" fill="none" stroke-linecap="round">{g}</svg><span>Beat {i*4 or 1}</span></div>'
    return f'<section class="walk">{out}</section>'
# repeating pattern: the riff stacked, each row two steps late, with a star in every rest
def pattern(uid,bg,c1,c2,c3):
    sw,lh,rowh=20,10,74; W=16*sw; out=''
    for r in range(4):
        lev0=RIFF[-(r*4)%16:]+RIFF[:-(r*4)%16]; lev=lev0*3
        for k in range(3): out+=f'<path d="{riff(lev,sw,lh,9,(k-1)*8,-W,rowh*(r+1)-14)}" stroke="{(c1,c2,c1)[k]}" stroke-width="{(1.6,3.2,1.6)[k]}"/>'
        i=lev0.index(4); x=(i+8.5)%16*sw; y=rowh*r+22; out+=f'<path d="M{x} {y-11} {x+2.6} {y-2.6} {x+11} {y} {x+2.6} {y+2.6} {x} {y+11} {x-2.6} {y+2.6} {x-11} {y} {x-2.6} {y-2.6}Z" fill="{c3}" stroke="none"/>'
    return f'<svg class="pat" width="100%" height="100%" aria-hidden="true"><defs><pattern id="{uid}" width="{W}" height="{rowh*4}" patternUnits="userSpaceOnUse" patternTransform="scale(.8)"><rect width="{W}" height="{rowh*4}" fill="{bg}"/><g fill="none">{out}</g></pattern></defs><rect width="100%" height="100%" fill="url(#{uid})"/></svg>'
pal=[('Black lacquer','#120811','Every surface, first','ink',3),('Smoked mirror','#33212A','Second level, panels','ink',1),('Midnight velvet','#5A1440','Anything you lean on','ink',4),('Champagne brass','#E0B071','Edges, and every move you make','dark',2),('Shell','#F6E8D3','Year cards, body text','dark',5),('Persimmon','#FF5A1F','Films. The room’s first voice','dark',3),('Absinthe','#C6F21B','Products. The room’s answer','dark',2),('Orchid','#B57BFF','Pop culture. Used last','dark',1)]
mats=[('m_chrome','Liquid chrome','Still warm. It sets when nobody is looking.'),('m_lacquer','Channel-cut lacquer','Twelve coats of black, then a groove for the neon.'),('m_velvet','Ribbed velvet','Midnight plum, piped in brass.'),('m_terrazzo','Star terrazzo','Marble, amber and brass stars, ground flat.'),('m_glass','Brass and reeded glass','Every lamp has a filament that hums in E.'),('m_chips','House chips','Weighted. They stack with a click.')]
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Half Past Always: Team A mood board for The Time Table</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@400..800&family=Shrikhand&display=swap" rel="stylesheet"><link rel="stylesheet" href="board.css"></head><body><main>
<header class="art"><img src="key.jpg" alt="The lounge: a robot dealer at a round velvet-edged table, neon grooves round the walls, a spiral galaxy in the windows" width="1920" height="960"></header>
<div class="title"><h1><span>Half Past</span> <span>Always</span></h1></div>
{wide_riff(P,A,cls='r1')}
<section class="concept paper">{pin()}<p class="for">A house for <b>The Time Table</b></p><p class="big">It has been 3 a.m. here since before there were mornings.</p>
<p>A chrome polisher won the center of the universe at cards and built one room on it: lacquer, velvet, a mirrored ceiling that keeps going. The table is the clock. Sterling, the dealer, is its only hand. Every year that ever happened takes a seat.</p><p><b>It is</b> touchable, low-lit and sure of itself. <b>It is never</b> a neon outline, a sunset on a grid, or in a hurry.</p></section>
<figure class="print dealer">{pin()}<img src="dealer.jpg" alt="Sterling, the dealer: combed chrome hair, a visor meter, brass pencil moustache and a clock-ring halo"><figcaption><b>Sterling</b> Combed chrome, brass moustache, one corner of the mouth up. The visor plays the clip. The halo is a clock with no hands: he knows, he just won’t say.</figcaption></figure>
<div class="cards"><div class="mc film"><b>Mystery film</b></div><div class="mc product"><b>Mystery product</b></div><div class="mc pop"><b>Mystery moment</b></div></div>
<p class="note n1">Colour and shape both carry the category. Reel is persimmon, crate is absinthe, star is orchid.</p>
<figure class="print table">{pin()}<img src="table.jpg" alt="The table from above: years inlaid like clock hours, a cut neon riff, four cards in play"><figcaption><b>The table is the clock</b> Years sit where the hours go, 1955 round to 2025, in brass.</figcaption></figure>
<section class="riffbox"><div class="lacq"><svg viewBox="0 0 960 250" aria-hidden="true">{''.join(channel(riff(RIFF,60,34,30,(k-1)*21,0,186),c,14) for k,c in enumerate((A,P,P)))}{''.join(f'<text x="{i*60+30}" y="238" text-anchor="middle">{i+1}</text>' for i in range(16))}</svg></div><p><b>The riff</b> One bassline, sixteen steps. Every groove in the building follows it: cornice, table, card faces. High note, high groove.</p></section>
<figure class="print ceil">{pin()}<img src="ceiling.jpg" alt="Looking up: neon rings repeat into a mirrored well above the dealer"><figcaption><b>The well</b> Two mirrors, one ring of neon, no top floor.</figcaption></figure>
<div class="wall">{pattern('w1','#3c0d2c','#a4703f','#e0b071','#f6e8d3')}</div><div class="wall w2">{pattern('w2','#f6e8d3','#5a1440','#ff5a1f','#120811')}</div>
<section class="mats">{''.join(f'<figure class="m{i}"><img src="{f}.jpg" alt="{n}"><figcaption><b>{n}</b><span>{d}</span></figcaption></figure>' for i,(f,n,d) in enumerate(mats))}</section>
{wide_riff(P,A,cls='r2')}
<section class="kit"><div class="exp"><img src="exploded.webp" alt="One frame lifted apart into six layers"><ol class="call"><li>Cover glass</li><li>Brass bezel, chrome inner lip</li><li>Lacquer face, channel cut through</li><li>Frosted diffuser</li><li>Neon tubes on their clips</li><li>Smoked mirror and brass back</li></ol></div>
<h2>Built, then lit</h2><p class="lede">No box with a glow. Each frame is six layers deep, and the light comes from inside the cut.</p></section>
<section class="ctrls ui">
 <div class="panel"><div class="in"><h3>Any challengers?</h3><p>Stake one chip if you think Team 1 has it wrong.</p><div class="chips">{chip('p')}{chip('a')}{chip('o')}</div></div></div>
 <div class="stackbtn"><button class="play">{PLAY}<span>Play the clip</span></button><button class="play down">{PLAY}<span>Play the clip</span></button><div class="row"><button class="key lock">Lock it in</button><button class="key">Swap · 1 chip</button></div><p class="cap">Up, pressed, and the smaller keys. <b>Neon names a category. Metal is a move.</b></p></div>
 <ol class="demo">{yc(1981,'MTV goes on air','pop')}{yc(1984,'Apple Macintosh','product','last')}</ol>
 <div class="strips">{mystery('product','Mystery product')}{mystery('pop','Mystery moment','Locked')}</div>
 <div class="meter" aria-label="Clip meter"><span>Clip</span>{''.join('<i style="--n:%d"></i>'%b for b in (2,3,5,4,3,6,7,4,2,3,4,8,6,5,3,2))}<b>0:12</b></div>
</section>
<section class="use ui">{phone}</section>
<section class="usenote"><h2>In the hand</h2><p>The years are the loudest thing on the glass. The clip plays in Sterling’s visor, then his halo counts you down.</p><p>The open slot is a gap in the brass rail. The mystery card drops into it with a click.</p></section>
<section class="pal">{''.join(f'<div class="sw {t}" style="--c:{h};--l:{l}"><b>{n}</b><code>{h}</code><span>{r}</span></div>' for n,h,r,t,l in pal)}</section>
<section class="type paper">{pin()}<p class="yr">1984</p><p class="tt">The Time Table</p><p class="qq">When did it come out?</p><p class="sm"><b>Shrikhand</b> for years, names and the wordmark. It has hips.</p><hr><p class="ls">Play the clip<br>Lock it in</p><p class="bd">Slide the card to where you think it belongs. Rivals can stake a chip that you are wrong.</p><p class="sm ls2"><b>League Spartan</b> for everything you press or read. Geometric, tight, 1984 magazine.</p></section>
<section class="motion"><h2>How it moves</h2><p><b>Light walks the groove.</b> A brighter bead runs the riff at 96 bpm, one bar every 2.5 seconds.</p><p><b>Nothing pops.</b> Cards glide on lacquer, overshoot by a hair, and settle.</p><p><b>The reveal.</b> Room drops to one lamp. The years on the table light in turn, slow, and stop.</p></section>
<section class="sound"><h2>How it sounds</h2><p>Slap bass two rooms away. Ice. A neon transformer humming in E. Chips click in pairs. When you lock in, the band drops out for one beat.</p></section>
{walk()}
{wide_riff(P,A,cls='r3')}
</main></body></html>'''
open('/home/user/cosmic-casino/teams/a/board/index.html','w').write(html)
