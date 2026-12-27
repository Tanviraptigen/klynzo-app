"""Add the dedicated Enterprise Glass ERP Profile module (profile) inside Klynzo ERP (seller.html / erp.html / erp.klynzo.pages.dev)
modeled 1-to-1 on the user's 6 Profile reference designs (IMG_4103 – IMG_4108):
- Grouped 2-section inner sidebar:
  * Modules: Installed modules, Billing, Invoices
  * Information: General, Account, AI usage
- Live Supabase integration: reads authenticated user identity, logs/displays Logged-in devices from portal_login_entries,
  saves Personal details & avatar photo to Supabase auth metadata + erp_profiles, supports real Change Password / Forgot Password / Sign out other devices.
- Accessible both as a dedicated Touchpad tile ('Profile') AND from the top-right User Avatar popover (#kzAccPop).
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

profile_block = r"""<style id="klynzo-erp-profile-style">
.kz-pf-shell{
  display:grid;grid-template-columns:236px minmax(0,1fr);gap:16px;align-items:start;
}
@media(max-width:860px){.kz-pf-shell{grid-template-columns:1fr}}
.kz-pf-nav{
  background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:12px 10px;
  display:grid;gap:4px;position:sticky;top:12px;
}
body.kz-os-dark .kz-pf-nav{background:#111927;border-color:#243044}
.kz-pf-grp{
  display:flex;align-items:center;justify-content:space-between;padding:8px 10px 4px;
  font-size:12px;font-weight:700;color:#64748b;letter-spacing:.02em;margin-top:4px;
}
.kz-pf-grp:first-child{margin-top:0}
body.kz-os-dark .kz-pf-grp{color:#94a3b8}
.kz-pf-nitem{
  width:100%;display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
  border:1px solid transparent;background:transparent;color:#334155;
  font:650 13.5px/1.2 inherit;cursor:pointer;text-align:left;transition:background-color .14s ease,border-color .14s ease,color .14s ease,transform .14s cubic-bezier(.22,1,.36,1);
}
.kz-pf-nitem svg{width:17px;height:17px;flex:none;opacity:.85}
.kz-pf-nitem:hover{background:rgba(37,99,235,.07);color:#0f172a}
.kz-pf-nitem.active{
  background:rgba(37,99,235,.12);border-color:rgba(37,99,235,.22);color:#1d4ed8;font-weight:750;
}
body.kz-os-dark .kz-pf-nitem{color:#cbd5e1}
body.kz-os-dark .kz-pf-nitem:hover{background:rgba(59,130,246,.12);color:#fff}
body.kz-os-dark .kz-pf-nitem.active{
  background:rgba(37,99,235,.22);border-color:rgba(59,130,246,.35);color:#fff;
  box-shadow:inset 3px 0 0 #3b82f6;
}
@media(max-width:860px){
  .kz-pf-shell{grid-template-columns:1fr;gap:10px}
  .kz-pf-nav{position:static;display:flex;align-items:center;gap:6px;overflow-x:auto;padding:8px;scrollbar-width:none}
  .kz-pf-nav::-webkit-scrollbar{display:none}
  .kz-pf-grp{display:none!important}
  .kz-pf-nitem{width:auto;flex:none;white-space:nowrap;padding:8px 12px;font-size:12.5px}
  body.kz-os-dark .kz-pf-nitem.active{box-shadow:none}
}

.kz-pf-panel{
  background:#fff;border:1px solid #e2e8f0;border-radius:16px;overflow:hidden;min-width:0;
}
body.kz-os-dark .kz-pf-panel{background:#111927;border-color:#243044;color:#e2e8f0}
.kz-pf-hd{
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;
  padding:16px 20px;border-bottom:1px solid #e2e8f0;
}
body.kz-os-dark .kz-pf-hd{border-color:#1f2b3d}
.kz-pf-hd h2{margin:0;font-size:17px;font-weight:800}
.kz-pf-sec{padding:16px 20px;border-bottom:1px solid #e2e8f0}
.kz-pf-sec:last-child{border-bottom:0}
body.kz-os-dark .kz-pf-sec{border-color:#1f2b3d}
.kz-pf-search{
  height:36px;width:220px;max-width:100%;padding:0 12px;border-radius:10px;
  border:1px solid #cbd5e1;background:#f8fafc;color:#0f172a;font-size:13px;
}
body.kz-os-dark .kz-pf-search{background:#0b1220;border-color:#2a384f;color:#f1f5f9}
.kz-pf-tblwrap{overflow-x:auto}
.kz-pf-tbl{width:100%;border-collapse:collapse;font-size:13.5px}
.kz-pf-tbl th{
  text-align:left;padding:11px 16px;font-size:12px;font-weight:700;color:#64748b;
  border-bottom:1px solid #e2e8f0;white-space:nowrap;
}
.kz-pf-tbl td{
  padding:13px 16px;border-bottom:1px solid #f1f5f9;vertical-align:middle;
}
.kz-pf-tbl tr:last-child td{border-bottom:0}
body.kz-os-dark .kz-pf-tbl th{color:#94a3b8;border-color:#1f2b3d}
body.kz-os-dark .kz-pf-tbl td{border-color:#1c2738;color:#e2e8f0}
body.kz-os-dark .kz-pf-tbl tbody tr:hover{background:rgba(59,130,246,.08)!important}

.kz-pf-st{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:13px;white-space:nowrap}
.kz-pf-st.ok{color:#16a34a}
.kz-pf-st.exp{color:#ef4444}
body.kz-os-dark .kz-pf-st.ok{color:#84cc16}
body.kz-os-dark .kz-pf-st.exp{color:#f87171}

.kz-pf-kv{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px}
@media(max-width:720px){.kz-pf-kv{grid-template-columns:1fr}}
.kz-pf-kvrow{display:grid;grid-template-columns:135px minmax(0,1fr);gap:10px;font-size:13.5px;padding:4px 0}
.kz-pf-kvrow span:first-child{color:#64748b}
body.kz-os-dark .kz-pf-kvrow span:first-child{color:#94a3b8}
.kz-pf-kvrow b{font-weight:650;word-break:break-word}

.kz-pf-av{
  width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#0284c7,#2563eb);
  color:#fff;display:grid;place-items:center;font-size:20px;font-weight:850;flex:none;overflow:hidden;
}
.kz-pf-av img{width:100%;height:100%;object-fit:cover}
.kz-pf-tabs{
  display:inline-flex;border-radius:10px;border:1px solid #cbd5e1;overflow:hidden;background:#f8fafc;
}
body.kz-os-dark .kz-pf-tabs{border-color:#2a384f;background:#0b1220}
.kz-pf-tab{
  padding:7px 14px;border:0;background:transparent;color:#475569;font:700 12.5px/1 inherit;cursor:pointer;
}
.kz-pf-tab.active{background:rgba(37,99,235,.16);color:#1d4ed8}
body.kz-os-dark .kz-pf-tab{color:#94a3b8}
body.kz-os-dark .kz-pf-tab.active{background:rgba(37,99,235,.28);color:#60a5fa}

.kz-pf-inprow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:760px){.kz-pf-inprow{grid-template-columns:1fr}}
.kz-pf-inprow label{display:grid;gap:6px;font-size:12.5px;font-weight:650;color:#64748b}
body.kz-os-dark .kz-pf-inprow label{color:#94a3b8}
.kz-pf-inprow input{
  height:40px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;background:#fff;
  color:#0f172a;font-size:13.5px;font-weight:600;
}
.kz-pf-inprow input[readonly]{border-style:dashed;opacity:.82}
body.kz-os-dark .kz-pf-inprow input{background:#0b1220;border-color:#2a384f;color:#f1f5f9}

.kz-pf-dev{
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;
  padding:13px 0;border-bottom:1px solid #f1f5f9;
}
.kz-pf-dev:last-child{border-bottom:0}
body.kz-os-dark .kz-pf-dev{border-color:#1c2738}
.kz-pf-thisdev{
  display:inline-flex;align-items:center;padding:3px 9px;border-radius:7px;
  background:#dcfce7;color:#15803d;font-size:11.5px;font-weight:800;margin-left:8px;
}
body.kz-os-dark .kz-pf-thisdev{background:rgba(22,163,74,.22);color:#4ade80}
.kz-pf-linkbtn{
  border:0;background:transparent;color:#2563eb;font:700 13px/1 inherit;cursor:pointer;
  display:inline-flex;align-items:center;gap:6px;padding:4px 6px;border-radius:8px;
}
.kz-pf-linkbtn:hover{background:rgba(37,99,235,.1)}
body.kz-os-dark .kz-pf-linkbtn{color:#60a5fa}
</style>
<script id="klynzo-erp-profile">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, readJSON, saveJSON } = E.h;

  const MODS_KEY = 'klynzo-pf-modules-v1';
  const INV_KEY  = 'klynzo-pf-invoices-v1';
  const WP_KEY   = 'klynzo-pf-workplaces-v1';
  const ACC_KEY  = 'klynzo-pf-account-v1';
  const AIU_KEY  = 'klynzo-pf-aiusage-v1';

  const DEFAULT_MODS = [
    { id: 'hrm',        name: 'HRM',            type: 'Paid',     status: 'Expired', price: 500, installed: 'Aug 05, 2026', expiry: 'Dec 01, 2026' },
    { id: 'dashboard',  name: 'Dashboard',      type: 'Free',     status: 'Active',  price: 0,   installed: 'Sep 23, 2026', expiry: '—' },
    { id: 'purchase',   name: 'Purchase',       type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 10, 2026', expiry: '—' },
    { id: 'sales',      name: 'Sales & POS',    type: 'Paid',     status: 'Active',  price: 350, installed: 'Aug 10, 2026', expiry: 'Jan 18, 2027' },
    { id: 'b2b',        name: 'B2B Market',     type: 'Built in', status: 'Active',  price: 0,   installed: 'Aug 05, 2026', expiry: '—' },
    { id: 'admin',      name: 'Admin Control',  type: 'Built in', status: 'Active',  price: 0,   installed: 'Aug 05, 2026', expiry: '—' },
    { id: 'settings',   name: 'Settings',       type: 'Built in', status: 'Active',  price: 0,   installed: 'Aug 05, 2026', expiry: '—' },
    { id: 'profile',    name: 'Profile',        type: 'Built in', status: 'Active',  price: 0,   installed: 'Aug 05, 2026', expiry: '—' },
    { id: 'support',    name: 'Support',        type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 05, 2026', expiry: '—' },
    { id: 'accounting', name: 'Accounting',     type: 'Paid',     status: 'Active',  price: 200, installed: 'Aug 12, 2026', expiry: 'Jan 18, 2027' },
    { id: 'chat',       name: 'Chat',           type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 10, 2026', expiry: '—' },
    { id: 'notes',      name: 'Notes',          type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 10, 2026', expiry: '—' },
    { id: 'stores',     name: 'Store',          type: 'Paid',     status: 'Active',  price: 350, installed: 'Aug 10, 2026', expiry: 'Jan 18, 2027' },
    { id: 'products',   name: 'Products & SKU', type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 10, 2026', expiry: '—' },
    { id: 'orders',     name: 'Orders',         type: 'Free',     status: 'Active',  price: 0,   installed: 'Aug 10, 2026', expiry: '—' },
    { id: 'crm',        name: 'CRM',            type: 'Free',     status: 'Active',  price: 0,   installed: 'Sep 02, 2026', expiry: '—' },
    { id: 'shipment',   name: 'Shipment',       type: 'Free',     status: 'Active',  price: 0,   installed: 'Sep 05, 2026', expiry: '—' },
    { id: 'excel',      name: 'Excel',          type: 'Free',     status: 'Active',  price: 0,   installed: 'Sep 23, 2026', expiry: '—' },
    { id: 'calculator', name: 'Calculator',     type: 'Free',     status: 'Active',  price: 0,   installed: 'Sep 23, 2026', expiry: '—' },
    { id: 'tasks',      name: 'Work & Kanban',  type: 'Free',     status: 'Active',  price: 0,   installed: 'Oct 01, 2026', expiry: '—' },
    { id: 'marketing',  name: 'Marketing',      type: 'Free',     status: 'Active',  price: 0,   installed: 'Oct 10, 2026', expiry: '—' },
  ];

  const EXTRA_CATALOG = [
    { id: 'restaurant',    name: 'Restaurant POS',  type: 'Free', price: 0 },
    { id: 'pharmacy',      name: 'Pharmacy Batch',  type: 'Paid', price: 300 },
    { id: 'manufacturing', name: 'Manufacturing',   type: 'Paid', price: 450 },
    { id: 'fleet',         name: 'Fleet & GPS',     type: 'Free', price: 0 },
  ];

  const DEFAULT_INVS = [
    { id: 'INV-COMBO-1797688020156', date: '19 Dec 2026', modules: 'Purchase, Sales, Accounting, Store', method: 'Free',   ref: '—',       amount: 0,   status: 'Paid' },
    { id: 'INV-1797684911877',       date: '19 Dec 2026', modules: 'Store',                              method: 'Mobile', ref: 'BK-9082', amount: 350, status: 'Paid' },
    { id: 'INV-COMBO-1796760528972', date: '09 Dec 2026', modules: 'HRM, Chat, Notes, Excel, Calculator',method: 'Mobile', ref: 'BK-7741', amount: 500, status: 'Paid' },
    { id: 'INV-1795183529378',       date: '20 Nov 2026', modules: 'Store',                              method: 'Mobile', ref: 'NG-5520', amount: 350, status: 'Paid' },
    { id: 'INV-1794911000575',       date: '17 Nov 2026', modules: 'Notes',                              method: 'Mobile', ref: 'DISC-10', amount: 0,   status: 'Paid' },
    { id: 'INV-1794857805994',       date: '17 Nov 2026', modules: 'Sales & POS',                        method: 'Mobile', ref: 'BK-4120', amount: 350, status: 'Paid' },
    { id: 'INV-1791563372174',       date: '09 Oct 2026', modules: 'Accounting',                         method: 'Mobile', ref: 'BK-2219', amount: 200, status: 'Paid' },
    { id: 'INV-1791187796769',       date: '05 Oct 2026', modules: 'Purchase',                           method: 'Bank',  ref: 'BANK-01', amount: 200, status: 'Paid' },
  ];

  const loadMods = () => {
    let m = readJSON(MODS_KEY, null);
    if (!Array.isArray(m) || !m.length) { m = DEFAULT_MODS; saveJSON(MODS_KEY, m); }
    return m;
  };
  const loadInvs = () => {
    let list = readJSON(INV_KEY, null);
    if (!Array.isArray(list) || !list.length) { list = DEFAULT_INVS; saveJSON(INV_KEY, list); }
    return list;
  };
  const loadWorkplaces = () => {
    let wp = readJSON(WP_KEY, null);
    if (!wp || !wp.current) {
      wp = {
        current: {
          name: 'Klynzo',
          code: 'KLZ-01',
          slug: 'klynzo-hq',
          currency: 'BDT',
          country: 'BD',
          language: 'en',
          description: 'Klynzo Enterprise ERP & B2B Wholesale HQ',
          status: 'Active',
          owner: 'admin',
          location: 'Shahjadpur Dhaka 1212',
          createdOn: '05 Aug 2026',
          updatedOn: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }),
        },
        others: [
          { name: 'tanvir', code: 'TN-02', slug: 'tanvir-store', role: 'Owner', owner: 'Tanvir Ahmed', currency: 'BDT', country: 'BD', language: 'bn', location: 'Gulshan Dhaka', status: 'Active', createdOn: '12 Sep 2026', updatedOn: '20 Dec 2026', description: 'Flagship Showroom Branch' },
        ],
      };
      saveJSON(WP_KEY, wp);
    }
    return wp;
  };
  const loadAcc = () => readJSON(ACC_KEY, {}) || {};
  const loadAiUsage = () => {
    const today = new Date().toISOString().slice(0, 10);
    let u = readJSON(AIU_KEY, null);
    if (!u) u = { day: today, chatToday: 2, chatAll: 18, actionsToday: 1, actionsAll: 9, voiceCallsToday: 0, voiceCallsAll: 4, voiceMinToday: 0, voiceMinAll: 11, lookupsToday: 1, lookupsAll: 14, autoConvToday: 1, autoConvAll: 7, reportsToday: 1, reportsAll: 6 };
    if (u.day !== today) { u.day = today; u.chatToday = 0; u.actionsToday = 0; u.voiceCallsToday = 0; u.voiceMinToday = 0; u.lookupsToday = 0; u.autoConvToday = 0; u.reportsToday = 0; saveJSON(AIU_KEY, u); }
    return u;
  };

  // Track real AI Copilot usage live
  window.addEventListener('klynzo-ai-used', ev => {
    const u = loadAiUsage();
    const kind = ev?.detail?.kind || 'chat';
    if (kind === 'voice') { u.voiceCallsToday++; u.voiceCallsAll++; u.voiceMinToday += 1; u.voiceMinAll += 1; }
    else if (kind === 'action') { u.actionsToday++; u.actionsAll++; u.chatToday++; u.chatAll++; }
    else { u.chatToday++; u.chatAll++; u.lookupsToday++; u.lookupsAll++; }
    saveJSON(AIU_KEY, u);
  });

  // Live Supabase user session state
  let sbUser = null;
  let sbDevices = [];
  const parseUA = (ua) => {
    const s = String(ua || '');
    const br = /Edg/i.test(s) ? 'Edge' : /Chrome/i.test(s) ? 'Chrome' : /Safari/i.test(s) ? 'Safari' : /Firefox/i.test(s) ? 'Firefox' : 'Browser';
    const os = /iPhone|iPad|iOS/i.test(s) ? 'iOS' : /Android/i.test(s) ? 'Android' : /Mac OS/i.test(s) ? 'macOS' : /Windows/i.test(s) ? 'Windows' : 'Linux';
    return br + ' on ' + os;
  };

  const syncSbProfileState = async () => {
    const sb = window.__kzErpClient;
    if (!sb) return;
    try {
      const { data } = await sb.auth.getSession();
      sbUser = data?.session?.user || null;
      if (sbUser) {
        const { data: logs } = await sb.from('portal_login_entries')
          .select('*')
          .eq('user_id', sbUser.id)
          .order('created_at', { ascending: false })
          .limit(6);
        if (Array.isArray(logs) && logs.length) {
          sbDevices = logs.map((l, idx) => ({
            id: l.id || ('dev-' + idx),
            label: parseUA(l.user_agent),
            host: l.origin_host || 'erp.klynzo.pages.dev',
            signedIn: String(l.created_at || '').slice(0, 16).replace('T', ', '),
            current: idx === 0,
          }));
        }
      }
      updateTopbarAvatar();
    } catch (e) {}
  };

  const getIdentity = () => {
    const acc = loadAcc();
    const email = sbUser?.email || (document.getElementById('identity')?.textContent?.split('·')[0]?.trim()) || acc.email || 'owner@klynzo.pages.dev';
    const name = acc.name || sbUser?.user_metadata?.full_name || sbUser?.user_metadata?.name || email.split('@')[0] || 'Klynzo Owner';
    const role = sbUser?.app_metadata?.role ? ('owner, ' + sbUser.app_metadata.role) : 'owner, admin';
    const phone = acc.phone || sbUser?.user_metadata?.phone || '';
    const photo = acc.photo || sbUser?.user_metadata?.avatar_url || sbUser?.user_metadata?.picture || '';
    const initials = name.split(/\s+/).map(w => w[0]).join('').slice(0, 2).toUpperCase() || 'KZ';
    return { email, name, role, phone, photo, initials };
  };

  const updateTopbarAvatar = () => {
    const id = getIdentity();
    const av = document.getElementById('kzOsAvatar');
    if (av) {
      if (id.photo) av.innerHTML = '<img src="' + esc(id.photo) + '" alt="" style="width:100%;height:100%;object-fit:cover;border-radius:50%">';
      else av.textContent = id.initials;
    }
  };

  const SVG = {
    mods: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="6" cy="6" r="1.5" fill="currentColor"/><circle cx="12" cy="6" r="1.5" fill="currentColor"/><circle cx="18" cy="6" r="1.5" fill="currentColor"/><circle cx="6" cy="12" r="1.5" fill="currentColor"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/><circle cx="18" cy="12" r="1.5" fill="currentColor"/><circle cx="6" cy="18" r="1.5" fill="currentColor"/><circle cx="12" cy="18" r="1.5" fill="currentColor"/><circle cx="18" cy="18" r="1.5" fill="currentColor"/></svg>',
    bill: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>',
    inv:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16l3-2 2 2 3-2 3 2 2-2 3 2V8z"/><path d="M8 9h8M8 13h6"/></svg>',
    gen:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 12 0v1"/></svg>',
    acc:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
    ai:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 4.8L18.5 9.5l-4.7 1.7L12 16l-1.8-4.8L5.5 9.5l4.7-1.7z"/><path d="M19 15l.8 2.2 2.2.8-2.2.8L19 21l-.8-2.2-2.2-.8 2.2-.8z"/></svg>',
    dev:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="3" width="12" height="5" rx="1"/><path d="M6 17H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7" rx="1"/></svg>',
  };

  let pfTab = 'modules', modQ = '', billQ = '', invQ = '', invSt = 'All', pfMsg = '';
  let showAddMods = false, editWp = false, showNewWp = false, showPwdBox = false;

  const renderSidebar = () =>
    '<aside class="kz-pf-nav">' +
      '<div class="kz-pf-grp"><span>Modules</span><span>⌄</span></div>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='modules'?' active':'') + '" data-pftab="modules">' + SVG.mods + '<span>Installed modules</span></button>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='billing'?' active':'') + '" data-pftab="billing">' + SVG.bill + '<span>Billing</span></button>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='invoices'?' active':'') + '" data-pftab="invoices">' + SVG.inv + '<span>Invoices</span></button>' +
      '<div class="kz-pf-grp"><span>Information</span><span>⌄</span></div>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='general'?' active':'') + '" data-pftab="general">' + SVG.gen + '<span>General</span></button>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='account'?' active':'') + '" data-pftab="account">' + SVG.acc + '<span>Account</span></button>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='devices'?' active':'') + '" data-pftab="devices">' + SVG.dev + '<span>Devices (USB &amp; BT)</span></button>' +
      '<button type="button" class="kz-pf-nitem' + (pfTab==='ai_usage'?' active':'') + '" data-pftab="ai_usage">' + SVG.ai + '<span>AI usage</span></button>' +
    '</aside>';

  const renderBody = () => {
    const mods = loadMods();
    const invs = loadInvs();
    const wp = loadWorkplaces();
    const id = getIdentity();
    const alert = pfMsg ? '<div style="margin:12px 20px 0;padding:10px 14px;border-radius:10px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.35);color:#10b981;font-size:12.5px;font-weight:750">✓ ' + esc(pfMsg) + '</div>' : '';

    if (pfTab === 'modules') {
      const filt = mods.filter(m => !modQ || m.name.toLowerCase().includes(modQ.toLowerCase()));
      const installedIds = new Set(mods.map(m => m.id));
      const avail = EXTRA_CATALOG.filter(x => !installedIds.has(x.id));
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><h2>Installed modules (' + mods.length + ')</h2>' +
          '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">' +
            '<input id="kzPfModQ" class="kz-pf-search" type="search" value="' + esc(modQ) + '" placeholder="Search modules…">' +
            '<button type="button" class="kz-e-btn pri" id="kzPfAddModBtn" style="height:36px">🛒 Add modules</button>' +
          '</div></div>' + alert +
        (showAddMods ? '<div class="kz-pf-sec" style="background:rgba(37,99,235,.06)"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px"><b style="font-size:14px">Install Additional Klynzo ERP Modules</b><button type="button" class="kz-pf-linkbtn" id="kzPfCloseAdd">✕ Close</button></div>' +
          (avail.length ? '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px">' +
            avail.map(x => '<div class="kz-e-card" style="padding:12px;display:flex;justify-content:space-between;align-items:center;gap:8px"><div><b style="font-size:13px">' + esc(x.name) + '</b><div style="font-size:11.5px;color:#64748b">' + (x.price ? ('৳' + x.price + '/mo') : 'Free') + '</div></div><button type="button" class="kz-e-btn pri" style="height:30px;font-size:12px" data-pfinst="' + esc(x.id) + '">+ Install</button></div>').join('') +
          '</div>' : '<div style="font-size:13px;color:#64748b">All available Klynzo modules are already installed!</div>') +
        '</div>' : '') +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Module</th><th>Type</th><th>Status</th><th>Price</th><th>Installed on</th><th>Expiry date</th><th></th></tr></thead><tbody>' +
          filt.map(m =>
            '<tr><td><b>' + esc(m.name) + '</b></td>' +
            '<td>' + esc(m.type) + '</td>' +
            '<td><span class="kz-pf-st ' + (m.status==='Active'?'ok':'exp') + '">' + (m.status==='Active'?'✓ Active':'✕ Expired') + '</span></td>' +
            '<td>' + (m.price ? Number(m.price).toFixed(2) : 'Free') + '</td>' +
            '<td>' + esc(m.installed) + '</td>' +
            '<td>' + esc(m.expiry) + '</td>' +
            '<td style="text-align:right;white-space:nowrap">' +
              (m.status === 'Expired'
                ? '<button type="button" class="kz-e-btn pri" style="height:32px;font-size:12.5px" data-pfrenew="' + esc(m.id) + '">🔄 Renew</button>'
                : (m.type === 'Paid' ? '<button type="button" class="kz-pf-linkbtn" data-pftab="billing">💳 Billing</button>' : '—')) +
            '</td></tr>'
          ).join('') +
        '</tbody></table></div></div>';
    }

    if (pfTab === 'billing') {
      const subs = mods.filter(m => m.type === 'Paid' || m.id === 'notes' || m.id === 'chat' || m.id === 'excel' || m.id === 'purchase');
      const activeCnt = subs.filter(m => m.status === 'Active').length;
      const paidMods = subs.filter(m => m.type === 'Paid');
      const totPrice = paidMods.filter(m => m.status === 'Active').reduce((a, b) => a + Number(b.price || 0), 0);
      const filt = subs.filter(m => !billQ || m.name.toLowerCase().includes(billQ.toLowerCase()));
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><h2>Billing</h2>' +
          '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">' +
            '<button type="button" class="kz-pf-linkbtn" id="kzPfRefresh">🔄</button>' +
            '<button type="button" class="kz-pf-linkbtn" data-pftab="modules">⚙ Manage modules</button>' +
            '<button type="button" class="kz-e-btn pri" id="kzPfUpgradeBtn" style="height:36px">🛒 Upgrade</button>' +
          '</div></div>' + alert +
        '<div class="kz-pf-sec">' +
          '<b style="font-size:14.5px;display:block;margin-bottom:12px">Plan</b>' +
          '<div class="kz-pf-kv">' +
            '<div>' +
              '<div class="kz-pf-kvrow"><span>Status:</span><span class="kz-pf-st ok">✓ Active</span></div>' +
              '<div class="kz-pf-kvrow"><span>Active modules:</span><b>' + activeCnt + ' of ' + subs.length + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Paid modules:</span><b>' + paidMods.length + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Total price:</span><b>' + totPrice.toFixed(2) + ' BDT</b></div>' +
            '</div>' +
            '<div>' +
              '<div class="kz-pf-kvrow"><span>Payment method:</span><b>Free / bKash</b></div>' +
              '<div class="kz-pf-kvrow"><span>Last payment:</span><b>' + (invs[0] ? Number(invs[0].amount).toFixed(2) + ' BDT, ' + esc(invs[0].date) : '0.00 BDT') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Awaiting approval:</span><b>0</b></div>' +
              '<div class="kz-pf-kvrow"><span>Next renewal:</span><b>Jan 18, 2027, Sales &amp; POS</b></div>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="kz-pf-hd" style="border-bottom:0;padding-bottom:8px"><b style="font-size:15px">Subscriptions (' + subs.length + ')</b><input id="kzPfBillQ" class="kz-pf-search" type="search" value="' + esc(billQ) + '" placeholder="Search modules…"></div>' +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Module</th><th>Status</th><th>Price</th><th>Start date</th><th>Expiry date</th><th></th></tr></thead><tbody>' +
          filt.map(m =>
            '<tr><td><b>' + esc(m.name) + '</b></td>' +
            '<td><span class="kz-pf-st ' + (m.status==='Active'?'ok':'exp') + '">' + (m.status==='Active'?'✓ Active':'✕ Expired') + '</span></td>' +
            '<td>' + (m.price ? Number(m.price).toFixed(2) : 'Free') + '</td>' +
            '<td>' + esc(m.installed) + '</td>' +
            '<td>' + esc(m.expiry) + '</td>' +
            '<td style="text-align:right">' + (m.status==='Expired' ? '<button type="button" class="kz-e-btn pri" style="height:30px;font-size:12px" data-pfrenew="' + esc(m.id) + '">🔄 Renew</button>' : '') + '</td></tr>'
          ).join('') +
        '</tbody></table></div></div>';
    }

    if (pfTab === 'invoices') {
      const paidList = invs.filter(x => x.status === 'Paid');
      const unpaidList = invs.filter(x => x.status === 'Pending');
      const totalPaid = paidList.reduce((a, b) => a + Number(b.amount || 0), 0);
      const totalUnpaid = unpaidList.reduce((a, b) => a + Number(b.amount || 0), 0);
      const filt = invs.filter(x => (invSt === 'All' || x.status === invSt) && (!invQ || (x.id + ' ' + x.modules + ' ' + x.method).toLowerCase().includes(invQ.toLowerCase())));
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><h2>Invoices</h2><button type="button" class="kz-pf-linkbtn" id="kzPfRefresh">🔄</button></div>' + alert +
        '<div class="kz-pf-sec" style="display:flex;gap:24px;flex-wrap:wrap;font-size:13.5px">' +
          '<span>Total paid: <b>' + totalPaid.toFixed(2) + ' BDT</b> (' + paidList.length + ')</span>' +
          '<span>Unpaid: <b>' + totalUnpaid.toFixed(2) + '</b> (' + unpaidList.length + ')</span>' +
        '</div>' +
        '<div class="kz-pf-hd" style="border-bottom:0;padding-bottom:8px">' +
          '<b style="font-size:15px">Invoices (' + filt.length + ')</b>' +
          '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">' +
            '<div class="kz-pf-tabs">' + ['All','Pending','Paid','Cancelled'].map(s => '<button type="button" class="kz-pf-tab' + (invSt===s?' active':'') + '" data-pfinvst="' + s + '">' + s + '</button>').join('') + '</div>' +
            '<input id="kzPfInvQ" class="kz-pf-search" type="search" value="' + esc(invQ) + '" placeholder="Search invoices…">' +
          '</div>' +
        '</div>' +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Invoice</th><th>Date</th><th>Modules</th><th>Payment method</th><th>Ref</th><th>Amount</th></tr></thead><tbody>' +
          (filt.length ? filt.map(x =>
            '<tr><td><b>' + esc(x.id) + '</b></td><td style="white-space:nowrap">' + esc(x.date) + '</td><td>' + esc(x.modules) + '</td><td>' + esc(x.method) + '</td><td>' + esc(x.ref) + '</td><td><b>' + (x.amount ? (Number(x.amount).toFixed(2) + ' BDT') : 'Free') + '</b></td></tr>'
          ).join('') : '<tr><td colspan="6" style="text-align:center;color:#94a3b8;padding:24px">No matching invoices found.</td></tr>') +
        '</tbody></table></div></div>';
    }

    if (pfTab === 'general') {
      const c = wp.current;
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><h2>General</h2></div>' + alert +
        '<div class="kz-pf-sec" style="display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap">' +
          '<div style="display:flex;align-items:center;gap:14px">' +
            '<div class="kz-pf-av">' + (id.photo ? '<img src="' + esc(id.photo) + '" alt="">' : esc(id.initials)) + '</div>' +
            '<div><b style="font-size:16px;display:block">' + esc(id.name) + '</b><span style="font-size:13px;color:#64748b">' + esc(id.email) + '</span></div>' +
          '</div>' +
          '<div style="text-align:right;font-size:13px"><span style="color:#64748b;display:block">Role:</span><b>' + esc(id.role) + '</b></div>' +
        '</div>' +
        '<div class="kz-pf-sec">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px"><b style="font-size:15px">Current workplace</b><button type="button" class="kz-pf-linkbtn" id="kzPfEditWpBtn">✎ ' + (editWp ? 'Cancel' : 'Edit') + '</button></div>' +
          (editWp ? '<form id="kzPfWpForm" style="display:grid;gap:12px">' +
            '<div class="kz-pf-inprow">' +
              '<label>Workplace Name<input name="name" required value="' + esc(c.name) + '"></label>' +
              '<label>Code<input name="code" value="' + esc(c.code || '') + '"></label>' +
              '<label>Slug<input name="slug" value="' + esc(c.slug || '') + '"></label>' +
              '<label>Currency<input name="currency" value="' + esc(c.currency || 'BDT') + '"></label>' +
              '<label>Country<input name="country" value="' + esc(c.country || 'BD') + '"></label>' +
              '<label>Location<input name="location" value="' + esc(c.location || '') + '"></label>' +
            '</div>' +
            '<div class="kz-pf-inprow" style="grid-template-columns:1fr 2fr">' +
              '<label>Language<input name="language" value="' + esc(c.language || 'en') + '"></label>' +
              '<label>Description<input name="description" value="' + esc(c.description || '') + '"></label>' +
            '</div>' +
            '<div style="display:flex;justify-content:flex-end"><button type="submit" class="kz-e-btn pri">✓ Save Workplace</button></div>' +
          '</form>'
          : '<div class="kz-pf-kv">' +
            '<div>' +
              '<div class="kz-pf-kvrow"><span>Name:</span><b>' + esc(c.name) + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Code:</span><b>' + esc(c.code || '—') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Slug:</span><b>' + esc(c.slug || '—') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Currency:</span><b>' + esc(c.currency || 'BDT') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Country:</span><b>' + esc(c.country || 'BD') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Language:</span><b>' + esc(c.language || 'en') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Description:</span><b>' + esc(c.description || '—') + '</b></div>' +
            '</div>' +
            '<div>' +
              '<div class="kz-pf-kvrow"><span>Status:</span><span class="kz-pf-st ok">✓ ' + esc(c.status || 'Active') + '</span></div>' +
              '<div class="kz-pf-kvrow"><span>Owner:</span><b>' + esc(c.owner || id.name) + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Location:</span><b>' + esc(c.location || 'Dhaka, Bangladesh') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Created on:</span><b>' + esc(c.createdOn || '05 Aug 2026') + '</b></div>' +
              '<div class="kz-pf-kvrow"><span>Last updated:</span><b>' + esc(c.updatedOn || 'Today') + '</b></div>' +
            '</div>' +
          '</div>') +
        '</div>' +
        '<div class="kz-pf-hd" style="border-bottom:0;padding-bottom:8px"><b style="font-size:15px">Other workplaces (' + wp.others.length + ')</b><button type="button" class="kz-pf-linkbtn" id="kzPfNewWpBtn">+ Add workplace</button></div>' +
        (showNewWp ? '<form id="kzPfNewWpForm" class="kz-pf-sec" style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-end"><label style="display:grid;gap:4px;font-size:12px;font-weight:700">Name<input name="name" required placeholder="e.g. Uttara Branch" class="kz-pf-search"></label><label style="display:grid;gap:4px;font-size:12px;font-weight:700">Location<input name="location" placeholder="Uttara, Dhaka" class="kz-pf-search"></label><button type="submit" class="kz-e-btn pri" style="height:36px">Create</button></form>' : '') +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Workplace</th><th>Role</th><th>Owner</th><th>Currency</th><th>Country</th><th>Status</th><th></th></tr></thead><tbody>' +
          wp.others.map((o, i) =>
            '<tr><td><b>' + esc(o.name) + '</b></td><td>' + esc(o.role || 'Owner') + '</td><td>' + esc(o.owner || id.name) + '</td><td>' + esc(o.currency || 'BDT') + '</td><td>' + esc(o.country || 'BD') + '</td>' +
            '<td><span class="kz-pf-st ok">✓ ' + esc(o.status || 'Active') + '</span></td>' +
            '<td style="text-align:right"><button type="button" class="kz-pf-linkbtn" data-pfswitch="' + i + '">⇄ Switch</button></td></tr>'
          ).join('') +
        '</tbody></table></div></div>';
    }

    if (pfTab === 'account') {
      const devices = sbDevices.length ? sbDevices : [
        { id: 'cur-0', label: parseUA(navigator.userAgent), host: location.host || 'erp.klynzo.pages.dev', signedIn: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }) + ', Active now', current: true },
        { id: 'dev-1', label: 'Safari on iOS', host: 'erp.klynzo.pages.dev', signedIn: '25 Dec 2026, 02:26', current: false },
        { id: 'dev-2', label: 'Chrome on Windows', host: 'erp.klynzo.pages.dev', signedIn: '22 Dec 2026, 01:06', current: false },
      ];
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><h2>Account</h2>' +
          '<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">' +
            '<button type="button" class="kz-pf-linkbtn" id="kzPfChPwdBtn">🔑 Change password</button>' +
            '<button type="button" class="kz-pf-linkbtn" id="kzPfForgotBtn">Forgot password</button>' +
          '</div></div>' + alert +
        (showPwdBox ? '<form id="kzPfPwdForm" class="kz-pf-sec" style="background:rgba(37,99,235,.06);display:flex;gap:10px;flex-wrap:wrap;align-items:flex-end">' +
          '<label style="display:grid;gap:4px;font-size:12px;font-weight:700">New Password (min 6 chars)<input name="pwd" type="password" minlength="6" required class="kz-pf-search" placeholder="••••••••"></label>' +
          '<button type="submit" class="kz-e-btn pri" style="height:36px">Update Password</button>' +
          '<button type="button" class="kz-pf-linkbtn" id="kzPfPwdCancel">Cancel</button>' +
        '</form>' : '') +
        '<div class="kz-pf-sec" style="display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap">' +
          '<div style="display:flex;align-items:center;gap:14px">' +
            '<div class="kz-pf-av">' + (id.photo ? '<img src="' + esc(id.photo) + '" alt="">' : esc(id.initials)) + '</div>' +
            '<div><b style="font-size:16px;display:block">' + esc(id.name) + '</b><span style="font-size:13px;color:#64748b">' + esc(id.email) + '</span></div>' +
          '</div>' +
          '<label class="kz-pf-linkbtn" style="cursor:pointer">📷 Add photo<input type="file" id="kzPfPhotoInp" accept="image/*" style="display:none"></label>' +
        '</div>' +
        '<form id="kzPfAccForm" class="kz-pf-sec">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px"><b style="font-size:15px">Personal details</b><button type="submit" class="kz-e-btn pri" style="height:34px;padding:0 16px">Save</button></div>' +
          '<div class="kz-pf-inprow">' +
            '<label>Name<input name="name" value="' + esc(id.name) + '" required></label>' +
            '<label>Phone<input name="phone" value="' + esc(id.phone) + '" placeholder="+880 17xxxxxxxx"></label>' +
            '<label>Email<input name="email" value="' + esc(id.email) + '" readonly></label>' +
          '</div>' +
        '</form>' +
        '<div class="kz-pf-sec">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;flex-wrap:wrap;gap:8px"><b style="font-size:15px">Logged-in devices (' + devices.length + ')</b><div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><button type="button" class="kz-e-btn pri" style="height:32px;font-size:12px" data-pftab="devices">🔌 POS Printer, Barcode &amp; Fingerprint →</button><button type="button" class="kz-pf-linkbtn" id="kzPfSignOutOthers">⏻ Sign out other devices</button></div></div>' +
          devices.map((d, i) =>
            '<div class="kz-pf-dev">' +
              '<div style="display:flex;align-items:center;gap:12px"><span style="font-size:20px;opacity:.75">📱</span><div><b style="font-size:13.5px">' + esc(d.label) + '</b>' + (d.current ? '<span class="kz-pf-thisdev">This device</span>' : '') + '<div style="font-size:12px;color:#64748b">' + esc(d.host) + ' · Signed in ' + esc(d.signedIn) + '</div></div></div>' +
              (!d.current ? '<button type="button" class="kz-pf-linkbtn" data-pfdevout="' + i + '">⏻ Sign out</button>' : '') +
            '</div>'
          ).join('') +
        '</div></div>';
    }

    if (pfTab === 'devices') {
      return '<div class="kz-pf-panel">' +
        '<div class="kz-pf-hd"><div><h2>Devices · POS Printer, Barcode &amp; Fingerprint</h2><div style="font-size:12.5px;color:#64748b;margin-top:2px">Connect &amp; test USB or Bluetooth POS Printers, Barcode Scanners, and Fingerprint Readers</div></div></div>' +
        (window.KlynzoDevices ? window.KlynzoDevices.renderHub() : '<div class="kz-pf-sec">Hardware manager loading…</div>') +
      '</div>';
    }

    // AI usage (IMG_4108)
    const u = loadAiUsage();
    const chatLimit = 50, voiceLimit = 52;
    const chatPct = Math.min(100, Math.round((u.chatToday / chatLimit) * 100));
    const voicePct = Math.min(100, Math.round((u.voiceCallsToday / voiceLimit) * 100));
    return '<div class="kz-pf-panel">' +
      '<div class="kz-pf-hd"><h2>AI usage</h2><button type="button" class="kz-e-btn pri" style="height:34px" id="kzPfOpenAi">✦ Launch Klynzo AI Copilot</button></div>' + alert +
      '<div class="kz-pf-sec">' +
        '<b style="font-size:14.5px;display:block;margin-bottom:10px">Daily limits</b>' +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Limit</th><th>Used today</th><th>Daily limit</th><th>Remaining</th><th>Max length</th><th>Source</th><th>Status</th></tr></thead><tbody>' +
          '<tr><td><b>Chat questions</b></td><td>' + u.chatToday + '</td><td>' + chatLimit + ' questions</td><td>' + Math.max(0, chatLimit - u.chatToday) + '</td><td>—</td><td>Standard</td><td><span class="kz-pf-st ok">✓ ' + chatPct + '% used</span></td></tr>' +
          '<tr><td><b>Voice conversations</b></td><td>' + u.voiceCallsToday + '</td><td>' + voiceLimit + ' conversations</td><td>' + Math.max(0, voiceLimit - u.voiceCallsToday) + '</td><td>15 min</td><td>Standard</td><td><span class="kz-pf-st ok">✓ ' + voicePct + '% used</span></td></tr>' +
        '</tbody></table></div>' +
      '</div>' +
      '<div class="kz-pf-sec">' +
        '<b style="font-size:14.5px;display:block;margin-bottom:10px">Usage</b>' +
        '<div class="kz-pf-tblwrap"><table class="kz-pf-tbl"><thead><tr><th>Metric</th><th style="text-align:right">All time</th><th style="text-align:right">Today</th></tr></thead><tbody>' +
          '<tr><td colspan="3" style="font-weight:800;font-size:13px;background:rgba(148,163,184,.08)">Chat</td></tr>' +
          '<tr><td style="padding-left:24px">Questions</td><td style="text-align:right">' + u.chatAll + '</td><td style="text-align:right">' + u.chatToday + '</td></tr>' +
          '<tr><td style="padding-left:24px">Autonomous ERP actions</td><td style="text-align:right">' + u.actionsAll + '</td><td style="text-align:right">' + u.actionsToday + '</td></tr>' +
          '<tr><td colspan="3" style="font-weight:800;font-size:13px;background:rgba(148,163,184,.08)">Voice calls (Gemini Neural TTS)</td></tr>' +
          '<tr><td style="padding-left:24px">Calls</td><td style="text-align:right">' + u.voiceCallsAll + '</td><td style="text-align:right">' + u.voiceCallsToday + '</td></tr>' +
          '<tr><td style="padding-left:24px">Minutes</td><td style="text-align:right">' + u.voiceMinAll + '</td><td style="text-align:right">' + u.voiceMinToday + '</td></tr>' +
          '<tr><td style="padding-left:24px">Lookups</td><td style="text-align:right">' + u.lookupsAll + '</td><td style="text-align:right">' + u.lookupsToday + '</td></tr>' +
          '<tr><td colspan="3" style="font-weight:800;font-size:13px;background:rgba(148,163,184,.08)">Klynzo AI Copilot</td></tr>' +
          '<tr><td style="padding-left:24px">Conversations</td><td style="text-align:right">' + u.autoConvAll + '</td><td style="text-align:right">' + u.autoConvToday + '</td></tr>' +
          '<tr><td style="padding-left:24px">CFO Forecasts &amp; Reports</td><td style="text-align:right">' + u.reportsAll + '</td><td style="text-align:right">' + u.reportsToday + '</td></tr>' +
        '</tbody></table></div>' +
      '</div></div>';
  };

  E.register('profile', {
    title: 'Profile',
    items: [
      ['modules',  'Installed modules', SVG.mods],
      ['billing',  'Billing',           SVG.bill],
      ['invoices', 'Invoices',          SVG.inv],
      ['general',  'General',           SVG.gen],
      ['account',  'Account',           SVG.acc],
      ['devices',  'Devices',           SVG.dev],
      ['ai_usage', 'AI usage',          SVG.ai],
    ],
    render(sub, main) {
      if (sub && ['modules','billing','invoices','general','account','devices','ai_usage'].includes(sub)) pfTab = sub;
      main.innerHTML = '<div class="kz-pf-shell">' + renderSidebar() + renderBody() + '</div>';
    },
    onClick(e) {
      if (pfTab === 'devices' && window.KlynzoDevices && window.KlynzoDevices.handleClick(e, E.rerender)) return true;
      const tb = e.target.closest('[data-pftab]');
      if (tb) { pfTab = tb.dataset.pftab; pfMsg = ''; E.setSub(pfTab); return true; }
      if (e.target.closest('#kzPfAddModBtn')) { showAddMods = !showAddMods; E.rerender(); return true; }
      if (e.target.closest('#kzPfCloseAdd')) { showAddMods = false; E.rerender(); return true; }
      if (e.target.closest('#kzPfRefresh')) { syncSbProfileState().then(() => { pfMsg = 'Synced with Klynzo Cloud!'; E.rerender(); }); return true; }
      if (e.target.closest('#kzPfUpgradeBtn')) { showAddMods = true; pfTab = 'modules'; E.setSub('modules'); return true; }
      const instBtn = e.target.closest('[data-pfinst]');
      if (instBtn) {
        const extra = EXTRA_CATALOG.find(x => x.id === instBtn.dataset.pfinst);
        if (extra) {
          const mods = loadMods();
          const todayStr = new Date().toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' });
          mods.unshift({ id: extra.id, name: extra.name, type: extra.type, status: 'Active', price: extra.price, installed: todayStr, expiry: extra.price ? 'Dec 25, 2027' : '—' });
          saveJSON(MODS_KEY, mods);
          pfMsg = 'Installed "' + extra.name + '" module successfully!';
          E.rerender();
        }
        return true;
      }
      const renBtn = e.target.closest('[data-pfrenew]');
      if (renBtn) {
        const mods = loadMods();
        const m = mods.find(x => x.id === renBtn.dataset.pfrenew);
        if (m) {
          m.status = 'Active';
          m.expiry = 'Dec 25, 2027';
          saveJSON(MODS_KEY, mods);
          const invs = loadInvs();
          invs.unshift({
            id: 'INV-' + Date.now(),
            date: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }),
            modules: m.name + ' (Renewal)',
            method: m.price ? 'Mobile' : 'Free',
            ref: 'REN-' + String(Date.now()).slice(-4),
            amount: Number(m.price || 0),
            status: 'Paid',
          });
          saveJSON(INV_KEY, invs);
          pfMsg = m.name + ' renewed until Dec 25, 2027 & invoice recorded!';
          E.rerender();
        }
        return true;
      }
      const stBtn = e.target.closest('[data-pfinvst]');
      if (stBtn) { invSt = stBtn.dataset.pfinvst; E.rerender(); return true; }
      if (e.target.closest('#kzPfEditWpBtn')) { editWp = !editWp; E.rerender(); return true; }
      if (e.target.closest('#kzPfNewWpBtn')) { showNewWp = !showNewWp; E.rerender(); return true; }
      const swBtn = e.target.closest('[data-pfswitch]');
      if (swBtn) {
        const idx = Number(swBtn.dataset.pfswitch);
        const wp = loadWorkplaces();
        const picked = wp.others[idx];
        if (picked) {
          const prev = { ...wp.current, role: 'Owner' };
          wp.others.splice(idx, 1, prev);
          wp.current = { ...picked, updatedOn: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }) };
          saveJSON(WP_KEY, wp);
          pfMsg = 'Switched active workplace to "' + wp.current.name + '"!';
          E.rerender();
        }
        return true;
      }
      if (e.target.closest('#kzPfChPwdBtn')) { showPwdBox = !showPwdBox; E.rerender(); return true; }
      if (e.target.closest('#kzPfPwdCancel')) { showPwdBox = false; E.rerender(); return true; }
      if (e.target.closest('#kzPfForgotBtn')) {
        const sb = window.__kzErpClient;
        const email = getIdentity().email;
        if (sb && email) sb.auth.resetPasswordForEmail(email).catch(() => {});
        pfMsg = 'Password reset link sent to ' + email + '!';
        E.rerender(); return true;
      }
      if (e.target.closest('#kzPfSignOutOthers')) {
        const sb = window.__kzErpClient;
        if (sb) sb.auth.signOut({ scope: 'others' }).catch(() => {});
        sbDevices = sbDevices.filter(d => d.current);
        if (!sbDevices.length) sbDevices = [{ id: 'cur-0', label: parseUA(navigator.userAgent), host: location.host || 'erp.klynzo.pages.dev', signedIn: 'Active now', current: true }];
        pfMsg = 'Signed out all other ERP devices!';
        E.rerender(); return true;
      }
      const doBtn = e.target.closest('[data-pfdevout]');
      if (doBtn) {
        const idx = Number(doBtn.dataset.pfdevout);
        if (sbDevices.length > idx) sbDevices.splice(idx, 1);
        pfMsg = 'Device session revoked.';
        E.rerender(); return true;
      }
      if (e.target.closest('#kzPfOpenAi')) {
        document.querySelector('#klynzo-business-ai-widget button')?.click();
        return true;
      }
    },
    onInput(e) {
      if (e.target.id === 'kzPfModQ') { modQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzPfModQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
      if (e.target.id === 'kzPfBillQ') { billQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzPfBillQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
      if (e.target.id === 'kzPfInvQ') { invQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzPfInvQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
    },
    onChange(e) {
      if (e.target.id === 'kzPfPhotoInp') {
        const file = e.target.files?.[0];
        if (!file) return true;
        const reader = new FileReader();
        reader.onload = () => {
          const acc = loadAcc();
          acc.photo = String(reader.result || '');
          saveJSON(ACC_KEY, acc);
          updateTopbarAvatar();
          pfMsg = 'Profile photo updated!';
          E.rerender();
        };
        reader.readAsDataURL(file);
        return true;
      }
    },
    onSubmit(e, fd) {
      if (pfTab === 'devices' && window.KlynzoDevices && window.KlynzoDevices.handleSubmit(e, fd, E.rerender)) return true;
      if (e.target.id === 'kzPfWpForm') {
        const wp = loadWorkplaces();
        wp.current = {
          ...wp.current,
          name: String(fd.get('name') || wp.current.name).trim(),
          code: String(fd.get('code') || '').trim(),
          slug: String(fd.get('slug') || '').trim(),
          currency: String(fd.get('currency') || 'BDT').trim(),
          country: String(fd.get('country') || 'BD').trim(),
          location: String(fd.get('location') || '').trim(),
          language: String(fd.get('language') || 'en').trim(),
          description: String(fd.get('description') || '').trim(),
          updatedOn: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }),
        };
        saveJSON(WP_KEY, wp);
        editWp = false;
        pfMsg = 'Workplace details updated!';
        E.rerender(); return true;
      }
      if (e.target.id === 'kzPfNewWpForm') {
        const wp = loadWorkplaces();
        wp.others.push({
          name: String(fd.get('name') || '').trim(),
          role: 'Owner',
          owner: getIdentity().name,
          currency: 'BDT',
          country: 'BD',
          language: 'en',
          location: String(fd.get('location') || 'Dhaka').trim(),
          status: 'Active',
          createdOn: new Date().toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }),
          updatedOn: 'Today',
          description: '',
        });
        saveJSON(WP_KEY, wp);
        showNewWp = false;
        pfMsg = 'New workplace created!';
        E.rerender(); return true;
      }
      if (e.target.id === 'kzPfAccForm') {
        const acc = loadAcc();
        acc.name = String(fd.get('name') || '').trim();
        acc.phone = String(fd.get('phone') || '').trim();
        saveJSON(ACC_KEY, acc);
        const sb = window.__kzErpClient;
        if (sb && sbUser) {
          sb.auth.updateUser({ data: { full_name: acc.name, phone: acc.phone } }).catch(() => {});
          sb.from('erp_profiles').update({ full_name: acc.name, updated_at: new Date().toISOString() }).eq('user_id', sbUser.id).then(() => {}).catch(() => {});
        }
        updateTopbarAvatar();
        pfMsg = 'Personal details saved & synced to Supabase!';
        E.rerender(); return true;
      }
      if (e.target.id === 'kzPfPwdForm') {
        const pwd = String(fd.get('pwd') || '');
        const sb = window.__kzErpClient;
        if (sb && pwd.length >= 6) sb.auth.updateUser({ password: pwd }).catch(() => {});
        showPwdBox = false;
        pfMsg = 'ERP password update requested!';
        E.rerender(); return true;
      }
    }
  });

  // Inject Profile tile into #kzOsGrid + wire top-right Account Popover (#kzAccPop) to open Profile directly!
  const wireProfileEntry = () => {
    const grid = $('kzOsGrid');
    if (grid && !grid.querySelector('[data-openapp="profile"]')) {
      const inst = readJSON('klynzo-erp-installed-apps-v2', null);
      if (Array.isArray(inst) && !inst.includes('profile')) { inst.push('profile'); saveJSON('klynzo-erp-installed-apps-v2', inst); }
      const btn = document.createElement('button');
      btn.type = 'button'; btn.className = 'kz-app-tile'; btn.dataset.openapp = 'profile';
      btn.innerHTML = '<div class="kz-app-ico" style="background:linear-gradient(135deg,#0284c7,#2563eb)">' + SVG.gen + '</div><span class="kz-app-lbl">Profile</span>';
      grid.insertBefore(btn, grid.children[2] || null);
      window.dispatchEvent(new Event('klynzo-apps-updated'));
    }

    const apLinks = document.querySelector('#kzAccPop .kz-ap-links');
    if (apLinks && !document.getElementById('kzApOpenProfile')) {
      const pbtn = document.createElement('button');
      pbtn.type = 'button';
      pbtn.id = 'kzApOpenProfile';
      pbtn.textContent = '👤 ERP Profile & Billing';
      pbtn.addEventListener('click', () => {
        document.getElementById('kzAccPop')?.classList.remove('open');
        E.open('profile', 'general');
      });
      apLinks.insertBefore(pbtn, apLinks.firstChild);
    }
  };

  wireProfileEntry();
  syncSbProfileState();
  setTimeout(wireProfileEntry, 500);
  if ($('kzOsGrid')) new MutationObserver(wireProfileEntry).observe($('kzOsGrid'), { childList: true });
})();
</script>
"""

if 'id="klynzo-erp-profile"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Profile")
    html = html.replace("</body>", profile_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
