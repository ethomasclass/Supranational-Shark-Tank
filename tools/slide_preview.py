"""Build the screen-slide preview with art. Usage: python3 build.py
Art for each slide is looked up in ART (slide id -> file in ../art). Missing files show a placeholder."""
import base64, json, os, mimetypes

HERE = os.path.dirname(os.path.abspath(__file__))
ART_DIR = '/home/claude/style-test/art'
DATA = json.load(open('/home/claude/supranational-shark-tank/content/exhibits.json'))

# slide id -> (file, fit) ; fit 'cover' crops to fill the panel, 'contain' shows the whole image
ART = {
    'b1': ('flow-b1-map.png', 'cover'), 'b2': ('flow-b2-harbor.png', 'cover'), 'b3': ('flow-b3-islands.png', 'cover'),
    'b4': ('flow-b4-rally.png', 'cover'), 'b5': ('flow-b5-warships.png', 'cover'), 'b6': ('flow-b6-port.png', 'cover'),
    'b7': ('flow-b7-vote.png', 'cover'),
    'eu1': ('map-eu.png', 'contain'), 'eu2': ('flow-eu2-border.png', 'cover'), 'eu3': ('flow-eu3-fleets.png', 'cover'),
    'eu4': ('flow-eu4-parliament.png', 'cover'),
    'nato1': ('map-nato.png', 'contain'), 'nato2': ('flow-nato2-patrol.png', 'cover'), 'nato3': ('flow-nato3-training.png', 'cover'),
    'un1': ('flow-un1-assembly.png', 'cover'), 'un2': ('diagram-unclos.svg', 'contain'), 'un3': ('flow-un3-observers.png', 'cover'),
    'un4': ('flow-un4-council.png', 'cover'),
    'ac1': ('map-arctic.png', 'contain'), 'ac2': ('flow-ac2-table.png', 'cover'), 'ac3': ('flow-ac3-rescue.png', 'cover'),
    'ac4': ('flow-ac4-room.png', 'cover'),
    'op1': ('flow-op1-rig.png', 'cover'), 'op2': ('flow-op2-control.png', 'cover'), 'op3': ('map-opec.png', 'contain'),
    'us1': ('map-unasur.png', 'contain'), 'us2': ('flow-us2-hq.png', 'cover'), 'us3': ('flow-us3-andes.png', 'cover'),
    'us4': ('flow-b6-port.png', 'cover'),
}

def uri(path):
    mime = mimetypes.guess_type(path)[0] or 'image/png'
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

art_uris = {}
for sid, (fn, fit) in ART.items():
    p = os.path.join(ART_DIR, fn)
    if os.path.exists(p):
        art_uris[sid] = {'src': uri(p), 'fit': fit}

screen = uri(os.path.join(HERE, 'screen.webp'))

HTML = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Shark Tank: Supranational Edition: screen slides</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0b1222;color:#f4efe4;font-family:Inter,"Segoe UI",system-ui,sans-serif;padding:28px}
h1{font-size:26px;margin-bottom:4px}
.sub{color:#b9c0d0;margin-bottom:22px;font-size:14px;max-width:1100px}
h2{font-size:18px;margin:28px 0 10px;color:#f1d48f;letter-spacing:.06em;text-transform:uppercase}
.row{display:grid;grid-template-columns:repeat(auto-fill,minmax(460px,1fr));gap:18px}
.slide{position:relative;aspect-ratio:555/340;background:url(SCR) center/cover;border:3px solid #a8894f;border-radius:4px;
  container-type:inline-size;overflow:hidden;box-shadow:0 8px 24px #0008}
.panel{position:absolute;inset:1.3cqw;border-radius:.6cqw;overflow:hidden}
.in{position:absolute;inset:0;padding:5.6cqw 4.2cqw 4cqw 5cqw;display:grid;grid-template-columns:1fr 42%;gap:3.4cqw}
.txt{position:relative;display:flex;flex-direction:column;gap:1.8cqw;min-width:0}
.kicker{font-size:2cqw;letter-spacing:.2em;text-transform:uppercase;font-weight:700}
.title{font-size:4.9cqw;line-height:1.05;font-weight:800}
.lead{font-size:2.8cqw;line-height:1.3}
ul{list-style:none;display:flex;flex-direction:column;gap:1.2cqw}
li{font-size:2.4cqw;line-height:1.26;padding-left:3cqw;position:relative}
li:before{content:"";position:absolute;left:0;top:1cqw;width:1.3cqw;height:1.3cqw;border-radius:50%}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:1.4cqw;margin-top:auto}
.stat{border-radius:1cqw;padding:1.6cqw}
.stat b{display:block;font-size:4.1cqw;line-height:1}
.stat span{font-size:1.75cqw;line-height:1.25;display:block;margin-top:.7cqw}
.fig{position:relative;overflow:hidden;min-height:0}
.fig img{position:absolute;inset:0;width:100%;height:100%}
.fig.cover img{object-fit:cover}
.fig.contain img{object-fit:contain;padding:1.4cqw}
.fig.todo{border:.4cqw dashed currentColor;display:flex;align-items:center;justify-content:center;text-align:center;padding:2cqw;font-size:1.8cqw;opacity:.6}
.legend{position:absolute;left:1.4cqw;bottom:1.2cqw;font-size:1.55cqw;padding:.5cqw 1cqw;border-radius:.6cqw;display:flex;gap:.8cqw;align-items:center;background:#0f1b33e0;color:#fff}
.legend i{display:inline-block;width:1.6cqw;height:1.6cqw;background:#c9a45c;border-radius:.3cqw}
.tag{position:absolute;right:2cqw;bottom:1.6cqw;font-size:1.5cqw;opacity:.45}
.deco{position:absolute;inset:0;pointer-events:none}

/* VESTMARK BRIEFING: ministry of foreign affairs */
.th-briefing .panel{background:linear-gradient(160deg,#f4fbfc,#dcecef);color:#0c3b45;font-family:Lora,Georgia,serif}
.th-briefing .deco{background:linear-gradient(#0e5e6f14,#0e5e6f14) 30% 0/5cqw 100% no-repeat,linear-gradient(#0e5e6f14,#0e5e6f14) 0 54%/100% 5cqw no-repeat}
.th-briefing .kicker{color:#0e5e6f;font-family:Inter,sans-serif}
.th-briefing .kicker:before{content:"\2734  ";color:#c9a45c}
.th-briefing .lead,.th-briefing li{font-family:Inter,sans-serif;color:#1f4a52}
.th-briefing li:before{background:#0e5e6f}
.th-briefing .stat{background:#0e5e6f;color:#fff;border-top:.6cqw solid #c9a45c;font-family:Inter,sans-serif}
.th-briefing .stat b{color:#f1d48f;font-family:Lora,serif}
.th-briefing .fig{border-radius:.8cqw;border:.5cqw solid #fff;box-shadow:0 0 0 .3cqw #0e5e6f,0 1cqw 2cqw #0c3b4540}

/* EU: royal blue and gold, scattered stars, clean modern sans */
.th-eu .panel{background:radial-gradient(circle at 85% 15%,#1d55b8,#0b3d91 45%,#072c6b);color:#fff;font-family:Montserrat,sans-serif}
.th-eu .deco{background-image:radial-gradient(circle,#ffcc0055 .35cqw,transparent .4cqw);background-size:6cqw 6cqw;background-position:0 0;mask-image:linear-gradient(115deg,transparent 45%,#000 100%);-webkit-mask-image:linear-gradient(115deg,transparent 45%,#000 100%)}
.th-eu .kicker{color:#ffcc00}
.th-eu .title{font-weight:800;letter-spacing:-.01em}
.th-eu .lead,.th-eu li{color:#dbe6ff}
.th-eu li:before{background:#ffcc00;border-radius:0;clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
.th-eu .stat{background:#fff;color:#0b3d91;border-bottom:.6cqw solid #ffcc00}
.th-eu .stat b{color:#0b3d91}
.th-eu .fig{border-radius:1.2cqw;border:.45cqw solid #ffcc00}
.th-eu .fig.contain{background:#eef3ff}

/* NATO: tactical briefing, radar grid, condensed type */
.th-nato .panel{background:#0a1a33;color:#e8eef7;font-family:Roboto,sans-serif}
.th-nato .deco{background:repeating-linear-gradient(0deg,#5a7fa81a 0 1px,transparent 1px 3.2cqw),repeating-linear-gradient(90deg,#5a7fa81a 0 1px,transparent 1px 3.2cqw),radial-gradient(circle at 92% 88%,transparent 9cqw,#5a7fa833 9cqw 9.2cqw,transparent 9.2cqw 15cqw,#5a7fa833 15cqw 15.2cqw,transparent 15.2cqw)}
.th-nato .kicker{color:#8fb3d9;font-family:Roboto,sans-serif}
.th-nato .kicker:before{content:"\25A0  ";color:#c9d6e6}
.th-nato .title{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.02em;font-size:6cqw}
.th-nato .lead,.th-nato li{color:#c9d6e6}
.th-nato li:before{background:none;border:.35cqw solid #8fb3d9;border-radius:0;transform:rotate(45deg)}
.th-nato .stat{background:#132a4d;border-left:.6cqw solid #8fb3d9;border-radius:0}
.th-nato .stat b{font-family:Anton,Impact,sans-serif;font-weight:400;color:#fff;font-size:4.6cqw}
.th-nato .fig{border:.3cqw solid #8fb3d9;border-radius:0}
.th-nato .fig:after{content:"";position:absolute;inset:.8cqw;border:.3cqw solid #ffffffaa;clip-path:polygon(0 0,15% 0,15% .4cqw,.4cqw .4cqw,.4cqw 15%,0 15%,0 100%,0 85%,.4cqw 85%,.4cqw calc(100% - .4cqw),15% calc(100% - .4cqw),15% 100%,85% 100%,85% calc(100% - .4cqw),calc(100% - .4cqw) calc(100% - .4cqw),calc(100% - .4cqw) 85%,100% 85%,100% 15%,calc(100% - .4cqw) 15%,calc(100% - .4cqw) .4cqw,85% .4cqw,85% 0)}
.th-nato .fig.contain{background:#dfe7f2}

/* UN: white and light blue, globe lines, friendly humanist sans */
.th-un .panel{background:#ffffff;color:#1b3a5c;font-family:"Source Sans 3","Open Sans",sans-serif}
.th-un .deco{background:radial-gradient(circle at 105% 105%,transparent 18cqw,#4b92db22 18cqw 18.25cqw,transparent 18.25cqw 24cqw,#4b92db22 24cqw 24.25cqw,transparent 24.25cqw 30cqw,#4b92db22 30cqw 30.25cqw,transparent 30.25cqw),linear-gradient(#4b92db,#4b92db) 0 0/100% 1.2cqw no-repeat}
.th-un .kicker{color:#4b92db}
.th-un .title{color:#123a63;font-weight:700}
.th-un .lead,.th-un li{color:#33506f}
.th-un li:before{background:#4b92db}
.th-un .stat{background:#e9f2fc;color:#123a63;border-radius:2cqw}
.th-un .stat b{color:#4b92db}
.th-un .fig{border-radius:3cqw;border:.5cqw solid #4b92db}
.th-un .fig.contain{background:#f3f8fe}

/* ARCTIC COUNCIL: ice, aurora band, woven trim */
.th-arctic .panel{background:linear-gradient(180deg,#e9f6fb,#ffffff 60%);color:#1d3242;font-family:"Fira Sans",sans-serif}
.th-arctic .deco{background:linear-gradient(90deg,#29c69a,#2aa6c9,#7f6fd6,#29c69a) 0 0/100% 1.4cqw no-repeat,
  repeating-linear-gradient(90deg,#c0392b 0 2cqw,#f2c230 2cqw 3cqw,#1f5fa8 3cqw 5cqw,#f2c230 5cqw 6cqw) 0 100%/100% 1cqw no-repeat}
.th-arctic .kicker{color:#16806a}
.th-arctic .title{color:#14303f;font-weight:700}
.th-arctic .lead,.th-arctic li{color:#34505f}
.th-arctic li:before{background:none;border:.35cqw solid #2aa6c9}
.th-arctic .stat{background:#ffffff;border:.3cqw solid #bfe3ee;border-top:.6cqw solid #29c69a}
.th-arctic .stat b{color:#1f6f8b}
.th-arctic .fig{border-radius:1cqw;border:.6cqw solid #fff;box-shadow:0 0 0 .25cqw #bfe3ee,0 1cqw 2.4cqw #1d324230}
.th-arctic .fig.contain{background:#f2fafd}

/* OPEC: oil black and copper */
.th-opec .panel{background:linear-gradient(160deg,#1c1813,#0e0c09);color:#f3e9da;font-family:"DM Sans",sans-serif}
.th-opec .deco{background:radial-gradient(ellipse at 100% 100%,#e0a44a33,transparent 55%),linear-gradient(90deg,#b8742a,#f0c27a,#b8742a) 0 0/100% .6cqw no-repeat}
.th-opec .kicker{color:#e0a44a}
.th-opec .title{font-family:"Archivo Black",sans-serif;font-weight:400;color:#fff2dc}
.th-opec .lead,.th-opec li{color:#d9ccb8}
.th-opec li:before{background:linear-gradient(#f0c27a,#b8742a);border-radius:50% 50% 50% 0;transform:rotate(-45deg)}
.th-opec .stat{background:#2a231a;border:.25cqw solid #b8742a}
.th-opec .stat b{color:#f0c27a;font-family:"Archivo Black",sans-serif;font-weight:400}
.th-opec .fig{border-radius:.6cqw;border:.4cqw solid #b8742a}
.th-opec .fig.contain{background:#efe6d8}

/* UNASUR: warm Andes sunrise, optimistic */
.th-unasur .panel{background:#fff8ec;color:#3a2410;font-family:Poppins,sans-serif}
.th-unasur .deco{background:linear-gradient(90deg,#f6c343,#f08a24,#e0533d) 0 0/100% 1.3cqw no-repeat,
  url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 20' preserveAspectRatio='none'><path d='M0 20 L12 9 L20 14 L33 3 L45 13 L55 7 L68 15 L80 5 L92 12 L100 8 L100 20 Z' fill='%231e8c5a' opacity='.16'/></svg>") 0 100%/100% 7cqw no-repeat}
.th-unasur .kicker{color:#e0533d}
.th-unasur .title{color:#1e5f8c;font-weight:700}
.th-unasur .lead,.th-unasur li{color:#5a3e22}
.th-unasur li:before{background:#1e8c5a}
.th-unasur .stat{background:#1e8c5a;color:#fff;border-radius:1.6cqw}
.th-unasur .stat b{color:#ffe08a}
.th-unasur .fig{border-radius:2cqw 6cqw 2cqw 6cqw;border:.5cqw solid #f6c343}
.th-unasur .fig.contain{background:#fff3da}
</style></head><body>
<h1>Shark Tank: Supranational Edition: screen slides</h1>
<div class="sub">Each set has its own look: the Vestmark ministry briefing, then one style per organization, drawn on the real stage screen. Maps are drawn from country border data, scenes are Google Flow illustrations, and all text is live so it stays sharp. Styles suggest each organization through color and pattern only; no official emblems are used.</div>
<div id="out"></div>
<script>
const D=DATA, ART=ARTMAP;
const LEG={eu1:'EU members',nato1:'NATO members',ac1:'Arctic Council members',op3:'OPEC members',us1:'UNASUR founding members'};
const names={briefing:'Briefing · Foreign Minister Astrid Holmvik',eu:'European Union · Margit Vandenberg',nato:'NATO · Gen. Ruth Okafor-Brandt',un:'United Nations · Amadou Diallo',arctic:'Arctic Council · Nils Aikio',opec:'OPEC · Dr. Leila Haddad',unasur:'UNASUR · Rodrigo Valcárcel'};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const fig=s=>{const a=ART[s.id]; if(!a) return `<div class="fig todo">Art coming for ${s.id}</div>`;
  return `<div class="fig ${a.fit}"><img src="${a.src}" alt="">${LEG[s.id]?`<div class="legend"><i></i>${LEG[s.id]}</div>`:''}</div>`;};
const slide=(g,s)=>`<div class="slide th-${g}"><div class="panel"><div class="deco"></div><div class="in"><div class="txt"><div class="kicker">${esc(s.kicker)}</div><div class="title">${esc(s.title)}</div>
${s.lead?`<div class="lead">${esc(s.lead)}</div>`:''}
${s.bullets?`<ul>${s.bullets.map(b=>`<li>${esc(b)}</li>`).join('')}</ul>`:''}
${s.stats?`<div class="stats">${s.stats.map(t=>`<div class="stat"><b>${esc(t.big)}</b><span>${esc(t.small)}</span></div>`).join('')}</div>`:''}
</div>${fig(s)}</div><div class="tag">${s.id}</div></div></div>`;
const groups=[['briefing',D.briefing],...Object.entries(D.pitches)];
document.getElementById('out').innerHTML=groups.map(([k,arr])=>`<h2>${names[k]}</h2><div class="row">${arr.map(s=>slide(k,s)).join('')}</div>`).join('');
</script></body></html>'''

html = HTML.replace('SCR', screen).replace('ARTMAP', json.dumps(art_uris)).replace('DATA', json.dumps(DATA))
open('/home/claude/style-test/screen-slides.html', 'w').write(html)
print('art found:', len(art_uris), 'of', len(ART))
