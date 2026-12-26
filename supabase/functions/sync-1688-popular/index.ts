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

const DEFAULT_KEYWORDS = [
  "smart watch",
  "wireless earbuds",
  "thermal printer",
  "fast charger",
  "desk lamp",
  "sunglasses",
];

type FeedType = "bestseller" | "viral" | "recent";
type Provider = "tmapi" | "apify" | "rapidapi";

interface SyncItem {
  offer_id: string;
  feed_type: FeedType;
  title: string;
  image_url: string | null;
  price_cny: number | null;
  moq: number;
  url: string;
  listed_at: string;
  fetched_at: string;
}

const cleanHttpsUrl = (raw: unknown, allowedHostRe: RegExp): string | null => {
  if (!raw || typeof raw !== "string") return null;
  let u = raw.trim();
  if (u.startsWith("//")) u = "https:" + u;
  if (u.startsWith("http://")) u = "https://" + u.slice(7);
  try {
    const parsed = new URL(u);
    if (parsed.protocol !== "https:") return null;
    if (!allowedHostRe.test(parsed.hostname)) return null;
    return parsed.href;
  } catch {
    return null;
  }
};

const extractOfferId = (item: Record<string, unknown>, fallbackUrl?: string): string | null => {
  for (const k of ["offer_id", "offerId", "item_id", "itemId", "id", "num_iid"]) {
    const v = item[k];
    if (v != null) {
      const m = String(v).match(/\d{6,}/);
      if (m) return m[0];
    }
  }
  if (fallbackUrl) {
    const m = fallbackUrl.match(/offer\/(\d{6,})\.html/i) || fallbackUrl.match(/[?&]offerId=(\d{6,})/i);
    if (m) return m[1];
  }
  return null;
};

const parsePriceCny = (raw: unknown): number | null => {
  if (raw == null) return null;
  if (typeof raw === "number" && Number.isFinite(raw) && raw > 0) return Number(raw.toFixed(2));
  if (typeof raw === "object") {
    const o = raw as Record<string, unknown>;
    return parsePriceCny(o.price ?? o.sale_price ?? o.origin_price ?? o.min_price ?? o.low);
  }
  const m = String(raw).replace(/,/g, "").match(/(\d+(?:\.\d+)?)/);
  if (!m) return null;
  const n = Number(m[1]);
  return Number.isFinite(n) && n > 0 ? Number(n.toFixed(2)) : null;
};

const parseMoq = (raw: unknown): number => {
  if (typeof raw === "number" && Number.isFinite(raw) && raw >= 1) return Math.min(9999, Math.round(raw));
  const m = String(raw ?? "").match(/(\d+)/);
  const n = m ? Number(m[1]) : 1;
  return Number.isFinite(n) && n >= 1 ? Math.min(9999, Math.round(n)) : 1;
};

function normalizeItems(rawList: unknown[], feedType: FeedType, nowIso: string): SyncItem[] {
  const out: SyncItem[] = [];
  const seen = new Set<string>();
  for (const entry of rawList) {
    if (!entry || typeof entry !== "object") continue;
    const item = entry as Record<string, unknown>;
    const rawUrl = String(item.product_url ?? item.detail_url ?? item.url ?? item.offerUrl ?? "");
    const offerId = extractOfferId(item, rawUrl);
    if (!offerId || seen.has(offerId)) continue;
    const url = cleanHttpsUrl(rawUrl, /(^|\.)1688\.com$/i) || `https://detail.1688.com/offer/${offerId}.html`;
    const title = String(item.title ?? item.titleEn ?? item.title_en ?? item.subject ?? item.name ?? "").trim();
    if (!title) continue;
    const imgRaw = item.img ?? item.image_url ?? item.imageUrl ?? item.image ?? item.main_image ?? item.pic_url ?? null;
    const imageUrl = cleanHttpsUrl(imgRaw, /(^|\.)(alicdn\.com|1688\.com)$/i);
    const priceCny = parsePriceCny(item.price_cny ?? item.priceCny ?? item.price ?? item.price_info ?? item.minPrice);
    if (!priceCny || priceCny <= 0) continue;
    const moq = parseMoq(item.moq ?? item.minOrder ?? item.min_order ?? item.quantity_begin ?? item.quantityBegin ?? 1);
    seen.add(offerId);
    out.push({
      offer_id: offerId,
      feed_type: feedType,
      title: title.slice(0, 220),
      image_url: imageUrl,
      price_cny: priceCny,
      moq,
      url,
      listed_at: nowIso,
      fetched_at: nowIso,
    });
  }
  return out;
}

async function fetchFromTmapi(token: string, keyword: string, feedType: FeedType, limit: number): Promise<unknown[]> {
  const sort = feedType === "bestseller" ? "sales" : feedType === "recent" ? "new" : "default";
  const pageSize = Math.max(5, Math.min(20, limit));
  const urls = [
    `https://api.tmapi.top/1688/global/search/items?apiToken=${encodeURIComponent(token)}&keyword=${encodeURIComponent(keyword)}&sort=${sort}&page=1&page_size=${pageSize}&language=en`,
    `https://api.tmapi.top/1688/search/items?apiToken=${encodeURIComponent(token)}&keyword=${encodeURIComponent(keyword)}&sort=${sort}&page=1&page_size=${pageSize}`,
  ];
  let lastErr = "TMAPI request failed";
  for (const u of urls) {
    try {
      const r = await fetch(u, { headers: { "Accept": "application/json" } });
      if (!r.ok) {
        lastErr = `TMAPI HTTP ${r.status}`;
        continue;
      }
      const data = await r.json();
      const items = data?.data?.items ?? data?.items ?? data?.data?.result ?? [];
      if (Array.isArray(items) && items.length) return items;
      if (data?.msg) lastErr = String(data.msg);
    } catch (e) {
      lastErr = String((e as Error)?.message || e);
    }
  }
  throw new Error(lastErr);
}

async function fetchFromApify(token: string, keyword: string, feedType: FeedType, limit: number): Promise<unknown[]> {
  const maxItems = Math.max(5, Math.min(40, limit));
  const url = `https://api.apify.com/v2/acts/factorylens_data~1688-product-search/run-sync-get-dataset-items?token=${encodeURIComponent(token)}`;
  const r = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      keyword,
      maxItems,
      sortBy: feedType === "bestseller" ? "sales" : "default",
      language: "en",
    }),
  });
  if (!r.ok) {
    const body = await r.text();
    throw new Error(`Apify 1688 HTTP ${r.status}: ${body.slice(0, 180)}`);
  }
  const data = await r.json();
  return Array.isArray(data) ? data : (data?.items ?? []);
}

async function fetchFromRapidApi(
  key: string,
  host: string,
  keyword: string,
  feedType: FeedType,
  limit: number,
): Promise<unknown[]> {
  const sort = feedType === "bestseller" ? "sales" : "default";
  const safeHost = host.trim() || "otapi-1688.p.rapidapi.com";
  const url = `https://${safeHost}/item_search?q=${encodeURIComponent(keyword)}&sort=${sort}&page=1&page_size=${Math.max(5, Math.min(20, limit))}`;
  const r = await fetch(url, {
    headers: {
      "X-RapidAPI-Key": key,
      "X-RapidAPI-Host": safeHost,
      "Accept": "application/json",
    },
  });
  if (!r.ok) {
    throw new Error(`RapidAPI 1688 HTTP ${r.status}`);
  }
  const data = await r.json();
  const items = data?.result?.items ?? data?.items ?? data?.data?.items ?? data?.data ?? [];
  return Array.isArray(items) ? items : [];
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });
  if (req.method !== "POST") return json({ ok: false, error: "Method not allowed" }, 405);

  const supabaseUrl = Deno.env.get("SUPABASE_URL") ?? "";
  const serviceKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
  const syncSecret = Deno.env.get("SYNC_1688_SECRET") ?? "";
  if (!supabaseUrl || !serviceKey) {
    return json({ ok: false, error: "Supabase runtime environment missing" }, 500);
  }

  const adminClient = createClient(supabaseUrl, serviceKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  // Authorize via x-sync-secret OR valid Supabase Admin Bearer JWT
  const givenSecret = req.headers.get("x-sync-secret") ?? "";
  let authorized = Boolean(syncSecret && givenSecret && givenSecret === syncSecret);

  if (!authorized) {
    const authHeader = req.headers.get("Authorization") ?? "";
    const jwt = authHeader.replace(/^Bearer\s+/i, "").trim();
    if (!jwt) return json({ ok: false, error: "Unauthorized: Admin login required" }, 401);
    const { data: userData, error: userErr } = await adminClient.auth.getUser(jwt);
    if (userErr || !userData?.user) {
      return json({ ok: false, error: "Unauthorized: Invalid session token" }, 401);
    }
    const role = userData.user.app_metadata?.role;
    if (role !== "admin") {
      return json({ ok: false, error: "Forbidden: Admin access required for 1688 sync" }, 403);
    }
    authorized = true;
  }

  let body: Record<string, unknown> = {};
  try {
    body = await req.json();
  } catch {
    body = {};
  }

  const reqProvider = String(body.provider ?? "auto").toLowerCase();
  const reqKey = String(body.apiKey ?? "").trim();
  const rapidHost = String(body.rapidHost ?? Deno.env.get("RAPIDAPI_1688_HOST") ?? "otapi-1688.p.rapidapi.com").trim();
  const rawFeed = String(body.feedType ?? "bestseller").toLowerCase();
  const feedType: FeedType = rawFeed === "viral" || rawFeed === "recent" ? rawFeed : "bestseller";
  const limit = Math.max(5, Math.min(40, Number(body.limit) || 12));
  const alsoPublishToMarket = Boolean(body.alsoPublishToMarket);

  let keywords = DEFAULT_KEYWORDS.slice(0, 3);
  if (Array.isArray(body.keywords)) {
    const cleanKw = body.keywords.map((k) => String(k || "").trim()).filter(Boolean).slice(0, 5);
    if (cleanKw.length) keywords = cleanKw;
  } else if (typeof body.keywords === "string" && body.keywords.trim()) {
    const cleanKw = body.keywords.split(",").map((k) => k.trim()).filter(Boolean).slice(0, 5);
    if (cleanKw.length) keywords = cleanKw;
  }

  // Pick provider + token
  const envTmapi = Deno.env.get("TMAPI_1688_TOKEN") ?? "";
  const envApify = Deno.env.get("APIFY_1688_TOKEN") ?? "";
  const envRapid = Deno.env.get("RAPIDAPI_1688_KEY") ?? "";

  let chosenProvider: Provider | null = null;
  let token = "";

  if (reqProvider === "tmapi" && (reqKey || envTmapi)) {
    chosenProvider = "tmapi";
    token = reqKey || envTmapi;
  } else if (reqProvider === "apify" && (reqKey || envApify)) {
    chosenProvider = "apify";
    token = reqKey || envApify;
  } else if (reqProvider === "rapidapi" && (reqKey || envRapid)) {
    chosenProvider = "rapidapi";
    token = reqKey || envRapid;
  } else if (reqProvider === "auto") {
    if (envTmapi) {
      chosenProvider = "tmapi";
      token = envTmapi;
    } else if (envApify) {
      chosenProvider = "apify";
      token = envApify;
    } else if (envRapid) {
      chosenProvider = "rapidapi";
      token = envRapid;
    }
  }

  if (!chosenProvider || !token) {
    return json({
      ok: false,
      needsApiKey: true,
      message: "No 1688 API key configured yet. Paste a TMAPI, Apify 1688 ($5 free/mo), or RapidAPI 1688 key in the ERP form — or set TMAPI_1688_TOKEN / APIFY_1688_TOKEN / RAPIDAPI_1688_KEY as a Supabase or GitHub Secret.",
      providers: [
        { id: "apify", name: "Apify 1688 ($5/mo Free Credit)", url: "https://apify.com/factorylens_data/1688-product-search/api", secret: "APIFY_1688_TOKEN" },
        { id: "tmapi", name: "TMAPI 1688 Global Search", url: "https://tmapi.top/", secret: "TMAPI_1688_TOKEN" },
        { id: "rapidapi", name: "RapidAPI OTAPI 1688", url: "https://rapidapi.com/open-trade-commerce-open-trade-commerce-default/api/otapi-1688", secret: "RAPIDAPI_1688_KEY" },
      ],
    });
  }

  const nowIso = new Date().toISOString();
  const collected: unknown[] = [];
  const errors: string[] = [];

  for (const kw of keywords) {
    try {
      let batch: unknown[] = [];
      if (chosenProvider === "tmapi") batch = await fetchFromTmapi(token, kw, feedType, limit);
      else if (chosenProvider === "apify") batch = await fetchFromApify(token, kw, feedType, limit);
      else batch = await fetchFromRapidApi(token, rapidHost, kw, feedType, limit);
      collected.push(...batch);
    } catch (e) {
      errors.push(`${kw}: ${String((e as Error)?.message || e)}`);
    }
  }

  const normalized = normalizeItems(collected, feedType, nowIso);
  if (!normalized.length) {
    return json({
      ok: false,
      provider: chosenProvider,
      synced: 0,
      message: errors.length
        ? `Provider ${chosenProvider} returned no valid 1688 products. Errors: ${errors.join(" | ")}`
        : `Provider ${chosenProvider} returned 0 matching 1688 listings.`,
      errors,
    });
  }

  const { error: upsertErr } = await adminClient
    .from("products_1688")
    .upsert(normalized, { onConflict: "offer_id,feed_type" });

  if (upsertErr) {
    return json({ ok: false, error: upsertErr.message, provider: chosenProvider }, 500);
  }

  let marketPublished = 0;
  if (alsoPublishToMarket) {
    const { data: exRows } = await adminClient.from("products").select("source_url,name");
    const exUrls = new Set((exRows ?? []).map((r) => String(r.source_url ?? "").trim()));
    const exNames = new Set((exRows ?? []).map((r) => String(r.name ?? "").trim().toLowerCase()));
    const toInsert = normalized
      .filter((r) => !exUrls.has(r.url) && !exNames.has(r.title.toLowerCase()) && r.price_cny)
      .slice(0, 25)
      .map((r) => {
        const price = Math.max(250, Math.round((r.price_cny ?? 1) * 17 * 1.35 / 10) * 10);
        return {
          name: r.title,
          category: "China Wholesale",
          price,
          original_price: Math.round(price * 1.2 / 10) * 10,
          rating: 4.7,
          emoji: "📦",
          theme: "--t1",
          stock: 50,
          active: true,
          seller_id: null,
          image_url: r.image_url,
          description: `1688 popular wholesale item (MOQ ${r.moq}). Source price ¥${r.price_cny}. Verify final landed cost before ordering.`,
          source_url: r.url,
        };
      });
    if (toInsert.length) {
      const { error: prodErr } = await adminClient.from("products").insert(toInsert);
      if (!prodErr) marketPublished = toInsert.length;
    }
  }

  return json({
    ok: true,
    provider: chosenProvider,
    feedType,
    keywords,
    synced: normalized.length,
    marketPublished,
    errors,
    sample: normalized.slice(0, 5),
  });
});
