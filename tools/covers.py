# © Computational Classnotes · CC BY-NC-SA 4.0
# Draws the two Pyon covers (art/covers/) from the game's own pictures: run in a folder holding sprites.html (the sprite blocks of welcome.html) and ccn-brand-stacked.png.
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
.logo{position:absolute;z-index:60;background:#fff;border-radius:%(lr)dpx;padding:%(lp)dpx;box-shadow:0 0 0 %(ring)dpx #2b1055}
.logo img{display:block;height:100%%}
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
const box=document.getElementById('things'); const placed=[];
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
def content(W,H,land):
    u = min(W,H)
    if land:
        t = f'<div class="title" style="top:{H*0.26}px"><h1 style="font-size:{u*0.30}px">Pyon<span class="jp" style="font-size:{u*0.14}px">ぴょん</span></h1>'\
            f'<div style="margin-top:{u*0.03}px"><span class="badge" style="font-size:{u*0.05}px">A monoidal picture language</span></div>'\
            f'<div style="margin-top:{u*0.025}px"><span class="formula" style="font-size:{u*0.042}px">a line is a product · c · x</span></div></div>'
        logo = f'<div class="logo" style="left:{u*0.03}px;top:{u*0.03}px;height:{u*0.12}px"><img src="ccn-brand-stacked.png"></div>'
        foot = f'<div class="foot" style="right:{u*0.03}px;bottom:{u*0.03}px;font-size:{u*0.022}px">© Computational Classnotes · CC BY-NC-SA 4.0</div>'
        band = [H*0.24, H*0.80]
    else:
        t = f'<div class="title" style="top:{H*0.30}px"><h1 style="font-size:{u*0.36}px">Pyon<span class="jp" style="font-size:{u*0.17}px">ぴょん</span></h1>'\
            f'<div style="margin-top:{u*0.04}px"><span class="badge" style="font-size:{u*0.06}px">A monoidal<br>picture language</span></div>'\
            f'<div style="margin-top:{u*0.03}px"><span class="formula" style="font-size:{u*0.05}px">a line is a product · c · x</span></div></div>'
        logo = f'<div class="logo" style="left:{u*0.05}px;top:{u*0.04}px;height:{u*0.17}px"><img src="ccn-brand-stacked.png"></div>'
        foot = f'<div class="foot" style="left:50%;transform:translateX(-50%);bottom:{u*0.03}px;font-size:{u*0.028}px;white-space:nowrap">© Computational Classnotes · CC BY-NC-SA 4.0</div>'
        band = [H*0.28, H*0.70]
    return t+logo+foot, band
def render(name, W, H, land, seed, NP, NK):
    c, band = content(W,H,land); u=min(W,H)
    html = PAGE % dict(W=W,H=H,SPR=SPR,CONTENT=c,seed=seed,POSES=POSES,KEYS=KEYS,BAND=band,NP=NP,NK=NK,
        stroke=u*0.018, stroke2=u*0.012, sh=u*0.012, sh2=u*0.022, sh3=u*0.032, ring=u*0.008, ring2=u*0.016, lr=u*0.02, lp=u*0.012)
    pathlib.Path(name+".html").write_text(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=2)
        pg.goto("file://"+str(pathlib.Path(name+".html").resolve())); pg.wait_for_timeout(1500)
        pg.screenshot(path=name+".png"); b.close()
render("pyon-cover-portrait", 1240, 1754, False, int(sys.argv[1]) if len(sys.argv)>1 else 7, 14, 26)
render("pyon-cover-landscape", 1920, 1080, True, int(sys.argv[2]) if len(sys.argv)>2 else 11, 14, 30)
