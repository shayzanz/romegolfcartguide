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
    const info = { title: p.title, reviews: p.reviews && { total: p.reviews.totalReviews, avg: p.reviews.combinedAverageRating }, duration: p.itinerary && p.itinerary.duration, status: p.status, maxTravelers: p.bookingRequirements && p.bookingRequirements.maxTravelersPerBooking, options: (p.productOptions || []).map(o => o.title), cancel: p.cancellationPolicy && p.cancellationPolicy.description };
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

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === "www.romegolfcartguide.com") {
      url.hostname = "romegolfcartguide.com";
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/api/viator-photos") return viatorPhotos(url, env, ctx);
    return env.ASSETS.fetch(request);
  },
};
