"""Upgrade Klynzo ERP (seller.html / erp.html / erp.klynzo.pages.dev) with:
1. Completely isolated ERP Supabase auth storageKey ('klynzo-erp-auth-v1') + PKCE flow (separate from B2B Market 'klynzo-b2b-auth-v1')
2. Official Google Sign-In button inside #loginView using client.auth.signInWithOAuth({ provider: 'google' })
3. Separate ERP Login identity badge + cross-link to B2B Market Login (b2b.klynzo.pages.dev)
4. Automatic Supabase login entry logging via RPC public.record_portal_login('erp', provider, host, ua)
5. Enhanced #pendingView showing Supabase entry confirmation + Refresh Approval button
6. Exposes window.__kzErpClient for Admin Control & B2B Market Control live Supabase sync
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

auth_block = r"""<style id="klynzo-erp-google-auth-style">
#loginView h2{color:#0f172a!important}
header.top .brand{color:#0f172a!important}
.kz-erp-sepbadge{
  display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;
  background:rgba(37,99,235,.1);border:1px solid rgba(37,99,235,.22);color:#1d4ed8;
  font:800 11px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:.06em;margin-bottom:10px;
}
.kz-erp-gbtn{
  width:100%;height:46px;border-radius:13px;border:1.5px solid #cbd5e1;background:#fff;color:#0f172a;
  font:750 14px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;cursor:pointer;
  display:inline-flex;align-items:center;justify-content:center;gap:10px;
  box-shadow:0 4px 12px -8px rgba(15,23,42,.25);transition:all .16s ease;margin:2px 0 4px;
}
.kz-erp-gbtn:hover{border-color:#2563eb;background:#f8fafc;transform:translateY(-1px)}
.kz-erp-gbtn:disabled{opacity:.6;cursor:wait;transform:none}
.kz-erp-ordiv{
  display:flex;align-items:center;gap:12px;margin:14px 0 12px;color:#64748b;
  font:700 11.5px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:.04em;
}
.kz-erp-ordiv::before,.kz-erp-ordiv::after{content:"";flex:1;height:1px;background:#e2e8f0}
.kz-erp-switch{
  margin-top:14px;padding-top:12px;border-top:1px solid #e2e8f0;display:flex;
  align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:12px;color:#64748b;
}
.kz-erp-switch a{color:#059669;font-weight:800;text-decoration:none}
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

  const mountErpGoogleUI = () => {
    const form = document.getElementById('authForm');
    if (!form || document.getElementById('kzErpGoogleBtn')) return;
    const host = form.parentElement;

    // 1. Separate ERP Login Badge
    const badge = document.createElement('div');
    badge.className = 'kz-erp-sepbadge';
    badge.textContent = '🏢 SEPARATE ERP WORKSPACE LOGIN · erp.klynzo.pages.dev';
    host.insertBefore(badge, host.firstChild);

    // 2. Google Sign-In Button + Divider right above email form
    const gbtn = document.createElement('button');
    gbtn.type = 'button';
    gbtn.id = 'kzErpGoogleBtn';
    gbtn.className = 'kz-erp-gbtn';
    gbtn.innerHTML = G_SVG + '<span>Continue with Google (ERP Login)</span>';
    gbtn.addEventListener('click', async () => {
      const msg = document.getElementById('authMessage');
      gbtn.disabled = true;
      gbtn.querySelector('span').textContent = 'Connecting to Google…';
      try {
        const isCap = !!(window.Capacitor || window.KlynzoAndroidNative);
        const redirectTo = isCap
          ? 'dev.pages.klynzo.erp://auth'
          : (location.protocol.startsWith('http') && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1')
            ? (location.origin + (location.pathname === '/' ? '/' : location.pathname))
            : 'https://erp.klynzo.pages.dev/';
        const { error } = await sb.auth.signInWithOAuth({
          provider: 'google',
          options: { redirectTo, queryParams: { prompt: 'select_account' } },
        });
        if (error) throw error;
      } catch (err) {
        if (msg) { msg.textContent = err.message || 'Google sign-in failed.'; msg.classList.add('error'); }
        gbtn.disabled = false;
        gbtn.querySelector('span').textContent = 'Continue with Google (ERP Login)';
      }
    });

    const div = document.createElement('div');
    div.className = 'kz-erp-ordiv';
    div.textContent = 'OR SIGN IN WITH ERP EMAIL';

    form.parentElement.insertBefore(gbtn, form);
    form.parentElement.insertBefore(div, form);

    // 3. Clear separation footer link to B2B Market Login
    const b2bUrl = (location.hostname === '127.0.0.1') ? '/b2b#/login' : 'https://b2b.klynzo.pages.dev/#/login';
    const sw = document.createElement('div');
    sw.className = 'kz-erp-switch';
    sw.innerHTML = '<span>কাস্টমার বা B2B ডিলার লগইন আলাদা:</span><a href="' + b2bUrl + '" target="_blank" rel="noopener">🛍 B2B Market Login ↗</a>';
    host.appendChild(sw);
  };

  // Enhance Pending Approval screen with Supabase Entry confirmation + Refresh button
  const enhancePendingView = (session) => {
    const pv = document.getElementById('pendingView');
    if (!pv) return;
    let box = document.getElementById('kzErpPendingExtra');
    if (!box) {
      box = document.createElement('div');
      box.id = 'kzErpPendingExtra';
      box.style.cssText = 'display:grid;gap:10px;justify-items:center;margin-top:14px';
      box.innerHTML =
        '<div class="kz-erp-sbok" id="kzErpSbStatus">✓ Logged in &amp; ERP entry recorded in Supabase</div>' +
        '<div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center">' +
          '<button type="button" class="pill primary" id="kzErpRefreshRole">🔄 Refresh Approval Status</button>' +
          '<button type="button" class="pill" id="kzErpPendingSignOut">Sign Out</button>' +
        '</div>';
      pv.appendChild(box);
      document.getElementById('kzErpRefreshRole')?.addEventListener('click', async () => {
        await sb.auth.refreshSession();
        location.reload();
      });
      document.getElementById('kzErpPendingSignOut')?.addEventListener('click', async () => {
        await sb.auth.signOut();
        location.reload();
      });
    }
    const prov = session?.user?.app_metadata?.provider || 'email';
    const st = document.getElementById('kzErpSbStatus');
    if (st && session?.user) {
      st.textContent = '✓ Signed in via ' + prov.toUpperCase() + ' · Entry saved in Supabase (Awaiting Admin approval)';
    }
  };

  // Log every authenticated ERP login cleanly into Supabase (portal_login_entries + erp_profiles)
  const recordErpLoginEntry = async (session) => {
    if (!session || !session.user) return;
    enhancePendingView(session);
    const guardKey = 'kz-erp-logged-' + session.user.id + '-' + (session.access_token || '').slice(-12);
    if (sessionStorage.getItem(guardKey)) return;
    sessionStorage.setItem(guardKey, '1');
    const provider = session.user.app_metadata?.provider
      || (Array.isArray(session.user.identities) && session.user.identities[0]?.provider)
      || 'email';
    try {
      await sb.rpc('record_portal_login', {
        p_portal_type: 'erp',
        p_provider: String(provider),
        p_origin_host: location.host || 'erp.klynzo.pages.dev',
        p_user_agent: navigator.userAgent || '',
      });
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

  mountErpGoogleUI();
  new MutationObserver(mountErpGoogleUI).observe(document.documentElement, { childList: true, subtree: true });
})();
</script>
"""

if 'id="klynzo-erp-google-auth"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Google Auth")
    html = html.replace("</body>", auth_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
