"""Storefront B2B Control Bridge (index.html only):
- Reads live B2B Market Control config published by Klynzo ERP (klynzo-b2b-market-cfg-v1)
- Renders live B2B Announcement Topbar, Hero Banner updates, Maintenance Mode overlay (when toggled in ERP)
- Adds a sleek 'B2B Wholesale Quote (RFQ)' modal whose requests flow directly into ERP -> B2B Market Control -> RFQs!
Strictly Storefront-only. Never injects Business AI into index.html.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

bridge_block = r"""<style id="klynzo-sf-b2b-bridge-style">
#kzB2bAnnBar{
  display:none;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;
  padding:8px 16px;background:linear-gradient(110deg,#064e3b,#0f766e 55%,#1d4ed8);
  color:#ecfdf5;font:700 12.5px/1.3 "Plus Jakarta Sans",Inter,system-ui,sans-serif;
  position:relative;z-index:1200;text-align:center;
}
#kzB2bAnnBar.show{display:flex}
#kzB2bRfqOpen{
  height:26px;padding:0 11px;border-radius:999px;border:1px solid rgba(255,255,255,.32);
  background:rgba(255,255,255,.16);color:#fff;font:800 11.5px/1 inherit;cursor:pointer;
}
#kzB2bRfqOpen:hover{background:#fff;color:#064e3b}
#kzB2bMaint{
  position:fixed;inset:0;z-index:2147483000;display:none;place-items:center;padding:24px;
  background:rgba(6,20,16,.94);backdrop-filter:blur(16px);color:#ecfdf5;text-align:center;
  font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;
}
#kzB2bMaint.show{display:grid}
#kzB2bRfqModal{
  position:fixed;inset:0;z-index:2147482500;display:none;place-items:center;padding:16px;
  background:rgba(2,12,9,.64);backdrop-filter:blur(8px);
}
#kzB2bRfqModal.open{display:grid}
.kz-rfqm-card{
  width:min(460px,94vw);padding:20px;border-radius:20px;background:#fff;color:#0f172a;
  box-shadow:0 24px 60px -18px rgba(0,0,0,.45);display:grid;gap:12px;
  font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;
}
.kz-rfqm-card h3{margin:0;font-size:18px;font-weight:850}
.kz-rfqm-card label{display:grid;gap:4px;font-size:12px;font-weight:700;color:#475569}
.kz-rfqm-card input,.kz-rfqm-card textarea{
  padding:9px 11px;border-radius:10px;border:1px solid #cbd5e1;font:600 13px/1.3 inherit;color:#0f172a;
}
.kz-rfqm-acts{display:flex;justify-content:flex-end;gap:8px;margin-top:4px}
.kz-rfqm-btn{height:36px;padding:0 14px;border-radius:10px;border:1px solid #cbd5e1;background:#fff;color:#334155;font:700 13px/1 inherit;cursor:pointer}
.kz-rfqm-btn.pri{background:linear-gradient(120deg,#065f46,#0f766e);color:#fff;border-color:transparent}
</style>
<script id="klynzo-sf-b2b-bridge">
(() => {
  if (location.protocol.startsWith('http') && location.pathname === '/b2b.html') {
    try { history.replaceState(null, '', '/b2b' + location.search + location.hash); } catch (e) {}
  }
  if (document.getElementById('kzB2bAnnBar')) return;
  const CFG_KEY = 'klynzo-b2b-market-cfg-v1';
  const RFQ_KEY = 'klynzo-b2b-rfqs-v1';
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };

  // Cross-subdomain live config handoff from erp.klynzo.pages.dev (#kzcfg=<base64>)
  try {
    const m = location.hash.match(/kzcfg=([A-Za-z0-9+/=_-]+)/);
    if (m && m[1]) {
      const parsed = JSON.parse(decodeURIComponent(escape(atob(m[1]))));
      if (parsed && typeof parsed === 'object') {
        saveJSON(CFG_KEY, parsed);
        history.replaceState(null, '', location.pathname + location.search);
      }
    }
  } catch (e) {}

  const erpHref = (location.hostname === '127.0.0.1') ? '/erp' : 'https://erp.klynzo.pages.dev';

  const bar = document.createElement('div');
  bar.id = 'kzB2bAnnBar';
  bar.innerHTML = '<span id="kzB2bAnnTxt"></span><button type="button" id="kzB2bRfqOpen">🏢 Request B2B Bulk Quote</button>';
  document.body.insertBefore(bar, document.body.firstChild);

  const maint = document.createElement('div');
  maint.id = 'kzB2bMaint';
  maint.innerHTML = '<div style="max-width:440px;display:grid;gap:12px"><div style="font-size:44px">🏢</div><h2 style="margin:0;font-size:24px">Klynzo Market Maintenance</h2><p style="margin:0;opacity:.8;font-size:14px">Storefront is temporarily paused from Klynzo ERP Control Center. We will be back shortly.</p><div><a href="' + erpHref + '" style="display:inline-flex;align-items:center;height:38px;padding:0 16px;border-radius:10px;background:#10b981;color:#022c22;font-weight:800;text-decoration:none">Open Klynzo ERP →</a></div></div>';
  document.body.appendChild(maint);

  const modal = document.createElement('div');
  modal.id = 'kzB2bRfqModal';
  modal.innerHTML =
    '<form class="kz-rfqm-card" id="kzSfRfqForm">' +
      '<div style="display:flex;justify-content:space-between;align-items:center"><h3>🏢 Request B2B Bulk Quote</h3><button type="button" id="kzSfRfqClose" style="border:0;background:none;font-size:22px;cursor:pointer;color:#64748b">×</button></div>' +
      '<div id="kzSfRfqMsg" style="display:none;padding:9px 11px;border-radius:10px;background:#dcfce7;color:#15803d;font-size:12.5px;font-weight:750"></div>' +
      '<label>Company / Shop Name<input name="buyer" required placeholder="e.g. Dhaka Retail Mart"></label>' +
      '<label>Phone / WhatsApp<input name="phone" required placeholder="017xxxxxxxx"></label>' +
      '<label>Product Name<input name="item" required placeholder="e.g. Silk Panjabi / Thermal Printer"></label>' +
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">' +
        '<label>Bulk Qty (pcs)<input name="qty" type="number" min="5" value="25" required></label>' +
        '<label>Target Unit Price (৳)<input name="targetPrice" type="number" min="1" value="1500" required></label>' +
      '</div>' +
      '<label>Delivery / Notes<textarea name="note" rows="2" placeholder="Location, sizes, preferred delivery date…"></textarea></label>' +
      '<div class="kz-rfqm-acts"><button type="button" class="kz-rfqm-btn" id="kzSfRfqCancel">Cancel</button><button type="submit" class="kz-rfqm-btn pri">Send to Klynzo B2B Desk →</button></div>' +
    '</form>';
  document.body.appendChild(modal);

  const applyB2bConfig = () => {
    const cfg = readJSON(CFG_KEY, null);
    if (!cfg) return;
    const txt = document.getElementById('kzB2bAnnTxt');
    const rbtn = document.getElementById('kzB2bRfqOpen');
    if (txt) txt.textContent = cfg.announceText || '🏢 B2B Wholesale Active';
    if (rbtn) rbtn.style.display = cfg.rfqBtnOn === false ? 'none' : '';
    bar.classList.toggle('show', !!cfg.announceOn);
    maint.classList.toggle('show', cfg.mode === 'maintenance');

    // Sync Hero Flash Sale Banner text if present
    if (cfg.heroTitle) {
      const h = document.querySelector('.hero h1, .hero h2, .flash-hero h1, .banner h1, .banner h2');
      if (h) h.textContent = cfg.heroTitle;
    }
    if (cfg.heroSub) {
      const sp = document.querySelector('.hero p, .flash-hero p, .banner p');
      if (sp) sp.textContent = cfg.heroSub;
    }
  };

  document.getElementById('kzB2bRfqOpen')?.addEventListener('click', () => { modal.classList.add('open'); });
  ['kzSfRfqClose', 'kzSfRfqCancel'].forEach(id => document.getElementById(id)?.addEventListener('click', () => modal.classList.remove('open')));
  modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });
  document.getElementById('kzSfRfqForm')?.addEventListener('submit', e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const list = readJSON(RFQ_KEY, []);
    const id = 'RFQ-2026-' + String(list.length + 1).padStart(2, '0');
    list.unshift({
      id,
      buyer: String(fd.get('buyer') || '').trim(),
      phone: String(fd.get('phone') || '').trim(),
      item: String(fd.get('item') || '').trim(),
      qty: Number(fd.get('qty') || 10),
      targetPrice: Number(fd.get('targetPrice') || 0),
      offerPrice: Number(fd.get('targetPrice') || 0),
      status: 'Open',
      date: new Date().toISOString().slice(0, 10),
      note: String(fd.get('note') || '').trim(),
    });
    saveJSON(RFQ_KEY, list);
    const msg = document.getElementById('kzSfRfqMsg');
    if (msg) { msg.style.display = 'block'; msg.textContent = '✓ Quote Request ' + id + ' sent to Klynzo ERP B2B Desk!'; }
    e.target.reset();
    setTimeout(() => modal.classList.remove('open'), 1300);
  });

  window.addEventListener('storage', ev => { if (ev.key === CFG_KEY) applyB2bConfig(); });
  applyB2bConfig();
  setTimeout(applyB2bConfig, 600);

  // Pull live B2B Market config published by erp.klynzo.pages.dev from Supabase klynzo_erp_config
  const syncFromSupabase = async () => {
    const sb = window.__kzB2bClient;
    if (!sb) return;
    try {
      const { data } = await sb.from('klynzo_erp_config').select('value').eq('key', 'b2b_market_cfg').maybeSingle();
      if (data && data.value && typeof data.value === 'object') {
        saveJSON(CFG_KEY, data.value);
        applyB2bConfig();
      }
    } catch (e) {}
  };

  // Record separate B2B Market login entries into Supabase (portal_type = 'b2b')
  const logB2bLogin = async (session) => {
    const sb = window.__kzB2bClient;
    if (!sb || !session || !session.user) return;
    const gk = 'kz-b2b-logged-' + session.user.id + '-' + (session.access_token || '').slice(-12);
    if (sessionStorage.getItem(gk)) return;
    sessionStorage.setItem(gk, '1');
    const provider = session.user.app_metadata?.provider
      || (Array.isArray(session.user.identities) && session.user.identities[0]?.provider)
      || 'email';
    try {
      await sb.rpc('record_portal_login', {
        p_portal_type: 'b2b',
        p_provider: String(provider),
        p_origin_host: location.host || 'b2b.klynzo.pages.dev',
        p_user_agent: navigator.userAgent || '',
      });
    } catch (e) {}
  };

  // Show clear Separate B2B Login badge + link to separate ERP login cleanly on .sec card
  const enhanceB2bLoginCard = () => {
    const gbtn = document.querySelector('[data-act="google"]');
    if (!gbtn) return;
    const box = gbtn.closest('.sec') || gbtn.closest('form, section');
    if (!box || box.dataset.kzB2bCardDone === '1' || document.getElementById('kzB2bSepLoginNote')) return;
    box.dataset.kzB2bCardDone = '1';
    const badge = document.createElement('div');
    badge.id = 'kzB2bSepLoginNote';
    badge.style.cssText = 'display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.28);color:#047857;font:800 11px/1 "Plus Jakarta Sans",system-ui,sans-serif;letter-spacing:.05em;margin-bottom:10px';
    badge.textContent = 'B2B MARKET LOGIN · SEPARATE FROM ERP';
    box.insertBefore(badge, box.firstChild);

    const foot = document.createElement('div');
    foot.style.cssText = 'margin-top:12px;padding-top:10px;border-top:1px solid rgba(148,163,184,.25);display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;font-size:12px;color:#64748b';
    foot.innerHTML = '<span>ERP / Seller ওয়ার্কস্পেস লগইন আলাদা:</span><a href="' + erpHref + '" target="_blank" rel="noopener" style="color:#2563eb;font-weight:800;text-decoration:none">ERP Login (Google) ↗</a>';
    box.appendChild(foot);
  };

  const hookB2bSb = () => {
    const sb = window.__kzB2bClient;
    if (!sb) { setTimeout(hookB2bSb, 350); return; }
    syncFromSupabase();
    sb.auth.onAuthStateChange((ev, session) => {
      if (session && (ev === 'SIGNED_IN' || ev === 'INITIAL_SESSION')) logB2bLogin(session);
    });
    sb.auth.getSession().then(({ data }) => { if (data?.session) logB2bLogin(data.session); });
  };
  const rewriteCrossLinks = () => {
    if (location.hostname === '127.0.0.1') return;
    document.querySelectorAll('a[href]').forEach(a => {
      const h = (a.getAttribute('href') || '').trim();
      if (/^(?:\.?\/)?(?:seller\.html|erp\.html|erp)$/.test(h)) {
        a.setAttribute('href', 'https://erp.klynzo.pages.dev');
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
      } else if (/^(?:\.?\/)?(?:downloads\.html|downloads)$/.test(h)) {
        a.setAttribute('href', 'https://klynzo.pages.dev/downloads');
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
      }
    });
  };

  let mutRaf = 0;
  const scheduleDomEnhance = () => {
    if (mutRaf) return;
    mutRaf = requestAnimationFrame(() => {
      mutRaf = 0;
      enhanceB2bLoginCard();
      rewriteCrossLinks();
    });
  };

  hookB2bSb();
  enhanceB2bLoginCard();
  rewriteCrossLinks();
  new MutationObserver(scheduleDomEnhance).observe(document.documentElement, { childList: true, subtree: true });
})();
</script>
"""

if 'id="klynzo-sf-b2b-bridge"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for Storefront B2B Bridge")
    html = html.replace("</body>", bridge_block + "</body>", 1)
p.write_text(html, encoding="utf-8")

# Also isolate sibling app.js Supabase storageKey ('klynzo-b2b-auth-v1') & patch all B2B auth/OAuth/PKCE/boot race bugs
app_js = p.parent / "app.js"
if app_js.exists():
    js = app_js.read_text(encoding="utf-8")

    # 1. Isolate Supabase auth client storageKey + expose window.__kzB2bClient
    old_sb = 'const sb=window.supabase.createClient(SUPABASE_URL,SUPABASE_KEY,{auth:{flowType:"pkce",detectSessionInUrl:false,persistSession:true,autoRefreshToken:true}});'
    new_sb = 'const sb=window.supabase.createClient(SUPABASE_URL,SUPABASE_KEY,{auth:{storageKey:"klynzo-b2b-auth-v1",flowType:"pkce",detectSessionInUrl:false,persistSession:true,autoRefreshToken:true}});window.__kzB2bClient=sb;'
    if old_sb in js:
        js = js.replace(old_sb, new_sb, 1)
    elif 'window.__kzB2bClient=sb;' not in js:
        raise SystemExit("Could not find B2B app.js Supabase createClient init")

    # 2. Never show login form to an already-logged-in user
    old_case_login = 'case"login":html=pLogin();break;'
    new_case_login = 'case"login":if(S.user){const dest=S.pendingCheckout?"#/checkout":"#/me";S.pendingCheckout=false;history.replaceState(null,"",location.pathname+dest);html=dest==="#/checkout"?pCheckout():pMe();}else html=pLogin();break;'
    if old_case_login in js:
        js = js.replace(old_case_login, new_case_login, 1)
    elif 'if(S.user){const dest=S.pendingCheckout?"#/checkout":"#/me";' not in js:
        raise SystemExit("Could not find B2B app.js case\"login\"")

    # 3. Reset error color & clean loading state inside submitAuth()
    old_submit = (
        'async function submitAuth(){\n'
        ' const d=Object.fromEntries(new FormData($("#af"))),err=$("#aerr"),btn=$("#asub"),su=S.authMode==="signup";\n'
        ' const email=(d.email||"").trim().toLowerCase();if(!email||!d.password){err.textContent="ইমেইল ও পাসওয়ার্ড দিন।";return}\n'
        ' if(su&&!(d.name||"").trim()){err.textContent="আপনার নাম লিখুন।";return}\n'
        ' btn.disabled=true;err.textContent="";\n'
        ' try{\n'
        '  const r=su?await sb.auth.signUp({email,password:d.password,options:{data:{full_name:d.name.trim()}}}):await sb.auth.signInWithPassword({email,password:d.password});\n'
        '  if(r.error){err.textContent=authMsg(r.error);return}\n'
        '  if(su&&!r.data.session){err.style.color="var(--ok)";err.textContent="ইমেইলে পাঠানো link চাপলে অ্যাকাউন্ট চালু হবে।";return}\n'
        ' }catch(e){err.textContent=authMsg(e)}finally{btn.disabled=false}\n'
        '}'
    )
    new_submit = (
        'async function submitAuth(){\n'
        ' const form=$("#af");if(!form)return;\n'
        ' const d=Object.fromEntries(new FormData(form)),err=$("#aerr"),btn=$("#asub"),su=S.authMode==="signup";\n'
        ' if(!err||!btn||btn.disabled)return;\n'
        ' err.style.color="";\n'
        ' const email=(d.email||"").trim().toLowerCase();if(!email||!d.password){err.textContent="ইমেইল ও পাসওয়ার্ড দিন।";return}\n'
        ' if(su&&!(d.name||"").trim()){err.textContent="আপনার নাম লিখুন।";return}\n'
        ' const prevTxt=btn.textContent;btn.disabled=true;btn.textContent="অপেক্ষা করুন…";err.textContent="";\n'
        ' try{\n'
        '  const r=su?await sb.auth.signUp({email,password:d.password,options:{data:{full_name:d.name.trim()}}}):await sb.auth.signInWithPassword({email,password:d.password});\n'
        '  if(r.error){err.textContent=authMsg(r.error);return}\n'
        '  if(su&&!r.data.session){err.style.color="var(--ok)";err.textContent="ইমেইলে পাঠানো link চাপলে অ্যাকাউন্ট চালু হবে।";return}\n'
        ' }catch(e){err.textContent=authMsg(e)}finally{if(document.body.contains(btn)){btn.disabled=false;btn.textContent=prevTxt}}\n'
        '}'
    )
    if old_submit in js:
        js = js.replace(old_submit, new_submit, 1)
    elif 'err.style.color="";' not in js:
        raise SystemExit("Could not find B2B app.js submitAuth()")

    # 4. Guard googleLogin() against PKCE double-clicks & reset button on pageshow (Back button)
    old_google = (
        'async function googleLogin(){\n'
        ' try{\n'
        '  const redirectTo=native?APP_SCHEME+"://auth":location.origin;\n'
        '  const {data,error}=await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo,skipBrowserRedirect:native}});\n'
        '  if(error)throw error;if(native&&data?.url)await openExternal(data.url);\n'
        ' }catch(e){const el=$("#aerr");if(el)el.textContent=authMsg(e)}\n'
        '}'
    )
    new_google = (
        'let _kzGoogleBusy=false;\n'
        'const _kzUsedCodes=new Set();\n'
        'function _kzResetGoogleBtn(){_kzGoogleBusy=false;const gb=$("[data-act=\\"google\\"]");if(gb){gb.disabled=false;gb.dataset.kzBusy="";if(gb.dataset.kzLabel)gb.lastChild&&(gb.lastChild.textContent=gb.dataset.kzLabel)}}\n'
        'window.addEventListener("pageshow",_kzResetGoogleBtn);\n'
        'async function googleLogin(){\n'
        ' if(_kzGoogleBusy)return;\n'
        ' _kzGoogleBusy=true;\n'
        ' const gb=$("[data-act=\\"google\\"]");\n'
        ' if(gb){gb.disabled=true;gb.dataset.kzBusy="1";if(!gb.dataset.kzLabel)gb.dataset.kzLabel=gb.lastChild?.textContent||"Google দিয়ে চালিয়ে যান";if(gb.lastChild)gb.lastChild.textContent="Google-এ সংযুক্ত হচ্ছে…"}\n'
        ' try{\n'
        '  const redirectTo=native?APP_SCHEME+"://auth":location.origin;\n'
        '  const {data,error}=await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo,skipBrowserRedirect:native}});\n'
        '  if(error)throw error;if(native&&data?.url)await openExternal(data.url);\n'
        ' }catch(e){_kzResetGoogleBtn();const el=$("#aerr");if(el){el.style.color="";el.textContent=authMsg(e)}}\n'
        '}'
    )
    if old_google in js:
        js = js.replace(old_google, new_google, 1)
    elif 'let _kzGoogleBusy=false;' not in js:
        raise SystemExit("Could not find B2B app.js googleLogin()")

    # 5. Deduplicate Android handleDeepLink code exchange
    old_dl = 'try{const u=new URL(url.replace(APP_SCHEME+"://","https://x/")),code=u.searchParams.get("code");if(code){const {error}=await sb.auth.exchangeCodeForSession(code);if(error)throw error;toast("লগইন সফল হয়েছে ✓")}}catch(e){toast("লগইন সম্পন্ন করা যায়নি")}'
    new_dl = 'try{const u=new URL(url.replace(APP_SCHEME+"://","https://x/")),code=u.searchParams.get("code");if(code&&!_kzUsedCodes.has(code)){_kzUsedCodes.add(code);const {error}=await sb.auth.exchangeCodeForSession(code);if(error)throw error;toast("লগইন সফল হয়েছে ✓")}}catch(e){_kzResetGoogleBtn();toast("লগইন সম্পন্ন করা যায়নি")}'
    if old_dl in js:
        js = js.replace(old_dl, new_dl, 1)
    elif '_kzUsedCodes.has(code)' not in js:
        raise SystemExit("Could not find B2B app.js handleDeepLink()")

    # 6. Fix handleWebOAuthReturn(): show clean loader & navigate to #/me or #/checkout (NEVER #/login on success!)
    old_oauth = (
        'async function handleWebOAuthReturn(){\n'
        ' if(native)return;\n'
        ' try{\n'
        '  const q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.replace(/^#\\/?/,"").replace(/^[^?]*\\?/,""));\n'
        '  const code=q.get("code"),errD=q.get("error_description")||h.get("error_description")||q.get("error");\n'
        '  if(!code&&!errD)return;\n'
        '  const clean=()=>history.replaceState(null,"",location.pathname+(location.hash&&!/access_token|error/.test(location.hash)?location.hash:"#/login"));\n'
        '  if(code){\n'
        '   const {error}=await sb.auth.exchangeCodeForSession(code);\n'
        '   clean();\n'
        '   if(error)throw error;\n'
        '   toast("লগইন সফল হয়েছে ✓");\n'
        '  }else{clean();toast("Google লগইন ব্যর্থ: "+errD)}\n'
        ' }catch(e){console.error("OAuth exchange failed",e);toast("লগইন সম্পন্ন করা যায়নি: "+(e.message||e))}\n'
        '}'
    )
    new_oauth = (
        'async function handleWebOAuthReturn(){\n'
        ' if(native)return;\n'
        ' try{\n'
        '  const q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.replace(/^#\\/?/,"").replace(/^[^?]*\\?/,""));\n'
        '  const code=q.get("code"),errD=q.get("error_description")||h.get("error_description")||q.get("error")||h.get("error");\n'
        '  if(!code&&!errD)return;\n'
        '  const root=$("#app");\n'
        '  if(code){\n'
        '   if(_kzUsedCodes.has(code))return;\n'
        '   _kzUsedCodes.add(code);\n'
        '   if(root)root.innerHTML=\'<div style="min-height:70dvh;display:grid;place-items:center;padding:24px;text-align:center"><div><strong style="font-size:16px">Google দিয়ে লগইন যাচাই হচ্ছে…</strong><p style="color:var(--muted,#64748b);font-size:13px;margin:6px 0 0">অনুগ্রহ করে এক মুহূর্ত অপেক্ষা করুন</p></div></div>\';\n'
        '   const {error}=await sb.auth.exchangeCodeForSession(code);\n'
        '   if(error){history.replaceState(null,"",location.pathname+"#/login");throw error;}\n'
        '   const dest=S.pendingCheckout?"#/checkout":"#/me";S.pendingCheckout=false;\n'
        '   history.replaceState(null,"",location.pathname+dest);\n'
        '   toast("লগইন সফল হয়েছে ✓");\n'
        '  }else{\n'
        '   history.replaceState(null,"",location.pathname+"#/login");\n'
        '   _kzResetGoogleBtn();\n'
        '   toast("Google লগইন ব্যর্থ: "+errD);\n'
        '  }\n'
        ' }catch(e){console.error("OAuth exchange failed",e);_kzResetGoogleBtn();history.replaceState(null,"",location.pathname+"#/login");toast("লগইন সম্পন্ন করা যায়নি: "+(e.message||e))}\n'
        '}'
    )
    if old_oauth in js:
        js = js.replace(old_oauth, new_oauth, 1)
    elif 'Google দিয়ে লগইন যাচাই হচ্ছে…' not in js:
        raise SystemExit("Could not find B2B app.js handleWebOAuthReturn()")

    # 7. Gate onAuthStateChange routing until booted=true & ignore TOKEN_REFRESHED (same user ID)
    old_boot = (
        'async function boot(){\n'
        ' const th=ls.get("kz.theme",null);if(th)document.documentElement.dataset.theme=th;\n'
        ' sb.auth.onAuthStateChange((_ev,session)=>{\n'
        '  const was=S.user?.id;S.user=session?.user||null;\n'
        '  if(S.user&&!was){S.ordersCache=null;if(location.hash==="#/login"||location.hash==="#/checkout"){history.replaceState(null,"",S.pendingCheckout||location.hash==="#/checkout"?"#/checkout":"#/me");S.pendingCheckout=false;route()}else if(S.pendingCheckout){S.pendingCheckout=false;go("#/checkout")}else route(true)}\n'
        '  else if(!S.user&&was)route(true);\n'
        ' });\n'
        ' await handleWebOAuthReturn();\n'
        ' await refreshUser();\n'
        ' route();'
    )
    new_boot = (
        'async function boot(){\n'
        ' const th=ls.get("kz.theme",null);if(th)document.documentElement.dataset.theme=th;\n'
        ' let booted=false;\n'
        ' sb.auth.onAuthStateChange((_ev,session)=>{\n'
        '  const was=S.user?.id;S.user=session?.user||null;\n'
        '  if(!booted)return;\n'
        '  if(S.user?.id===was)return;\n'
        '  if(S.user&&!was){S.ordersCache=null;if(location.hash==="#/login"||location.hash==="#/checkout"){history.replaceState(null,"",S.pendingCheckout||location.hash==="#/checkout"?"#/checkout":"#/me");S.pendingCheckout=false;route()}else if(S.pendingCheckout){S.pendingCheckout=false;go("#/checkout")}else route(true)}\n'
        '  else if(!S.user&&was)route(true);\n'
        ' });\n'
        ' await handleWebOAuthReturn();\n'
        ' await refreshUser();\n'
        ' booted=true;\n'
        ' route();'
    )
    if old_boot in js:
        js = js.replace(old_boot, new_boot, 1)
    elif 'let booted=false;' not in js:
        raise SystemExit("Could not find B2B app.js boot()")

    app_js.write_text(js, encoding="utf-8")

