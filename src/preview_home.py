# Draft v3 of the redesigned home page: clean travel-site style (Booking / GetYourGuide feel), written to
# site/preview/index.html (noindex, not linked, not in the sitemap). Goal: visitor -> tour on GYG/Viator in few taps.
# Run: python3 src/preview_home.py
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "preview", "index.html")
U = lambda i, w=1200: f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=70"
P = dict(
    COLOSSEUM="1567613747183-fcc1e30a18eb", COLOSSEUM2="1462747772350-460bb4aad7f4", TREVI="1569397906655-7a1fce6866d2",
    PANTHEON="1570054623147-dbccfd1efa98", NAVONA="1661693800496-6a803cba5ff9", VATICAN="1748189748849-bda21f8e1e43",
    TRASTEVERE="1586102724225-3503518c3b1c", FORUM_NIGHT="1678970388666-e50b8006ab51", GELATO="1723248954986-5c24d9333f94",
    TRATTORIA="1569230516306-5a8cb5586399", COLOSSEUM_NIGHT="1722312864179-d4c4c5ac05bb", FORUM="1704841632993-148afae64231",
)
GYG_SEARCH = "https://www.getyourguide.com/s/?q=golf%20cart%20rome&partner_id=EQTZMZ9&utm_medium=online_publisher&cmp=rgcg-search"
WA = "https://wa.me/393938552086?text=Hi%21%20Can%20you%20help%20me%20choose%20a%20golf%20cart%20tour%20in%20Rome%3F"

CATS = [  # (label, filter key=value, photo)
    ("Private carts", "must=private", "PANTHEON"),
    ("Under 2 hours", "hours=short", "TREVI"),
    ("After dark", "must=night", "COLOSSEUM_NIGHT"),
    ("Gelato & food", "must=food", "GELATO"),
    ("Hotel pickup", "must=pickup", "NAVONA"),
    ("With kids", "must=kids", "TRASTEVERE"),
]
GUIDES = [
    ("/golf-cart-tour-rome-price/", "What a golf cart tour really costs", "FORUM"),
    ("/rome-night-golf-cart-tour/", "Rome by night, by golf cart", "FORUM_NIGHT"),
    ("/golf-cart-tour-rome-seniors/", "Rome for seniors and limited mobility", "COLOSSEUM2"),
    ("/rome-christmas-lights-tour/", "Christmas lights 2026: dates and route", "VATICAN"),
]

ICONS = {"private": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-7 8a7 7 0 0 1 14 0", "short": "M12 7v5l3 2M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Z",
         "night": "M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z", "food": "M8 3v8a3 3 0 0 0 6 0V3M11 11v10M18 3c-2 2-2 6 0 8v10",
         "pickup": "M3 21V9l9-6 9 6v12M9 21v-6h6v6", "kids": "M12 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm-5 14l2-9h6l2 9M9 13l-3-3M15 13l3-3"}
cats = "".join(f'<button class="cat" type="button" data-set="{k}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[k.split("=")[1]]}"/></svg><span>{l}</span></button>' for l, k, p in CATS)
guides = "".join(f'<a class="guide" href="{u}"><img src="{U(P[p], 700)}" alt="" loading="lazy"><span>{t}</span></a>' for u, t, p in GUIDES)

HTML = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>Golf Cart Tours in Rome: Compare the Best Ones (2026)</title>
<meta name="description" content="20 golf cart tours in Rome compared: private or shared, hotel pickup, night and food tours. Most with free cancellation.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap" rel="stylesheet">
<style>
:root{
  --blue:#1f4fd1; --blue-d:#163a9c; --blue-l:#eef3ff; --sun:#ffcb3d; --ink:#1a1b1f; --mut:#62666f; --line:#e4e6eb; --bg:#f5f6f8;
  --r:12px; --r-s:8px; --sh:0 1px 2px rgba(16,24,40,.06),0 4px 14px rgba(16,24,40,.07);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:var(--ink);font:400 16px/1.5 "Lato",-apple-system,"Segoe UI",Roboto,sans-serif}
img{display:block;max-width:100%}
a{color:inherit}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
h1,h2,h3{margin:0;font-weight:900;letter-spacing:-.01em}
h2{font-size:clamp(24px,3vw,30px);line-height:1.2}
h3{font-size:17px;line-height:1.3;font-weight:700}
.mut{color:var(--mut)}
[id]{scroll-margin-top:80px}

/* header */
.top{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:20px;height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:900;font-size:18px;color:var(--blue)}
.logo i{width:30px;height:30px;border-radius:8px;background:var(--blue);display:grid;place-items:center}
.logo i:after{content:"";width:12px;height:12px;border-radius:50%;background:var(--sun)}
.top nav{margin-left:auto;display:flex;gap:6px}
.top nav a{text-decoration:none;color:var(--ink);font-weight:700;font-size:15px;padding:8px 12px;border-radius:var(--r-s)}
.top nav a:hover{background:var(--bg)}
@media (max-width:760px){.top nav{display:none}}

/* hero + search */
.hero{position:relative;min-height:460px;display:flex;align-items:flex-end;color:#fff}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 65%}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,30,.15) 0%,rgba(10,14,30,.6) 100%);z-index:1}
.hero .wrap{position:relative;z-index:2;width:100%;padding-bottom:96px}
.hero h1{font-size:clamp(32px,5vw,54px);line-height:1.08;max-width:720px}
.hero p{font-size:18px;margin:12px 0 0;max-width:560px;opacity:.95}
.search{position:relative;z-index:3;margin-top:-56px}
.sbox{background:#fff;border-radius:var(--r);box-shadow:0 8px 30px rgba(16,24,40,.16);padding:10px;display:grid;grid-template-columns:1fr 1fr 1fr auto;gap:8px}
.field{display:flex;flex-direction:column;justify-content:center;border:1px solid var(--line);border-radius:var(--r-s);padding:8px 14px;min-height:58px;position:relative}
.field label{font-size:12px;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.04em}
.field select{appearance:none;border:0;background:transparent;font:700 16px/1.3 "Lato",sans-serif;color:var(--ink);padding:2px 22px 0 0;cursor:pointer;width:100%}
.field:after{content:"";position:absolute;right:14px;top:50%;width:8px;height:8px;border-right:2px solid var(--mut);border-bottom:2px solid var(--mut);transform:translateY(-70%) rotate(45deg);pointer-events:none}
.field:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-l)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 22px;border-radius:var(--r-s);font:900 16px/1 "Lato",sans-serif;text-decoration:none;border:0;cursor:pointer;white-space:nowrap}
.btn-blue{background:var(--blue);color:#fff}
.btn-blue:hover{background:var(--blue-d)}
.btn-line{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}
.btn-line:hover{background:var(--blue-l)}
@media (max-width:860px){
  .hero{min-height:380px}.hero .wrap{padding-bottom:84px}
  .sbox{grid-template-columns:1fr 1fr}.sbox .btn{grid-column:1/-1}
}
@media (max-width:520px){.sbox{grid-template-columns:1fr}}

/* trust */
.trust{display:flex;flex-wrap:wrap;gap:10px 28px;padding:18px 0 4px;font-size:15px}
.trust span{display:flex;align-items:center;gap:8px}
.trust svg{flex:none;color:#138a4e}

section{padding:44px 0}
.shead{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:8px 16px;margin-bottom:18px}
.shead p{margin:4px 0 0}

/* categories */
.cats{display:flex;flex-wrap:wrap;gap:10px}
.cat{appearance:none;display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:10px 16px;font:700 15px/1 "Lato",sans-serif;color:var(--ink);cursor:pointer;transition:background .15s,border-color .15s,box-shadow .15s,transform .15s}
.cat svg{color:var(--blue)}
.cat:hover{border-color:var(--blue);background:var(--blue-l);color:var(--blue-d);box-shadow:0 4px 12px rgba(31,79,209,.18);transform:translateY(-2px)}
.cat:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.cat[aria-pressed="true"]{background:var(--blue);border-color:var(--blue);color:#fff}
.cat[aria-pressed="true"] svg{color:#fff}
@media (max-width:900px){.cats{flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px}.cat{flex:none}}

/* tours */
.active{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pill{display:inline-flex;align-items:center;gap:6px;background:var(--blue-l);color:var(--blue-d);border-radius:999px;padding:6px 12px;font-size:14px;font-weight:700;border:0;cursor:pointer}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media (max-width:1060px){.grid{grid-template-columns:repeat(3,1fr)}}
@media (max-width:780px){.grid{grid-template-columns:1fr 1fr;gap:14px}}
@media (max-width:520px){.grid{grid-template-columns:1fr}}
.card{display:flex;flex-direction:column;text-decoration:none;color:inherit;border-radius:var(--r);background:#fff;transition:box-shadow .2s}
.card:hover{box-shadow:var(--sh)}
.card:hover h3{text-decoration:underline}
.card:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.ph{position:relative;border-radius:var(--r);overflow:hidden}
.ph img{width:100%;aspect-ratio:4/3;object-fit:cover}
.badge{position:absolute;left:10px;top:10px;background:#fff;color:var(--ink);font-size:12px;font-weight:900;padding:5px 9px;border-radius:6px;box-shadow:0 1px 4px rgba(0,0,0,.15)}
.badge.sun{background:var(--sun)}
.bd{padding:10px 4px 6px;display:flex;flex-direction:column;gap:6px;flex:1}
.kind{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}
.feat{font-size:14px;color:var(--mut);display:flex;flex-wrap:wrap;gap:2px 12px}
.feat span:before{content:"✓ ";color:#138a4e;font-weight:900}
.price{margin-top:auto;padding-top:6px;font-size:14px;color:var(--mut)}
.price b{font-size:18px;color:var(--ink);font-weight:900}
.on{font-size:12px;color:var(--mut)}
.card[hidden],.none[hidden]{display:none}
.more{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:24px}


/* guides */
.guides{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media (max-width:900px){.guides{grid-template-columns:1fr 1fr}}
.guide{text-decoration:none;color:inherit}
.guide img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:var(--r)}
.guide span{display:block;font-weight:700;margin-top:10px}
.guide:hover span{text-decoration:underline}

/* help */
.help{background:var(--blue);color:#fff;border-radius:16px;padding:28px;display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;justify-content:space-between}
.help h2{color:#fff}
.help .btn{background:#fff;color:var(--blue)}
footer{border-top:1px solid var(--line);padding:24px 0 96px;font-size:14px;color:var(--mut)}
footer .wrap{display:flex;flex-wrap:wrap;gap:8px 20px}

/* phone dock */
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);box-shadow:0 -4px 14px rgba(16,24,40,.08)}
.dock .btn{flex:1;min-height:48px;font-size:15px}
@media (max-width:760px){.dock{display:flex}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="/"><i aria-hidden="true"></i>Rome Golf Cart Guide</a>
  <nav aria-label="Main"><a href="#tours">Tours</a><a href="/golf-cart-tour-rome-price/">Prices</a><a href="/rome-night-golf-cart-tour/">At night</a><a href="#help">Help</a></nav>
</div></header>

<main>
  <section class="hero" style="padding:0">
    <img src="__HERO__" alt="Tourists on an electric golf cart in a street in central Rome" fetchpriority="high">
    <div class="wrap">
      <h1>Golf cart tours in Rome that are worth it</h1>
      <p>We compared 20 tours so you don't have to. Tell us what you need and see the ones that fit.</p>
    </div>
  </section>

  <div class="wrap search" id="finder">
    <form class="sbox" onsubmit="return false">
      <div class="field"><label for="s-people">Who's coming</label>
        <select id="s-people"><option value="">Any group</option><option value="2">1–2 people</option><option value="4">3–4 people</option><option value="6">5–6 people</option><option value="8">7 or more</option></select></div>
      <div class="field"><label for="s-hours">How long</label>
        <select id="s-hours"><option value="">Any length</option><option value="short">Under 2 hours</option><option value="mid">2–3 hours</option><option value="long">Half a day</option></select></div>
      <div class="field"><label for="s-must">Must have</label>
        <select id="s-must"><option value="">Nothing special</option><option value="pickup">Hotel pickup</option><option value="private">Our own cart</option><option value="night">After dark</option><option value="food">Gelato &amp; food</option><option value="kids">Kids on board</option></select></div>
      <a class="btn btn-blue" href="#tours" id="show">Show 20 tours</a>
    </form>
    <div class="trust">
      <span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12l5 5L20 7"/></svg>Free cancellation on most tours</span>
      <span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12l5 5L20 7"/></svg>Prices checked December 2026</span>
    </div>
  </div>

  <section style="padding-top:28px"><div class="wrap">
    <div class="shead"><div><h2>What kind of tour?</h2></div></div>
    <div class="cats">__CATS__</div>
  </div></section>

  <section id="tours" style="padding-top:8px"><div class="wrap">
    <div class="shead"><div><h2 id="tours-h">Golf cart tours in Rome</h2><p class="mut" id="pickcount"></p></div><div class="active" id="active"></div></div>
    <div class="grid" id="picks"></div>
    <div class="more">
      <a class="btn btn-line" href="__GYG__" target="_blank" rel="sponsored nofollow noopener" data-src="list">See more golf cart tours</a>
      <span class="mut" style="font-size:14px">Prices in the currency each tour is sold in (€ or $), checked in December 2026.</span>
    </div>
  </div></section>



  <section id="help" style="padding-top:0"><div class="wrap">
    <div class="help"><div><h2>Not sure which tour to pick?</h2><p style="margin:6px 0 0">Send us your dates and who's coming. We reply on WhatsApp the same day.</p></div>
    <a class="btn" href="__WA__" target="_blank" rel="noopener">Ask on WhatsApp</a></div>
  </div></section>
</main>

<footer><div class="wrap"><span>© 2026 RomeGolfCartGuide.com</span><a href="/privacy.html">Privacy</a><a href="/about/">About</a><span>Photos: Unsplash and tour operators</span></div></footer>
<div class="dock"><a class="btn btn-line" href="#finder">Filters</a><a class="btn btn-blue" href="#tours">See tours</a></div>

<script src="/assets/tours.js?v=20261216"></script>
<script>
(function(){
  var U = function(i,w){return 'https://images.unsplash.com/photo-'+i+'?auto=format&fit=crop&w='+(w||800)+'&q=70'};
  var S = {people:'', hours:'', must:''};
  var LBL = {hours:{short:'Under 2 hours',mid:'2–3 hours',long:'Half a day'}, must:{pickup:'Hotel pickup',private:'Own cart',night:'After dark',food:'Gelato & food',kids:'Kids on board'}, people:{2:'1–2 people',4:'3–4 people',6:'5–6 people',8:'7 or more'}};
  var $ = function(id){return document.getElementById(id)};
  function href(t){ return t.gyg ? gyg(t.gyg, t.id) : viator(t.path, t.id); }
  function fits(t){
    if (t.wa) return false;
    if (S.people && +S.people > (t.maxGroup||6)) return false;
    if (S.hours==='short' && !(t.hours<=2)) return false;
    if (S.hours==='mid' && !(t.hours>2 && t.hours<=3)) return false;
    if (S.hours==='long' && !(t.hours>3)) return false;
    var m=S.must;
    if (m==='pickup' && !t.pickup) return false;
    if (m==='private' && t.type==='group') return false;
    if (m==='night' && !t.night) return false;
    if (m==='food' && !(t.food||t.treat)) return false;
    if (m==='kids' && !t.kids) return false;
    return true;
  }
  // one unique photo per tour (no repeats on the page)
  var VPHOTO = {'rolling-private':'1567613747183-fcc1e30a18eb','biga-express':'1570054623147-dbccfd1efa98','iteritaly-private':'1723248954986-5c24d9333f94',
    'key-sights':'1569230516306-5a8cb5586399','city-center-private':'1661693800496-6a803cba5ff9','four-hours':'1748189748849-bda21f8e1e43',
    'private-gelato':'1569397906655-7a1fce6866d2','pinnacle':'1704841632993-148afae64231','tailorable':'1586102724225-3503518c3b1c','livtours-semi':'1654670027962-bbfa198e02f7',
    'gyg-vip-trevi':'1761733133824-ab5b1d81e493','gyg-private-highlights':'1514897083766-6d22cf909486','gyg-trevi-group':'1696407868324-460a69a81c11',
    'gyg-private-local':'1680040436512-8d786dd37758','gyg-express':'1610412215329-a4ce5c25b9bb','gyg-night':'1722312864179-d4c4c5ac05bb',
    'gyg-aperitivo':'1647953815782-647b79f68bba','gyg-catacombs-private':'1744743128383-61d87063bbcb','gyg-aqueducts':'1678970388666-e50b8006ab51','night-popolo':'1654874106386-c81a5cd7007a'};
  var vcode = function(t){ return (t.path||'').split('/').pop().replace(/^d\d+-/,''); };
  function card(t){
    var kind = (t.type==='private'?'Private tour':(t.type==='group'?'Small group':'Private or group')) + ' · ' + t.dur;
    var feats = [];
    if (t.pickup) feats.push('Hotel pickup');
    if (t.treat||t.food) feats.push('Gelato or food');
    if (t.night) feats.push('Evening');
    if (/free cancellation/i.test(t.note||'')) feats.push('Free cancellation');
    var price = t.price ? 'From <b'+(t.gyg?'':' data-pmin="'+vcode(t)+'"')+'>'+(t.cur||'$')+t.price+'</b> per person'+(t.p2?'<span class="p2"><span'+(t.gyg?'':' data-p2="'+vcode(t)+'"')+'>'+(t.cur||'$')+t.p2+'</span>'+' per person for 2</span>':'') : '<b>See today\'s price</b>';
    return '<a class="card" data-id="'+t.id+'"'+(t.gyg?'':' data-code="'+vcode(t)+'"')+' href="'+href(t)+'" target="_blank" rel="sponsored nofollow noopener" data-src="card">'+
      '<div class="ph"><img src="'+U(VPHOTO[t.id]||t.img,700)+'" alt="'+(t.alt||'')+'" loading="lazy">'+(t.badge?'<span class="badge'+(t.rank<=2?' sun':'')+'">'+t.badge+'</span>':'')+'</div>'+
      '<div class="bd"><span class="kind">'+kind+'</span><h3>'+t.name+'</h3>'+(t.gyg?'':'<span class="rv" data-rvcode="'+vcode(t)+'" data-href="'+viator(t.path, t.id+'-reviews')+'"></span>')+
      (feats.length?'<div class="feat">'+feats.map(function(f){return '<span>'+f+'</span>'}).join('')+'</div>':'')+
      '<div class="price">'+price+'</div></div></a>';
  }
  var ALL = TOURS.filter(function(t){return !t.wa}).sort(function(a,b){return (a.rank||99)-(b.rank||99)});
  $('picks').innerHTML = ALL.map(card).join('') + '<p class="none" hidden>No tour matches all of that. <a href="#help">Ask us on WhatsApp</a> and we\'ll find one.</p>';
  // real tour photos where available
  fetch('/api/viator-photos?codes=' + ALL.filter(function(t){return !t.gyg}).map(vcode).join(',')).then(function(r){return r.ok?r.json():{}}).then(function(m){
    document.querySelectorAll('#picks a.card[data-code]').forEach(function(a){ var u=m[a.dataset.code]; if(u){ a.querySelector('.ph img').src=u; } });
  }).catch(function(){});
  function render(){
    var n = 0;
    ALL.forEach(function(t){ var el = document.querySelector('#picks [data-id="'+t.id+'"]'); var ok = fits(t); el.hidden = !ok; if (ok) n++; });
    document.querySelector('#picks .none').hidden = n > 0;
    $('pickcount').textContent = n + (n===1?' tour':' tours') + ' match';
    $('show').textContent = n ? 'Show ' + n + (n===1?' tour':' tours') : 'No exact match';
    var act = []; ['people','hours','must'].forEach(function(k){ if (S[k]) act.push('<button class="pill" type="button" data-clear="'+k+'">'+LBL[k][S[k]]+' ✕</button>'); });
    $('active').innerHTML = act.join('');
    document.querySelectorAll('.cat').forEach(function(c){ var kv=c.dataset.set.split('='); c.setAttribute('aria-pressed', S[kv[0]]===kv[1] ? 'true':'false'); });
    $('s-people').value=S.people; $('s-hours').value=S.hours; $('s-must').value=S.must;
  }
  ['people','hours','must'].forEach(function(k){ $('s-'+k).addEventListener('change', function(e){ S[k]=e.target.value; render(); }); });
  document.querySelectorAll('.cat').forEach(function(c){ c.addEventListener('click', function(){
    var kv=c.dataset.set.split('='); S[kv[0]] = S[kv[0]]===kv[1] ? '' : kv[1]; render(); $('tours').scrollIntoView({behavior:'smooth'}); }); });
  $('active').addEventListener('click', function(e){ var b=e.target.closest('[data-clear]'); if(b){ S[b.dataset.clear]=''; render(); } });
  render();
})();
</script>
</body>
</html>
'''

out = (HTML.replace("__GYG__", GYG_SEARCH).replace("__WA__", WA).replace("__HERO__", U("1758499579274-1de8da3271a6", 2000))
       .replace("__CATS__", cats).replace("__GUIDES__", guides))
# ES/DE: same layout, UI strings translated (tour names/durations come from i18n.js)
TR = {
 "es": [
  ("Who's coming","¿Cuántos sois?"),("Any group","Cualquier grupo"),("1–2 people","1–2 personas"),("3–4 people","3–4 personas"),("5–6 people","5–6 personas"),
  ("7 or more","7 o más"),("How long","Duración"),("Any length","Cualquier duración"),("Under 2 hours","Menos de 2 horas"),("2–3 hours","2–3 horas"),
  ("Half a day","Medio día"),("Must have","Imprescindible"),("Nothing special","Nada en especial"),("Hotel pickup","Recogida en el hotel"),
  ("Our own cart","Carrito privado"),("Own cart","Carrito privado"),("After dark","De noche"),("Gelato &amp; food","Helado y comida"),("Gelato & food","Helado y comida"),
  ("Kids on board","Con niños"),("With kids","Con niños"),("Private carts","Carritos privados"),
  ("Free cancellation on most tours","Cancelación gratuita en la mayoría de tours"),("Prices checked December 2026","Precios revisados en diciembre de 2026"),
  ("What kind of tour?","¿Qué tipo de tour?"),('id="tours-h">Golf cart tours in Rome','id="tours-h">Tours en carrito de golf por Roma'),
  ("See more golf cart tours","Ver más tours en carrito de golf"),("Prices in the currency each tour is sold in (€ or $), checked in December 2026.","Precios en la moneda de cada tour (€ o $), revisados en diciembre de 2026."),
  ("Not sure which tour to pick?","¿No sabes cuál elegir?"),("Send us your dates and who's coming. We reply on WhatsApp the same day.","Envíanos tus fechas y cuántos sois. Te respondemos por WhatsApp el mismo día."),
  ("Ask on WhatsApp","Pregunta por WhatsApp"),('>Privacy<','>Privacidad<'),('>About<','>Quiénes somos<'),("Photos: Unsplash and tour operators","Fotos: Unsplash y operadores de tours"),
  ('>Filters<','>Filtros<'),('>See tours<','>Ver tours<'),
  ("'Private tour'","'Tour privado'"),("'Small group'","'Grupo reducido'"),("'Private or group'","'Privado o en grupo'"),("'Gelato or food'","'Helado o comida'"),
  ("feats.push('Evening')","feats.push('Al atardecer')"),("feats.push('Free cancellation')","feats.push('Cancelación gratuita')"),
  ("'</b> per person'","'</b> por persona'"),("? 'From <b'","? 'Desde <b'"),("' per person for 2</span>'","' por persona para 2</span>'"),("'<b>See today\\'s price</b>'","'<b>Ver el precio de hoy</b>'"),
  ("No tour matches all of that. <a href=\"#help\">Ask us on WhatsApp</a> and we\\'ll find one.","Ningún tour cumple todo. <a href=\"#help\">Pregúntanos por WhatsApp</a> y te buscamos uno."),
  ("n + (n===1?' tour':' tours') + ' match'","n + (n===1?' tour encontrado':' tours encontrados')"),
  ("'Show ' + n + (n===1?' tour':' tours') : 'No exact match'","'Ver ' + n + (n===1?' tour':' tours') : 'Sin coincidencias'"),
  ("Show 20 tours","Ver 20 tours"),
 ],
 "de": [
  ("Who's coming","Wer kommt mit?"),("Any group","Beliebige Gruppe"),("1–2 people","1–2 Personen"),("3–4 people","3–4 Personen"),("5–6 people","5–6 Personen"),
  ("7 or more","7 oder mehr"),("How long","Wie lange"),("Any length","Beliebige Dauer"),("Under 2 hours","Unter 2 Stunden"),("2–3 hours","2–3 Stunden"),
  ("Half a day","Halber Tag"),("Must have","Wichtig ist"),("Nothing special","Nichts Besonderes"),("Hotel pickup","Abholung am Hotel"),
  ("Our own cart","Eigenes Cart"),("Own cart","Eigenes Cart"),("After dark","Bei Nacht"),("Gelato &amp; food","Eis &amp; Essen"),("Gelato & food","Eis & Essen"),
  ("Kids on board","Mit Kindern"),("With kids","Mit Kindern"),("Private carts","Private Carts"),
  ("Free cancellation on most tours","Kostenlose Stornierung bei den meisten Touren"),("Prices checked December 2026","Preise geprüft im Dezember 2026"),
  ("What kind of tour?","Welche Art von Tour?"),('id="tours-h">Golf cart tours in Rome','id="tours-h">Golfcart-Touren in Rom'),
  ("See more golf cart tours","Weitere Golfcart-Touren ansehen"),("Prices in the currency each tour is sold in (€ or $), checked in December 2026.","Preise in der Währung der jeweiligen Tour (€ oder $), geprüft im Dezember 2026."),
  ("Not sure which tour to pick?","Unsicher, welche Tour passt?"),("Send us your dates and who's coming. We reply on WhatsApp the same day.","Schick uns deine Reisedaten und wer mitkommt. Wir antworten am selben Tag auf WhatsApp."),
  ("Ask on WhatsApp","Auf WhatsApp fragen"),('>Privacy<','>Datenschutz<'),('>About<','>Über uns<'),("Photos: Unsplash and tour operators","Fotos: Unsplash und Touranbieter"),
  ('>Filters<','>Filter<'),('>See tours<','>Touren ansehen<'),
  ("'Private tour'","'Private Tour'"),("'Small group'","'Kleine Gruppe'"),("'Private or group'","'Privat oder Gruppe'"),("'Gelato or food'","'Eis oder Essen'"),
  ("feats.push('Evening')","feats.push('Abends')"),("feats.push('Free cancellation')","feats.push('Kostenlose Stornierung')"),
  ("'</b> per person'","'</b> pro Person'"),("? 'From <b'","? 'ab <b'"),("' per person for 2</span>'","' pro Person zu zweit</span>'"),("'<b>See today\\'s price</b>'","'<b>Heutigen Preis ansehen</b>'"),
  ("No tour matches all of that. <a href=\"#help\">Ask us on WhatsApp</a> and we\\'ll find one.","Keine Tour passt zu allem. <a href=\"#help\">Frag uns auf WhatsApp</a>, wir finden eine."),
  ("n + (n===1?' tour':' tours') + ' match'","n + (n===1?' Tour passt':' Touren passen')"),
  ("'Show ' + n + (n===1?' tour':' tours') : 'No exact match'","n + (n===1?' Tour zeigen':' Touren zeigen') : 'Keine genaue Übereinstimmung'"),
  ("Show 20 tours","20 Touren zeigen"),
 ],
}
WA_L = {"es": "https://wa.me/393938552086?text=%C2%A1Hola%21%20%C2%BFMe%20ayud%C3%A1is%20a%20elegir%20un%20tour%20en%20carrito%20de%20golf%20por%20Roma%3F",
        "de": "https://wa.me/393938552086?text=Hallo%21%20K%C3%B6nnt%20ihr%20mir%20helfen%2C%20eine%20Golfcart-Tour%20in%20Rom%20auszuw%C3%A4hlen%3F"}
GYG_L = {"es": GYG_SEARCH.replace("getyourguide.com/s/", "getyourguide.com/es-es/s/").replace("cmp=rgcg-search", "cmp=rgcg-search-es"),
         "de": GYG_SEARCH.replace("getyourguide.com/s/", "getyourguide.com/de-de/s/").replace("cmp=rgcg-search", "cmp=rgcg-search-de")}

def build(lang="en"):
    if lang == "en":
        return out
    s = out.replace(WA, WA_L[lang]).replace(GYG_SEARCH, GYG_L[lang])
    for a, b in TR[lang]:
        if a not in s:
            raise ValueError(f"preview_home {lang}: missing {a!r}")
        s = s.replace(a, b)
    return s.replace('<html lang="en">', f'<html lang="{lang}">')

if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(out)
    print("wrote", OUT)
