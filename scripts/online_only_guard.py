"""Klynzo Strict Online-Only Guard & Network-Only Service Worker Enforcer.

Ensures EVERY Klynzo surface (Portal, B2B Market, ERP OS, Android APKs, Desktop apps)
requires live internet connectivity and refuses to run offline.

Usage:
  python3 scripts/online_only_guard.py <html1> [html2 ...] [--sw <sw1.js> ...]
"""
import argparse
from pathlib import Path

ONLINE_ONLY_CSS = """<style id="klynzo-online-only-css">
html.kz-offline-locked,html.kz-offline-locked body{overflow:hidden!important;touch-action:none!important}
#kzOnlineLock{position:fixed;inset:0;z-index:2147483647;display:none;align-items:center;justify-content:center;padding:24px;background:rgba(9,14,28,.92);backdrop-filter:blur(22px) saturate(1.2);-webkit-backdrop-filter:blur(22px) saturate(1.2);font-family:"Plus Jakarta Sans","Hind Siliguri",system-ui,-apple-system,"Segoe UI",sans-serif;color:#f8fafc}
#kzOnlineLock.kz-open{display:flex}
.kz-ol-card{width:min(100%,460px);border-radius:26px;padding:34px 28px 28px;text-align:center;background:linear-gradient(160deg,rgba(15,23,42,.96),rgba(30,41,59,.92));border:1px solid rgba(148,163,184,.24);box-shadow:0 32px 80px -24px rgba(0,0,0,.72)}
.kz-ol-icon{width:70px;height:70px;margin:0 auto 18px;border-radius:22px;display:grid;place-items:center;background:linear-gradient(135deg,rgba(239,68,68,.20),rgba(249,115,22,.16));border:1px solid rgba(248,113,113,.38);color:#fca5a5}
.kz-ol-icon svg{width:34px;height:34px;display:block}
.kz-ol-badge{display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fde68a;background:rgba(245,158,11,.14);border:1px solid rgba(245,158,11,.35);margin-bottom:14px}
.kz-ol-badge svg{width:13px;height:13px;display:block}
.kz-ol-card h2{margin:0 0 6px;font-size:24px;line-height:1.25;font-weight:800;color:#ffffff;letter-spacing:-.02em}
.kz-ol-sub{margin:0 0 14px;font-size:13.5px;font-weight:700;color:#93c5fd}
.kz-ol-desc{margin:0 0 18px;font-size:14px;line-height:1.65;color:#cbd5e1}
.kz-ol-status{display:inline-flex;align-items:center;gap:8px;margin:0 0 20px;padding:7px 14px;border-radius:12px;background:rgba(15,23,42,.72);border:1px solid rgba(148,163,184,.2);font-size:12.5px;font-weight:700;color:#e2e8f0}
.kz-ol-dot{width:8px;height:8px;border-radius:999px;background:#ef4444;box-shadow:0 0 0 4px rgba(239,68,68,.22);flex:0 0 8px}
.kz-ol-status.checking .kz-ol-dot{background:#f59e0b;box-shadow:0 0 0 4px rgba(245,158,11,.22)}
.kz-ol-actions{display:grid;gap:10px}
.kz-ol-btn{appearance:none;border:0;border-radius:14px;min-height:46px;padding:0 18px;font:800 14px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:8px;transition:transform .15s,opacity .15s,background .15s}
.kz-ol-btn:active{transform:scale(.985)}
.kz-ol-btn svg{width:17px;height:17px;display:block}
.kz-ol-btn-pri{background:linear-gradient(120deg,#1d4ed8,#2563eb);color:#fff;box-shadow:0 12px 24px -12px rgba(37,99,235,.8)}
.kz-ol-btn-pri:hover{opacity:.95}
.kz-ol-btn-sec{background:rgba(255,255,255,.08);color:#e2e8f0;border:1px solid rgba(148,163,184,.28)}
.kz-ol-btn-sec:hover{background:rgba(255,255,255,.14)}
</style>"""

ONLINE_ONLY_SCRIPT = r"""<script id="klynzo-online-only-guard">
(() => {
  if (window.KlynzoOnlineGuard) return;

  const isBundled =
    location.protocol === 'file:' ||
    location.protocol === 'capacitor:' ||
    !!window.Capacitor ||
    !!window.KlynzoAndroidNative ||
    /Electron/i.test(navigator.userAgent || '');

  let locked = false;
  let checking = false;
  let overlay = null;
  let statusEl = null;
  let statusTextEl = null;
  let retryBtn = null;
  let netBtn = null;
  let pollTimer = null;

  const buildOverlay = () => {
    if (overlay && document.body && document.body.contains(overlay)) return overlay;
    if (!document.body) return null;
    const el = document.createElement('div');
    el.id = 'kzOnlineLock';
    el.setAttribute('role', 'alertdialog');
    el.setAttribute('aria-modal', 'true');
    el.setAttribute('aria-labelledby', 'kzOnlineTitle');
    el.innerHTML =
      '<div class="kz-ol-card">' +
        '<div class="kz-ol-icon" aria-hidden="true">' +
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
            '<path d="M12 20h.01"/>' +
            '<path d="M8.5 16.429a5 5 0 0 1 7 0"/>' +
            '<path d="M5 12.859a10 10 0 0 1 5.17-2.69"/>' +
            '<path d="M19 12.859a10 10 0 0 0-2.007-1.523"/>' +
            '<path d="M2 8.82a15 15 0 0 1 4.177-2.643"/>' +
            '<path d="M22 8.82a15 15 0 0 0-11.288-3.764"/>' +
            '<line x1="2" y1="2" x2="22" y2="22"/>' +
          '</svg>' +
        '</div>' +
        '<div class="kz-ol-badge">' +
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
            '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>' +
          '</svg>' +
          '<span>ONLINE ONLY &middot; LIVE CLOUD REQUIRED</span>' +
        '</div>' +
        '<h2 id="kzOnlineTitle">ইন্টারনেট সংযোগ প্রয়োজন</h2>' +
        '<p class="kz-ol-sub">Internet Connection Required</p>' +
        '<p class="kz-ol-desc">Klynzo সম্পূর্ণ অনলাইন ক্লাউড সিস্টেম। অফলাইনে ERP, POS, B2B মার্কেট বা কোনো মডিউল চলবে না। ইন্টারনেট চালু করলে স্বয়ংক্রিয়ভাবে আনলক হবে।</p>' +
        '<div class="kz-ol-status" id="kzOnlineStatus">' +
          '<span class="kz-ol-dot" aria-hidden="true"></span>' +
          '<span id="kzOnlineStatusText">ইন্টারনেট সংযোগ পাওয়া যায়নি</span>' +
        '</div>' +
        '<div class="kz-ol-actions">' +
          '<button type="button" class="kz-ol-btn kz-ol-btn-pri" id="kzOnlineRetry">' +
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
              '<path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/>' +
              '<path d="M21 3v5h-5"/>' +
            '</svg>' +
            '<span>আবার চেষ্টা করুন &middot; Retry</span>' +
          '</button>' +
          '<button type="button" class="kz-ol-btn kz-ol-btn-sec" id="kzOnlineNetBtn" style="display:none">' +
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">' +
              '<circle cx="12" cy="12" r="3"/>' +
              '<path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.604.852.997 1.51 1H21a2 2 0 0 1 0 4h-.09c-.658.003-1.25.396-1.51 1Z"/>' +
            '</svg>' +
            '<span>Wi-Fi / নেটওয়ার্ক সেটিংস</span>' +
          '</button>' +
        '</div>' +
      '</div>';
    document.body.appendChild(el);
    overlay = el;
    statusEl = el.querySelector('#kzOnlineStatus');
    statusTextEl = el.querySelector('#kzOnlineStatusText');
    retryBtn = el.querySelector('#kzOnlineRetry');
    netBtn = el.querySelector('#kzOnlineNetBtn');

    if (window.KlynzoAndroidNative && typeof window.KlynzoAndroidNative.openNetworkSettings === 'function') {
      netBtn.style.display = 'inline-flex';
      netBtn.addEventListener('click', () => {
        try { window.KlynzoAndroidNative.openNetworkSettings(); } catch (e) {}
      });
    }
    retryBtn.addEventListener('click', () => checkOnline(true));
    return overlay;
  };

  const schedulePoll = () => {
    if (pollTimer) clearInterval(pollTimer);
    pollTimer = setInterval(() => {
      if (document.hidden && !locked) return;
      checkOnline(false);
    }, locked ? 5000 : 15000);
  };

  const setStatus = (text, isChecking) => {
    buildOverlay();
    if (statusTextEl) statusTextEl.textContent = text;
    if (statusEl) statusEl.classList.toggle('checking', !!isChecking);
  };

  const setLocked = (nextLocked, reasonText) => {
    const prev = locked;
    locked = !!nextLocked;
    buildOverlay();
    document.documentElement.classList.toggle('kz-offline-locked', locked);
    if (overlay) overlay.classList.toggle('kz-open', locked);
    if (locked) {
      setStatus(reasonText || 'ইন্টারনেট সংযোগ পাওয়া যায়নি', false);
    }
    if (prev !== locked) {
      schedulePoll();
      try {
        window.dispatchEvent(new CustomEvent('klynzo:connectivity', { detail: { online: !locked } }));
      } catch (e) {}
    }
  };

  const blockOutside = (e) => {
    if (!locked) return;
    if (overlay && overlay.contains(e.target)) return;
    e.preventDefault();
    e.stopImmediatePropagation();
  };

  window.addEventListener('click', blockOutside, true);
  window.addEventListener('keydown', (e) => {
    if (!locked) return;
    if (overlay && overlay.contains(e.target)) return;
    e.preventDefault();
    e.stopImmediatePropagation();
  }, true);

  const purgeCaches = () => {
    try {
      if ('caches' in window && window.caches && typeof window.caches.keys === 'function') {
        window.caches.keys().then((keys) => {
          keys.forEach((k) => window.caches.delete(k).catch(() => {}));
        }).catch(() => {});
      }
    } catch (e) {}
  };

  const checkNativeNetwork = () => {
    try {
      if (window.KlynzoAndroidNative && typeof window.KlynzoAndroidNative.isNetworkConnected === 'function') {
        return !!window.KlynzoAndroidNative.isNetworkConnected();
      }
    } catch (e) {}
    return true;
  };

  const checkOnline = async (fromUser) => {
    if (checking) return !locked;
    checking = true;
    if (fromUser || locked) setStatus('ক্লাউড সংযোগ যাচাই হচ্ছে...', true);

    try {
      if (navigator.onLine === false) {
        setLocked(true, 'ডিভাইস অফলাইনে আছে · সংযোগ চালু করুন');
        return false;
      }
      if (!checkNativeNetwork()) {
        setLocked(true, 'ইন্টারনেট সংযোগ পাওয়া যায়নি');
        return false;
      }

      const controller = typeof AbortController === 'function' ? new AbortController() : null;
      const timer = controller ? setTimeout(() => controller.abort(), 5000) : null;
      try {
        const ts = Date.now();
        if (isBundled) {
          await fetch('https://klynzo.pages.dev/portal.css?kz_ping=' + ts, {
            method: 'HEAD',
            mode: 'no-cors',
            cache: 'no-store',
            signal: controller ? controller.signal : undefined,
          });
        } else {
          const res = await fetch(location.origin + '/?kz_ping=' + ts, {
            method: 'GET',
            mode: 'same-origin',
            cache: 'no-store',
            signal: controller ? controller.signal : undefined,
          });
          if (!res || (!res.ok && res.status >= 500)) {
            throw new Error('Server unreachable');
          }
        }
      } finally {
        if (timer) clearTimeout(timer);
      }

      if (navigator.onLine === false || !checkNativeNetwork()) {
        setLocked(true, 'ইন্টারনেট সংযোগ পাওয়া যায়নি');
        return false;
      }
      setLocked(false);
      return true;
    } catch (e) {
      setLocked(true, 'ক্লাউড সার্ভারের সাথে সংযোগ বিচ্ছিন্ন');
      return false;
    } finally {
      checking = false;
    }
  };

  window.addEventListener('offline', () => setLocked(true, 'ইন্টারনেট সংযোগ বিচ্ছিন্ন হয়েছে'));
  window.addEventListener('online', () => checkOnline(false));
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) checkOnline(false);
  });

  window.KlynzoOnlineGuard = {
    isOnline: () => !locked,
    checkNow: () => checkOnline(true),
  };

  const boot = () => {
    purgeCaches();
    buildOverlay();
    schedulePoll();
    if (navigator.onLine === false || !checkNativeNetwork()) {
      setLocked(true, 'ডিভাইস অফলাইনে আছে · সংযোগ চালু করুন');
    } else {
      checkOnline(false);
    }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot, { once: true });
  } else {
    boot();
  }
})();
</script>"""

NETWORK_ONLY_SW = """// Klynzo Strict Online-Only Service Worker (no offline caching)
self.addEventListener('install', (event) => {
  event.waitUntil(self.skipWaiting());
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  event.respondWith(fetch(event.request));
});
"""


def inject_html(html_path: Path) -> None:
    if not html_path.exists():
        print(f"[ONLINE ONLY] Skip missing HTML: {html_path}")
        return
    txt = html_path.read_text(encoding="utf-8")
    changed = False
    if 'id="klynzo-online-only-css"' not in txt:
        if "</head>" in txt:
            txt = txt.replace("</head>", ONLINE_ONLY_CSS + "\n</head>", 1)
        else:
            txt = ONLINE_ONLY_CSS + "\n" + txt
        changed = True
    if 'id="klynzo-online-only-guard"' not in txt:
        if "</body>" in txt:
            txt = txt.replace("</body>", ONLINE_ONLY_SCRIPT + "\n</body>", 1)
        else:
            txt = txt + "\n" + ONLINE_ONLY_SCRIPT
        changed = True
    if changed:
        html_path.write_text(txt, encoding="utf-8")
        print(f"[ONLINE ONLY] Injected guard into {html_path}")
    else:
        print(f"[ONLINE ONLY] Guard already present in {html_path}")


def enforce_sw(sw_path: Path) -> None:
    sw_path.parent.mkdir(parents=True, exist_ok=True)
    sw_path.write_text(NETWORK_ONLY_SW, encoding="utf-8")
    print(f"[ONLINE ONLY] Rewrote network-only SW: {sw_path}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Inject Klynzo strict online-only guard and network-only SW.")
    ap.add_argument("html_files", nargs="*", help="HTML files to inject")
    ap.add_argument("--sw", nargs="*", default=[], help="Service worker files to replace with network-only SW")
    args = ap.parse_args()

    for hp in args.html_files:
        inject_html(Path(hp))
    for sp in args.sw:
        enforce_sw(Path(sp))


if __name__ == "__main__":
    main()
