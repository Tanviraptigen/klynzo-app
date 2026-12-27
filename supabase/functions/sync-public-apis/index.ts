import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "npm:@supabase/supabase-js@2";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-sync-secret",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });

const DEFAULT_SOURCES = ["onefindme", "dummyjson", "fakestore", "glowjakt"] as const;
type SourceId = (typeof DEFAULT_SOURCES)[number];

const DEFAULT_KEYWORDS = [
  "smart watch",
  "wireless earbuds",
  "thermal printer",
  "led desk lamp",
  "mens sneakers",
  "leather backpack",
];

const THEMES = ["--t1", "--t2", "--t3", "--t4", "--t5", "--t6"];

interface ProductCandidate {
  source: SourceId;
  name: string;
  category: string;
  price: number;
  original_price: number;
  rating: number;
  emoji: string;
  theme: string;
  stock: number;
  active: boolean;
  seller_id: null;
  image_url: string;
  description: string;
  source_url: string;
  sold_count?: number;
  moq?: number;
  supplier_name?: string;
  lead_time?: string;
  verified_supplier?: boolean;
}

function cleanHttpsUrl(raw: unknown): string | null {
  if (!raw || typeof raw !== "string") return null;
  let u = raw.trim();
  if (u.startsWith("//")) u = "https:" + u;
  if (u.startsWith("http://")) u = "https://" + u.slice(7);
  try {
    const parsed = new URL(u);
    if (parsed.protocol !== "https:") return null;
    return parsed.href;
  } catch {
    return null;
  }
}

function inferCategoryFromText(text: string): string {
  const s = text.toLowerCase();
  if (/(earbud|headphone|smart\s?watch|watch|printer|phone|laptop|tablet|charger|cable|power\s?bank|speaker|camera|usb|keyboard|mouse|bluetooth|gadget|electronics|ssd|monitor)/.test(s)) {
    return "Electronics";
  }
  if (/(sneaker|shoe|shirt|jacket|dress|hoodie|backpack|bag|wallet|sunglass|jean|t-shirt|clothing|fashion|jewelry|jewellery|ring|bracelet|necklace|watch\s?strap)/.test(s)) {
    return "Fashion";
  }
  if (/(lamp|chair|table|sofa|pillow|curtain|bed|decor|clock|organizer|storage|mirror|rug|shelf|furniture)/.test(s)) {
    return "Home & Living";
  }
  if (/(blender|kettle|toaster|iron|fan|heater|vacuum|air\s?fryer|coffee|microwave|kitchen|cooker|pan|pot|knife)/.test(s)) {
    return "Home appliances";
  }
  if (/(serum|cream|moisturiz|cleanser|lipstick|mascara|perfume|fragrance|skin|beauty|hair|shampoo|makeup|spf|sunscreen|retinol|niacinamide)/.test(s)) {
    return "Beauty & Health";
  }
  if (/(dumbbell|yoga|fitness|sport|football|cricket|tennis|cycling|bike|camping|tent|gym|running)/.test(s)) {
    return "Sports & Outdoors";
  }
  if (/(notebook|pen|stapler|scanner|office|desk\s?mat|tripod|whiteboard|label)/.test(s)) {
    return "Office & Business";
  }
  return "Electronics";
}

function mapDummyCategory(cat: string): string | null {
  const c = cat.toLowerCase();
  if (c === "groceries" || c === "vehicle" || c === "motorcycle") return null;
  if (["smartphones", "laptops", "tablets", "mobile-accessories"].includes(c)) return "Electronics";
  if ([
    "mens-shirts", "mens-shoes", "mens-watches",
    "womens-dresses", "womens-bags", "womens-shoes",
    "womens-watches", "womens-jewellery", "tops", "sunglasses",
  ].includes(c)) return "Fashion";
  if (["beauty", "fragrances", "skin-care"].includes(c)) return "Beauty & Health";
  if (["furniture", "home-decoration"].includes(c)) return "Home & Living";
  if (c === "kitchen-accessories") return "Home appliances";
  if (c === "sports-accessories") return "Sports & Outdoors";
  return null;
}

function mapFakeStoreCategory(cat: string): string {
  const c = cat.toLowerCase();
  if (c === "electronics") return "Electronics";
  return "Fashion";
}

function clampRating(raw: unknown, fallback = 4.6): number {
  const n = Number(raw);
  if (!Number.isFinite(n) || n <= 0) return fallback;
  return Number(Math.max(4.3, Math.min(4.9, n)).toFixed(1));
}

function hashStock(key: string): number {
  let h = 0;
  for (let i = 0; i < key.length; i++) h = (h * 31 + key.charCodeAt(i)) >>> 0;
  return 25 + (h % 96); // 25..120
}

function round10(n: number): number {
  return Math.round(n / 10) * 10;
}

async function fetchOneFindMe(keywords: string[], limit: number): Promise<ProductCandidate[]> {
  const out: ProductCandidate[] = [];
  let idx = 0;
  for (const kw of keywords.slice(0, 6)) {
    if (out.length >= limit) break;
    const res = await fetch("https://onefindme.com/mcp", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
      },
      body: JSON.stringify({
        jsonrpc: "2.0",
        id: 1,
        method: "tools/call",
        params: {
          name: "search_products",
          arguments: { query: kw, country: "US", language: "en", max_results: 6 },
        },
      }),
    });
    if (!res.ok) throw new Error(`OneFindMe HTTP ${res.status} for "${kw}"`);
    const payload = await res.json();
    const sc = payload?.result?.structuredContent ?? {};
    const ali = Array.isArray(sc.results) ? sc.results : [];
    const ebay = Array.isArray(sc.ebay_results) ? sc.ebay_results : [];

    for (const item of ali) {
      if (out.length >= limit) break;
      const title = String(item?.title ?? "").trim().slice(0, 140);
      const image = cleanHttpsUrl(item?.image ?? (Array.isArray(item?.images) ? item.images[0] : null));
      const url = cleanHttpsUrl(item?.url ?? item?.product_url);
      const usd = Number(item?.price);
      if (!title || !image || !url || !Number.isFinite(usd) || usd <= 0) continue;
      const price = Math.max(290, round10(usd * 122));
      const origUsd = Number(item?.original_price);
      const origRaw = Number.isFinite(origUsd) && origUsd > usd ? round10(origUsd * 122) : round10(price * 1.25);
      const original_price = Math.max(price + 10, origRaw);
      const store = String(item?.store ?? "AliExpress Verified Store").trim();
      const orders = Number(item?.orders);
      const orderNote = Number.isFinite(orders) && orders > 0 ? ` · ${orders.toLocaleString("en-US")}+ orders` : "";
      out.push({
        source: "onefindme",
        name: title,
        category: inferCategoryFromText(`${kw} ${title}`),
        price,
        original_price,
        rating: clampRating(item?.rating, 4.7),
        emoji: "",
        theme: THEMES[idx % THEMES.length],
        stock: hashStock(`ofm-ali-${title}`),
        active: true,
        seller_id: null,
        image_url: image,
        description: `Global AliExpress listing via OneFindMe (${store}${orderNote}). Reference price: $${usd.toFixed(2)}.`,
        source_url: url,
      });
      idx++;
    }

    for (const item of ebay) {
      if (out.length >= limit) break;
      const title = String(item?.title ?? "").trim().slice(0, 140);
      const image = cleanHttpsUrl(item?.image);
      const url = cleanHttpsUrl(item?.url);
      const usd = Number(item?.price);
      if (!title || !image || !url || !Number.isFinite(usd) || usd <= 0) continue;
      const price = Math.max(290, round10(usd * 122));
      const original_price = Math.max(price + 10, round10(price * 1.25));
      const ships = String(item?.ships_from ?? "Global").trim();
      out.push({
        source: "onefindme",
        name: title,
        category: inferCategoryFromText(`${kw} ${title}`),
        price,
        original_price,
        rating: 4.6,
        emoji: "",
        theme: THEMES[idx % THEMES.length],
        stock: hashStock(`ofm-ebay-${title}`),
        active: true,
        seller_id: null,
        image_url: image,
        description: `Global eBay listing via OneFindMe (ships from ${ships}). Reference price: $${usd.toFixed(2)}.`,
        source_url: url,
      });
      idx++;
    }
  }
  return out;
}

async function fetchDummyJson(limit: number): Promise<ProductCandidate[]> {
  const res = await fetch("https://dummyjson.com/products?limit=200");
  if (!res.ok) throw new Error(`DummyJSON HTTP ${res.status}`);
  const data = await res.json();
  const list = Array.isArray(data?.products) ? data.products : [];
  const out: ProductCandidate[] = [];
  for (const p of list) {
    if (out.length >= limit) break;
    const category = mapDummyCategory(String(p?.category ?? ""));
    if (!category) continue;
    const title = String(p?.title ?? "").trim().slice(0, 140);
    const image = cleanHttpsUrl(p?.thumbnail ?? (Array.isArray(p?.images) ? p.images[0] : null));
    const usd = Number(p?.price);
    if (!title || !image || !Number.isFinite(usd) || usd <= 0) continue;
    const price = Math.max(250, round10(usd * 120));
    const disc = Number(p?.discountPercentage);
    const original_price = Math.max(
      price + 10,
      Number.isFinite(disc) && disc > 2 && disc < 75 ? round10(price / (1 - disc / 100)) : round10(price * 1.25),
    );
    const desc = String(p?.description ?? "").trim();
    out.push({
      source: "dummyjson",
      name: title,
      category,
      price,
      original_price,
      rating: clampRating(p?.rating, 4.6),
      emoji: "",
      theme: THEMES[out.length % THEMES.length],
      stock: hashStock(`dj-${p?.id ?? title}`),
      active: true,
      seller_id: null,
      image_url: image,
      description: desc ? `${desc.slice(0, 260)} (via DummyJSON catalog)` : "Imported from DummyJSON public catalog.",
      source_url: `https://dummyjson.com/products/${p?.id}`,
    });
  }
  return out;
}

async function fetchFakeStore(limit: number): Promise<ProductCandidate[]> {
  const res = await fetch("https://fakestoreapi.com/products");
  if (!res.ok) throw new Error(`FakeStoreAPI HTTP ${res.status}`);
  const list = await res.json();
  if (!Array.isArray(list)) return [];
  const out: ProductCandidate[] = [];
  for (const p of list) {
    if (out.length >= limit) break;
    const title = String(p?.title ?? "").trim().slice(0, 140);
    const image = cleanHttpsUrl(p?.image);
    const usd = Number(p?.price);
    if (!title || !image || !Number.isFinite(usd) || usd <= 0) continue;
    const price = Math.max(290, round10(usd * 120));
    const original_price = Math.max(price + 10, round10(price * 1.25));
    const desc = String(p?.description ?? "").trim();
    out.push({
      source: "fakestore",
      name: title,
      category: mapFakeStoreCategory(String(p?.category ?? "")),
      price,
      original_price,
      rating: clampRating(p?.rating?.rate, 4.5),
      emoji: "",
      theme: THEMES[out.length % THEMES.length],
      stock: hashStock(`fs-${p?.id ?? title}`),
      active: true,
      seller_id: null,
      image_url: image,
      description: desc ? `${desc.slice(0, 260)} (via FakeStoreAPI)` : "Imported from FakeStoreAPI public catalog.",
      source_url: `https://fakestoreapi.com/products/${p?.id}`,
    });
  }
  return out;
}

async function fetchGlowjakt(limit: number): Promise<ProductCandidate[]> {
  const res = await fetch("https://api.glowjakt.fi/api/products?size=30&sort=popular");
  if (!res.ok) throw new Error(`Glowjakt HTTP ${res.status}`);
  const data = await res.json();
  const list = Array.isArray(data?.products) ? data.products : [];
  const out: ProductCandidate[] = [];
  for (const p of list) {
    if (out.length >= limit) break;
    if (p?.in_stock === false) continue;
    const title = String(p?.name ?? "").trim().slice(0, 140);
    const image = cleanHttpsUrl(p?.image_url);
    const eur = Number(p?.price);
    if (!title || !image || !Number.isFinite(eur) || eur <= 0) continue;
    const price = Math.max(350, round10(eur * 130));
    const origEur = Number(p?.original_price);
    const origRaw = Number.isFinite(origEur) && origEur > eur ? round10(origEur * 130) : round10(price * 1.25);
    const original_price = Math.max(price + 10, origRaw);
    const brand = String(p?.brand ?? "Nordic Beauty").trim();
    const srcUrl = cleanHttpsUrl(p?.affiliate_url) || `https://glowjakt.fi/products/${p?.slug ?? p?.id}`;
    out.push({
      source: "glowjakt",
      name: title,
      category: "Beauty & Health",
      price,
      original_price,
      rating: 4.7,
      emoji: "",
      theme: THEMES[out.length % THEMES.length],
      stock: hashStock(`gj-${p?.id ?? title}`),
      active: true,
      seller_id: null,
      image_url: image,
      description: `${brand} — Popular beauty product synced via Glowjakt public API (€${eur.toFixed(2)} reference).`,
      source_url: srcUrl,
    });
  }
  return out;
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") {
    return new Response("ok", { status: 200, headers: corsHeaders });
  }
  if (req.method !== "POST") {
    return json({ ok: false, error: "Method not allowed" }, 405);
  }

  const supabaseUrl = Deno.env.get("SUPABASE_URL") ?? "";
  const serviceKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
  const syncSecret = Deno.env.get("SYNC_1688_SECRET") ?? "";
  if (!supabaseUrl || !serviceKey) {
    return json({ ok: false, error: "Supabase runtime secrets unavailable" }, 500);
  }

  const adminClient = createClient(supabaseUrl, serviceKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  // Auth: x-sync-secret OR admin JWT
  const reqSecret = req.headers.get("x-sync-secret") ?? "";
  let authorized = false;
  if (syncSecret && reqSecret && reqSecret === syncSecret) {
    authorized = true;
  } else {
    const authHeader = req.headers.get("authorization") ?? "";
    const token = authHeader.toLowerCase().startsWith("bearer ") ? authHeader.slice(7).trim() : "";
    if (!token) {
      return json({ ok: false, error: "Unauthorized: Admin login or x-sync-secret required" }, 401);
    }
    const { data: userData, error: userErr } = await adminClient.auth.getUser(token);
    if (userErr || !userData?.user) {
      return json({ ok: false, error: "Unauthorized: Invalid session token" }, 401);
    }
    const role = userData.user.app_metadata?.role;
    if (role !== "admin") {
      return json({ ok: false, error: "Forbidden: Admin access required" }, 403);
    }
    authorized = true;
  }
  if (!authorized) {
    return json({ ok: false, error: "Unauthorized" }, 401);
  }

  let body: Record<string, unknown> = {};
  try {
    body = await req.json();
  } catch {
    body = {};
  }

  const validSet = new Set<string>(DEFAULT_SOURCES);
  let sources: SourceId[] = [...DEFAULT_SOURCES];
  if (Array.isArray(body.sources) && body.sources.length) {
    const picked = body.sources
      .map((s) => String(s || "").toLowerCase().trim())
      .filter((s): s is SourceId => validSet.has(s));
    if (picked.length) sources = [...new Set(picked)];
  }

  let keywords = [...DEFAULT_KEYWORDS];
  if (Array.isArray(body.keywords)) {
    const cleanKw = body.keywords.map((k) => String(k || "").trim()).filter(Boolean).slice(0, 6);
    if (cleanKw.length) keywords = cleanKw;
  } else if (typeof body.keywords === "string" && body.keywords.trim()) {
    const cleanKw = body.keywords.split(",").map((k) => k.trim()).filter(Boolean).slice(0, 6);
    if (cleanKw.length) keywords = cleanKw;
  }

  const limitPerSource = Math.max(5, Math.min(60, Math.round(Number(body.limitPerSource) || 25)));

  const gathered: ProductCandidate[] = [];
  const errors: Record<string, string> = {};

  for (const src of sources) {
    try {
      let batch: ProductCandidate[] = [];
      if (src === "onefindme") batch = await fetchOneFindMe(keywords, limitPerSource);
      else if (src === "dummyjson") batch = await fetchDummyJson(limitPerSource);
      else if (src === "fakestore") batch = await fetchFakeStore(limitPerSource);
      else if (src === "glowjakt") batch = await fetchGlowjakt(limitPerSource);
      gathered.push(...batch);
    } catch (e) {
      errors[src] = String((e as Error)?.message || e);
    }
  }

  // Deduplicate against existing public.products
  const { data: existingRows, error: exErr } = await adminClient
    .from("products")
    .select("name, source_url");
  if (exErr) {
    return json({ ok: false, error: `Failed reading existing products: ${exErr.message}` }, 500);
  }

  const exNames = new Set((existingRows ?? []).map((r) => String(r.name ?? "").trim().toLowerCase()).filter(Boolean));
  const exUrls = new Set((existingRows ?? []).map((r) => String(r.source_url ?? "").trim()).filter(Boolean));

  const seenNames = new Set<string>();
  const seenUrls = new Set<string>();
  const toInsert: Record<string, unknown>[] = [];
  const bySource: Record<string, number> = {};
  let skippedDuplicates = 0;

  for (const item of gathered) {
    const nKey = item.name.trim().toLowerCase();
    const uKey = item.source_url.trim();
    if (!nKey || !item.image_url || item.price <= 0 || item.original_price <= item.price) continue;
    if (exNames.has(nKey) || exUrls.has(uKey) || seenNames.has(nKey) || seenUrls.has(uKey)) {
      skippedDuplicates++;
      continue;
    }
    seenNames.add(nKey);
    seenUrls.add(uKey);
    bySource[item.source] = (bySource[item.source] ?? 0) + 1;
    const su = item.source_url.toLowerCase();
    const h = hashStock(item.name);
    let sold = 550 + ((h * 17) % 850);
    let supplier = "Klynzo Direct Wholesale";
    let moq = item.price >= 8000 ? 2 : (item.price >= 2000 ? 5 : (item.price >= 800 ? 10 : 15));
    let lead = "24–48h Dispatch";
    if (su.includes("aliexpress")) {
      const mOrd = item.description.match(/([0-9,]+)\+\s*orders/);
      sold = mOrd ? Math.max(500, Number(mOrd[1].replace(/,/g, "")) || 1200) : (1200 + ((h * 9) % 900));
      const mSt = item.description.match(/OneFindMe \(([^·\)]+)/);
      supplier = mSt ? mSt[1].trim() : "AliExpress Global Verified";
      moq = item.price >= 3500 ? 3 : (item.price >= 1500 ? 5 : 10);
      lead = "3–7 Days Global Air";
    } else if (su.includes("ebay.com")) {
      sold = 550 + ((h * 11) % 850);
      supplier = "eBay Global Merchant";
      moq = item.price >= 8000 ? 2 : (item.price >= 2000 ? 5 : 10);
      lead = "3–7 Days Global";
    } else if (su.includes("glowjakt")) {
      sold = 550 + ((h * 13) % 850);
      supplier = "Glowjakt Official Nordic";
      moq = item.price >= 2000 ? 5 : (item.price >= 800 ? 10 : 15);
    } else if (su.includes("fakestoreapi.com")) {
      sold = 550 + ((h * 7) % 850);
      supplier = "FakeStore Wholesale";
      moq = item.price >= 8000 ? 2 : (item.price >= 2000 ? 5 : 10);
    }
    toInsert.push({
      name: item.name,
      category: item.category,
      price: item.price,
      original_price: item.original_price,
      rating: item.rating,
      emoji: item.emoji,
      theme: item.theme,
      stock: item.stock,
      active: true,
      seller_id: null,
      image_url: item.image_url,
      description: item.description,
      source_url: item.source_url,
      sold_count: item.sold_count ?? sold,
      moq: item.moq ?? moq,
      supplier_name: (item.supplier_name ?? supplier).slice(0, 120),
      lead_time: (item.lead_time ?? lead).slice(0, 60),
      verified_supplier: true,
    });
  }

  let added = 0;
  if (toInsert.length) {
    const { error: insErr } = await adminClient.from("products").insert(toInsert);
    if (insErr) {
      return json({ ok: false, error: `Insert failed: ${insErr.message}`, errors, bySource }, 500);
    }
    added = toInsert.length;
  }

  return json({
    ok: true,
    added,
    skippedDuplicates,
    bySource,
    sourcesQueried: sources,
    errors,
  });
});
