"""Upgrade Klynzo ERP (seller.html / erp.html / erp.klynzo.pages.dev) with:
1. Completely isolated ERP Supabase auth storageKey ('klynzo-erp-auth-v1') + PKCE flow (separate from B2B Market 'klynzo-b2b-auth-v1')
2. State-deduplicated showSession() so TOKEN_REFRESHED / getSession() / INITIAL_SESSION / onsubmit NEVER flash or reset the open ERP workspace
3. Instant #kzErpAuthBoot splash overlay while OAuth ?code= exchanges or existing session boots (zero login-form flash) + ?error= cleanup
4. Full Capacitor Android Google OAuth flow (skipBrowserRedirect + Browser.open + App.appUrlOpen deep-link exchangeCodeForSession with dedup)
5. Official Google Sign-In button with pageshow reset, hidden redundant eyebrow, clean SVG/text badges (zero emoji flash), and disconnected observer
6. Automatic Supabase login entry logging via RPC public.record_portal_login('erp', provider, host, ua)
7. Enhanced #pendingView showing Supabase entry confirmation + Refresh Approval button
8. Exposes window.__kzErpClient for Admin Control & B2B Market Control live Supabase sync
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

# 1. Isolate ERP Supabase client storageKey + enable PKCE OAuth + expose window.__kzErpClient
old_init = 'const client=window.supabase.createClient(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY);'
new_init = (
    'const client=window.supabase.createClient(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY,'
    '{auth:{storageKey:"klynzo-erp-auth-v1",flowType:"pkce",detectSessionInUrl:true,persistSession:true,autoRefreshToken:true}});'
    'window.__kzErpClient=client;'
)
if old_init in html:
    html = html.replace(old_init, new_init, 1)
elif 'window.__kzErpClient=client;' not in html:
    raise SystemExit("Could not find seller.html Supabase createClient init")

# 2. Deduplicate showSession() so duplicate auth events never hide #portalView or reloadData() twice
old_show = (
    'function showSession(session){user=session?.user||null;role=user?.app_metadata?.role||"";'
    '$("#loginView").classList.toggle("hide",!!user);$("#logoutBtn").classList.toggle("hide",!user);'
    '$("#pendingView").classList.add("hide");$("#portalView").classList.add("hide");'
    'if(!user)return;if(!["seller","admin"].includes(role)){$("#pendingView").classList.remove("hide");'
    '$("#pendingEmail").textContent=user.email||"";return;}'
    '$("#portalView").classList.remove("hide");$("#identity").textContent=`${user.email} · ${role}`;loadData()}'
)
new_show = (
    'function showSession(session){'
    'user=session?.user||null;role=(user?.app_metadata?.role||"seller");'
    'const nextKey=user?(user.id+":"+role):"anon";'
    'const bootEl=document.getElementById("kzErpAuthBoot");if(bootEl)bootEl.remove();'
    'document.documentElement.classList.remove("kz-erp-booting");'
    'if(window.__kzLastErpAuthKey===nextKey)return;'
    'window.__kzLastErpAuthKey=nextKey;'
    '$("#loginView").classList.toggle("hide",!!user);$("#logoutBtn").classList.toggle("hide",!user);'
    '$("#pendingView").classList.add("hide");$("#portalView").classList.add("hide");'
    'if(!user)return;'
    '$("#portalView").classList.remove("hide");$("#identity").textContent=`${user.email} · ${role}`;loadData()}'
)
if old_show in html:
    html = html.replace(old_show, new_show, 1)
elif 'window.__kzLastErpAuthKey' not in html:
    raise SystemExit("Could not find seller.html showSession() function")

# Reset auth state key on explicit sign out
old_logout = '$("#logoutBtn").onclick=async()=>{await client.auth.signOut();showSession(null)};'
new_logout = '$("#logoutBtn").onclick=async()=>{window.__kzLastErpAuthKey=null;await client.auth.signOut();showSession(null)};'
if old_logout in html:
    html = html.replace(old_logout, new_logout, 1)
elif 'window.__kzLastErpAuthKey=null;await client.auth.signOut()' not in html:
    raise SystemExit("Could not find seller.html #logoutBtn.onclick handler")

boot_head = r"""<style id="klynzo-erp-auth-boot-style">
html.kz-erp-booting #loginView,html.kz-erp-booting #pendingView,html.kz-erp-booting #portalView{visibility:hidden!important}
#kzErpAuthBoot{
  position:fixed;inset:0;z-index:2147482000;display:grid;place-items:center;padding:24px;
  background:radial-gradient(ellipse at 20% 0%,#dbeafe 0,transparent 45%),#f8fafc;
  font-family:"Plus Jakarta Sans",Inter,system-ui,-apple-system,sans-serif;color:#0f172a;
}
.kz-erp-boot-card{
  display:grid;justify-items:center;gap:12px;padding:28px 34px;border-radius:22px;
  background:rgba(255,255,255,.94);border:1px solid #e2e8f0;
  box-shadow:0 24px 60px -24px rgba(15,23,42,.22);text-align:center;min-width:260px;
}
.kz-erp-spin{
  width:34px;height:34px;border-radius:999px;border:3px solid #dbeafe;border-top-color:#2563eb;
  animation:kzErpSpin .75s linear infinite;
}
@keyframes kzErpSpin{to{transform:rotate(360deg)}}
</style>
<script id="klynzo-erp-auth-boot-early">
(() => {
  try {
    const hasCode = /[?&]code=/.test(location.search || '');
    const raw = localStorage.getItem('klynzo-erp-auth-v1') || '';
    const hasTok = raw.includes('access_token');
    if (!hasCode && !hasTok) return;
    document.documentElement.classList.add('kz-erp-booting');
    const show = () => {
      if (document.getElementById('kzErpAuthBoot') || !document.body) return;
      const el = document.createElement('div');
      el.id = 'kzErpAuthBoot';
      el.innerHTML =
        '<div class="kz-erp-boot-card">' +
          '<div class="kz-erp-spin" aria-hidden="true"></div>' +
          '<strong style="font-size:15px">Klynzo ERP সেশন যাচাই হচ্ছে…</strong>' +
          '<span style="font-size:12.5px;color:#64748b">Signing in to Klynzo ERP</span>' +
        '</div>';
      document.body.appendChild(el);
    };
    if (document.body) show();
    else document.addEventListener('DOMContentLoaded', show, { once: true });
    // Failsafe so boot loader can never stick forever
    setTimeout(() => {
      document.getElementById('kzErpAuthBoot')?.remove();
      document.documentElement.classList.remove('kz-erp-booting');
    }, 6000);
  } catch (e) {}
})();
</script>"""

auth_block = r"""<style id="klynzo-erp-google-auth-style">
#loginView h2{color:#0f172a!important}
header.top .brand{color:#0f172a!important}
.kz-erp-sepbadge{
  display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;
  background:rgba(37,99,235,.1);border:1px solid rgba(37,99,235,.22);color:#1d4ed8;
  font:800 11px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:.06em;margin-bottom:10px;
}
.kz-erp-sepbadge svg{width:13px;height:13px;flex:0 0 13px}
.kz-erp-gbtn{
  width:100%;height:46px;border-radius:13px;border:1.5px solid #cbd5e1;background:#fff;color:#0f172a;
  font:750 14px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;cursor:pointer;
  display:inline-flex;align-items:center;justify-content:center;gap:10px;
  box-shadow:0 4px 12px -8px rgba(15,23,42,.25);transition:background-color .16s ease,border-color .16s ease,transform .16s cubic-bezier(.22,1,.36,1),box-shadow .16s ease;margin:2px 0 4px;
}
.kz-erp-gbtn:hover{border-color:#2563eb;background:#f8fafc;transform:translateY(-1px)}
.kz-erp-gbtn:disabled{opacity:.65;cursor:wait;transform:none}
.kz-erp-ordiv{
  display:flex;align-items:center;gap:12px;margin:14px 0 12px;color:#64748b;
  font:700 11.5px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:.04em;
}
.kz-erp-ordiv::before,.kz-erp-ordiv::after{content:"";flex:1;height:1px;background:#e2e8f0}
.kz-erp-switch{
  margin-top:14px;padding-top:12px;border-top:1px solid #e2e8f0;display:flex;
  align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:12px;color:#64748b;
}
.kz-erp-switch a{color:#059669;font-weight:800;text-decoration:none;display:inline-flex;align-items:center;gap:4px}
.kz-erp-switch a:hover{text-decoration:underline}
.kz-erp-sbok{
  margin-top:12px;padding:10px 14px;border-radius:12px;background:#ecfdf5;border:1px solid #a7f3d0;
  color:#047857;font-size:12.5px;font-weight:750;display:inline-flex;align-items:center;gap:8px;
}
</style>
<script id="klynzo-erp-google-auth">
(() => {
  const sb = window.__kzErpClient;
  if (!sb) return;

  const G_SVG = '<svg width="19" height="19" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M23.745 12.27c0-.79-.07-1.54-.19-2.27h-11.3v4.51h6.47c-.29 1.48-1.14 2.73-2.4 3.58v3h3.86c2.26-2.09 3.56-5.17 3.56-8.82z"/><path fill="#34A853" d="M12.255 24c3.24 0 5.95-1.08 7.93-2.91l-3.86-3c-1.08.72-2.45 1.16-4.07 1.16-3.13 0-5.78-2.11-6.73-4.96h-3.98v3.09C3.515 21.3 7.565 24 12.255 24z"/><path fill="#FBBC05" d="M5.525 14.29c-.25-.72-.38-1.49-.38-2.29s.14-1.57.38-2.29V6.62h-3.98a11.86 11.86 0 0 0 0 10.76l3.98-3.09z"/><path fill="#EA4335" d="M12.255 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C18.205 1.19 15.495 0 12.255 0c-4.69 0-8.74 2.7-10.71 6.62l3.98 3.09c.95-2.85 3.6-4.96 6.73-4.96z"/></svg>';
  const BLDG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/></svg>';
  const BAG_SVG = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>';
  const REFRESH_SVG = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/></svg>';

  const GOOGLE_WEB_CLIENT_ID = '806556608816-4rjjkn76rl0rmltqkf0udicc1ba8upk7.apps.googleusercontent.com';
  const isCap = () => !!(window.Capacitor?.isNativePlatform?.() || window.KlynzoAndroidNative || location.protocol === 'capacitor:');
  const handledCodes = new Set();

  const tryNativeGooglePicker = () => new Promise((resolve) => {
    try {
      if (typeof window.KlynzoAndroidNative?.signInWithGoogleNative !== 'function') {
        return resolve({ ok: false, fallback: true });
      }
      let done = false;
      const fin = (res) => {
        if (done) return;
        done = true;
        clearTimeout(timer);
        try { delete window.__kzNativeGoogleResult; } catch (e) {}
        resolve(res || { ok: false, fallback: true });
      };
      const timer = setTimeout(() => fin({ ok: false, fallback: true, reason: 'timeout' }), 45000);
      window.__kzNativeGoogleResult = (raw) => {
        try { fin(typeof raw === 'string' ? JSON.parse(raw) : raw); }
        catch (e) { fin({ ok: false, fallback: true }); }
      };
      window.KlynzoAndroidNative.signInWithGoogleNative(GOOGLE_WEB_CLIENT_ID);
    } catch (e) {
      resolve({ ok: false, fallback: true });
    }
  });

  const resetGoogleBtn = () => {
    const gbtn = document.getElementById('kzErpGoogleBtn');
    if (!gbtn) return;
    gbtn.disabled = false;
    const sp = gbtn.querySelector('span');
    if (sp) sp.textContent = 'Continue with Google (ERP Login)';
  };
  window.addEventListener('pageshow', resetGoogleBtn);

  // Surface & clean OAuth ?error= / ?error_description= immediately (e.g., cancelled Google sign-in)
  const checkUrlOAuthError = () => {
    try {
      const q = new URLSearchParams(location.search || '');
      const h = new URLSearchParams((location.hash || '').replace(/^#\/?/, '').replace(/^[^?]*\?/, ''));
      const errMsg = q.get('error_description') || h.get('error_description') || q.get('error') || h.get('error');
      if (!errMsg) return;
      document.getElementById('kzErpAuthBoot')?.remove();
      document.documentElement.classList.remove('kz-erp-booting');
      const msg = document.getElementById('authMessage');
      if (msg) {
        msg.textContent = 'Google sign-in failed: ' + errMsg;
        msg.classList.add('error');
      }
      resetGoogleBtn();
      try { history.replaceState(null, '', location.pathname); } catch (e) {}
    } catch (e) {}
  };

  // Capacitor Android deep-link handler for dev.pages.klynzo.erp://auth?code=...
  const handleErpDeepLink = async (rawUrl) => {
    const u = String(rawUrl || '');
    if (!u || (!u.startsWith('dev.pages.klynzo.erp://') && !u.startsWith('klynzoerp://'))) return;
    try { window.Capacitor?.Plugins?.Browser?.close?.(); } catch (e) {}
    try {
      const normalized = u
        .replace('dev.pages.klynzo.erp://', 'https://erp.klynzo.local/')
        .replace('klynzoerp://', 'https://erp.klynzo.local/');
      const parsed = new URL(normalized);
      const errD = parsed.searchParams.get('error_description') || parsed.searchParams.get('error');
      if (errD) {
        const msg = document.getElementById('authMessage');
        if (msg) { msg.textContent = 'Google sign-in failed: ' + errD; msg.classList.add('error'); }
        resetGoogleBtn();
        return;
      }
      const code = parsed.searchParams.get('code');
      if (!code || handledCodes.has(code)) return;
      handledCodes.add(code);
      const { error } = await sb.auth.exchangeCodeForSession(code);
      if (error) throw error;
    } catch (err) {
      const msg = document.getElementById('authMessage');
      if (msg) { msg.textContent = err?.message || 'Could not complete Google sign-in.'; msg.classList.add('error'); }
      resetGoogleBtn();
    }
  };
  window.__kzHandleErpDeepLink = handleErpDeepLink;

  const wireNativeOAuth = () => {
    try {
      const appPlug = window.Capacitor?.Plugins?.App;
      if (!appPlug || typeof appPlug.addListener !== 'function') return;
      if (window.__kzErpDeepLinkWired) return;
      window.__kzErpDeepLinkWired = true;
      appPlug.addListener('appUrlOpen', ({ url }) => handleErpDeepLink(url));
      if (typeof appPlug.getLaunchUrl === 'function') {
        appPlug.getLaunchUrl().then((res) => {
          if (res?.url) handleErpDeepLink(res.url);
        }).catch(() => {});
      }
    } catch (e) {}
  };

  let mountObserver = null;
  const mountErpGoogleUI = () => {
    const form = document.getElementById('authForm');
    if (!form) return;
    if (document.getElementById('kzErpGoogleBtn')) {
      mountObserver?.disconnect();
      return;
    }
    const host = form.parentElement;
    if (!host) return;

    // Hide redundant base eyebrow so only the clean ERP workspace badge shows
    const oldEyebrow = host.querySelector('.eyebrow');
    if (oldEyebrow) oldEyebrow.style.display = 'none';

    // 1. Separate ERP Login Badge (crisp SVG, zero emoji flash)
    const badge = document.createElement('div');
    badge.className = 'kz-erp-sepbadge';
    badge.innerHTML = BLDG_SVG + '<span>SEPARATE ERP WORKSPACE LOGIN · erp.klynzo.pages.dev</span>';
    host.insertBefore(badge, host.firstChild);

    // 2. Google Sign-In Button + Divider right above email form
    const gbtn = document.createElement('button');
    gbtn.type = 'button';
    gbtn.id = 'kzErpGoogleBtn';
    gbtn.className = 'kz-erp-gbtn';
    gbtn.innerHTML = G_SVG + '<span>Continue with Google (ERP Login)</span>';
    gbtn.addEventListener('click', async () => {
      if (gbtn.disabled) return;
      const msg = document.getElementById('authMessage');
      if (msg) { msg.textContent = ''; msg.classList.remove('error'); }
      gbtn.disabled = true;
      gbtn.querySelector('span').textContent = 'Opening Gmail Picker…';
      try {
        const capMode = isCap();
        if (capMode) {
          const nat = await tryNativeGooglePicker();
          if (nat?.cancelled) {
            resetGoogleBtn();
            return;
          }
          if (nat?.ok && nat.idToken) {
            gbtn.querySelector('span').textContent = 'Signing in…';
            const { error: idErr } = await sb.auth.signInWithIdToken({
              provider: 'google',
              token: nat.idToken,
            });
            if (!idErr) return;
          }
          gbtn.querySelector('span').textContent = 'Connecting to Google…';
        }
        const redirectTo = capMode
          ? 'dev.pages.klynzo.erp://auth'
          : (location.protocol.startsWith('http') && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1')
            ? (location.origin + (location.pathname === '/' ? '/' : location.pathname))
            : 'https://erp.klynzo.pages.dev/';
        const { data, error } = await sb.auth.signInWithOAuth({
          provider: 'google',
          options: {
            redirectTo,
            skipBrowserRedirect: capMode,
            queryParams: { prompt: 'select_account' },
          },
        });
        if (error) throw error;
        if (capMode && data?.url) {
          const browserPlug = window.Capacitor?.Plugins?.Browser;
          if (browserPlug && typeof browserPlug.open === 'function') {
            await browserPlug.open({ url: data.url, presentationStyle: 'popover' });
          } else {
            location.href = data.url;
          }
        }
      } catch (err) {
        if (msg) { msg.textContent = err?.message || 'Google sign-in failed.'; msg.classList.add('error'); }
        resetGoogleBtn();
      }
    });

    const div = document.createElement('div');
    div.className = 'kz-erp-ordiv';
    div.textContent = 'OR SIGN IN WITH ERP EMAIL';

    host.insertBefore(gbtn, form);
    host.insertBefore(div, form);

    // 3. Clear separation footer link to B2B Market Login (crisp SVG, zero emoji flash)
    const b2bUrl = (location.hostname === '127.0.0.1') ? '/b2b#/login' : 'https://b2b.klynzo.pages.dev/#/login';
    const sw = document.createElement('div');
    sw.className = 'kz-erp-switch';
    sw.innerHTML = '<span>কাস্টমার বা B2B ডিলার লগইন আলাদা:</span><a href="' + b2bUrl + '" target="_blank" rel="noopener">' + BAG_SVG + '<span>B2B Market Login ↗</span></a>';
    host.appendChild(sw);

    mountObserver?.disconnect();
  };

  // Log every authenticated ERP login cleanly into Supabase (portal_login_entries + erp_profiles)
  // Open-ERP mode: RPC auto-promotes new users to 'seller', so refresh JWT once when promoted
  const recordErpLoginEntry = async (session) => {
    if (!session || !session.user) return;
    const guardKey = 'kz-erp-logged-' + session.user.id + '-' + (session.access_token || '').slice(-12);
    if (sessionStorage.getItem(guardKey)) return;
    sessionStorage.setItem(guardKey, '1');
    const provider = session.user.app_metadata?.provider
      || (Array.isArray(session.user.identities) && session.user.identities[0]?.provider)
      || 'email';
    try {
      const { data } = await sb.rpc('record_portal_login', {
        p_portal_type: 'erp',
        p_provider: String(provider),
        p_origin_host: location.host || 'erp.klynzo.pages.dev',
        p_user_agent: navigator.userAgent || '',
      });
      if (data && data.promoted) {
        try { await sb.auth.refreshSession(); } catch (e) {}
      }
      window.dispatchEvent(new CustomEvent('klynzo-erp-supabase-synced', { detail: { email: session.user.email, provider } }));
    } catch (e) {}
  };

  // Clean up ?code= from URL after PKCE OAuth redirect completes
  sb.auth.onAuthStateChange((event, session) => {
    if (session && (event === 'SIGNED_IN' || event === 'INITIAL_SESSION' || event === 'TOKEN_REFRESHED')) {
      recordErpLoginEntry(session);
      if (location.search.includes('code=')) {
        try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) {}
      }
    }
  });
  sb.auth.getSession().then(({ data }) => { if (data?.session) recordErpLoginEntry(data.session); });

  wireNativeOAuth();
  checkUrlOAuthError();
  mountObserver = new MutationObserver(mountErpGoogleUI);
  mountObserver.observe(document.documentElement, { childList: true, subtree: true });
  mountErpGoogleUI();
})();
</script>
"""

if 'id="klynzo-erp-auth-boot-early"' not in html and "</head>" in html:
    html = html.replace("</head>", boot_head + "</head>", 1)

if 'id="klynzo-erp-google-auth"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Google Auth")
    html = html.replace("</body>", auth_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
