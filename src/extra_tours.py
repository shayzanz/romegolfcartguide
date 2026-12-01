"""Static cards for non-golf-cart tours (Vespa, Fiat 500) shown on their guide pages.
Data read from the tour listings on 1 December 2026. No platform names shown to visitors."""
import html

EXTRA = {
    "401080": ("Highlights Vespa Sidecar Tour with Gelato", 1.5, 3, "4.9", "844"),
    "977450": ("Vespa Sidecar Tour: 90-Minute Panoramic Experience", 1.5, None, "4.9", "739"),
    "701881": ("Vespa Sidecar Tour with Hotel Transfers & Gelato", 3, None, "5.0", "269"),
    "26098":  ("Rome by Night Vespa Tour with Driver", 3, None, "4.9", "91"),
    "951294": ("City Tour in a Retro Fiat 500 with Photo Stops", 1.5, None, "4.9", "982"),
    "38619":  ("2-Hour Self-Drive Tour in a Vintage Fiat 500", 2, None, "4.9", "244"),
    "463578": ("Vintage Fiat 500 Cabriolet Small-Group City Tour", 2, None, "4.9", "180"),
    "429799": ("Vintage Fiat 500 Guided City Tour", 3, None, "5.0", "13"),
}
L = {
    "en": dict(loc="", h="h", rev="reviews", btn="See dates & prices", dec="."),
    "es": dict(loc="es-es/", h="h", rev="reseñas", btn="Ver fechas y precios", dec=","),
    "de": dict(loc="de-de/", h="Std.", rev="Bewertungen", btn="Termine & Preise", dec=","),
}

def cards(ids, lang="en", camp=""):
    t = L[lang]
    num = lambda x: (("%g" % x).replace(".", t["dec"]))
    out = []
    for i in ids.split(","):
        name, a, b, r, n = EXTRA[i]
        dur = num(a) + ("–" + num(b) if b else "") + " " + t["h"]
        href = f"https://www.getyourguide.com/{t['loc']}-t{i}/?partner_id=EQTZMZ9&utm_medium=online_publisher&cmp=rgcg-{camp}{i}"
        out.append(f'<a class="xcard" href="{href}" target="_blank" rel="sponsored nofollow noopener" data-src="list">'
                   f'<b>{html.escape(name)}</b><span>{dur} · ★ {r.replace(".", t["dec"])} ({n} {t["rev"]})</span>'
                   f'<em>{t["btn"]} →</em></a>')
    return '<div class="xcards">' + "".join(out) + "</div>"
