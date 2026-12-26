"""Klynzo 1688 Popular Products Scheduled Auto-Sync Runner.

Supports 3 real 1688 product API providers (auto-detects whichever secret is set):
  1. TMAPI_1688_TOKEN     -> https://api.tmapi.top/1688/global/search/items
  2. APIFY_1688_TOKEN     -> Apify factorylens_data~1688-product-search ($5/mo free credit)
  3. RAPIDAPI_1688_KEY    -> RapidAPI OTAPI 1688 (optional RAPIDAPI_1688_HOST)

Upserts validated records cleanly into Supabase `public.products_1688` using
SUPABASE_ACCESS_TOKEN (Management API) or SUPABASE_SERVICE_ROLE_KEY (REST API).
Exits cleanly with code 0 and setup instructions if no 1688 API key is configured yet.
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

PROJECT_REF = "qratwfobqkbdwkyvbxol"
SUPABASE_URL = f"https://{PROJECT_REF}.supabase.co"

DEFAULT_KEYWORDS = [
    "smart watch",
    "wireless earbuds",
    "thermal printer",
    "fast charger",
    "desk lamp",
    "sunglasses",
]


def sql_str(v):
    if v is None:
        return "NULL"
    return "'" + str(v).replace("'", "''") + "'"


def clean_https_url(raw, host_re):
    if not raw or not isinstance(raw, str):
        return None
    u = raw.strip()
    if u.startswith("//"):
        u = "https:" + u
    elif u.startswith("http://"):
        u = "https://" + u[7:]
    try:
        parsed = urllib.parse.urlparse(u)
        if parsed.scheme != "https":
            return None
        if not re.search(host_re, parsed.hostname or "", re.I):
            return None
        return u
    except Exception:
        return None


def extract_offer_id(item, fallback_url=""):
    for k in ("offer_id", "offerId", "item_id", "itemId", "id", "num_iid"):
        v = item.get(k)
        if v is not None:
            m = re.search(r"\d{6,}", str(v))
            if m:
                return m.group(0)
    if fallback_url:
        m = re.search(r"offer/(\d{6,})\.html", fallback_url, re.I) or re.search(r"[?&]offerId=(\d{6,})", fallback_url, re.I)
        if m:
            return m.group(1)
    return None


def parse_price_cny(raw):
    if raw is None:
        return None
    if isinstance(raw, (int, float)) and raw > 0:
        return round(float(raw), 2)
    if isinstance(raw, dict):
        return parse_price_cny(raw.get("price") or raw.get("sale_price") or raw.get("origin_price") or raw.get("min_price"))
    m = re.search(r"(\d+(?:\.\d+)?)", str(raw).replace(",", ""))
    if not m:
        return None
    val = float(m.group(1))
    return round(val, 2) if val > 0 else None


def parse_moq(raw):
    if isinstance(raw, (int, float)) and raw >= 1:
        return max(1, min(9999, int(round(raw))))
    m = re.search(r"(\d+)", str(raw or ""))
    return max(1, min(9999, int(m.group(1)))) if m else 1


def normalize_items(raw_list, feed_type, now_iso):
    out = []
    seen = set()
    for item in raw_list:
        if not isinstance(item, dict):
            continue
        raw_url = str(item.get("product_url") or item.get("detail_url") or item.get("url") or item.get("offerUrl") or "")
        offer_id = extract_offer_id(item, raw_url)
        if not offer_id or offer_id in seen:
            continue
        url = clean_https_url(raw_url, r"(^|\.)1688\.com$") or f"https://detail.1688.com/offer/{offer_id}.html"
        title = str(item.get("title") or item.get("titleEn") or item.get("title_en") or item.get("subject") or item.get("name") or "").strip()
        if not title:
            continue
        img_raw = item.get("img") or item.get("image_url") or item.get("imageUrl") or item.get("image") or item.get("main_image") or item.get("pic_url")
        image_url = clean_https_url(img_raw, r"(^|\.)(alicdn\.com|1688\.com)$")
        price_cny = parse_price_cny(item.get("price_cny") or item.get("priceCny") or item.get("price") or item.get("price_info") or item.get("minPrice"))
        if not price_cny:
            continue
        moq = parse_moq(item.get("moq") or item.get("minOrder") or item.get("min_order") or item.get("quantity_begin") or 1)
        seen.add(offer_id)
        out.append({
            "offer_id": offer_id,
            "feed_type": feed_type,
            "title": title[:220],
            "image_url": image_url,
            "price_cny": price_cny,
            "moq": moq,
            "url": url,
            "listed_at": now_iso,
            "fetched_at": now_iso,
        })
    return out


def http_json(url, method="GET", headers=None, payload=None, timeout=30):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    hdrs = {"User-Agent": "Klynzo1688Sync/1.0", "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_tmapi(token, keyword, feed_type, limit):
    sort = "sales" if feed_type == "bestseller" else ("new" if feed_type == "recent" else "default")
    q = urllib.parse.urlencode({"apiToken": token, "keyword": keyword, "sort": sort, "page": 1, "page_size": limit, "language": "en"})
    for base in ("https://api.tmapi.top/1688/global/search/items", "https://api.tmapi.top/1688/search/items"):
        try:
            data = http_json(f"{base}?{q}")
            items = (data.get("data") or {}).get("items") or data.get("items") or []
            if isinstance(items, list) and items:
                return items
        except Exception as exc:
            print(f"[1688 TMAPI] {base} warning: {exc}")
    return []


def fetch_apify(token, keyword, feed_type, limit):
    url = f"https://api.apify.com/v2/acts/factorylens_data~1688-product-search/run-sync-get-dataset-items?token={urllib.parse.quote(token)}"
    data = http_json(
        url,
        method="POST",
        headers={"Content-Type": "application/json"},
        payload={"keyword": keyword, "maxItems": limit, "sortBy": "sales" if feed_type == "bestseller" else "default", "language": "en"},
        timeout=90,
    )
    return data if isinstance(data, list) else (data.get("items") or [])


def fetch_rapidapi(key, host, keyword, feed_type, limit):
    sort = "sales" if feed_type == "bestseller" else "default"
    q = urllib.parse.urlencode({"q": keyword, "sort": sort, "page": 1, "page_size": limit})
    url = f"https://{host}/item_search?{q}"
    data = http_json(url, headers={"X-RapidAPI-Key": key, "X-RapidAPI-Host": host})
    items = (data.get("result") or {}).get("items") or data.get("items") or (data.get("data") or {}).get("items") or []
    return items if isinstance(items, list) else []


def upsert_supabase(rows):
    pat = os.environ.get("SUPABASE_ACCESS_TOKEN", "").strip()
    srk = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if pat:
        vals = []
        for r in rows:
            vals.append(
                f"({sql_str(r['offer_id'])}, {sql_str(r['feed_type'])}, {sql_str(r['title'])}, "
                f"{sql_str(r['image_url'])}, {r['price_cny']}, {r['moq']}, {sql_str(r['url'])}, "
                f"{sql_str(r['listed_at'])}, {sql_str(r['fetched_at'])})"
            )
        sql = (
            "INSERT INTO public.products_1688 (offer_id, feed_type, title, image_url, price_cny, moq, url, listed_at, fetched_at) "
            "VALUES\n" + ",\n".join(vals) + "\n"
            "ON CONFLICT (offer_id, feed_type) DO UPDATE SET "
            "title = EXCLUDED.title, image_url = COALESCE(EXCLUDED.image_url, public.products_1688.image_url), "
            "price_cny = EXCLUDED.price_cny, moq = EXCLUDED.moq, url = EXCLUDED.url, fetched_at = EXCLUDED.fetched_at;"
        )
        http_json(
            f"https://api.supabase.com/v1/projects/{PROJECT_REF}/database/query",
            method="POST",
            headers={"Authorization": f"Bearer {pat}", "Content-Type": "application/json"},
            payload={"query": sql},
        )
        return "management-api"
    if srk:
        http_json(
            f"{SUPABASE_URL}/rest/v1/products_1688?on_conflict=offer_id,feed_type",
            method="POST",
            headers={
                "apikey": srk,
                "Authorization": f"Bearer {srk}",
                "Content-Type": "application/json",
                "Prefer": "resolution=merge-duplicates",
            },
            payload=rows,
        )
        return "rest-api"
    raise RuntimeError("Missing SUPABASE_ACCESS_TOKEN or SUPABASE_SERVICE_ROLE_KEY")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--keywords", default=os.environ.get("SYNC_1688_KEYWORDS", ""))
    ap.add_argument("--feed-type", default=os.environ.get("SYNC_1688_FEED_TYPE", "bestseller"))
    ap.add_argument("--limit", type=int, default=12)
    args = ap.parse_args()

    tmapi_tok = os.environ.get("TMAPI_1688_TOKEN", "").strip()
    apify_tok = os.environ.get("APIFY_1688_TOKEN", "").strip()
    rapid_key = os.environ.get("RAPIDAPI_1688_KEY", "").strip()
    rapid_host = os.environ.get("RAPIDAPI_1688_HOST", "otapi-1688.p.rapidapi.com").strip() or "otapi-1688.p.rapidapi.com"

    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()] or DEFAULT_KEYWORDS[:4]
    feed_type = args.feed_type if args.feed_type in ("bestseller", "viral", "recent") else "bestseller"

    if tmapi_tok:
        provider = "tmapi"
    elif apify_tok:
        provider = "apify"
    elif rapid_key:
        provider = "rapidapi"
    else:
        provider = None

    if args.dry_run:
        print(f"[1688 SYNC DRY-RUN] OK | provider={provider or 'none-configured'} | feed_type={feed_type} | keywords={keywords}")
        return

    if not provider:
        print("[1688 SYNC] No 1688 API secret configured yet (skipping cleanly).")
        print("Set ONE of these GitHub/Supabase Secrets to enable automatic 12-hour 1688 popular product sync:")
        print("  - APIFY_1688_TOKEN   (Recommended: $5/mo free credit on apify.com)")
        print("  - TMAPI_1688_TOKEN   (tmapi.top)")
        print("  - RAPIDAPI_1688_KEY  (RapidAPI OTAPI 1688)")
        return

    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    raw = []
    for kw in keywords:
        try:
            if provider == "tmapi":
                batch = fetch_tmapi(tmapi_tok, kw, feed_type, args.limit)
            elif provider == "apify":
                batch = fetch_apify(apify_tok, kw, feed_type, args.limit)
            else:
                batch = fetch_rapidapi(rapid_key, rapid_host, kw, feed_type, args.limit)
            print(f"[1688 SYNC] {provider} '{kw}' -> {len(batch)} raw items")
            raw.extend(batch)
        except Exception as exc:
            print(f"[1688 SYNC] Warning for '{kw}': {exc}")

    rows = normalize_items(raw, feed_type, now_iso)
    if not rows:
        print("[1688 SYNC] No valid 1688 items normalized.")
        return

    mode = upsert_supabase(rows)
    print(f"[1688 SYNC] SUCCESS: upserted {len(rows)} popular 1688 products ({feed_type}) via {mode}!")


if __name__ == "__main__":
    main()
