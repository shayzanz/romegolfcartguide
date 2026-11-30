# Draft of the redesigned home page (taste-skill system), written to site/preview/index.html.
# Not linked from the site, noindex, excluded from the sitemap. Run: python3 src/preview_home.py
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import tourpages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "preview", "index.html")
U = lambda i, w=1600: f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=70"
COLOSSEUM, TREVI, PANTHEON, NAVONA = "1567613747183-fcc1e30a18eb", "1569397906655-7a1fce6866d2", "1570054623147-dbccfd1efa98", "1661693800496-6a803cba5ff9"
VATICAN, TRASTEVERE, FORUM_NIGHT, GELATO = "1748189748849-bda21f8e1e43", "1586102724225-3503518c3b1c", "1678970388666-e50b8006ab51", "1723248954986-5c24d9333f94"
COLOSSEUM2, TRATTORIA = "1462747772350-460bb4aad7f4", "1569230516306-5a8cb5586399"

PID, MCID, GYGP = "P00328677", "42383", "EQTZMZ9"
def link(t):
    if t.get("gyg"):
        return f"https://www.getyourguide.com/{t['gyg']}?partner_id={GYGP}&utm_medium=online_publisher&cmp=rgcg-{t['id']}"
    return f"https://www.viator.com/{t['path']}?pid={PID}&mcid={MCID}&medium=link&campaign=rgcg-{t['id']}"

T = {t["id"]: t for t in tourpages.load_tours()}
L = tourpages.load_lists()
picks = [T[i] for i in L["best"] if i in T and not T[i].get("wa")][:6]
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
e = html.escape

def tour_row(t):
    price = f"From ${t['price']} a person" if t.get("price") else "Live price on the booking page"
    kind = "Private cart" if t["type"] == "private" else ("Shared cart" if t["type"] == "group" else "Private or shared")
    pick = "Hotel pickup" if t.get("pickup") else "Meeting point"
    where = "GetYourGuide" if t.get("gyg") else "Viator"
    return f'''<li class="tour">
  <div class="tour__main"><a class="tour__name" href="/tour/{t['id']}/">{e(t['name'])}</a>
    <p class="t-small muted">{e(t['by'])} · {e(t['dur'])} · {kind} · {pick}</p></div>
  <p class="tour__price">{price}</p>
  <a class="btn btn--primary" href="{link(t)}" target="_blank" rel="sponsored nofollow noopener">See dates on {where}</a>
</li>'''

CHAPTERS = [
 (COLOSSEUM2, "The Colosseum from the road", "Every tour starts or ends here. The cart stops on the Colosseo side, so you get the photo without the queue."),
 (TREVI, "Trevi Fountain", "Carts can't reach the fountain itself, so you walk the last two minutes. Some tours include timed access to the front."),
 (PANTHEON, "The Pantheon", "A short walk again, through Piazza della Rotonda. Entry is €5 and not included in most tours."),
 (NAVONA, "Piazza Navona", "Usually the cart drops you at one end and you cross the square on foot to meet it at the other."),
 (VATICAN, "St. Peter's from the outside", "On longer tours the cart crosses the Tiber for the view down Via della Conciliazione."),
]
CHOOSE = [
 ("/private-golf-cart-tour-rome/", "Private or shared", "A private cart starts around $400 for the whole group; a shared one around $69 a person.", PANTHEON),
 ("/golf-cart-tour-rome-hotel-pickup/", "Hotel pickup", "Most private tours collect you in the historic center, so there's no meeting point to find.", TRASTEVERE),
 ("/rome-night-golf-cart-tour/", "After dark", "Two hours from sunset, with the monuments lit up and fewer people around them.", FORUM_NIGHT),
 ("/golf-cart-tour-rome-seniors/", "Little walking", "With older parents or a folded wheelchair: what fits on a cart and what to ask.", COLOSSEUM),
]
FAQS = [
 ("How much is a golf cart tour in Rome?", "Shared tours start around $69 a person for 1.5 hours. A private cart for 2.5–3 hours costs roughly $400–800 for the group."),
 ("Do golf cart tours pick you up at the hotel?", "Most private tours do, inside the historic center. Shared tours start from a meeting point, often near the Pantheon."),
 ("How long does a golf cart tour take?", "Between 1.5 and 3 hours. The 3-hour tours add the Spanish Steps, Piazza del Popolo or the Aventine keyhole."),
 ("Do we book with you?", "No. You book on Viator or GetYourGuide, with their free cancellation. We compare the tours and may earn a commission."),
]

def page():
    rows = "\n".join(tour_row(t) for t in picks)
    chapters = "\n".join(f'''<li class="mo-ph__ch">
  <figure class="mo-ph__pic"><img src="{U(i, 1800)}" alt="{e(h)}" width="1800" height="1200" loading="lazy" data-source="library" data-subject="{e(h)}"></figure>
  <h3>{e(h)}</h3><p>{e(p)}</p></li>''' for i, h, p in CHAPTERS)
    cards = "\n".join(f'''<a class="card card--open card--link span-3" href="{u}">
  <div class="panel"><img class="frame__img" src="{U(i, 900)}" alt="" loading="lazy" data-source="library" data-subject="{e(h)}"></div>
  <h3>{e(h)}</h3><p>{e(p)}</p></a>''' for u, h, p, i in CHOOSE)
    faqs = "".join(f'<div class="faq__item"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in FAQS)
    wa = "https://wa.me/393938552086?text=" + "Hi%21%20Can%20you%20help%20me%20choose%20a%20golf%20cart%20tour%20in%20Rome%3F"
    return f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="block" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>Golf Cart Tours in Rome, Compared (2026)</title>
<meta name="description" content="19 golf cart tours in Rome side by side: private or shared, hotel pickup, night and food tours. Shared tours from about $69 a person.">
<meta property="og:type" content="website"><meta property="og:title" content="Golf Cart Tours in Rome, Compared (2026)">
<meta property="og:description" content="Private or shared, hotel pickup, night tours: every golf cart tour in Rome side by side.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#fbf8f2">
<meta name="site-kind" content="other"><meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="kit/system.css"><link rel="stylesheet" href="kit/ui/cards.css"><link rel="stylesheet" href="kit/motion/motion.css">
<link rel="stylesheet" href="kit/backgrounds/backgrounds.css"><link rel="stylesheet" href="kit/layout/layout.css"><link rel="stylesheet" href="kit/icons/icon.css">
<style>
:root {{
  --p-bg: #fbf8f2; --p-surface: #f2ede3; --p-ink: #16181d; --p-muted: #5b6270;
  --p-accent: #1f4fd1; --p-accent-ink: #fbf8f2; --p-action: #1f4fd1; --p-action-ink: #fbf8f2;
  --p-inv-bg: #16181d; --p-inv-surface: #232529; --p-inv-ink: #fbf8f2; --p-inv-muted: #9b9a99;
  --p-inv-accent: #ffcb3d; --p-inv-accent-ink: #16181d; --p-inv-action: #ffcb3d; --p-inv-action-ink: #16181d;
  --font-display: "Work Sans", system-ui, sans-serif; --font-text: "Work Sans", system-ui, sans-serif;
  --display-weight: 400; --display-tracking: -0.025em; --display-tracking-xl: -0.035em;
}}
/* page CSS: the tour list (no kit part lists bookable rows with a price and a button) */
.tours {{ list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line, #e2ddd2); }}
.tour {{ display: grid; grid-template-columns: 1fr 220px 240px; gap: 24px; align-items: center; padding: 20px 0; border-bottom: 1px solid var(--line, #e2ddd2); }}
.tour__name {{ font-size: 1.2rem; color: inherit; text-decoration: none; }}
.tour__name:hover {{ text-decoration: underline; }}
.tour__price {{ margin: 0; }}
.tour .btn {{ justify-self: end; }}
@media (max-width: 820px) {{ .tour {{ grid-template-columns: 1fr; gap: 8px; }} .tour .btn {{ justify-self: stretch; }} }}
</style>
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script src="kit/backgrounds/backgrounds.js"></script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="kit/moments/moments.js"><link rel="modulepreload" href="kit/moments/lib.js"><link rel="modulepreload" href="kit/moments/photo-chapters/moment.js">
</head>
<body>
<!-- type: service · deal: hero photo, nav centre, close photo, footer dark, rhythm dark-band, buttons block, mark ring
     palette: the client's own blue and yellow (start.mjs brand), type Work Sans · moments: photo-chapters (#route) -->
<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="#top"><span class="mark" data-mark="ring" aria-hidden="true"></span>Rome Golf Cart Guide</a>
    <nav class="nav__links" aria-label="Main">
      <div class="nav__item"><a class="nav__link" href="#tours">Tours</a></div>
      <div class="nav__item"><a class="nav__link" href="#route">The route</a></div>
      <div class="nav__item"><a class="nav__link" href="#choose">How to choose</a></div>
      <div class="nav__item"><a class="nav__link" href="#faq">Questions</a></div>
    </nav>
    <div class="nav__actions"><a class="btn btn--primary" href="#tours">Compare tours</a></div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>

<main id="top">
  <section class="hero hero--photo" data-enter data-calm="left" aria-labelledby="hero-h">
    <img class="hero__bg" src="{U(COLOSSEUM, 2400)}" alt="The Colosseum in Rome on a clear day" style="--ly-pos: 60% 50%; --ly-pos-phone: 70% 50%" fetchpriority="high" data-source="library" data-subject="the Colosseum">
    <div class="wrap"><div class="hero-text">
      <div class="hero__text">
        <h1 id="hero-h">Rome golf cart tours, compared</h1>
        <p class="hero__lead">19 tours on Viator and GetYourGuide side by side: private or shared, hotel pickup, night and food stops. Shared tours start around $69 a person.</p>
        <div class="btn-row"><a class="btn btn--primary" href="#tours">Compare tours{ARROW}</a><a class="btn btn--secondary" href="#route">See the route</a></div>
      </div>
    </div></div>
  </section>

  <section class="section" id="tours" aria-labelledby="tours-h" style="--h: 2">
    <div class="wrap">
      <div class="section-head"><h2 id="tours-h">Six tours worth booking first. <span class="muted">Picked for reviews, route and what's included.</span></h2></div>
      <ul class="tours">
{rows}
      </ul>
      <p class="t-small muted">Prices checked in November 2026 and shown in US dollars; the booking page has today's price. We may earn a commission at no cost to you.</p>
    </div>
  </section>

  <section class="section" id="route" data-moment="photo-chapters" aria-labelledby="route-h">
    <div class="wrap mo-ph">
      <div class="mo-ph__head"><h2 id="route-h">What you see from the cart</h2><p>The classic 3-hour route, stop by stop. Shorter tours drop the last one or two.</p></div>
      <ol class="mo-ph__list">
{chapters}
      </ol>
    </div>
  </section>

  <section class="section ground-inverse" id="choose" aria-labelledby="choose-h">
    <div class="wrap">
      <div class="section-head"><h2 id="choose-h">Four things that change the right tour.</h2></div>
      <div class="grid">
{cards}
      </div>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="section-head"><h2 id="faq-h">Questions before you book</h2></div>
      <div class="faq">{faqs}</div>
    </div>
  </section>
</main>

<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--photo">
      <div class="section-head--split">
        <div><h2 id="close-h">Not sure which tour fits?</h2><p class="t-lead">Tell us your dates and who's coming. We answer on WhatsApp the same day.</p></div>
        <a class="btn btn--primary" href="{wa}" target="_blank" rel="noopener">Ask on WhatsApp{ARROW}</a>
      </div>
      <div class="close__media"><img src="{U(TRATTORIA, 2000)}" alt="A trattoria street in Trastevere" loading="lazy" data-source="library" data-subject="Trastevere"></div>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo" href="#top"><span class="mark" data-mark="ring" aria-hidden="true"></span>Rome Golf Cart Guide</a>
          <p class="footer__lede">An independent comparison of golf cart, Vespa and Fiat 500 tours in Rome.</p>
        </div>
        <div class="span-2 footer__col"><h3>Tours</h3><ul><li><a href="/best-golf-cart-tours-rome/">Best tours</a></li><li><a href="/golf-cart-tour-rome-price/">Prices</a></li><li><a href="/private-golf-cart-tour-rome/">Private</a></li></ul></div>
        <div class="span-2 footer__col"><h3>When</h3><ul><li><a href="/rome-night-golf-cart-tour/">At night</a></li><li><a href="/rome-christmas-lights-tour/">Christmas</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Who</h3><ul><li><a href="/golf-cart-tour-rome-with-kids/">With kids</a></li><li><a href="/golf-cart-tour-rome-seniors/">Seniors</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Other ways</h3><ul><li><a href="/vespa-tour-rome/">Vespa</a></li><li><a href="/fiat-500-tour-rome/">Fiat 500</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 RomeGolfCartGuide.com &nbsp; <a href="/privacy.html">Privacy</a> &nbsp; <a href="/about/">About</a></span>
        <span class="credits">Photographs via Unsplash</span>
      </div>
    </div>
  </div>
</footer>
<script type="module" src="kit/system.js"></script>
<script type="module" src="kit/motion/motion.js"></script>
<script type="module" src="kit/layout/layout.js"></script>
</body>
</html>
'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w").write(page())
print("wrote", OUT)
