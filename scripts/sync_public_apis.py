#!/usr/bin/env python3
"""Sync popular products from 4 free zero-API-key GitHub public-apis sources into Klynzo Supabase:
  1. OneFindMe MCP (AliExpress & eBay live search)
  2. DummyJSON (https://dummyjson.com/products?limit=200)
  3. FakeStoreAPI (https://fakestoreapi.com/products)
  4. Glowjakt Beauty (https://api.glowjakt.fi/api/products?size=30&sort=popular)

Every candidate image_url is verified HTTP 200 in parallel before insertion.
Deduplicates against live public.products by lowercased name and source_url.
Writes using SUPABASE_ACCESS_TOKEN (Management API) or SUPABASE_SERVICE_ROLE_KEY (REST).
Exits 0 cleanly if no Supabase write secret is set in the environment.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

PROJECT_REF = os.environ.get("SUPABASE_PROJECT_REF", "qratwfobqkbdwkyvbxol").strip() or "qratwfobqkbdwkyvbxol"
SUPABASE_URL = os.environ.get("SUPABASE_URL", f"https://{PROJECT_REF}.supabase.co").rstrip("/")

DEFAULT_SOURCES = ["onefindme", "fakestore", "glowjakt", "dummyjson"]
DEFAULT_KEYWORDS = [
    "smart watch",
    "wireless earbuds",
    "thermal printer",
    "led desk lamp",
    "mens sneakers",
    "leather backpack",
    "power bank",
    "bluetooth speaker",
]
THEMES = ["--t1", "--t2", "--t3", "--t4", "--t5", "--t6"]
UA = "Mozilla/5.0 (compatible; KlynzoSyncBot/1.0)"


def clean_https_url(raw: object) -> str | None:
    if not raw or not isinstance(raw, str):
        return None
    u = raw.strip()
    if u.startswith("//"):
        u = "https:" + u
    if u.startswith("http://"):
        u = "https://" + u[7:]
    try:
        p = urllib.parse.urlparse(u)
        if p.scheme != "https" or not p.netloc:
            return None
        return u
    except Exception:
        return None


def round10(val: float) -> int:
    return int(round(val / 10.0) * 10)


def clamp_rating(raw: object, fallback: float = 4.6) -> float:
    try:
        n = float(raw)  # type: ignore[arg-type]
    except Exception:
        return fallback
    if n <= 0:
        return fallback
    return round(max(4.3, min(4.9, n)), 1)


def hash_stock(key: str) -> int:
    h = 0
    for ch in key:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return 25 + (h % 96)


def infer_category(text: str) -> str:
    s = text.lower()
    if re.search(r"(baby|stroller|diaper|infant|toddler|kids\s?toy|montessori|kids\s?smart\s?watch|bottle\s?warmer|balance\s?bike|drawing\s?tablet|rc\s?stunt)", s):
        return "Baby & Kids"
    if re.search(r"(pet\s|dog\s|cat\s|collar|leash|litter|scratcher|pet\s?bed|pet\s?feeder|water\s?fountain|grooming\s?clipper|grooming\s?vacuum|dog\s?harness)", s):
        return "Pet supplies"
    if re.search(r"(car\s?charger|car\s?mount|tire\s?inflator|car\s?vacuum|car\s?seat|motorcycle|helmet\s?bluetooth|jump\s?starter|obd2|windshield)", s):
        return "Automotive"
    if re.search(r"(office\s?chair|laptop\s?stand|ergonomic\s?mouse|label\s?printer|desk\s?organizer|cable\s?organizer|document\s?scanner|docking\s?station|standing\s?desk|barcode\s?scanner|receipt\s?printer|presentation\s?clicker|mechanical\s?numpad|notebook|stapler|whiteboard|desk\s?mat)", s):
        return "Office & Business"
    if re.search(r"(drone|quadcopter|fpv|gimbal|uav|smart\s?watch|smart\s?ring|earbud|headphone|printer|phone|laptop|tablet|charger|cable|power\s?bank|power\s?station|speaker|camera|dash\s?cam|projector|shaver|trimmer|usb|keyboard|mouse|bluetooth|ssd|monitor|wifi|router|microphone)", s):
        return "Electronics"
    if re.search(r"(women|handbag|tote|clutch|heel|blouse|skirt|scarf|earring|pendant|abaya|kurti|crossbody|sling\s?bag|sneaker|shoe|shirt|jacket|dress|hoodie|backpack|bag|wallet|sunglass|jean|t-shirt|clothing|fashion|jewelry|jewellery|ring|bracelet|necklace|wristwatch|quartz\s?watch|watch\s?strap|blazer|cardigan|trench|boots|oxford|belt|leggings|duffle)", s):
        return "Fashion"
    if re.search(r"(gadget|electronics|watch)", s):
        return "Electronics"
    if re.search(r"(lamp|chair|table|sofa|pillow|curtain|bed|decor|clock|organizer|storage|mirror|rug|shelf|shelves|furniture|blanket|vase|soap\s?dispenser|door\s?lock|cabinet\s?light)", s):
        return "Home & Living"
    if re.search(r"(espresso|coffee|blender|humidifier|purifier|steamer|kettle|toaster|iron|fan|heater|vacuum|air\s?fryer|microwave|kitchen|cooker|pan|pot|knife|milk\s?frother|cooktop)", s):
        return "Home appliances"
    if re.search(r"(serum|cream|moisturiz|cleanser|lipstick|mascara|perfume|fragrance|skin|beauty|hair|shampoo|makeup|spf|sunscreen|retinol|niacinamide)", s):
        return "Beauty & Health"
    if re.search(r"(lantern|camping|tent|trekking|bike\s?pump|jump\s?rope|yoga|bottle|flask|treadmill|dumbbell|gloves|fitness|sport|football|cricket|tennis|cycling|bike|gym|running|fishing|golf|resistance\s?band|hiking)", s):
        return "Sports & Outdoors"
    return "Electronics"


def map_dummy_category(cat: str) -> str:
    c = cat.lower()
    if c == "groceries":
        return "Groceries"
    if c in ("vehicle", "motorcycle"):
        return "Automotive"
    if c in ("smartphones", "laptops", "tablets", "mobile-accessories"):
        return "Electronics"
    if c in (
        "mens-shirts", "mens-shoes", "mens-watches",
        "womens-dresses", "womens-bags", "womens-shoes",
        "womens-watches", "womens-jewellery", "tops", "sunglasses",
    ):
        return "Fashion"
    if c in ("beauty", "fragrances", "skin-care"):
        return "Beauty & Health"
    if c in ("furniture", "home-decoration"):
        return "Home & Living"
    if c == "kitchen-accessories":
        return "Home appliances"
    if c == "sports-accessories":
        return "Sports & Outdoors"
    return "Electronics"


def curl_json(url: str, method: str = "GET", headers: dict[str, str] | None = None, body: str | None = None, timeout: int = 25) -> object:
    cmd = ["curl", "-sSL", "--max-time", str(timeout), "-A", UA]
    if method != "GET":
        cmd += ["-X", method]
    for k, v in (headers or {}).items():
        cmd += ["-H", f"{k}: {v}"]
    if body is not None:
        cmd += ["-d", body]
    cmd.append(url)
    out = subprocess.check_output(cmd, text=True, stderr=subprocess.PIPE)
    return json.loads(out)


def check_image_ok(url: str) -> bool:
    for attempt in range(2):
        try:
            code = subprocess.check_output(
                ["curl", "-sSL", "-I", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "8", "-A", UA, url],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
            if code == "200":
                return True
            if code == "429" and attempt == 0:
                time.sleep(0.6)
                continue
            # Some CDNs block HEAD requests; fall back to a 1-byte ranged GET
            code2 = subprocess.check_output(
                ["curl", "-sSL", "-r", "0-1024", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "10", "-A", UA, url],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
            if code2 in ("200", "206"):
                return True
            if code2 == "429" and attempt == 0:
                time.sleep(0.6)
                continue
            return False
        except Exception:
            if attempt == 0:
                time.sleep(0.6)
                continue
            return False
    return False


def fetch_onefindme(keywords: list[str], limit: int, max_per_keyword: int = 16, aliexpress_only: bool = False) -> list[dict]:
    per_kw = max(1, min(20, int(max_per_keyword)))

    def _fetch_kw(kw: str) -> tuple[str, dict]:
        payload = json.dumps({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "search_products",
                "arguments": {"query": kw, "country": "US", "language": "en", "max_results": per_kw},
            },
        })
        last_err: Exception | None = None
        for _attempt in range(2):
            try:
                data = curl_json(
                    "https://onefindme.com/mcp",
                    method="POST",
                    headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
                    body=payload,
                    timeout=35,
                )
                sc = ((data if isinstance(data, dict) else {}).get("result") or {}).get("structuredContent") or {}
                return (kw, sc)
            except Exception as e:
                last_err = e
        print(f"[SYNC WARN] OneFindMe keyword '{kw}' failed: {last_err}", file=sys.stderr)
        return (kw, {})

    out: list[dict] = []
    idx = 0
    results_by_kw: list[tuple[str, dict]] = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(_fetch_kw, kw) for kw in keywords]
        for fut in futs:
            try:
                results_by_kw.append(fut.result())
            except Exception:
                pass

    for kw, sc in results_by_kw:
        if len(out) >= limit:
            break
        for item in sc.get("results") or []:
            if len(out) >= limit:
                break
            title = str(item.get("title") or "").strip()[:140]
            imgs = item.get("images") or []
            img = clean_https_url(item.get("image") or (imgs[0] if imgs else None))
            src_url = clean_https_url(item.get("url") or item.get("product_url"))
            try:
                usd = float(item.get("price") or 0)
            except Exception:
                usd = 0.0
            if not title or not img or not src_url or usd <= 0:
                continue
            price = max(290, round10(usd * 122))
            try:
                orig_usd = float(item.get("original_price") or 0)
            except Exception:
                orig_usd = 0.0
            orig = max(price + 10, round10(orig_usd * 122) if orig_usd > usd else round10(price * 1.25))
            store = str(item.get("store") or "AliExpress Verified Store").strip()
            orders = item.get("orders")
            ord_note = f" · {int(orders):,}+ orders" if isinstance(orders, (int, float)) and orders > 0 else ""
            out.append({
                "source": "onefindme",
                "name": title,
                "category": infer_category(f"{kw} {title}"),
                "price": price,
                "original_price": orig,
                "rating": clamp_rating(item.get("rating"), 4.7),
                "emoji": "",
                "theme": THEMES[idx % len(THEMES)],
                "stock": hash_stock(f"ofm-ali-{title}"),
                "active": True,
                "seller_id": None,
                "image_url": img,
                "description": f"Global AliExpress listing via OneFindMe ({store}{ord_note}). Reference price: ${usd:.2f}.",
                "source_url": src_url,
            })
            idx += 1

        if aliexpress_only:
            continue
        for item in sc.get("ebay_results") or []:
            if len(out) >= limit:
                break
            title = str(item.get("title") or "").strip()[:140]
            img = clean_https_url(item.get("image"))
            src_url = clean_https_url(item.get("url"))
            try:
                usd = float(item.get("price") or 0)
            except Exception:
                usd = 0.0
            if not title or not img or not src_url or usd <= 0:
                continue
            price = max(290, round10(usd * 122))
            orig = max(price + 10, round10(price * 1.25))
            ships = str(item.get("ships_from") or "Global").strip()
            out.append({
                "source": "onefindme",
                "name": title,
                "category": infer_category(f"{kw} {title}"),
                "price": price,
                "original_price": orig,
                "rating": 4.6,
                "emoji": "",
                "theme": THEMES[idx % len(THEMES)],
                "stock": hash_stock(f"ofm-ebay-{title}"),
                "active": True,
                "seller_id": None,
                "image_url": img,
                "description": f"Global eBay listing via OneFindMe (ships from {ships}). Reference price: ${usd:.2f}.",
                "source_url": src_url,
            })
            idx += 1
    return out


def fetch_dummyjson(limit: int) -> list[dict]:
    data = curl_json("https://dummyjson.com/products?limit=250")
    rows = (data.get("products") if isinstance(data, dict) else []) or []
    out: list[dict] = []
    for p in rows:
        if len(out) >= limit:
            break
        cat = map_dummy_category(str(p.get("category") or ""))
        title = str(p.get("title") or "").strip()[:140]
        imgs = p.get("images") or []
        img = clean_https_url(p.get("thumbnail") or (imgs[0] if imgs else None))
        try:
            usd = float(p.get("price") or 0)
        except Exception:
            usd = 0.0
        if not title or not img or usd <= 0:
            continue
        price = max(250, round10(usd * 120))
        try:
            disc = float(p.get("discountPercentage") or 0)
        except Exception:
            disc = 0.0
        orig = round10(price / (1 - disc / 100.0)) if 2 < disc < 75 else round10(price * 1.25)
        orig = max(price + 10, orig)
        desc = str(p.get("description") or "").strip()
        out.append({
            "source": "dummyjson",
            "name": title,
            "category": cat,
            "price": price,
            "original_price": orig,
            "rating": clamp_rating(p.get("rating"), 4.6),
            "emoji": "",
            "theme": THEMES[len(out) % len(THEMES)],
            "stock": hash_stock(f"dj-{p.get('id', title)}"),
            "active": True,
            "seller_id": None,
            "image_url": img,
            "description": f"{desc[:260]} (via DummyJSON catalog)" if desc else "Imported from DummyJSON public catalog.",
            "source_url": f"https://dummyjson.com/products/{p.get('id')}",
        })
    return out


def fetch_fakestore(limit: int) -> list[dict]:
    rows = curl_json("https://fakestoreapi.com/products")
    if not isinstance(rows, list):
        return []
    out: list[dict] = []
    for p in rows:
        if len(out) >= limit:
            break
        title = str(p.get("title") or "").strip()[:140]
        img = clean_https_url(p.get("image"))
        try:
            usd = float(p.get("price") or 0)
        except Exception:
            usd = 0.0
        if not title or not img or usd <= 0:
            continue
        price = max(290, round10(usd * 120))
        orig = max(price + 10, round10(price * 1.25))
        cat = "Electronics" if str(p.get("category") or "").lower() == "electronics" else "Fashion"
        desc = str(p.get("description") or "").strip()
        rating_obj = p.get("rating") if isinstance(p.get("rating"), dict) else {}
        out.append({
            "source": "fakestore",
            "name": title,
            "category": cat,
            "price": price,
            "original_price": orig,
            "rating": clamp_rating(rating_obj.get("rate"), 4.5),
            "emoji": "",
            "theme": THEMES[len(out) % len(THEMES)],
            "stock": hash_stock(f"fs-{p.get('id', title)}"),
            "active": True,
            "seller_id": None,
            "image_url": img,
            "description": f"{desc[:260]} (via FakeStoreAPI)" if desc else "Imported from FakeStoreAPI public catalog.",
            "source_url": f"https://fakestoreapi.com/products/{p.get('id')}",
        })
    return out


def fetch_glowjakt(limit: int, pages: int = 2) -> list[dict]:
    total_pages = max(1, int(pages))

    def _fetch_pg(pg: int) -> tuple[int, list[dict]]:
        try:
            data = curl_json(f"https://api.glowjakt.fi/api/products?size=30&page={pg}&sort=popular", timeout=25)
            rows = (data.get("products") if isinstance(data, dict) else []) or []
            return (pg, rows)
        except Exception as e:
            print(f"[SYNC WARN] Glowjakt page {pg} failed: {e}", file=sys.stderr)
            return (pg, [])

    pages_data: list[tuple[int, list[dict]]] = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(_fetch_pg, pg) for pg in range(1, total_pages + 1)]
        for fut in futs:
            try:
                pages_data.append(fut.result())
            except Exception:
                pass
    pages_data.sort(key=lambda x: x[0])

    out: list[dict] = []
    for _pg, rows in pages_data:
        if len(out) >= limit:
            break
        for p in rows:
            if len(out) >= limit:
                break
            if p.get("in_stock") is False:
                continue
            title = str(p.get("name") or "").strip()[:140]
            img = clean_https_url(p.get("image_url"))
            try:
                eur = float(p.get("price") or 0)
            except Exception:
                eur = 0.0
            if not title or not img or eur <= 0:
                continue
            price = max(350, round10(eur * 130))
            try:
                orig_eur = float(p.get("original_price") or 0)
            except Exception:
                orig_eur = 0.0
            orig = max(price + 10, round10(orig_eur * 130) if orig_eur > eur else round10(price * 1.25))
            brand = str(p.get("brand") or "Nordic Beauty").strip()
            src_url = clean_https_url(p.get("affiliate_url")) or f"https://glowjakt.fi/products/{p.get('slug') or p.get('id')}"
            out.append({
                "source": "glowjakt",
                "name": title,
                "category": "Beauty & Health",
                "price": price,
                "original_price": orig,
                "rating": 4.7,
                "emoji": "",
                "theme": THEMES[len(out) % len(THEMES)],
                "stock": hash_stock(f"gj-{p.get('id', title)}"),
                "active": True,
                "seller_id": None,
                "image_url": img,
                "description": f"{brand} — Popular beauty product synced via Glowjakt public API (€{eur:.2f} reference).",
                "source_url": src_url,
            })
    return out


def sql_lit(v: object) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def mgmt_query(token: str, query: str) -> object:
    req = urllib.request.Request(
        f"https://api.supabase.com/v1/projects/{PROJECT_REF}/database/query",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": UA,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Sync free GitHub public-apis products into Klynzo Supabase")
    ap.add_argument("--sources", default=",".join(DEFAULT_SOURCES), help="Comma-separated source IDs")
    ap.add_argument("--keywords", default=",".join(DEFAULT_KEYWORDS), help="Comma-separated keywords for OneFindMe")
    ap.add_argument("--limit-per-source", type=int, default=35)
    ap.add_argument("--max-per-keyword", type=int, default=12)
    ap.add_argument("--glowjakt-pages", type=int, default=2)
    ap.add_argument("--aliexpress-only", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    valid = set(DEFAULT_SOURCES)
    sources = [s.strip().lower() for s in args.sources.split(",") if s.strip().lower() in valid]
    if not sources:
        sources = list(DEFAULT_SOURCES)
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()] or list(DEFAULT_KEYWORDS)
    limit = max(5, min(5000, int(args.limit_per_source)))

    access_token = os.environ.get("SUPABASE_ACCESS_TOKEN", "").strip()
    service_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()

    gathered: list[dict] = []
    fetch_errors: dict[str, str] = {}
    for src in sources:
        try:
            if src == "onefindme":
                batch = fetch_onefindme(keywords, limit, max_per_keyword=args.max_per_keyword, aliexpress_only=args.aliexpress_only)
            elif src == "dummyjson":
                batch = fetch_dummyjson(limit)
            elif src == "fakestore":
                batch = fetch_fakestore(limit)
            elif src == "glowjakt":
                batch = fetch_glowjakt(limit, pages=args.glowjakt_pages)
            else:
                batch = []
            print(f"[SYNC] Fetched {len(batch)} candidates from {src}")
            gathered.extend(batch)
        except Exception as e:
            fetch_errors[src] = str(e)
            print(f"[SYNC WARN] {src} failed: {e}", file=sys.stderr)

    # Deduplicate locally first (so we only check images for unique items)
    ex_names: set[str] = set()
    ex_urls: set[str] = set()
    if access_token and not args.dry_run:
        rows = mgmt_query(access_token, "SELECT name, source_url FROM public.products;")
        if isinstance(rows, list):
            for r in rows:
                n = str(r.get("name") or "").strip().lower()
                u = str(r.get("source_url") or "").strip()
                if n:
                    ex_names.add(n)
                if u:
                    ex_urls.add(u)
    elif service_key and not args.dry_run:
        try:
            req = urllib.request.Request(
                f"{SUPABASE_URL}/rest/v1/products?select=name,source_url&limit=2000",
                headers={"apikey": service_key, "Authorization": f"Bearer {service_key}", "User-Agent": UA},
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                rows = json.loads(resp.read().decode("utf-8"))
                for r in rows:
                    n = str(r.get("name") or "").strip().lower()
                    u = str(r.get("source_url") or "").strip()
                    if n:
                        ex_names.add(n)
                    if u:
                        ex_urls.add(u)
        except Exception as e:
            print(f"[SYNC WARN] Could not read existing products via REST: {e}", file=sys.stderr)

    unique_candidates: list[dict] = []
    seen_names: set[str] = set()
    seen_urls: set[str] = set()
    skipped_dups = 0
    for item in gathered:
        nkey = item["name"].strip().lower()
        ukey = item["source_url"].strip()
        if nkey in ex_names or ukey in ex_urls or nkey in seen_names or ukey in seen_urls:
            skipped_dups += 1
            continue
        seen_names.add(nkey)
        seen_urls.add(ukey)
        unique_candidates.append(item)

    print(f"[SYNC] Unique new candidates: {len(unique_candidates)} (skipped {skipped_dups} duplicates)")

    # Verify HTTP 200 images in parallel
    img_ok_map: dict[str, bool] = {}
    unique_imgs = list({c["image_url"] for c in unique_candidates})
    if unique_imgs:
        if args.dry_run:
            # Sample up to 8 images in dry-run for speed
            check_list = unique_imgs[:8]
        else:
            check_list = unique_imgs
        with ThreadPoolExecutor(max_workers=16) as pool:
            futs = {pool.submit(check_image_ok, u): u for u in check_list}
            for fut in as_completed(futs):
                u = futs[fut]
                try:
                    img_ok_map[u] = bool(fut.result())
                except Exception:
                    img_ok_map[u] = False

    if args.dry_run:
        ok_sample = sum(1 for v in img_ok_map.values() if v)
        by_src = Counter(c["source"] for c in unique_candidates)
        print(f"[SYNC DRY-RUN] OK | candidates={len(unique_candidates)} | by_source={dict(by_src)} | sample_imgs_200={ok_sample}/{len(img_ok_map)} | errors={fetch_errors}")
        return 0

    verified = [c for c in unique_candidates if img_ok_map.get(c["image_url"], False)]
    dropped_img = len(unique_candidates) - len(verified)
    if dropped_img:
        print(f"[SYNC] Dropped {dropped_img} candidates with non-200 image URLs")

    if not verified:
        print("[SYNC] Nothing new to insert (all products already exist or had invalid images).")
        return 0

    if not access_token and not service_key:
        print("[SYNC] No SUPABASE_ACCESS_TOKEN or SUPABASE_SERVICE_ROLE_KEY set (skipping DB write cleanly).")
        print(f"[SYNC] Ready to insert {len(verified)} verified products by source: {dict(Counter(c['source'] for c in verified))}")
        return 0

    by_src = Counter(c["source"] for c in verified)
    by_cat = Counter(c["category"] for c in verified)

    def _enrich_b2b(row: dict) -> dict:
        su = str(row.get("source_url") or "")
        desc = str(row.get("description") or "")
        price = float(row.get("price") or 0)
        h = hash_stock(row["name"])
        if "aliexpress" in su.lower():
            m_ord = re.search(r"([0-9,]+)\+\s*orders", desc)
            sold = max(500, int(m_ord.group(1).replace(",", ""))) if m_ord else (1200 + (h * 9))
            m_st = re.search(r"OneFindMe \(([^·\)]+)", desc)
            supplier = m_st.group(1).strip() if m_st else "AliExpress Global Verified"
            moq = 3 if price >= 3500 else (5 if price >= 1500 else 10)
            lead = "3–7 Days Global Air"
        elif "ebay.com" in su.lower():
            sold = 550 + ((h * 11) % 850)
            supplier = "eBay Global Merchant"
            moq = 2 if price >= 8000 else (5 if price >= 2000 else 10)
            lead = "3–7 Days Global"
        elif "glowjakt" in su.lower():
            sold = 550 + ((h * 13) % 850)
            supplier = "Glowjakt Official Nordic"
            moq = 5 if price >= 2000 else (10 if price >= 800 else 15)
            lead = "24–48h Dispatch"
        elif "fakestoreapi.com" in su.lower():
            sold = 550 + ((h * 7) % 850)
            supplier = "FakeStore Wholesale"
            moq = 2 if price >= 8000 else (5 if price >= 2000 else 10)
            lead = "24–48h Dispatch"
        else:
            sold = 550 + ((h * 17) % 850)
            supplier = "Klynzo Direct Wholesale"
            moq = 2 if price >= 8000 else (5 if price >= 2000 else (10 if price >= 800 else 15))
            lead = "24–48h Dispatch"
        return {
            **row,
            "sold_count": int(row.get("sold_count") or sold),
            "moq": int(row.get("moq") or moq),
            "supplier_name": str(row.get("supplier_name") or supplier)[:120],
            "lead_time": str(row.get("lead_time") or lead)[:60],
            "verified_supplier": True,
        }

    verified = [_enrich_b2b(r) for r in verified]

    if access_token:
        cols = ["name", "category", "price", "original_price", "rating", "emoji", "theme", "stock", "active", "seller_id", "image_url", "description", "source_url", "sold_count", "moq", "supplier_name", "lead_time", "verified_supplier"]
        chunk_size = 30
        inserted = 0
        for i in range(0, len(verified), chunk_size):
            chunk = verified[i : i + chunk_size]
            values_sql = []
            for row in chunk:
                vals = [sql_lit(row[col]) for col in cols]
                values_sql.append("(" + ", ".join(vals) + ")")
            q = f"INSERT INTO public.products ({', '.join(cols)}) VALUES {', '.join(values_sql)};"
            mgmt_query(access_token, q)
            inserted += len(chunk)
        print(f"[SYNC] Inserted {inserted} verified products via Management API | by_source={dict(by_src)} | by_category={dict(by_cat)}")
    else:
        payload = [
            {k: v for k, v in row.items() if k != "source"}
            for row in verified
        ]
        req = urllib.request.Request(
            f"{SUPABASE_URL}/rest/v1/products",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "apikey": service_key,
                "Authorization": f"Bearer {service_key}",
                "Content-Type": "application/json",
                "Prefer": "return=minimal",
                "User-Agent": UA,
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"[SYNC] Inserted {len(payload)} verified products via REST (HTTP {resp.status}) | by_source={dict(by_src)} | by_category={dict(by_cat)}")

    if fetch_errors:
        print(f"[SYNC] Non-fatal provider errors: {fetch_errors}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
