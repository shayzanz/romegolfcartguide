// 1) /api/viator-photos: real tour photos from the Viator Partner API (key in the VIATOR_API_KEY secret), cached for a day.
// 2) Redirects www.romegolfcartguide.com to romegolfcartguide.com.
// 3) Everything else: the static site.
async function viatorPhotos(url, env, ctx) {
  const empty = () => new Response("{}", { headers: { "content-type": "application/json", "cache-control": "public, max-age=300" } });
  const debug = url.searchParams.get("debug") === "1";
  if (!env.VIATOR_API_KEY) return debug ? new Response(JSON.stringify({ hasKey: false })) : empty();
  const KEY = String(env.VIATOR_API_KEY).trim().replace(/^["']|["']$/g, "");
  if (debug && url.searchParams.get("sandbox") === "1") {
    const r = await fetch("https://api.sandbox.viator.com/partner/products/tags", { headers: { "exp-api-key": KEY, "Accept-Language": "en-US", "Accept": "application/json;version=2.0" } });
    return new Response(JSON.stringify({ keyLen: KEY.length, rawLen: String(env.VIATOR_API_KEY).length, sandboxStatus: r.status }), { headers: { "content-type": "application/json" } });
  }
  const cache = caches.default;
  const hit = debug ? null : await cache.match(url.toString());
  if (hit) return hit;
  if (debug && url.searchParams.get("info") === "1") {
    const code = (url.searchParams.get("codes") || "").split(",")[0];
    if (!/^[0-9A-Za-z]{2,20}$/.test(code)) return empty();
    const r = await fetch(`https://api.viator.com/partner/products/${code}`, { headers: { "exp-api-key": KEY, "Accept-Language": "en-US", "Accept": "application/json;version=2.0" } });
    if (!r.ok) return new Response(JSON.stringify({ status: r.status }), { headers: { "content-type": "application/json" } });
    const p = await r.json();
    const info = { title: p.title, reviews: p.reviews && { total: p.reviews.totalReviews, avg: p.reviews.combinedAverageRating }, duration: p.itinerary && p.itinerary.duration, status: p.status, maxTravelers: p.bookingRequirements && p.bookingRequirements.maxTravelersPerBooking, options: (p.productOptions || []).map(o => o.title), cancel: p.cancellationPolicy && p.cancellationPolicy.description, pricing: p.pricingInfo, productUrl: p.productUrl, inclusions: (p.inclusions || []).map(i => i.otherDescription || i.typeDescription || i.description).slice(0, 8), pickup: p.logistics && p.logistics.travelerPickup && p.logistics.travelerPickup.pickupOptionType, start: p.logistics && (p.logistics.start || []).map(s => s.description).slice(0, 2) };
    try {
      const sr = await fetch(`https://api.viator.com/partner/availability/schedules/${code}`, { headers: { "exp-api-key": KEY, "Accept-Language": "en-US", "Accept": "application/json;version=2.0" } });
      info.schedStatus = sr.status;
      if (sr.ok) { const sj = await sr.json(); info.currency = sj.currency; info.summary = sj.summary; info.items = (sj.bookableItems || []).map(b => ({ opt: b.productOptionCode, seasons: (b.seasons || []).slice(-1).map(se => ({ from: se.startDate, to: se.endDate, prices: ((se.pricingRecords || [])[0] || {}).pricingDetails })) })).slice(0, 4); if (url.searchParams.get("full")) info.full = (sj.bookableItems || []).map(b => b.productOptionCode + ': ' + (b.seasons || []).map(se => se.startDate + '>' + (se.endDate || '') + ' [' + (se.pricingRecords || []).map(pr => (pr.daysOfWeek || []).length + 'd ' + (pr.pricingDetails || []).filter(d => d.ageBand === 'ADULT').map(d => d.minTravelers + '-' + (d.maxTravelers || '') + '=' + (d.price && d.price.original && d.price.original.recommendedRetailPrice)).join(',')).join(' / ') + ']').join(' ')); }
    } catch (e) {}
    return new Response(JSON.stringify(info), { headers: { "content-type": "application/json" } });
  }
  const codes = (url.searchParams.get("codes") || "").split(",").filter(c => /^[0-9A-Za-z]{2,20}$/.test(c)).slice(0, 30);
  const out = {}, status = {};
  await Promise.all(codes.map(async (code) => {
    try {
      const r = await fetch(`https://api.viator.com/partner/products/${code}`, {
        headers: { "exp-api-key": KEY, "Accept-Language": "en-US", "Accept": "application/json;version=2.0" },
      });
      status[code] = r.status;
      if (!r.ok) { if (debug) status[code] += " " + (await r.text()).slice(0, 200); return; }
      const p = await r.json();
      const imgs = (p.images || []);
      const img = imgs.find(i => i.isCover) || imgs[0];
      if (!img || !img.variants) return;
      const v = img.variants.filter(x => x.width >= 600).sort((a, b) => a.width - b.width)[0] || img.variants[img.variants.length - 1];
      if (v && v.url) out[code] = v.url;
    } catch (e) {}
  }));
  if (debug) return new Response(JSON.stringify({ hasKey: true, status, out }), { headers: { "content-type": "application/json" } });
  const res = new Response(JSON.stringify(out), { headers: { "content-type": "application/json", "cache-control": "public, max-age=86400" } });
  if (Object.keys(out).length) ctx.waitUntil(cache.put(url.toString(), res.clone()));
  return res;
}


// ---- Real Viator traveller reviews (same approach as amalficoastboatguide PR 20-22) ----
// Viator rules: reviews are Viator content, so they must not be indexed (robots.txt disallows /api/,
// responses carry X-Robots-Tag: noindex, the page loads them with JS only) and the provider is always named.
// Rating summary from /products/{code}; review texts from /reviews/product (Full access).
// Only product codes that appear in our tours.js are accepted, so this is not an open proxy.
const RV_LANGS = { en: "en-US", es: "es-ES", de: "de-DE" };
const DAY = 86400;
let CODES = null, CODES_AT = 0;
function rvJson(data, maxAge) {
  return new Response(JSON.stringify(data), { headers: { "content-type": "application/json; charset=utf-8", "x-robots-tag": "noindex", "cache-control": maxAge ? `public, max-age=${maxAge}` : "no-store" } });
}
async function ourCodes(env) {
  if (CODES && Date.now() - CODES_AT < 3600e3) return CODES;
  const r = await env.ASSETS.fetch(new Request("https://romegolfcartguide.com/assets/tours.js"));
  const t = r.ok ? await r.text() : "";
  CODES = new Set([...t.matchAll(/d\d+-([0-9A-Za-z]+)'/g)].map(m => m[1])); CODES_AT = Date.now();
  return CODES;
}
function clip(t, n) {
  t = String(t || "").replace(/\s+/g, " ").trim();
  if (t.length <= n) return t;
  const c = t.slice(0, n);
  return c.slice(0, Math.max(c.lastIndexOf(" "), n - 20)).replace(/[\s,.;:!-]+$/, "") + "…";
}
async function viatorReviews(url, env, ctx) {
  const code = url.searchParams.get("code") || "";
  const lang = RV_LANGS[url.searchParams.get("lang")] ? url.searchParams.get("lang") : "en";
  if (!/^[0-9A-Za-z]{2,20}$/.test(code) || !(await ourCodes(env)).has(code)) return rvJson({ error: "unknown code" }, 0);
  if (!env.VIATOR_API_KEY) return rvJson({ product: null, reviews: [] }, 600);
  const KEY = String(env.VIATOR_API_KEY).trim();
  const cache = caches.default;
  const key = new Request(`https://cache.internal/rgcg-reviews-v1?code=${code}&lang=${lang}`);
  const hit = await cache.match(key);
  if (hit) return hit;
  const H = { "exp-api-key": KEY, "Accept": "application/json;version=2.0", "Accept-Language": RV_LANGS[lang] };
  const pr = await fetch(`https://api.viator.com/partner/products/${code}`, { headers: H });
  if (!pr.ok) return rvJson({ product: null, reviews: [], status: pr.status }, 600);
  const p = await pr.json();
  const rv = p.reviews || {};
  if (!rv.totalReviews || !rv.combinedAverageRating) {
    const res = rvJson({ product: null, reviews: [] }, DAY);
    ctx.waitUntil(cache.put(key, res.clone()));
    return res;
  }
  const providers = [...new Set((rv.sources || []).filter(x => x.totalCount > 0).map(x => x.provider))];
  const product = { code, title: p.title || "", rating: Math.round(rv.combinedAverageRating * 10) / 10, count: rv.totalReviews, providers: providers.length ? providers : ["VIATOR"] };
  let reviews = [], rstatus = 0;
  const base = { productCode: code, count: 10, start: 1, provider: "ALL", reviewsForNonPrimaryLocale: true, showMachineTranslated: true };
  const post = (b) => fetch("https://api.viator.com/partner/reviews/product", { method: "POST", headers: { ...H, "Content-Type": "application/json" }, body: JSON.stringify(b) });
  let rr = await post({ ...base, sortBy: "MOST_HELPFUL_PER_LANGUAGE" });
  if (rr.status === 400) rr = await post({ ...base, sortBy: "MOST_RECENT" });
  rstatus = rr.status;
  if (rr.ok) {
    const rd = await rr.json();
    reviews = (rd.reviews || []).filter(x => x && x.text && x.rating).slice(0, 3).map(x => ({
      name: clip(x.userName || "", 40), rating: x.rating, title: clip(x.title || "", 80), text: clip(x.text, 260),
      date: String(x.publishedDate || x.submissionDate || "").slice(0, 10), provider: x.provider || "VIATOR", translated: !!x.machineTranslated,
    }));
  }
  const res = rvJson({ product, reviews, rstatus }, rstatus === 200 ? DAY : 3600);
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}


// ---- TEMPORARY (29/12/2026): review analysis for internal research, not linked anywhere; remove after use ----
async function viatorReviewsRaw(url, env) {
  const code = url.searchParams.get("code") || "";
  if (!/^[0-9A-Za-z]{2,20}$/.test(code) || !(await ourCodes(env)).has(code) || !env.VIATOR_API_KEY) return rvJson({ error: "no" }, 0);
  const H = { "exp-api-key": env.VIATOR_API_KEY, "Accept-Language": "en-US", Accept: "application/json;version=2.0" };
  const start = Math.max(1, parseInt(url.searchParams.get("start") || "1", 10));
  const body = { productCode: code, count: 50, start, provider: "ALL", sortBy: "MOST_RECENT", reviewsForNonPrimaryLocale: true, showMachineTranslated: true };
  const rt = (url.searchParams.get("ratings") || "").split(",").map(Number).filter(n => n >= 1 && n <= 5);
  if (rt.length) body.ratings = rt;
  const r = await fetch("https://api.viator.com/partner/reviews/product", { method: "POST", headers: { ...H, "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) return rvJson({ status: r.status, err: (await r.text()).slice(0, 300) }, 0);
  const d = await r.json();
  return rvJson({ total: d.totalReviewsSummary || d.totalCount || null, reviews: (d.reviews || []).map(x => ({ r: x.rating, d: String(x.publishedDate || "").slice(0, 10), t: clip(x.text, 700) })) }, 0);
}

// ---- Live "from" prices for our Viator tours (regular retail prices, adult, per person) ----
// Returns { code: { cur, min, p2 } }: min = lowest adult price per person (any group size),
// p2 = adult price per person when 2 people book. Only codes in tours.js. Cached 24 h. Nothing if Viator fails.
async function viatorPrices(url, env, ctx) {
  const ours = await ourCodes(env);
  const codes = [...new Set((url.searchParams.get("codes") || "").split(","))].filter(c => /^[0-9A-Za-z]{2,20}$/.test(c) && ours.has(c)).sort().slice(0, 30);
  if (!codes.length || !env.VIATOR_API_KEY) return rvJson({}, 600);
  const cache = caches.default;
  const key = new Request(`https://cache.internal/rgcg-prices-v2?codes=${codes.join(",")}`);
  const hit = await cache.match(key);
  if (hit) return hit;
  const KEY = String(env.VIATOR_API_KEY).trim();
  const out = {};
  await Promise.all(codes.map(async (code) => {
    try {
      const r = await fetch(`https://api.viator.com/partner/availability/schedules/${code}`, { headers: { "exp-api-key": KEY, "Accept-Language": "en-US", "Accept": "application/json;version=2.0" } });
      if (!r.ok) return;
      const j = await r.json();
      const today = new Date().toISOString().slice(0, 10);
      // skip past seasons and one-off promos shorter than a week (single-date offers), unless nothing else is left
      const days = se => se.endDate ? (Date.parse(se.endDate) - Date.parse(se.startDate)) / 864e5 + 1 : 999;
      const all = (j.bookableItems || []).flatMap(it => (it.seasons || []).filter(se => !se.endDate || se.endDate >= today));
      const long = all.filter(se => days(se) >= 7);
      let min = null, p2 = null;
      {
        for (const se of (long.length ? long : all)) {
          for (const pr of (se.pricingRecords || [])) for (const d of (pr.pricingDetails || [])) {
            if (d.pricingPackageType !== "PER_PERSON" || (d.ageBand && d.ageBand !== "ADULT")) continue;
            const v = d.price && d.price.original && d.price.original.recommendedRetailPrice;
            if (!v) continue;
            if (min === null || v < min) min = v;
            const lo = d.minTravelers || 1, hi = d.maxTravelers || 99;
            if (lo <= 2 && 2 <= hi && (p2 === null || v < p2)) p2 = v;
          }
        }
      }
      if (min !== null) out[code] = { cur: j.currency, min: Math.round(min), p2: p2 !== null && Math.round(p2) !== Math.round(min) ? Math.round(p2) : null };
    } catch (e) {}
  }));
  const res = rvJson(out, Object.keys(out).length ? DAY : 600);
  if (Object.keys(out).length) ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === "www.romegolfcartguide.com") {
      url.hostname = "romegolfcartguide.com";
      return Response.redirect(url.toString(), 301);
    }
    const h = url.pathname.match(/^\/h\/([a-z0-9-]{2,24})\/?$/);
    if (h) return new Response(null, { status: 302, headers: { Location: "/?ref=" + h[1], "X-Robots-Tag": "noindex", "Cache-Control": "no-store" } });
    if (url.pathname === "/api/viator-photos") return viatorPhotos(url, env, ctx);
    if (url.pathname === "/api/viator/reviews-raw") { try { return await viatorReviewsRaw(url, env); } catch (e) { return rvJson({ error: String(e) }, 0); } }
    if (url.pathname === "/api/viator/prices") {
      try { return await viatorPrices(url, env, ctx); } catch (e) { return rvJson({}, 300); }
    }
    if (url.pathname === "/api/viator/reviews") {
      try { return await viatorReviews(url, env, ctx); } catch (e) { return rvJson({ product: null, reviews: [], error: "upstream" }, 300); }
    }
    return env.ASSETS.fetch(request);
  },
};
