# -*- coding: utf-8 -*-
import json, os

HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: gururlu ama sade; jurinin 60 saniyesine saygi duyan bir saha karti.
   IDEA: sorgum tarlasindan laboratuvara uzanan bir tohum karti; proteinin kimlik karti.
   PICTURE: canli 3B protein gorunumu sayfanin resmi; basligin hemen altinda, buyuk.
   COLOUR: koyu yaprak zemini, sorgum tanesi kiremidi, tane kremi, filiz yesili vurgu.
   TYPE: Outfit baslik, Inter metin; dort boy. LAYOUT: baslik > 3B > buton > sonuclar. */
:root{
  color-scheme:light dark;
  --bg:light-dark(#f4f0e4,#111a12);
  --ink:light-dark(#1b2318,#eef2e6);
  --soft:light-dark(#5e6a53,#a8b59c);
  --card:light-dark(#fffdf6,#18231a);
  --line:light-dark(#ddd6c2,#2b3a2d);
  --brick:light-dark(#bb3f22,#e8613c);
  --sprout:light-dark(#4d7c2a,#a8d84a);
  --grain:light-dark(#f4f0e4,#1d2a1e);
}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
h1,h2,h3,.num{font-family:Outfit,Inter,sans-serif;font-weight:700;text-wrap:balance}
.band{padding:clamp(22px,3.4vw,46px) max(5vw,16px)}
.wrap{max-width:1180px;margin:0 auto}
header.band{background:light-dark(#1b2318,#0b120c);color:#eef2e6;
  background-image:radial-gradient(120% 90% at 85% -10%,rgba(232,97,60,.35),transparent 60%)}
header .eyebrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 10px}
.tag{font:600 12.5px/1 Inter;letter-spacing:.02em;padding:7px 11px;border-radius:999px;
  background:rgba(238,242,230,.12);color:#eef2e6;white-space:nowrap}
.tag.hot{background:var(--brick);color:#fff}
h1{font-size:clamp(30px,5.2vw,50px);line-height:1.04;margin:0 0 6px;color:#fff}
h1 small{display:block;font:500 clamp(15px,2.2vw,20px)/1.3 Outfit;color:#c9d6bd;margin-top:8px}
.lede{max-width:62ch;color:#d6dfcb;margin:14px 0 0;font-size:clamp(15px,1.7vw,17.5px)}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(16px,2.4vw,34px);
  align-items:stretch;margin-top:clamp(18px,2.6vw,30px)}
.viewbox{position:relative;border-radius:18px;overflow:hidden;background:#0a110b;
  border:1px solid rgba(238,242,230,.16);min-height:360px}
#view{position:absolute;inset:0}
.vhint{position:absolute;left:12px;bottom:10px;z-index:3;font:500 12px/1.4 Inter;color:#cfdcc3;
  background:rgba(10,17,11,.66);padding:6px 10px;border-radius:8px;pointer-events:none}
.vload{position:absolute;inset:0;display:grid;place-items:center;z-index:4;color:#cfdcc3;
  font:500 13px/1.5 Inter;text-align:center;padding:16px;background:#0a110b}
.vload b{display:block;font:700 17px/1.3 Outfit;color:#fff;margin-bottom:6px}
.bar{height:5px;width:190px;max-width:60vw;background:rgba(238,242,230,.18);border-radius:99px;margin:12px auto 0;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:var(--sprout);transition:width .2s}
.ctrls{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
button{font:600 14px/1 Inter;cursor:pointer;border-radius:11px;border:1px solid var(--line);
  background:var(--card);color:var(--ink);padding:12px 14px;min-height:44px}
header button{background:rgba(238,242,230,.1);border-color:rgba(238,242,230,.28);color:#eef2e6}
header button[aria-pressed=true]{background:#eef2e6;color:#18231a;border-color:#eef2e6}
button:focus-visible{outline:3px solid var(--sprout);outline-offset:2px}
.facts{display:grid;gap:10px;align-content:start}
.fact{background:rgba(238,242,230,.07);border:1px solid rgba(238,242,230,.14);border-radius:14px;padding:14px 16px}
.fact dt{font:600 12.5px/1 Inter;letter-spacing:.03em;text-transform:uppercase;color:#a9b89c;margin:0 0 6px}
.fact dd{margin:0;font:700 clamp(20px,2.6vw,27px)/1.15 Outfit;color:#fff}
.fact dd span{font:500 14px/1.4 Inter;color:#c9d6bd;display:block;margin-top:5px}
/* docking button */
.dockband{background:var(--grain);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.dockbtn{display:flex;align-items:center;gap:16px;width:100%;text-align:left;padding:20px 22px;
  border-radius:20px;border:0;background:linear-gradient(100deg,var(--brick),light-dark(#8f2f17,#c2451f));
  color:#fff;box-shadow:0 10px 26px light-dark(rgba(187,63,34,.28),rgba(0,0,0,.45))}
.dockbtn:hover{filter:brightness(1.06)}
.dockbtn .ic{flex:none;width:46px;height:46px;border-radius:13px;background:rgba(255,255,255,.17);
  display:grid;place-items:center}
.dockbtn .ic svg{width:26px;height:26px;display:block}
.dockbtn b{display:block;font:700 clamp(19px,2.6vw,25px)/1.15 Outfit}
.dockbtn em{font-style:normal;display:block;font:500 14px/1.4 Inter;color:#ffe4da;margin-top:4px}
.dockbtn .chev{margin-left:auto;font:700 22px/1 Outfit;transition:transform .25s}
.dockbtn[aria-expanded=true] .chev{transform:rotate(90deg)}
#results[hidden]{display:none}
.rgrid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(16px,2.4vw,30px);margin-top:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:clamp(16px,2vw,22px)}
.card h3{font-size:19px;margin:0 0 4px}
.card .sub{color:var(--soft);font-size:14px;margin:0 0 16px}
.row{display:grid;grid-template-columns:minmax(0,1fr) 54px;gap:10px;align-items:center;margin-bottom:11px}
.row .nm{font-size:14.5px;font-weight:500;overflow-wrap:anywhere}
.row .nm i{font-style:normal;display:block;font-size:12.5px;color:var(--soft);margin-top:2px}
.meter{grid-column:1/-1;height:12px;border-radius:99px;background:light-dark(#e7e1cf,#223024);overflow:hidden}
.meter i{display:block;height:100%;border-radius:99px;background:var(--sprout)}
.row.drug .meter i{background:light-dark(#8a8f80,#6e7a66)}
.row .sc{text-align:right;font:700 15px/1 Outfit;font-variant-numeric:tabular-nums;white-space:nowrap}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--soft);margin-top:4px}
.legend b{display:inline-block;width:11px;height:11px;border-radius:3px;vertical-align:-1px;margin-right:6px}
.simple{display:grid;gap:12px;margin:0;padding:0;list-style:none}
.simple li{display:grid;grid-template-columns:30px minmax(0,1fr);gap:12px;align-items:start}
.simple .n{width:30px;height:30px;border-radius:9px;background:var(--brick);color:#fff;
  display:grid;place-items:center;font:700 14px/1 Outfit}
.simple strong{display:block;font-size:15.5px}
.simple span{color:var(--soft);font-size:14.5px}
.chips{display:flex;flex-wrap:wrap;gap:7px;margin-top:6px}
.chip{font:600 12.5px/1 Inter;padding:7px 10px;border-radius:9px;background:light-dark(#eceadb,#223024);
  border:1px solid var(--line);white-space:nowrap}
.chip.key{background:var(--brick);color:#fff;border-color:transparent}
.fig{position:relative;min-height:190px;margin-top:6px}
.fig>svg{position:absolute;inset:0;width:100%;height:100%}
table{width:100%;border-collapse:collapse;font-size:14.5px}
th,td{text-align:left;padding:9px 8px;border-bottom:1px solid var(--line)}
th{font:600 12.5px/1.3 Inter;letter-spacing:.03em;text-transform:uppercase;color:var(--soft)}
td.n{text-align:right;font-variant-numeric:tabular-nums;font-weight:600;white-space:nowrap}
.note{font-size:13.5px;color:var(--soft);margin-top:14px}
footer{background:light-dark(#1b2318,#0b120c);color:#c9d6bd;font-size:14px}
footer a{color:#eef2e6}
footer .wrap{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
footer b{color:#fff;display:block;font:700 14px/1.4 Outfit;margin-bottom:4px}
.nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.nav a{font:600 13.5px/1 Inter;text-decoration:none;padding:11px 13px;border-radius:10px;
  background:rgba(238,242,230,.1);border:1px solid rgba(238,242,230,.22);color:#eef2e6}
@media(max-width:860px){.hero,.rgrid{grid-template-columns:minmax(0,1fr)}.viewbox{min-height:320px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>
</head>
<body>
<header class="band">
  <div class="wrap">
    <p class="eyebrow">
      <span class="tag hot">__BADGE__</span>
      <span class="tag">PDB __PDB__</span>
      <span class="tag">__SCORETAG__</span>
    </p>
    <h1>__H1__<small>__SUB__</small></h1>
    <p class="lede">__LEDE__</p>
    <div class="hero">
      <div>
        <div class="viewbox">
          <div id="view"></div>
          <div class="vload" id="vload"><div><b>3B yapı yükleniyor</b>Birkaç saniye sürebilir
            <div class="bar"><i id="vbar"></i></div></div></div>
          <p class="vhint" id="vhint">Parmağınla/fareyle döndür · iki parmakla yakınlaş</p>
        </div>
        <div class="ctrls">
          <button id="bspin" aria-pressed="true">Döndürmeyi durdur</button>
          <button id="bsurf" aria-pressed="false">Yüzeyi göster</button>
          <button id="bzoom">Bağlanma cebine git</button>
          <button id="breset">Baştan göster</button>
        </div>
        <div class="ctrls" id="ligpick"></div>
      </div>
      <dl class="facts">__FACTS__</dl>
    </div>
  </div>
</header>

<section class="band dockband">
  <div class="wrap">
    <button class="dockbtn" id="dockbtn" aria-expanded="false" aria-controls="results">
      <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
        stroke-width="2" stroke-linecap="round"><circle cx="8" cy="8" r="3.2"/><circle cx="17" cy="15" r="3.2"/>
        <path d="M10.6 9.8 14.4 13.2"/><path d="M8 2.6V4.8M2.6 8h2.2M17 19.2V21"/></svg></span>
      <span><b>DOCKING SONUÇLARI</b><em>Bu molekül proteine ne kadar iyi tutunuyor? Bas, sade anlatımla gör.</em></span>
      <span class="chev" aria-hidden="true">›</span>
    </button>

    <div id="results" hidden>
      <div class="rgrid">
        <div class="card">
          <h3>__BARTITLE__</h3>
          <p class="sub">Çubuk ne kadar uzunsa bağlanma o kadar güçlü. Birim: kkal/mol (eksi değer iyidir).</p>
          <div id="bars"></div>
          <p class="legend"><span><b style="background:var(--sprout)"></b>Sorgum bileşiği</span>
            __BARLEGEND__</p>
          <p class="note">__DRUGNOTE__</p>
        </div>
        <div class="card">
          <h3>Bu ne demek? Üç cümlede</h3>
          <p class="sub">Akademik terim yok, kapı kilidi benzetmesi var.</p>
          <ul class="simple">__SIMPLE__</ul>
        </div>
      </div>

      <div class="rgrid">
        <div class="card">
          <h3>__NTOTAL__ bileşiğin tamamı nasıl dağıldı?</h3>
          <p class="sub">Her çubuk, o aralıkta skor alan bileşik sayısı. Sol taraf = güçlü bağlanma.</p>
          <div class="fig"><svg id="hist" role="img" aria-label="Docking skoru dağılımı"></svg></div>
          <p class="note">__RANGE__</p>
        </div>
        <div class="card">
          <h3>Molekül proteine nereden tutunuyor?</h3>
          <p class="sub">Cebi saran amino asitler (4 Å içindekiler, kendi poz dosyalarından ölçüldü).</p>
          <div class="chips">__CHIPS__</div>
          <p class="note">__CONTACTNOTE__</p>
          <h3 style="margin-top:20px">En iyi 6 sorgum bileşiği</h3>
          <table><thead><tr><th>Bileşik</th><th style="text-align:right">Skor</th></tr></thead>
            <tbody>__TOPROWS__</tbody></table>
        </div>
      </div>
      <div class="rgrid">
        <div class="card">
          <h3>İlaç olabilir mi? ADME ön kontrolü</h3>
          <p class="sub">Bir molekül iyi bağlanıyor diye ilaç olmaz; vücutta emilmesi, dağılması ve
            atılması da gerekir. Lipinski ve Veber kuralları bunun ilk kaba elemesidir.</p>
          <table><thead><tr><th>Bileşik</th><th style="text-align:right">MA</th>
            <th style="text-align:right">LogP</th><th style="text-align:right">TPSA</th>
            <th style="text-align:right">İhlal</th></tr></thead>
            <tbody>__ADME__</tbody></table>
          <p class="note">__ADMENOTE__</p>
        </div>
      </div>
      __MARKET__
      <p class="note">__CAVEAT__</p>
    </div>
  </div>
</section>

<footer class="band">
  <div class="wrap">
    <div><b>Nasıl yapıldı</b>__HOWNOTE__</div>
    <div><b>Yapı ve veri</b>Protein: PDB __PDB__. __DATANOTE__</div>
    <div><b>Diğer hedefler</b>
      <div class="nav">__NAV__</div></div>
  </div>
</footer>

<script src="https://cdnjs.cloudflare.com/ajax/libs/3Dmol/2.4.2/3Dmol-min.js"></script>
<script>
{
const DATA = __DATA__;
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* ---------- bars ---------- */
const barsEl = document.getElementById('bars');
const all = DATA.bars;
const worst = Math.max(...all.map(b => Math.abs(b.v)));
barsEl.innerHTML = all.map(b => `<div class="row${b.drug ? ' drug' : ''}">
  <div class="nm">${esc(b.name)}${b.sub ? `<i>${esc(b.sub)}</i>` : ''}</div>
  <div class="sc">${b.v.toFixed(2)}</div>
  <div class="meter"><i style="width:${(Math.abs(b.v) / worst * 100).toFixed(1)}%"></i></div></div>`).join('');

/* ---------- histogram ---------- */
const svg = document.getElementById('hist');
const bins = DATA.bins;
const drawHist = () => {
  const W = svg.clientWidth || 420, H = svg.clientHeight || 190;
  if (!W) return;
  const padL = 8, padR = 8, padB = 26, padT = 10;
  const n = bins.length, maxv = Math.max(...bins.map(b => b[2]));
  const bw = (W - padL - padR) / n;
  const small = W < 420;
  let s = '';
  bins.forEach((b, i) => {
    const h = maxv ? (H - padB - padT) * b[2] / maxv : 0;
    const x = padL + i * bw, y = H - padB - h;
    const strong = b[0] <= -8;
    s += `<rect x="${(x + 2).toFixed(1)}" y="${y.toFixed(1)}" width="${Math.max(1, bw - 4).toFixed(1)}"
      height="${Math.max(1, h).toFixed(1)}" rx="3" fill="${strong ? 'var(--sprout)' : 'var(--line)'}"></rect>`;
    if (b[2] && h > 16) s += `<text x="${(x + bw / 2).toFixed(1)}" y="${(y + 13).toFixed(1)}" text-anchor="middle"
      font-size="11" font-weight="600" fill="var(--ink)">${b[2]}</text>`;
    if (!small || i % 2 === 0) s += `<text x="${(x + bw / 2).toFixed(1)}" y="${H - 9}" text-anchor="middle"
      font-size="11" fill="var(--soft)">${b[0]}</text>`;
  });
  s += `<text x="${padL}" y="${H - 9}" font-size="0" fill="none"></text>`;
  svg.innerHTML = s;
};
const ro = new ResizeObserver(drawHist); ro.observe(svg);

/* ---------- docking button ---------- */
const btn = document.getElementById('dockbtn'), res = document.getElementById('results');
btn.addEventListener('click', () => {
  const open = btn.getAttribute('aria-expanded') === 'true';
  btn.setAttribute('aria-expanded', String(!open));
  res.hidden = open;
  if (!open) { drawHist(); res.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
});

/* ---------- 3D ---------- */
const load = document.getElementById('vload'), barI = document.getElementById('vbar');
let viewer = null, spin = true, surf = null, ligModel = null, current = DATA.ligs[0];

const getText = async (url) => {
  const r = await fetch(url);
  if (!r.ok) throw new Error(url + ' ' + r.status);
  const total = +r.headers.get('content-length') || 0;
  if (!r.body) return r.text();
  const rd = r.body.getReader(); const parts = []; let got = 0;
  for (;;) {
    const { done, value } = await rd.read();
    if (done) break;
    parts.push(value); got += value.length;
    barI.style.width = (total ? Math.min(100, got / total * 100) : Math.min(95, got / 250000 * 100)) + '%';
  }
  return new TextDecoder().decode(await new Blob(parts).arrayBuffer());
};

const styleProtein = () => {
  viewer.setStyle({}, {});
  viewer.setStyle({ hetflag: false }, { cartoon: { colorscheme: 'ssPyMol', thickness: 0.5, arrows: true } });
  viewer.setStyle({ resn: DATA.cofactors }, { stick: { radius: 0.14, colorscheme: 'yellowCarbon' } });
  viewer.setStyle({ resn: 'ZN' }, { sphere: { radius: 0.9, color: '#9aa7b2' } });
};
const styleLig = () => {
  if (!ligModel) return;
  ligModel.setStyle({}, { stick: { radius: 0.21, colorscheme: 'orangeCarbon' },
    sphere: { radius: 0.34, colorscheme: 'orangeCarbon' } });
};
const focusPocket = () => {
  if (!ligModel) return;
  viewer.zoomTo({ model: ligModel });
  viewer.zoom(0.45);
  viewer.render();
};

const setLig = async (lg) => {
  current = lg;
  const txt = await getText(lg.file);
  if (ligModel) viewer.removeModel(ligModel);
  ligModel = viewer.addModel(txt, 'pdb');
  styleLig();
  document.querySelectorAll('#ligpick button').forEach(b =>
    b.setAttribute('aria-pressed', String(b.dataset.f === lg.file)));
  focusPocket();
};

const boot = async () => {
  try {
    if (!window.$3Dmol) throw new Error('3Dmol yok');
    const txt = await getText(DATA.prot);
    viewer = $3Dmol.createViewer(document.getElementById('view'),
      { backgroundColor: '#0a110b', antialias: true });
    viewer.addModel(txt, 'pdb');
    styleProtein();
    const lt = await getText(current.file);
    ligModel = viewer.addModel(lt, 'pdb');
    styleLig();
    viewer.zoomTo();
    viewer.render();
    viewer.spin('y', 0.4);
    load.remove();
    if (DATA.ligs.length > 1) {
      document.getElementById('ligpick').innerHTML = DATA.ligs.map((l, i) =>
        `<button data-f="${esc(l.file)}" aria-pressed="${i === 0}">${esc(l.label)}</button>`).join('');
      document.querySelectorAll('#ligpick button').forEach(b => b.addEventListener('click', () => {
        const lg = DATA.ligs.find(x => x.file === b.dataset.f);
        if (lg) setLig(lg).catch(e => console.error(e));
      }));
    }
  } catch (e) {
    console.error(e);
    load.innerHTML = '<div><b>3B görüntü açılamadı</b>Sayfayı yenilemeyi dene.</div>';
  }
};

document.getElementById('bspin').addEventListener('click', e => {
  spin = !spin;
  viewer && viewer.spin(spin ? 'y' : false, 0.4);
  e.currentTarget.textContent = spin ? 'Döndürmeyi durdur' : 'Döndürmeyi başlat';
  e.currentTarget.setAttribute('aria-pressed', String(spin));
});
document.getElementById('bsurf').addEventListener('click', e => {
  if (!viewer) return;
  if (surf !== null) { viewer.removeAllSurfaces(); surf = null; e.currentTarget.textContent = 'Yüzeyi göster'; }
  else {
    viewer.addSurface($3Dmol.SurfaceType.VDW, { opacity: 0.72, color: '#7f8f6d' }, { hetflag: false });
    surf = 1; e.currentTarget.textContent = 'Yüzeyi kaldır';
  }
  e.currentTarget.setAttribute('aria-pressed', String(surf !== null));
  viewer.render();
});
document.getElementById('bzoom').addEventListener('click', focusPocket);
document.getElementById('breset').addEventListener('click', () => {
  if (!viewer) return; viewer.zoomTo(); viewer.render();
});
boot();
}
</script>
</body>
</html>
"""


# Baslik butun sayfalarda birebir ayni; sayfaya ozel vurgu yok.
BARTITLE = 'Bizim en iyi bitkisel bileşiklerimiz, piyasadaki ilaçlarla yan yana'

HOWNOTE_DEFAULT = ('425 sorgum bileşiği SMILES olarak toplandı, LigPrep ile 3B hazırlandı, PAINS filtresiyle '
                   '38 reaktif bileşik atıldı, Tanimoto benzerliğine göre en çeşitli 50 molekül seçildi. '
                   'SwissTargetPrediction ile hedef tahmini yapıldı, en sık çıkan hedeflere Glide SP ile '
                   'docking uygulandı.')
DATANOTE_DEFAULT = ('Schrödinger Protein Preparation ile hazırlanmış hali. Skorlar ve 3B pozlar bu projenin '
                    'kendi Glide SP çıktılarından alındı.')


def admerows(items):
    out = []
    for label, a in items:
        cls = '' if a['ihlal'] == 0 else ' style="color:var(--brick)"'
        out.append('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td>'
                   '<td class="n"%s>%d</td></tr>'
                   % (label, ('%.1f' % a['mw']).replace('.', ','), ('%.2f' % a['logp']).replace('.', ','),
                      ('%.1f' % a['tpsa']).replace('.', ','), cls, a['ihlal']))
    return ''.join(out)


ADMENOTE_DEFAULT = ('MA = molekül ağırlığı (500’ün altı iyi), LogP = yağda çözünme (5’in altı iyi), '
                    'TPSA = polar yüzey (140 Å²’nin altı iyi). “İhlal” sütunu Lipinski’nin dört kuralından '
                    'kaçını çiğnediğini gösterir; 0 ihlal = ağızdan alınabilecek ilaç adayı profiline uyuyor. '
                    'Bu değerler bileşiğin kendi yapısından (SMILES) RDKit ile hesaplandı.')


def rows(top):
    return ''.join('<tr><td>%s</td><td class="n">%.2f</td></tr>' % (t, v) for t, v in top)


def chips(cs):
    out = []
    for c, key in cs:
        out.append('<span class="chip%s">%s</span>' % (' key' if key else '', c))
    return ''.join(out)


def facts(items):
    return ''.join('<div class="fact"><dt>%s</dt><dd>%s<span>%s</span></dd></div>' % i for i in items)


def simple(items):
    return ''.join('<li><span class="n">%d</span><span><strong>%s</strong><span>%s</span></span></li>'
                   % (i + 1, a, b) for i, (a, b) in enumerate(items))


PAGES = {}

# ---------------- CAII ----------------
PAGES['caii'] = dict(
    title='CA II · Sorgum docking',
    badge='Tümör pH dengesi · Karbonik anhidraz ailesi',
    pdb='5FDI',
    h1='Karbonik anhidraz II',
    sub='CA II · insan enzimi · sorgum bileşik kütüphanesinin 1 numaralı hedefi',
    lede='Karbonik anhidrazlar hücrenin asit–baz dengesini kuran enzimler. Tümörler hızlı büyürken çok asit üretir '
         've bu aileyi (özellikle CA IX ve CA XII) kullanarak kendi içini nötr, çevresini asidik tutar; bu da '
         'tümörün yayılmasını kolaylaştırır. CA II, ailenin en iyi çalışılmış üyesi ve ilaç tasarımında '
         'referans enzim: sorgum bileşikleri ilk olarak buna karşı denendi.',
    facts=facts([
        ('Hedef tahmininde sıklık', '%34,9', 'SwissTargetPrediction’da 50 molekülün en sık çıkan hedefi'),
        ('En iyi docking skoru', '-9,84', 'kkal/mol · (S)-2,3,4,5-tetrahidrodipikolinat'),
        ('Kıyas: Asetazolamid', '-7,5', 'Piyasadaki CA inhibitörü ilaç; sorgum bileşiği daha iyi skor verdi'),
    ]),
    ligs=[('caii_lig_top.pdb', '1. (S)-tetrahidrodipikolinat'),
          ('caii_lig_k.pdb', '2. Kynurenat'),
          ('caii_lig_h.pdb', '3. Homogentisat')],
    cofactors=['ZN'],
    bars=[
        dict(name='(S)-2,3,4,5-tetrahidrodipikolinat', sub='sorgum · 1. sıra', v=-9.842),
        dict(name='Kynurenat', sub='sorgum · 2. sıra', v=-9.640),
        dict(name='Homogentisat', sub='sorgum · 3. sıra', v=-9.614),
        dict(name='3-Dehidroşikimat', sub='sorgum · 4. sıra', v=-9.545),
        dict(name='Asetazolamid', sub='ilaç · CA inhibitörü', v=-7.5, drug=True),
        dict(name='SLC-0111 (doksorubisin sunumu)', sub='ilaç · kıyas', v=-7.2, drug=True),
        dict(name='Kemoplat (sisplatin)', sub='ilaç · kıyas', v=-7.0, drug=True),
    ],
    drugnote='İlaç skorları sunumdaki kıyas tablosundan; sorgum skorları bu projenin Glide SP çıktısından.',
    simple=simple([
        ('Protein bir kilit, molekül anahtar.', 'Docking, bilgisayarda anahtarı kilide sokup ne kadar '
         'oturduğunu ölçmek demek.'),
        ('Skor eksi oldukça iyidir.', '-9,84 ile -7,5’i karşılaştırırsak: sorgum bileşiği, piyasadaki '
         'asetazolamid ilacından bu kilide daha sıkı tutunuyor.'),
        ('En iyi molekül tam doğru yere oturdu.', 'Enzimin işini yaptığı çinko atomuna 1,9 Å mesafede durup '
         'His94, His96, His119 ve Thr199 ile temas kuruyor; yani enzimin motorunu tıkıyor.'),
        ('Ama bu daha bilgisayar aşaması.', 'Sıradaki adım laboratuvarda enzim inhibisyon testi ve hücre '
         'deneyleriyle (IC50) doğrulamak.'),
    ]),
    ntotal='365',
    rng='365 bileşik -9,84 ile +0,24 kkal/mol arasında skor verdi. 95 tanesi -8’den iyi, 25 tanesi -9’dan iyi.',
    bins=[[-10, -9, 25], [-9, -8, 70], [-8, -7, 78], [-7, -6, 53], [-6, -5, 50], [-5, -4, 51], [-4, -3, 27],
          [-3, -2, 9], [-2, -1, 1], [-1, 0, 0], [0, 1, 1]],
    chips=chips([('Zn²⁺ 1,9 Å', 1), ('Thr199 2,7 Å', 1), ('Thr198', 0), ('His94 3,1 Å', 1), ('His119', 1),
                 ('His96', 1), ('Pro200', 0), ('Leu197', 0), ('Pro201', 0), ('Val121', 0), ('Gln92', 0)]),
    contactnote='Kırmızı etiketler enzimin katalitik merkezi: çinko iyonu ve onu tutan üç histidin. '
                'Bir CA inhibitörünün tam olarak bağlanması beklenen yer burası.',
    toprows=rows([('(S)-2,3,4,5-tetrahidrodipikolinat', -9.84), ('Kynurenat', -9.64), ('Homogentisat', -9.61),
                  ('3-Dehidroşikimat', -9.54), ('α-D-galakturonat 1-fosfat', -9.50),
                  ('β-L-araabinoz 1-fosfat', -9.49)]),
    adme=[
        ('(S)-tetrahidrodipikolinat', dict(mw=169.1, logp=-2.52, tpsa=92.6, ihlal=0)),
        ('Kynurenat', dict(mw=187.2, logp=-0.33, tpsa=76.1, ihlal=0)),
        ('Homogentisat', dict(mw=167.1, logp=-0.61, tpsa=80.6, ihlal=0)),
    ],
    caveat='Not: Bu sayfadaki bütün sorgum skorları ve 3B pozlar projenin kendi Glide SP sonuç dosyalarından '
           'okundu, uydurulmuş değer yok. Docking bir tahmin yöntemidir; etki ancak laboratuvar testiyle kanıtlanır.',
)

# ---------------- COX-2 ----------------
PAGES['cox2'] = dict(
    title='COX-2 · Sorgum docking',
    badge='İltihap → kanser bağlantısı',
    pdb='5KIR',
    h1='COX-2',
    sub='Siklooksijenaz-2 · iltihap enzimi · sorgum kütüphanesinin 2. hedefi',
    lede='COX-2, vücutta iltihap sinyali üreten enzim. Kalın bağırsak, meme ve mide tümörlerinin çoğunda '
         'fazla miktarda üretilir: sürekli iltihap, hücrelerin kontrolsüz çoğalmasını ve tümörün kendine damar '
         'çekmesini kolaylaştırır. Bu yüzden COX-2’yi seçici olarak bloke eden moleküller hem ağrı kesici hem de '
         'kanser önleyici aday olarak araştırılıyor.',
    facts=facts([
        ('En iyi docking skoru', '-9,63', 'kkal/mol · Scopolin (sorgum bileşiği)'),
        ('Kıyas: Celebrex', '-9,5', 'Piyasadaki seçici COX-2 inhibitörü ilaç'),
        ('Resveratrol da ilk üçte', '-9,11', 'Sorgumda bulunan ünlü antioksidan, 3. sırada'),
    ]),
    ligs=[('cox2_lig_top.pdb', '1. Scopolin'),
          ('cox2_lig_k.pdb', '2. (S)-N-metilkoklaurin'),
          ('cox2_lig_resv.pdb', '3. trans-Resveratrol')],
    cofactors=['COH', 'HEM'],
    bars=[
        dict(name='Scopolin', sub='sorgum · 1. sıra', v=-9.628),
        dict(name='Celebrex (selekoksib)', sub='ilaç · seçici COX-2 inhibitörü', v=-9.5, drug=True),
        dict(name='(S)-N-metilkoklaurin', sub='sorgum · 2. sıra', v=-9.160),
        dict(name='trans-Resveratrol', sub='sorgum · 3. sıra', v=-9.108),
        dict(name='Vioxx (rofekoksib)', sub='ilaç · kıyas', v=-9.1, drug=True),
        dict(name='ent-Kaurenol', sub='sorgum · 5. sıra', v=-9.000),
        dict(name='Voltaren / Dikloron', sub='ilaç · diklofenak', v=-7.8, drug=True),
    ],
    drugnote='İlaç skorları sunumdaki kıyas tablosundan; sorgum skorları bu projenin Glide SP çıktısından.',
    simple=simple([
        ('COX-2 iltihap fabrikası.', 'Fabrikanın içinde dar bir tünel var; ilaçlar bu tüneli tıkayarak iltihap '
         'üretimini durduruyor.'),
        ('Sorgumun scopolini tüneli Celebrex kadar iyi tıkıyor.', '-9,63’e karşı -9,5: bir bitki bileşiği, '
         'reçeteli bir COX-2 ilacıyla aynı seviyede skor aldı.'),
        ('Tutunma noktaları da ilaçlarınkiyle aynı.', 'Ser516, Tyr341, Trp373, Arg499 ve Met508 gibi tünelin '
         'kendi amino asitlerine yapışıyor; yani rastgele bir yere değil, doğru cebe oturuyor.'),
        ('Resveratrol bonus.', 'Sorgumda doğal bulunan resveratrol da ilk üçte çıktı; bu, bitkinin tek bir '
         'moleküle değil, birden çok etkili bileşiğe sahip olduğunu gösteriyor.'),
    ]),
    ntotal='326',
    rng='326 bileşik -9,63 ile -0,81 kkal/mol arasında skor verdi. 22 tanesi -8’den iyi, 5 tanesi -9’dan iyi.',
    bins=[[-10, -9, 4], [-9, -8, 18], [-8, -7, 47], [-7, -6, 79], [-6, -5, 87], [-5, -4, 50], [-4, -3, 26],
          [-3, -2, 12], [-2, -1, 2], [-1, 0, 1]],
    chips=chips([('Ser516 2,6 Å', 1), ('Met508 2,6 Å', 1), ('Leu338', 0), ('Phe504', 0), ('His75', 0),
                 ('Tyr371', 1), ('Gln178', 0), ('Ser339', 0), ('Tyr341', 1), ('Trp373', 1), ('Arg499', 1),
                 ('Ile503', 0), ('Val509', 0), ('Ala513', 0), ('Val335', 0)]),
    contactnote='Kırmızı etiketler COX-2’nin kanalındaki kritik amino asitler. Seçici COX-2 ilaçları da '
                'buradaki yan cebi kullanır.',
    toprows=rows([('Scopolin', -9.63), ('(S)-N-metilkoklaurin', -9.16), ('trans-Resveratrol', -9.11),
                  ('(S)-Koklaurin', -9.10), ('ent-Kaurenol', -9.00),
                  ('(6aR,11aR)-3,9-dihidroksipterokarpan', -8.77)]),
    adme=[
        ('Scopolin', dict(mw=354.3, logp=-1.02, tpsa=138.8, ihlal=0)),
        ('(S)-N-metilkoklaurin', dict(mw=300.4, logp=1.46, tpsa=54.1, ihlal=0)),
        ('(S)-Koklaurin', dict(mw=286.4, logp=1.51, tpsa=66.3, ihlal=0)),
    ],
    caveat='Not: Skorlar ve 3B pozlar projenin kendi COX2 Glide SP dosyasından okundu. Sunumda bu hedef için '
           '317 bileşik yazıyor; sonuç dosyasında skor almış 326 bileşik var, sayfada dosyadaki sayı kullanıldı.',
)

# ---------------- CA12 ----------------
PAGES['ca12'] = dict(
    title='CA XII · Sorgum docking',
    badge='Tümör yüzeyi enzimi',
    pdb='6R71',
    h1='Karbonik anhidraz XII',
    sub='CA XII · tümör hücrelerinin zarında bol bulunan izoform',
    lede='CA XII, karbonik anhidraz ailesinin tümörle doğrudan ilişkili üyesi: meme, böbrek ve akciğer '
         'tümörlerinin yüzeyinde normal dokudan çok daha fazla bulunur ve tümörün asidik mikroçevresini '
         'yönetmesine yardım eder. Sağlıklı dokuda az olduğu için ilaç hedefi olarak çekici; sorgum '
         'kütüphanesi bu izoforma karşı da tarandı.',
    facts=facts([
        ('Hedef tahmininde sıklık', '%30,2', 'SwissTargetPrediction’da 3. sırada çıkan hedef'),
        ('En iyi docking skoru', '-10,16', 'kkal/mol · LN-22 (geçici çalışma kodu, aşağıda açıklandı)'),
        ('İkinci en iyi skor', '-9,34', '5-amino-1-(5-fosfo-D-ribozil)imidazol-4-karboksilat'),
    ]),
    ligs=[('ca12_lig_top.pdb', '1. LN-22'),
          ('ca12_lig_k.pdb', '2. Fosforibozil-imidazol karboksilat')],
    cofactors=['ZN'],
    bars=[
        dict(name='LN-22', sub='LN serisi · 1. sıra', v=-10.157),
        dict(name='5-amino-fosforibozil-imidazol-4-karboksilat', sub='sorgum · 2. sıra', v=-9.341),
        dict(name='(S)-2,3,4,5-tetrahidrodipikolinat', sub='sorgum · 3. sıra · CA II’de de 1. sıradaydı', v=-9.316),
        dict(name='2-süksinilbenzoat', sub='sorgum · 4. sıra', v=-9.278),
        dict(name='Asetazolamid', sub='ilaç · CA inhibitörü (CA II kıyası)', v=-7.5, drug=True),
    ],
    drugnote='Asetazolamid değeri sunumdaki CA II kıyas tablosundan alındı; aynı koşulda CA XII için '
             'ölçülmüş bir ilaç skoru dosyalarda yok, bu yüzden kaba bir referans olarak okunmalı.',
    simple=simple([
        ('CA XII tümörün dışarı açılan kapısı.', 'Hücre zarında durup tümörün çevresini asit tutar; sağlıklı '
         'dokuda pek bulunmaz.'),
        ('En iyi skor -10,16.', 'Bu, CA II’de bulduğumuz en iyi değerden de güçlü bir bağlanma tahmini.'),
        ('Aynı molekül iki hedefte de iyi.', '(S)-tetrahidrodipikolinat hem CA II hem CA XII’de ilk üçte: '
         'projenin “çift hedefli ilaç” fikrini destekleyen kısım.'),
        ('LN-22 bir isim değil, kod.', 'HPLC sonuçları listeye elle girilirken hızlıca verilmiş geçici bir çalışma etiketi; anlamlı bir kısaltma değil. Bileşiğin kimliği listedeki SMILES yapısıyla tanımlı: bir furan halkası, bir fenol eteri ve üç amid bağıyla birbirine bağlanmış glutamat benzeri birimler taşıyan büyük bir molekül.'),
        ('En iyi skoru alan molekül çok büyük.', 'LN-22’nin molekül ağırlığı 744 Da ve 26 dönebilen bağı '
         'var; Lipinski’nin iki kuralını birden çiğniyor. Yani iyi bağlansa da ağızdan alınacak bir ilaç '
         'profiline uymuyor. Onun hemen ardındaki küçük bileşikler bu açıdan daha umut verici.'),
    ]),
    ntotal='367',
    rng='367 bileşik -10,16 ile +0,93 kkal/mol arasında skor verdi. 84 tanesi -8’den iyi, 10 tanesi -9’dan iyi.',
    bins=[[-11, -10, 1], [-10, -9, 9], [-9, -8, 73], [-8, -7, 64], [-7, -6, 67], [-6, -5, 51], [-5, -4, 57],
          [-4, -3, 34], [-3, -2, 7], [-2, -1, 3], [-1, 0, 0], [0, 1, 1]],
    chips=chips([('Zn²⁺ 2,0 Å', 1), ('Gln117', 0), ('Glu199', 0), ('Trp32', 0), ('His119 2,9 Å', 1),
                 ('His145', 1), ('Thr226', 0), ('Thr227', 0), ('Lys97', 0), ('Asn99', 0), ('His121', 1),
                 ('Leu167', 0), ('Val147', 0), ('Tyr47', 0)]),
    contactnote='Yine katalitik çinko ve onu tutan histidinler: molekül enzimin aktif bölgesine oturuyor.',
    toprows=rows([('LN-22', -10.16), ('5-amino-fosforibozil-imidazol-4-karboksilat', -9.34),
                  ('(S)-2,3,4,5-tetrahidrodipikolinat', -9.32), ('2-süksinilbenzoat', -9.28),
                  ('ADP-5-etil-4-metiltiyazol-2-karboksilat', -9.23), ('Pimeloil-KoA', -9.18)]),
    admenote='Dikkat: bu hedefin en iyi skorunu alan LN-22, Lipinski’nin iki kuralını birden çiğniyor (744 Da ağırlık, 26 dönebilen bağ). Yani iyi bağlansa da ağızdan alınan bir ilaç olmaya uygun değil; listedeki küçük bileşikler bu açıdan daha umut verici. Değerler bileşiklerin yapısından RDKit ile hesaplandı.',
    adme=[
        ('LN-22', dict(mw=744.7, logp=-6.67, tpsa=338.0, ihlal=2)),
        ('5-amino-fosforibozil-imidazol-4-karboksilat', dict(mw=336.2, logp=-4.71, tpsa=206.1, ihlal=1)),
        ('(S)-tetrahidrodipikolinat', dict(mw=169.1, logp=-2.52, tpsa=92.6, ihlal=0)),
    ],
    caveat='Not: Skorlar ve 3B pozlar projenin kendi CA12 Glide SP dosyasından okundu. Bu hedef sunumda '
           'ayrıca anlatılmıyor; istersen sayfayı kaldırabiliriz.',
)

# ---------------- AKR1B1 ----------------
PAGES['akr1b1'] = dict(
    title='AKR1B1 · Sorgum docking',
    badge='Şeker yolu enzimi · tümör ilerlemesi',
    pdb='8FH5',
    scoretag='Ayrı tarama · gerçek sonuçlar',
    hownote='Sorgum bileşik kütüphanesi AKR1B1 için ayrı bir taramayla denendi: 408 bileşik, '
            '8FH5 numaralı insan AKR1B1 yapısı, NADP+ kofaktörü yerinde bırakılarak.',
    datanote='Skorlar ve 3B pozlar bu taramanın kendi çıktı dosyalarından alındı. Bu tarama diğer '
             'üç hedeften farklı bir programla ve farklı bir kütüphaneyle yapıldığı için skorlar '
             'doğrudan karşılaştırılmamalıdır.',
    h1='AKR1B1',
    sub='Aldoz redüktaz · hedef tahmininde 6. sırada çıkan insan enzimi',
    lede='AKR1B1 (aldoz redüktaz), hücredeki fazla şekeri sorbitole çeviren enzim. Diyabet '
         'komplikasyonlarının klasik ilaç hedefi; son yıllarda kolon, meme ve akciğer '
         'tümörlerinde de fazla üretildiği, iltihabı ve tümör büyümesini desteklediği gösterildi. '
         'Bu hedef için sorgum kütüphanesi ayrı bir taramayla, 8FH5 numaralı insan yapısı '
         'üzerinde denendi.',
    facts=facts([
        ('En iyi docking skoru', '-11,63', 'kkal/mol · 6aR,11aR-3,9-dihidroksipterokarpan'),
        ('-10’dan iyi skor alan', '54 bileşik', '408 bileşiğin 54’ü -9, 27’si -10 kkal/mol’den iyi'),
        ('İlk 15’te Lipinski ihlali', '0', 'En iyi 15 bileşiğin tamamı ilaç benzerliği kurallarına uyuyor'),
    ]),
    ligs=[('akr1b1_lig_top.pdb', '1. 6aR,11aR-3,9-dihidroksipterokarpan'),
          ('akr1b1_lig_p2.pdb', '2. Pseudobaptigenin'),
          ('akr1b1_lig_3.pdb', '3. 2′-hidroksipseudobaptigenin')],
    cofactors=['NAP'],
    bars=[
        dict(name='6aR,11aR-3,9-dihidroksipterokarpan', sub='sorgum · 1. sıra', v=-11.63),
        dict(name='Pseudobaptigenin', sub='sorgum · 2. sıra', v=-11.62),
        dict(name='2′-hidroksipseudobaptigenin', sub='sorgum · 3. sıra', v=-11.58),
        dict(name='2′-hidroksidaidzein', sub='sorgum · 4. sıra', v=-11.35),
        dict(name='Avenantramid C', sub='sorgum · 5. sıra', v=-11.09),
    ],
    market="""
      <div class="rgrid">
        <div class="card">
          <h3>Bu hedefte piyasada ne var?</h3>
          <p class="sub">Bu bölüm literatür bilgisidir; yukarıdaki docking skorlarıyla ilgisi yoktur.
            Buradaki hiçbir sayı bizim taramamızdan gelmiyor.</p>
          <ul class="simple">
            <li><span class="n">1</span><span><strong>Onaylı tek ilaç: epalrestat.</strong>
              <span>Japonya’da diyabete bağlı sinir hasarı için kullanılıyor; Hindistan, Çin ve
              Bangladeş’te de satılıyor. Dünya genelinde onaylanmış başka bir aldoz redüktaz
              inhibitörü yok. Kanser için onaylı değil.</span></span></li>
            <li><span class="n">2</span><span><strong>Sorbinil: ağır alerjik reaksiyonlar yüzünden bırakıldı.</strong>
              <span>Döküntü, ateş, lenf bezi şişmesi ve kan hücrelerinde düşüş görüldü. Bir çalışmada
              ilaç alanların %7,4’ünde bu reaksiyon çıktı, plasebo grubunda %1.</span></span></li>
            <li><span class="n">3</span><span><strong>Tolrestat: 1996’da piyasadan çekildi.</strong>
              <span>Birkaç ülkede onaylanmıştı, ölümcül karaciğer hasarı bildirimleri üzerine
              dünya genelinde geri çekildi.</span></span></li>
            <li><span class="n">4</span><span><strong>Diğerleri de yarı yolda kaldı.</strong>
              <span>Zenarestat böbrek değerleri yükseldiği için durduruldu, ponalrestat ise sinir
              dokusuna ulaşamadığı için işe yaramadı. Fidarestat ve ranirestat klinik çalışmalara
              girdi ama yaygın onay alamadı.</span></span></li>
            <li><span class="n">5</span><span><strong>Kanser tarafı henüz hücre ve fare aşamasında.</strong>
              <span>AKR1B1 meme, akciğer, mide, karaciğer ve kalın bağırsak tümörlerinde fazla
              üretiliyor ve tümörün yayılmasıyla (EMT) ve ilaç direnciyle ilişkilendiriliyor.
              Epalrestat hücre ve fare deneylerinde göç ve metastazı azalttı; fidarestat ve sorbinil
              kolon kanseri modellerinde karaciğer metastazını düşürdü. Ama kanser için yapılmış
              bir insan denemesi yok.</span></span></li>
            <li><span class="n">6</span><span><strong>Bizim için anlamı.</strong>
              <span>Bu hedefte sorun molekül bulmak değil, <em>güvenli</em> molekül bulmak: piyasadan
              düşen ilaçların hepsi etkisizlikten değil yan etkiden düştü. Doğal kaynaklı ve ilaç
              benzerliği kurallarına uyan bileşikler tam bu yüzden ilgi çekiyor.</span></span></li>
          </ul>
          <p class="note">Kaynaklar:
            <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC8406996/" target="_blank" rel="noopener">Cochrane derlemesi, diyabetik polinöropatide aldoz redüktaz inhibitörleri</a> ·
            <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC12561562/" target="_blank" rel="noopener">AKR1B1 ve EMT derlemesi (2025)</a> ·
            <a href="https://en.wikipedia.org/wiki/Epalrestat" target="_blank" rel="noopener">Epalrestat</a>.
            Bu bölümdeki bilgiler yayımlanmış literatürden derlendi, proje verisi değildir.</p>
        </div>
      </div>
    """,
    nodrugbar=True,
    drugnote='Bu hedef için piyasadaki AKR1B1 ilaçları (epalrestat, sorbinil gibi) henüz aynı koşullarda '
             'taranmadı; o yüzden grafikte ilaç çubuğu yok, sadece sorgum bileşiklerinin kendi skorları var.',
    simple=simple([
        ('Protein bir kilit, molekül anahtar.', 'Docking, bilgisayarda anahtarı kilide sokup ne kadar '
         'oturduğunu ölçmek demek. Skor ne kadar eksiyse tutunma o kadar sıkı.'),
        ('Skorlar bu hedefte çok yüksek çıktı.', 'En iyi bileşik -11,63 aldı; 27 bileşik -10’dan, '
         '54 bileşik -9’dan iyi skor verdi. Bu, sorgum kütüphanesinin bu enzime genel olarak iyi '
         'tutunduğunu gösteriyor.'),
        ('Kazananlar aynı aileden.', 'İlk sıralardaki moleküllerin neredeyse hepsi izoflavon ve pterokarpan '
         'türü bitkisel bileşikler. Bu, tesadüfi bir isabet değil, bir kalıp olduğunu gösteriyor.'),
        ('Doğru cebe oturuyorlar.', 'Moleküller enzimin "özgüllük cebi" denen bölgesine giriyor: Trp111, '
         'Phe122, Leu300, Cys303 ve Tyr309 ile temas ediyorlar. Bu bölge, AKR1B1 ilaçlarının seçici '
         'olmasını sağlayan yer.'),
        ('Ama bu hâlâ bilgisayar aşaması.', 'Sıradaki adım laboratuvarda enzim inhibisyon testi (IC50) '
         've hücre deneyleriyle doğrulamak.'),
    ]),
    ntotal='408',
    rng='408 bileşik -11,63 ile +18,41 kkal/mol arasında skor verdi. 110 tanesi -8’den iyi, '
        '54 tanesi -9’dan iyi, 27 tanesi -10’dan iyi.',
    bins=[[-12, -11, 5], [-11, -10, 22], [-10, -9, 27], [-9, -8, 56], [-8, -7, 73], [-7, -6, 81],
          [-6, -5, 78], [-5, -4, 40], [-4, -3, 13], [-3, -2, 6], [-2, -1, 1], [-1, 0, 2], [0, 1, 0]],
    chips=chips([('Trp79 2,3 Å', 1), ('Ala299 2,6 Å', 0), ('Trp111 2,6 Å', 1), ('Leu300 2,6 Å', 1),
                 ('Phe122 2,7 Å', 1), ('Tyr48 2,7 Å', 1), ('Trp219 2,7 Å', 0), ('Cys303 2,7 Å', 1),
                 ('Phe115', 0), ('Tyr309 3,0 Å', 1), ('Val47', 0), ('Trp20 3,1 Å', 0), ('Thr113', 0),
                 ('Pro310', 0)]),
    contactnote='Kırmızı etiketler AKR1B1’in aktif bölgesi ve özgüllük cebi: Tyr48 ve Trp111 enzimin '
                'katalitik çekirdeğinde, Leu300–Cys303–Tyr309 ise ilaçların seçiciliğini belirleyen cepte. '
                'En iyi bileşik NADP+ kofaktörüne 5,4 Å mesafede duruyor; yani katalitik merkezin hemen '
                'yanındaki cebi dolduruyor.',
    toprows=rows([('6aR,11aR-3,9-dihidroksipterokarpan', -11.63), ('Pseudobaptigenin', -11.62),
                  ('2′-hidroksipseudobaptigenin', -11.58), ('2′-hidroksidaidzein', -11.35),
                  ('Avenantramid C', -11.09), ('2-hidroksiformononetin', -10.89)]),
    adme=[
        ('6aR,11aR-3,9-dihidroksipterokarpan', dict(mw=256.3, logp=2.71, tpsa=58.9, ihlal=0)),
        ('Pseudobaptigenin', dict(mw=282.3, logp=2.89, tpsa=68.9, ihlal=0)),
        ('2′-hidroksidaidzein', dict(mw=270.2, logp=2.58, tpsa=90.9, ihlal=0)),
    ],
    caveat='Not: Bu sayfadaki skorlar, ADME değerleri ve 3B pozlar AKR1B1 için yapılan ayrı taramanın kendi çıktı '
           'dosyalarından okundu, uydurulmuş değer yok. Bu tarama 8FH5 yapısı üzerinde 408 bileşikle '
           'yapıldı; sayılar CA II, COX-2 ve CA XII sayfalarındaki Glide SP skorlarıyla doğrudan '
           'karşılaştırılmamalı, çünkü farklı program ve farklı kütüphaneyle hesaplandılar. '
           'Docking bir tahmin yöntemidir; etki ancak laboratuvar testiyle kanıtlanır.',
)

NAV_LABEL = {'caii': 'Karbonik anhidraz II', 'cox2': 'COX-2', 'ca12': 'Karbonik anhidraz XII',
             'akr1b1': 'AKR1B1'}
# Docking'i bitmemiş sayfalar yayında değil (taslak/ altında), menüde de görünmüyorlar.
EXTRA_NAV = []


def build(tag, urls):
    p = PAGES[tag]
    nav = ''.join('<a href="%s">%s</a>' % (urls[k], NAV_LABEL[k]) for k in NAV_LABEL if k != tag and urls.get(k))
    nav += ''.join('<a href="%s">%s</a>' % (u, t) for t, u in EXTRA_NAV)
    data = {
        'prot': tag + '_prot.pdb',
        'cofactors': p['cofactors'],
        'ligs': [{'file': f, 'label': l} for f, l in p['ligs']],
        'bars': p['bars'],
        'bins': p['bins'],
    }
    h = HTML
    for k, v in [('__TITLE__', p['title']), ('__BADGE__', p['badge']), ('__PDB__', p['pdb']),
                 ('__H1__', p['h1']), ('__SUB__', p['sub']), ('__LEDE__', p['lede']),
                 ('__FACTS__', p['facts']), ('__DRUGNOTE__', p['drugnote']), ('__SIMPLE__', p['simple']),
                 ('__NTOTAL__', p['ntotal']), ('__RANGE__', p['rng']), ('__CHIPS__', p['chips']),
                 ('__CONTACTNOTE__', p['contactnote']), ('__TOPROWS__', p['toprows']),
                 ('__CAVEAT__', p['caveat']), ('__NAV__', nav),
                 ('__MARKET__', p.get('market', '')),
                 ('__ADME__', admerows(p['adme'])),
                 ('__ADMENOTE__', p.get('admenote', ADMENOTE_DEFAULT)),
                 ('__SCORETAG__', p.get('scoretag', 'Glide SP · gerçek sonuçlar')),
                 ('__HOWNOTE__', p.get('hownote', HOWNOTE_DEFAULT)),
                 ('__DATANOTE__', p.get('datanote', DATANOTE_DEFAULT)),
                 ('__BARTITLE__', BARTITLE),
                 ('__BARLEGEND__', '' if p.get('nodrugbar') else
                  '<span><b style="background:light-dark(#8a8f80,#6e7a66)"></b>Bilinen ilaç (kıyas)</span>'),
                 ('__DATA__', json.dumps(data, ensure_ascii=False))]:
        h = h.replace(k, v)
    return h


if __name__ == '__main__':
    import sys
    urls = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
    for tag in PAGES:
        d = os.environ.get('OUTDIR', '/home/user/art') + '/' + tag
        os.makedirs(d, exist_ok=True)
        open(d + '/index.html', 'w', encoding='utf-8').write(build(tag, urls))
        print(d, len(build(tag, urls)))
