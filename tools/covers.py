# © Computational Classnotes · CC BY-NC-SA 4.0
# Draws the two Pyon covers (art/covers/) from the game's own pictures: run in a folder holding sprites.html (the sprite blocks of welcome.html) and ccn-brand-stacked.png.
# Since 4 December 2026 the covers also show the islands of cubes of Kirakira Hop · Cubes (cubes.html), drawn as the game draws them, with Mochi and Onigiri on top.
import pathlib, sys
from playwright.sync_api import sync_playwright
SPR = pathlib.Path("sprites.html").read_text()
PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;position:relative;font-family:"Hiragino Maru Gothic ProN","Noto Sans JP","Noto Sans CJK JP",system-ui,sans-serif}
.sprite{position:absolute;width:0;height:0;overflow:hidden}
#bg{position:absolute;inset:0}
.it{position:absolute}
.it svg{width:100%%;height:100%%;display:block;overflow:visible}
.title{position:absolute;left:0;right:0;text-align:center;z-index:50}
.title h1{margin:0;font-weight:900;color:#fff;letter-spacing:-0.02em;line-height:.92;
  -webkit-text-stroke:%(stroke)dpx #2b1055;paint-order:stroke fill;
  text-shadow: %(sh)dpx %(sh)dpx 0 #ff2fa0, %(sh2)dpx %(sh2)dpx 0 #00e0ff, %(sh3)dpx %(sh3)dpx 0 #ffe600}
.title .jp{display:block;color:#ffe600;-webkit-text-stroke:%(stroke2)dpx #2b1055}
.badge{display:inline-block;background:#2b1055;color:#fff;font-weight:900;border-radius:999px;padding:.25em .8em;
  box-shadow:0 0 0 %(ring)dpx #ffe600, 0 0 0 %(ring2)dpx #ff2fa0;transform:rotate(-2deg)}
.formula{display:inline-block;background:#fff;color:#2b1055;font-weight:900;border-radius:.6em;padding:.2em .7em;border:%(ring)dpx solid #00c853;transform:rotate(2.5deg)}
.logo{position:absolute;z-index:60;padding:%(lp)dpx}
.logo img{display:block;height:100%%;position:relative;z-index:2}
.logo .flash{position:absolute;left:-26%%;top:-52%%;width:152%%;height:204%%;z-index:1;overflow:visible;filter:drop-shadow(0 %(ring)dpx 0 rgba(43,16,85,.55))}
.foot{position:absolute;z-index:60;color:#2b1055;font-weight:800;background:rgba(255,255,255,.9);border-radius:999px;padding:.35em 1em}
</style></head><body>%(SPR)s
<canvas id="bg" width="%(W)d" height="%(H)d"></canvas>
<div id="things"></div>
%(CONTENT)s
<script>
let s=%(seed)d; const R=()=>{s=(s*1103515245+12345)%%2147483648; return s/2147483648;};
const W=%(W)d,H=%(H)d, c=document.getElementById('bg').getContext('2d');
const COLS=['#ff2fa0','#00e0ff','#ffe600','#7cff00','#ff6a00','#9b30ff','#00c853','#ff1744','#2979ff','#ff9100','#f500ff','#00ffd0'];
// stripes of clashing colour
c.save(); c.translate(W/2,H/2); c.rotate(-0.35); const L=Math.hypot(W,H);
const sw=L/16; for(let i=-10;i<10;i++){ c.fillStyle=COLS[(i+20)%%COLS.length]; c.fillRect(i*sw,-L,sw,2*L); } c.restore();
// giant blobs
for(let i=0;i<26;i++){ c.globalAlpha=.55+.4*R(); c.fillStyle=COLS[Math.floor(R()*COLS.length)]; c.beginPath();
  c.arc(R()*W,R()*H,(.05+.16*R())*Math.min(W,H),0,7); c.fill(); }
// polka dots
c.globalAlpha=.9; for(let i=0;i<260;i++){ c.fillStyle=COLS[Math.floor(R()*COLS.length)]; c.beginPath(); c.arc(R()*W,R()*H,(.004+.012*R())*Math.min(W,H),0,7); c.fill(); }
// zigzags
c.lineWidth=Math.min(W,H)*.012; c.lineJoin='round';
for(let i=0;i<14;i++){ c.strokeStyle=COLS[Math.floor(R()*COLS.length)]; c.beginPath(); let x=R()*W,y=R()*H; c.moveTo(x,y);
  for(let k=0;k<6;k++){ x+= (.03+.04*R())*W; y+= (k%%2?1:-1)*(.02+.03*R())*H; c.lineTo(x,y);} c.stroke(); }
// stars and sparkles
function star(x,y,r,col){ c.fillStyle=col; c.beginPath(); for(let k=0;k<10;k++){ const a=k*Math.PI/5-Math.PI/2, rr=k%%2?r*.45:r; c.lineTo(x+rr*Math.cos(a),y+rr*Math.sin(a)); } c.fill(); }
c.globalAlpha=1; for(let i=0;i<55;i++) star(R()*W,R()*H,(.008+.02*R())*Math.min(W,H),COLS[Math.floor(R()*COLS.length)]);
// things: poses and keys, scattered, avoiding the title band
const poses=%(POSES)s, keys=%(KEYS)s, band=%(BAND)s;
const box=document.getElementById('things'); const placed=%(PRE)s;
function put(id, size, vb, tries){ for(let t=0;t<tries;t++){ const x=R()*(W-size), y=R()*(H-size);
  if (y+size>band[0] && y<band[1]) continue;
  let ok=true; for(const p of placed){ if (Math.abs(p[0]-x)<(p[2]+size)*0.42 && Math.abs(p[1]-y)<(p[2]+size)*0.42){ok=false;break;} } if(!ok) continue;
  placed.push([x,y,size]); const d=document.createElement('div'); d.className='it';
  d.style.cssText=`left:${x}px;top:${y}px;width:${size}px;height:${size}px;transform:rotate(${(R()-.5)*44}deg);filter:drop-shadow(${size*.03}px ${size*.04}px 0 rgba(43,16,85,.55))`;
  d.innerHTML=`<svg viewBox="${vb}"><use href="#${id}"/></svg>`; box.appendChild(d); return true; } return false; }
const big=Math.min(W,H);
for(let i=0;i<%(NP)d;i++) put(poses[i%%poses.length], big*(.17+.13*R()), '0 0 240 240', 400);
for(let i=0;i<%(NK)d;i++) put(keys[Math.floor(R()*keys.length)], big*(.07+.06*R()), '0 0 200 204', 400);
</script></body></html>"""
POSES = ["pose-mochi-jump","pose-onigiri-jump","pose-mochi-heart","pose-onigiri-sing","pose-mochi-flip","pose-onigiri-run","pose-both-friends","pose-mochi-surprise","pose-onigiri-heart","pose-mochi-sing","pose-onigiri-wave","pose-mochi-run","pose-onigiri-flip","pose-mochi-nya","pose-onigiri-surprise","pose-mochi-wave","pose-onigiri-nya","pose-mochi-walk"]
KEYS = ["k-jump","k-run","k-flip","k-nap","k-nya","k-note","k-heart","k-surprise","k-wait","k-twice","k-thrice","k-up","k-down","k-left","k-right","k-mochi","k-onigiri","k-both","k-lamp-near","k-dark-near","k-lamp-wall","k-lamp-home","k-dice","k-again","k-zero","k-jump-onigiri","k-run-both"]
# ---------- the islands of cubes, drawn as cubes.html draws them (an oblique view; the same colours) ----------
CW, SK, D, HY = 56, 20, 32, 26
TOPS = ['#9be58f', '#8fdcc0', '#ffd36e', '#ff9ec2']; FRONT = ['#e8743b', '#f2a541', '#d9603a', '#f7b955']; RIGHT = ['#b9542a', '#c98330', '#a84528', '#cf9440']
def _P(x, y, z): return (x * CW + z * SK, -z * D - y * HY)
def _pts(a): return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in a)
def island(Hm, heroes):
    """An island of cubes as an SVG: Hm[z][x] is the height of each stack (z = 0 the nearest row); heroes are (x, z, pose)."""
    Z, Wd = len(Hm), len(Hm[0]); top = max(max(r) for r in Hm)
    x0, x1, y0, y1 = -40, Wd * CW + Z * SK + 40, -(Z * D + top * HY) - 150, 50
    s = [f'<svg viewBox="{x0} {y0} {x1-x0} {y1-y0}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;overflow:visible">',
         f'<ellipse cx="{(Wd*CW+Z*SK)/2:.0f}" cy="22" rx="{(Wd*CW+Z*SK)/2-10:.0f}" ry="20" fill="#2b1055" opacity=".28"/>']
    hz = {(x, z): pose for x, z, pose in heroes}
    for z in range(Z - 1, -1, -1):
        for x in range(Wd):
            h = Hm[z][x]
            for y in range(h):
                b = (y + x + z) % 2
                s.append(f'<polygon points="{_pts([_P(x,y,z),_P(x+1,y,z),_P(x+1,y+1,z),_P(x,y+1,z)])}" fill="{FRONT[(y+b)%4]}" stroke="#7a3a1c" stroke-width="1.6" stroke-linejoin="round"/>')
                s.append(f'<polygon points="{_pts([_P(x+1,y,z),_P(x+1,y,z+1),_P(x+1,y+1,z+1),_P(x+1,y+1,z)])}" fill="{RIGHT[(y+b)%4]}" stroke="#7a3a1c" stroke-width="1.6" stroke-linejoin="round"/>')
            if h:
                s.append(f'<polygon points="{_pts([_P(x,h,z),_P(x+1,h,z),_P(x+1,h,z+1),_P(x,h,z+1)])}" fill="{TOPS[(h-1)%4]}" stroke="#3c6b2c" stroke-width="1.8" stroke-linejoin="round"/>')
                if (x, z) in hz:
                    cx, cy = _P(x + .5, h, z + .5)
                    s.append(f'<use href="#pose-{hz[(x, z)]}" x="{cx-78:.1f}" y="{cy-136:.1f}" width="156" height="156"/>')
    s.append('</svg>')
    return "".join(s)
def islands(W, H, land):
    """Where the islands go on each cover (left, top, width, height in pixels), and the squares the scattered pictures must avoid."""
    if land:
        spots = [((W*0.015, H*0.36, W*0.25, H*0.40), [[2,3,2,1],[1,2,4,2],[1,1,2,3]], [(2,1,"mochi-jump"),(3,2,"onigiri-wave")]),
                 ((W*0.735, H*0.38, W*0.25, H*0.40), [[1,2,1,2],[3,2,1,1],[2,4,3,1]], [(1,2,"onigiri-jump"),(0,1,"mochi-heart")])]
    else:
        spots = [((W*0.52, H*0.085, W*0.47, H*0.22), [[1,2,1,2],[2,3,1,3],[1,4,2,1]], [(1,2,"mochi-jump"),(3,1,"onigiri-sing")])]
    html, pre = "", []
    for (l, t, w, h), Hm, heroes in spots:
        html += f'<div class="it" style="left:{l:.0f}px;top:{t:.0f}px;width:{w:.0f}px;height:{h:.0f}px;z-index:40;filter:drop-shadow({w*0.012:.0f}px {w*0.016:.0f}px 0 rgba(43,16,85,.45))">{island(Hm, heroes)}</div>'
        n = 4; step = w / n
        for i in range(n):
            for j in range(max(1, round(h / step))):
                pre.append([round(l + i*step), round(t + j*step), round(step)])
    return html, pre
FLASH = '<svg class="flash" viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="50.0,9.0 54.8,16.5 64.9,-0.9 67.6,11.4 73.8,13.0 73.6,22.8 92.3,13.3 74.8,34.0 92.8,30.5 86.6,39.2 108.4,41.6 81.7,50.0 99.5,57.1 88.7,61.4 87.3,67.0 78.5,68.3 90.1,84.7 77.8,82.1 73.8,87.0 65.0,82.7 65.8,103.7 54.2,79.2 50.0,97.0 44.6,87.8 33.4,106.6 36.8,78.8 23.0,92.1 23.6,80.5 19.0,76.8 21.5,68.3 1.8,72.0 9.2,62.0 6.4,56.3 14.0,50.0 -5.4,42.0 21.7,41.7 7.2,30.5 17.9,29.4 5.4,11.4 29.3,26.1 23.0,7.9 33.3,13.3 38.4,10.7 45.2,16.5" fill="#ff2fa0" stroke="#2b1055" stroke-width="1.2" stroke-linejoin="round"/><polygon points="50.0,14.3 54.2,20.8 62.4,7.7 64.8,17.6 70.4,18.2 70.3,26.6 84.9,19.7 72.2,35.8 86.3,33.4 81.2,40.8 97.8,43.1 77.9,50.0 91.6,56.0 82.7,59.6 82.5,64.8 74.8,65.9 83.3,78.9 73.3,76.9 70.4,81.8 62.9,78.2 63.0,94.3 53.7,76.1 50.0,89.9 45.4,82.2 36.4,96.3 38.4,75.4 27.3,85.3 27.7,75.8 23.0,73.4 25.2,65.9 9.9,68.3 15.8,60.0 12.6,55.4 19.0,50.0 4.3,43.4 24.7,42.6 13.7,33.4 22.6,32.4 13.5,18.4 31.7,28.9 27.3,14.7 35.8,19.0 39.9,15.7 45.8,20.8" fill="#ffe600" stroke="#2b1055" stroke-width=".8" stroke-linejoin="round"/></svg>'   # the comic flash behind the logo (owner, 4 December 2026, 01:00)
def content(W,H,land):
    u = min(W,H)
    if land:
        t = f'<div class="title" style="top:{H*0.26}px"><h1 style="font-size:{u*0.30}px">Pyon<span class="jp" style="font-size:{u*0.14}px">ぴょん</span></h1>'\
            f'<div style="margin-top:{u*0.03}px"><span class="badge" style="font-size:{u*0.05}px">A monoidal picture language</span></div>'\
            f'<div style="margin-top:{u*0.025}px"><span class="formula" style="font-size:{u*0.042}px">a line is a product · c · x</span></div></div>'
        logo = f'<div class="logo" style="left:{u*0.10}px;top:{u*0.09}px;height:{u*0.11}px">{FLASH}<img src="ccn-brand-stacked.png"></div>'
        foot = f'<div class="foot" style="right:{u*0.03}px;bottom:{u*0.03}px;font-size:{u*0.022}px">© Computational Classnotes · CC BY-NC-SA 4.0</div>'
        band = [H*0.24, H*0.80]
    else:
        t = f'<div class="title" style="top:{H*0.30}px"><h1 style="font-size:{u*0.36}px">Pyon<span class="jp" style="font-size:{u*0.17}px">ぴょん</span></h1>'\
            f'<div style="margin-top:{u*0.04}px"><span class="badge" style="font-size:{u*0.06}px">A monoidal<br>picture language</span></div>'\
            f'<div style="margin-top:{u*0.03}px"><span class="formula" style="font-size:{u*0.05}px">a line is a product · c · x</span></div></div>'
        logo = f'<div class="logo" style="left:{u*0.10}px;top:{u*0.09}px;height:{u*0.12}px">{FLASH}<img src="ccn-brand-stacked.png"></div>'
        foot = f'<div class="foot" style="left:50%;transform:translateX(-50%);bottom:{u*0.03}px;font-size:{u*0.028}px;white-space:nowrap">© Computational Classnotes · CC BY-NC-SA 4.0</div>'
        band = [H*0.28, H*0.70]
    return t+logo+foot, band
def render(name, W, H, land, seed, NP, NK):
    c, band = content(W,H,land); u=min(W,H)
    isl, pre = islands(W, H, land); c = isl + c
    html = PAGE % dict(W=W,H=H,SPR=SPR,CONTENT=c,PRE=pre,seed=seed,POSES=POSES,KEYS=KEYS,BAND=band,NP=NP,NK=NK,
        stroke=u*0.018, stroke2=u*0.012, sh=u*0.012, sh2=u*0.022, sh3=u*0.032, ring=u*0.008, ring2=u*0.016, lr=u*0.02, lp=u*0.012)
    pathlib.Path(name+".html").write_text(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=2)
        pg.goto("file://"+str(pathlib.Path(name+".html").resolve())); pg.wait_for_timeout(1500)
        pg.screenshot(path=name+".png"); b.close()
render("pyon-cover-portrait", 1240, 1754, False, int(sys.argv[1]) if len(sys.argv)>1 else 7, 14, 26)
render("pyon-cover-landscape", 1920, 1080, True, int(sys.argv[2]) if len(sys.argv)>2 else 11, 14, 30)
