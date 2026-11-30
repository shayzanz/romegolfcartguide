# Draft v2 of the redesigned home page, written to site/preview/index.html (noindex, not linked, not in the sitemap).
# Goal: get the visitor to a tour on Viator/GetYourGuide in as few taps as possible.
# Run: python3 src/preview_home.py
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "preview", "index.html")
U = lambda i, w=1200: f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=70"
COLOSSEUM, TREVI, PANTHEON, NAVONA = "1567613747183-fcc1e30a18eb", "1569397906655-7a1fce6866d2", "1570054623147-dbccfd1efa98", "1661693800496-6a803cba5ff9"
VATICAN, TRASTEVERE, FORUM_NIGHT, GELATO = "1748189748849-bda21f8e1e43", "1586102724225-3503518c3b1c", "1678970388666-e50b8006ab51", "1723248954986-5c24d9333f94"
COLOSSEUM2, TRATTORIA, COLOSSEUM_NIGHT = "1462747772350-460bb4aad7f4", "1569230516306-5a8cb5586399", "1722312864179-d4c4c5ac05bb"

GYG_SEARCH = "https://www.getyourguide.com/s/?q=golf%20cart%20rome&partner_id=EQTZMZ9&utm_medium=online_publisher&cmp=rgcg-search"
WA = "https://wa.me/393938552086?text=Hi%21%20Can%20you%20help%20me%20choose%20a%20golf%20cart%20tour%20in%20Rome%3F"

HTML = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>Golf Cart Tours in Rome: the Best Ones, Compared (2026)</title>
<meta name="description" content="The best golf cart tour in Rome? We compared 18 of them. Filter by group, time and pickup and book on Viator or GetYourGuide.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#1f4fd1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Onest:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{
  --blue:#1f4fd1; --blue-d:#163a9c; --sun:#ffcb3d; --ink:#111318; --mut:#5b6270; --paper:#fffdf7; --cream:#f6f0e3; --line:#111318;
  --head:"Archivo",Impact,sans-serif; --body:"Onest",system-ui,sans-serif;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.5 var(--body)}
img{display:block;max-width:100%}
a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:var(--head);font-stretch:75%;font-weight:900;text-transform:uppercase;letter-spacing:-.005em;line-height:.92;margin:0}
h1{font-size:clamp(38px,6.4vw,76px)}
[id]{scroll-margin-top:72px}
h2{font-size:clamp(34px,5.4vw,60px)}
h3{font-size:22px;font-stretch:85%;font-weight:800;line-height:1.05;text-transform:none}
.kicker{display:inline-block;font:800 13px/1 var(--head);font-stretch:110%;letter-spacing:.12em;text-transform:uppercase;background:var(--sun);color:var(--ink);padding:7px 10px;border:2px solid var(--ink)}

/* top bar */
.bar{position:sticky;top:0;z-index:20;background:var(--blue);color:#fff;border-bottom:3px solid var(--ink)}
.bar .wrap{display:flex;align-items:center;gap:16px;height:60px}
.logo{font:900 20px/1 var(--head);font-stretch:80%;text-transform:uppercase;text-decoration:none;display:flex;align-items:center;gap:10px}
.logo i{width:26px;height:26px;background:var(--sun);border:2px solid var(--ink);display:inline-block;transform:rotate(-8deg)}
.bar nav{margin-left:auto;display:flex;gap:20px;font-weight:500}
.bar nav a{text-decoration:none}
.bar nav a:hover{text-decoration:underline;text-underline-offset:4px}
@media (max-width:760px){.bar nav{display:none}}

/* hero */
.hero{position:relative;overflow:hidden;border-bottom:3px solid var(--ink);background:var(--cream)}
.hero .wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:36px;padding-top:32px;padding-bottom:36px}
.hero h1 span{color:var(--blue);display:block}
.hero p.lead{font-size:18px;max-width:520px;margin:14px 0 0}
.pile{position:relative;min-height:640px}
.snap{position:absolute;margin:0;background:#fff;padding:8px 8px 30px;border:2px solid var(--ink);box-shadow:6px 6px 0 var(--ink);width:62%}
.snap img{aspect-ratio:1/1;object-fit:cover;width:100%}
.snap b{position:absolute;left:10px;bottom:6px;font:700 13px/1.2 var(--body)}
.snap:nth-child(1){left:2%;top:0;transform:rotate(-5deg)}
.snap:nth-child(2){right:0;top:150px;transform:rotate(4deg)}
.snap:nth-child(3){left:6%;top:330px;transform:rotate(-2deg)}
@media (max-width:860px){
  .hero .wrap{grid-template-columns:1fr;padding-top:28px}
  .pile{min-height:0;display:flex;gap:10px;overflow-x:auto;padding:6px 2px 14px;scroll-snap-type:x mandatory}
  .snap{position:relative;flex:0 0 46%;left:auto!important;right:auto!important;top:auto!important;scroll-snap-align:start;box-shadow:4px 4px 0 var(--ink)}
}

/* finder */
.finder{background:#fff;border:3px solid var(--ink);box-shadow:8px 8px 0 var(--blue);padding:20px;margin-top:26px}
.q{margin:0 0 14px}
.q:last-of-type{margin-bottom:18px}
.q p{margin:0 0 8px;font:800 14px/1 var(--head);font-stretch:110%;letter-spacing:.08em;text-transform:uppercase}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{appearance:none;font:500 16px/1 var(--body);color:var(--ink);background:#fff;border:2px solid var(--ink);padding:12px 14px;min-height:46px;cursor:pointer}
.chip:hover{background:var(--cream)}
.chip[aria-pressed="true"]{background:var(--ink);color:#fff}
.go{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 22px;font:800 17px/1 var(--head);font-stretch:100%;text-transform:uppercase;letter-spacing:.02em;text-decoration:none;border:3px solid var(--ink);cursor:pointer}
.btn-main{background:var(--sun);color:var(--ink);box-shadow:4px 4px 0 var(--ink)}
.btn-main:hover{transform:translate(-1px,-1px);box-shadow:5px 5px 0 var(--ink)}
.btn-main:active{transform:translate(3px,3px);box-shadow:1px 1px 0 var(--ink)}
.btn-out{background:var(--blue);color:#fff}
.small{font-size:14px;color:var(--mut)}
@media (max-width:560px){.btn{width:100%}}

/* proof strip */
.proof{background:var(--ink);color:#fff}
.proof .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding-top:18px;padding-bottom:18px}
.proof b{display:block;font:900 30px/1 var(--head);font-stretch:80%;color:var(--sun)}
.proof span{font-size:14px}
@media (max-width:700px){.proof .wrap{grid-template-columns:1fr 1fr}}

/* tours */
section{padding:56px 0}
.head{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:12px;margin-bottom:24px}
.count{font:800 18px/1 var(--head);font-stretch:100%}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
@media (max-width:980px){.grid{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.grid{grid-template-columns:1fr}.card .ph{aspect-ratio:16/9}}
.card{position:relative;display:flex;flex-direction:column;background:#fff;border:3px solid var(--ink);text-decoration:none;transition:transform .12s, box-shadow .12s}
.card:hover{transform:translate(-3px,-3px);box-shadow:7px 7px 0 var(--ink)}
.card:focus-visible{outline:4px solid var(--sun);outline-offset:3px}
.card .ph{position:relative;aspect-ratio:4/3;overflow:hidden;border-bottom:3px solid var(--ink)}
.card .ph img{width:100%;height:100%;object-fit:cover;transition:transform .3s}
.card:hover .ph img{transform:scale(1.04)}
.tag{position:absolute;left:10px;top:10px;background:var(--sun);border:2px solid var(--ink);font:800 12px/1 var(--head);font-stretch:110%;letter-spacing:.06em;text-transform:uppercase;padding:6px 8px}
.card .bd{padding:16px;display:flex;flex-direction:column;gap:8px;flex:1}
.meta{display:flex;flex-wrap:wrap;gap:6px}
.meta span{font-size:13px;border:1.5px solid var(--ink);padding:4px 7px;background:var(--cream)}
.card .ft{margin-top:auto;display:flex;align-items:end;justify-content:space-between;gap:10px;padding-top:10px;border-top:2px dashed #c9c2b2}
.price{font-size:14px;color:var(--mut)}
.price b{display:block;font:900 26px/1 var(--head);font-stretch:85%;color:var(--ink)}
.cta{font:800 15px/1 var(--head);text-transform:uppercase;background:var(--blue);color:#fff;padding:12px 12px;border:2px solid var(--ink);white-space:nowrap}
.card:hover .cta{background:var(--blue-d)}
.on{font-size:12px;color:var(--mut);text-align:right;margin-top:4px}
.more{margin-top:26px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}

/* why */
.why{background:var(--sun);border-top:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.why .wrap{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.why h3{font-size:24px;margin-bottom:6px}
@media (max-width:760px){.why .wrap{grid-template-columns:1fr}}

/* guides */
.guides{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
@media (max-width:900px){.guides{grid-template-columns:1fr 1fr}}
.g{display:block;text-decoration:none;border:2px solid var(--ink);background:#fff}
.g img{aspect-ratio:3/2;object-fit:cover;width:100%;border-bottom:2px solid var(--ink)}
.g span{display:block;padding:12px;font-weight:700}
.g:hover span{text-decoration:underline}

footer{background:var(--blue);color:#fff;border-top:3px solid var(--ink);padding:36px 0 90px}
footer .wrap{display:flex;flex-wrap:wrap;gap:18px 30px;align-items:center;justify-content:space-between}
footer a{color:#fff}

/* sticky phone bar */
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:3px solid var(--ink)}
.dock .btn{min-height:48px;font-size:15px;padding:0 12px}
@media (max-width:760px){.dock{display:flex}.dock .btn{flex:1}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<header class="bar"><div class="wrap">
  <a class="logo" href="/"><i aria-hidden="true"></i>Rome Golf Cart Guide</a>
  <nav aria-label="Main"><a href="#tours">Tours</a><a href="/golf-cart-tour-rome-price/">Prices</a><a href="/rome-night-golf-cart-tour/">At night</a><a href="#help">Help</a></nav>
</div></header>

<main>
<section class="hero" style="padding:0"><div class="wrap">
  <div>
    <span class="kicker">18 tours compared · Nov 2026</span>
    <h1 style="margin-top:16px">The best golf cart tour in Rome? <span>We did the homework.</span></h1>
    <p class="lead">Three taps and we show you the tours that fit. You book on GetYourGuide or Viator, with free cancellation.</p>

    <div class="finder" id="finder">
      <div class="q"><p>Who's coming?</p><div class="chips" data-q="people">
        <button class="chip" type="button" data-v="2" aria-pressed="false">Just us two</button>
        <button class="chip" type="button" data-v="4" aria-pressed="false">3–4 people</button>
        <button class="chip" type="button" data-v="6" aria-pressed="false">5–6</button>
        <button class="chip" type="button" data-v="8" aria-pressed="false">7 or more</button></div></div>
      <div class="q"><p>How long?</p><div class="chips" data-q="hours">
        <button class="chip" type="button" data-v="short" aria-pressed="false">Under 2 hours</button>
        <button class="chip" type="button" data-v="mid" aria-pressed="false">2–3 hours</button>
        <button class="chip" type="button" data-v="long" aria-pressed="false">Half a day</button></div></div>
      <div class="q"><p>Must have</p><div class="chips" data-q="must" data-multi>
        <button class="chip" type="button" data-v="pickup" aria-pressed="false">Hotel pickup</button>
        <button class="chip" type="button" data-v="private" aria-pressed="false">Our own cart</button>
        <button class="chip" type="button" data-v="night" aria-pressed="false">After dark</button>
        <button class="chip" type="button" data-v="food" aria-pressed="false">Gelato &amp; food</button>
        <button class="chip" type="button" data-v="kids" aria-pressed="false">Kids on board</button></div></div>
      <div class="go">
        <a class="btn btn-main" href="#tours" id="show">Show all 18 tours</a>
        <a class="btn btn-out" href="__GYG__" target="_blank" rel="sponsored nofollow noopener" data-src="hero">Browse on GetYourGuide</a>
      </div>
    </div>
  </div>
  <div class="pile" aria-hidden="true">
    <figure class="snap"><img src="__P1__" alt=""><b>Colosseum, 9:40am</b></figure>
    <figure class="snap"><img src="__P2__" alt=""><b>Trevi, short walk</b></figure>
    <figure class="snap"><img src="__P3__" alt=""><b>Gelato stop</b></figure>
  </div>
</div></section>

<div class="proof"><div class="wrap">
  <div><b>18</b><span>golf cart tours compared</span></div>
  <div><b>$69</b><span>cheapest shared tour, per person</span></div>
  <div><b>1.5–4 h</b><span>from express to half day</span></div>
  <div><b>EN · ES · DE</b><span>guides in your language</span></div>
</div></div>

<section id="tours"><div class="wrap">
  <div class="head"><h2>Tours that fit</h2><span class="count" id="pickcount"></span></div>
  <div class="grid" id="picks"></div>
  <div class="more">
    <a class="btn btn-out" href="__GYG__" target="_blank" rel="sponsored nofollow noopener" data-src="list">See every golf cart tour on GetYourGuide</a>
    <span class="small">Prices checked in November 2026, in US dollars. We may earn a commission when you book, at no cost to you.</span>
  </div>
</div></section>

<section class="why"><div class="wrap">
  <div><h3>No walking marathon</h3><p>A walking tour of the center is 8–10 km on cobbles. The cart does the hills; you hop off for the photos.</p></div>
  <div><h3>Pickup at your door</h3><p>Most private tours collect you at your hotel in the historic center. No meeting point to hunt for.</p></div>
  <div><h3>Free cancellation</h3><p>Almost every tour here can be cancelled free up to 24 hours before, on GetYourGuide and Viator.</p></div>
</div></section>

<section><div class="wrap">
  <div class="head"><h2>Before you pick</h2></div>
  <div class="guides">
    <a class="g" href="/golf-cart-tour-rome-price/"><img src="__G1__" alt="" loading="lazy"><span>What a tour really costs</span></a>
    <a class="g" href="/rome-night-golf-cart-tour/"><img src="__G2__" alt="" loading="lazy"><span>Rome by night</span></a>
    <a class="g" href="/golf-cart-tour-rome-with-kids/"><img src="__G3__" alt="" loading="lazy"><span>With kids</span></a>
    <a class="g" href="/rome-christmas-lights-tour/"><img src="__G4__" alt="" loading="lazy"><span>Christmas lights 2026</span></a>
  </div>
</div></section>
</main>

<footer id="help"><div class="wrap">
  <div><b style="font:900 26px/1 var(--head);font-stretch:80%;text-transform:uppercase">Still not sure?</b><br>Tell us your dates and who's coming. We answer on WhatsApp the same day.</div>
  <a class="btn btn-main" href="__WA__" target="_blank" rel="noopener">Ask on WhatsApp</a>
  <div class="small" style="color:#dbe5ff;width:100%">© 2026 RomeGolfCartGuide.com · <a href="/privacy.html">Privacy</a> · <a href="/about/">About</a> · Photos: Unsplash</div>
</div></footer>

<div class="dock"><a class="btn btn-main" href="#finder">Find my tour</a><a class="btn btn-out" href="__GYG__" target="_blank" rel="sponsored nofollow noopener" data-src="dock">GetYourGuide</a></div>

<script src="/assets/tours.js?v=20261106"></script>
<script>
(function(){
  var U = function(i,w){return 'https://images.unsplash.com/photo-'+i+'?auto=format&fit=crop&w='+(w||800)+'&q=70'};
  var state = {people:null, hours:null, must:[]};
  var list = document.getElementById('picks'), count = document.getElementById('pickcount'), show = document.getElementById('show');
  function href(t){ return t.gyg ? gyg(t.gyg, t.id) : viator(t.path, t.id); }
  function fits(t){
    if (t.wa) return false;
    if (state.people && state.people > (t.maxGroup||6)) return false;
    if (state.hours==='short' && !(t.hours<=2)) return false;
    if (state.hours==='mid' && !(t.hours>2 && t.hours<=3)) return false;
    if (state.hours==='long' && !(t.hours>3)) return false;
    for (var i=0;i<state.must.length;i++){
      var m = state.must[i];
      if (m==='pickup' && !t.pickup) return false;
      if (m==='private' && t.type==='group') return false;
      if (m==='night' && !t.night) return false;
      if (m==='food' && !(t.food||t.treat)) return false;
      if (m==='kids' && !t.kids) return false;
    }
    return true;
  }
  function card(t){
    var price = t.price ? '<span class="price">from<b>$'+t.price+'</b>per person</span>' : '<span class="price">price<b>Live</b>on the booking page</span>';
    var kind = t.type==='private' ? 'Private cart' : (t.type==='group' ? 'Shared cart' : 'Private or shared');
    var where = t.gyg ? 'GetYourGuide' : 'Viator';
    return '<a class="card" href="'+href(t)+'" target="_blank" rel="sponsored nofollow noopener" data-src="card">'+
      '<div class="ph"><img src="'+U(t.img,800)+'" alt="'+(t.alt||'')+'" loading="lazy">'+(t.badge?'<span class="tag">'+t.badge+'</span>':'')+'</div>'+
      '<div class="bd"><h3>'+t.name+'</h3>'+
      '<div class="meta"><span>'+t.dur+'</span><span>'+kind+'</span>'+(t.pickup?'<span>Hotel pickup</span>':'')+'</div>'+
      '<div class="ft">'+price+'<span><span class="cta">See dates →</span><div class="on">on '+where+'</div></span></div></div></a>';
  }
  function render(){
    var r = TOURS.filter(fits).sort(function(a,b){return (a.rank||99)-(b.rank||99)});
    list.innerHTML = r.map(card).join('') || '<p>No tour fits all of that. <a href="#help">Ask us on WhatsApp</a> and we\'ll find one.</p>';
    count.textContent = r.length + (r.length===1?' tour':' tours');
    show.textContent = r.length ? 'Show ' + r.length + (r.length===1?' tour':' tours') : 'No exact match';
  }
  document.querySelectorAll('.chips').forEach(function(g){
    var key = g.dataset.q, multi = g.hasAttribute('data-multi');
    g.addEventListener('click', function(e){
      var b = e.target.closest('.chip'); if(!b) return;
      var v = b.dataset.v, on = b.getAttribute('aria-pressed')!=='true';
      if (!multi) g.querySelectorAll('.chip').forEach(function(x){x.setAttribute('aria-pressed','false')});
      b.setAttribute('aria-pressed', on?'true':'false');
      if (multi) state.must = Array.prototype.filter.call(g.querySelectorAll('[aria-pressed="true"]'), function(){return true}).map(function(x){return x.dataset.v});
      else state[key] = on ? (key==='people' ? +v : v) : null;
      render();
    });
  });
  render();
})();
</script>
</body>
</html>
'''

out = (HTML.replace("__GYG__", GYG_SEARCH).replace("__WA__", WA)
       .replace("__P1__", U(COLOSSEUM2, 700)).replace("__P2__", U(TREVI, 700)).replace("__P3__", U(GELATO, 700))
       .replace("__G1__", U(PANTHEON, 600)).replace("__G2__", U(COLOSSEUM_NIGHT, 600)).replace("__G3__", U(NAVONA, 600)).replace("__G4__", U(TRASTEVERE, 600)))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w").write(out)
print("wrote", OUT)
