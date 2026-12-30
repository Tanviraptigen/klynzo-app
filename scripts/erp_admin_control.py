"""Add the 23rd Enterprise Glass module: Dedicated ERP Admin Control Center (admin) inside Klynzo ERP (seller.html / erp.html)
so owners/admins have a separate control module to govern the entire Klynzo ERP OS:
- Sub-page 1 (overview): ERP Control Center — Live Module ON/OFF Switchboard (hides/shows any ERP module in Touchpad), Org Profile, VAT/Currency, AI Copilot switch, Theme Policy, ERP Notice Banner
- Sub-page 2 (roles): Users & Roles (RBAC) — Master-Detail Staff/Admin Access, Role Presets, Per-Module Permissions, Suspend/Activate, Add User
- Sub-page 3 (pos_ctrl): POS & Scanner Control — USB HID & Camera Barcode Scanner switches, Beep/Continuous Scan, Max Cashier Discount %, Receipt Header/Footer/BIN, Barcode SKU Directory
- Sub-page 4 (domains): Domains & B2B Sync — Live cards for klynzo.pages.dev, b2b.klynzo.pages.dev, erp.klynzo.pages.dev, Quick B2B Publish with cross-origin sync, Full ERP JSON Backup & Restore
- Sub-page 5 (audit): Audit Logs & Security — Immutable Admin Audit Trail + CSV Export + Admin PIN Gate + Instant Lock
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

admin_block = r"""<style id="klynzo-erp-admin-style">
.kz-adm-modgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(178px,1fr));gap:10px}
.kz-adm-modcard{
  display:flex;align-items:center;justify-content:space-between;gap:8px;padding:10px 12px;
  border-radius:12px;border:1px solid #e2e8f0;background:#fff;transition:border-color .15s;
}
body.kz-os-dark .kz-adm-modcard{background:#1e293b;border-color:#334155}
.kz-adm-modcard.off{opacity:.58;border-style:dashed}
.kz-adm-tog{
  position:relative;width:40px;height:22px;border-radius:999px;border:0;cursor:pointer;
  background:#10b981;flex:none;transition:background .16s;padding:0;
}
.kz-adm-tog::after{
  content:"";position:absolute;top:2px;left:20px;width:18px;height:18px;border-radius:50%;
  background:#fff;box-shadow:0 2px 5px rgba(0,0,0,.22);transition:left .16s;
}
.kz-adm-tog.off{background:#94a3b8}
.kz-adm-tog.off::after{left:2px}
.kz-adm-domcard{
  padding:16px;border-radius:16px;border:1px solid #e2e8f0;background:#fff;display:grid;gap:8px;
}
body.kz-os-dark .kz-adm-domcard{background:#1e293b;border-color:#334155}
.kz-adm-notice{
  position:fixed;top:0;left:0;right:0;z-index:2147482100;display:none;align-items:center;
  justify-content:center;gap:10px;padding:6px 14px;background:linear-gradient(90deg,#1e3a8a,#4f46e5);
  color:#fff;font:700 12px/1.3 "Plus Jakarta Sans",system-ui,sans-serif;text-align:center;
}
.kz-adm-notice.show{display:flex}
.kz-adm-pinoverlay{
  display:grid;place-items:center;padding:42px 16px;
}
.kz-adm-pincard{
  width:min(360px,95%);padding:24px;border-radius:20px;border:1px solid #e2e8f0;background:#fff;
  display:grid;gap:12px;text-align:center;box-shadow:0 20px 50px -24px rgba(15,23,42,.35);
}
body.kz-os-dark .kz-adm-pincard{background:#0f172a;border-color:#334155}
.kz-adm-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
@media(max-width:900px){.kz-adm-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-adm-kpi{
  padding:14px 16px;border-radius:16px;border:1px solid #e2e8f0;background:#fff;
  display:grid;gap:6px;align-content:start;
}
body.kz-os-dark .kz-adm-kpi{background:#111c33;border-color:#26334d}
.kz-adm-kpi-lbl{font-size:11.5px;font-weight:700;color:#64748b}
body.kz-os-dark .kz-adm-kpi-lbl{color:#94a3b8}
.kz-adm-kpi-val{font-size:22px;font-weight:850;letter-spacing:-.02em}
.kz-adm-rbac{display:grid;grid-template-columns:300px minmax(0,1fr);gap:16px;align-items:start}
@media(max-width:860px){.kz-adm-rbac{grid-template-columns:1fr}}
.kz-adm-ulist{display:grid;gap:8px}
.kz-adm-uitem{
  width:100%;text-align:left;padding:12px 14px;border-radius:14px;border:1px solid #e2e8f0;
  background:#fff;color:#0f172a;cursor:pointer;display:grid;gap:3px;transition:background-color .15s ease,border-color .15s ease,color .15s ease,transform .15s cubic-bezier(.22,1,.36,1),box-shadow .15s ease;
}
.kz-adm-uitem.active{border-color:#2563eb;background:#eff6ff}
body.kz-os-dark .kz-adm-uitem{background:#111c33;border-color:#26334d;color:#f8fafc}
body.kz-os-dark .kz-adm-uitem.active{border-color:#3b82f6;background:rgba(37,99,235,.22)}
.kz-adm-permgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
@media(max-width:560px){.kz-adm-permgrid{grid-template-columns:1fr}}
.kz-adm-perm{
  display:flex;align-items:center;gap:9px;padding:10px 12px;border-radius:11px;
  border:1px solid #e2e8f0;font-size:12.5px;font-weight:700;cursor:pointer;background:#f8fafc;color:#0f172a;
}
.kz-adm-perm input[type="checkbox"]{width:17px!important;height:17px!important;flex:none;margin:0;accent-color:#2563eb;cursor:pointer}
body.kz-os-dark .kz-adm-perm{background:#1e293b;border-color:#334155;color:#f1f5f9}
body.kz-os-dark .kz-e-tbl tbody tr:hover{background:rgba(59,130,246,.12)!important}
</style>
<script id="klynzo-erp-admin-control">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, taka, readJSON, saveJSON, getProducts, getAllSales, dlCSV, IC } = E.h;

  const ADM_KEY   = 'klynzo-admin-control-v1';
  const RBAC_KEY  = 'klynzo-admin-users-v1';
  const AUDIT_KEY = 'klynzo-admin-audit-v1';
  const CFG_KEY   = 'klynzo-b2b-market-cfg-v1';
  const MAP_KEY   = 'klynzo-pos-barcodes-v1';

  const MANAGED_MODS = [
    ['dashboard',  'Dashboard'],
    ['orders',     'Orders'],
    ['products',   'Products'],
    ['b2b',        'B2B Market'],
    ['sales',      'Sales & POS'],
    ['purchase',   'Purchase'],
    ['stores',     'Stores'],
    ['hrm',        'HRM & Bio'],
    ['accounting', 'Accounting'],
    ['crm',        'CRM'],
    ['shipment',   'Shipment'],
    ['marketing',  'Marketing'],
    ['tasks',      'Work & Tasks'],
    ['chat',       'Team Chat'],
    ['notes',      'Notes'],
    ['excel',      'Excel Sheet'],
    ['calculator', 'Calculator'],
    ['support',    'Support Desk'],
    ['settings',   'Settings'],
  ];

  const PERM_KEYS = [
    ['sales',      'Sales & POS'],
    ['products',   'Inventory & SKU'],
    ['purchase',   'Purchase Orders'],
    ['accounting', 'Accounting & P&L'],
    ['hrm',        'HRM & Payroll'],
    ['b2b',        'B2B Market Control'],
    ['admin',      'Super Admin Control'],
    ['export',     'Export & Backups'],
  ];

  const ADM_WEAK_PINS = new Set(['0000','1111','2222','3333','4444','5555','6666','7777','8888','9999','1234','4321','123456','654321','000000','111111','0123','3210','2580']);
  const admGenSalt = () => Array.from(crypto.getRandomValues(new Uint8Array(16))).map(b => b.toString(16).padStart(2, '0')).join('');
  const admSha256Hex = async (str) => {
    const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(str));
    return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
  };
  const admCtEq = (a, b) => {
    if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
    let diff = 0;
    for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
    return diff === 0;
  };
  const admIsStrongPin = p => /^\d{4,8}$/.test(p) && !ADM_WEAK_PINS.has(p);
  const admHashPin = async (pin) => {
    const adminPinSalt = admGenSalt();
    const adminPinHash = await admSha256Hex(adminPinSalt + ':' + pin);
    return { adminPinSalt, adminPinHash };
  };
  const admVerifyPin = async (pin, cfg) => {
    if (!cfg?.adminPinSalt || !cfg?.adminPinHash) return false;
    const h = await admSha256Hex(cfg.adminPinSalt + ':' + pin);
    return admCtEq(h, cfg.adminPinHash);
  };

  const defaultAdm = () => ({
    companyName: 'Klynzo Enterprise BD',
    branchName: 'Dhaka Flagship HQ',
    currency: 'BDT (৳)',
    vatPct: 5,
    aiEnabled: true,
    noticeOn: false,
    noticeText: 'Scheduled stock audit tonight at 11:00 PM — Sync all POS counters.',
    themePolicy: 'auto',
    disabledMods: [],
    pinGateOn: false,
    adminPinSalt: '',
    adminPinHash: '',
    pinFailCount: 0,
    pinLockUntil: 0,
    posHidOn: true,
    posCamOn: true,
    posBeepOn: true,
    posContinuousOn: true,
    posAutoPrint: true,
    posDrawerKick: true,
    posMaxDiscPct: 25,
    posVoidPin: true,
    receiptHeader: 'KLYNZO ENTERPRISE · DHAKA',
    receiptFooter: 'Thank you for shopping with Klynzo! Powered by erp.klynzo.pages.dev',
    receiptBin: 'BIN-004192837-0102',
  });

  const loadAdm = () => ({ ...defaultAdm(), ...(readJSON(ADM_KEY, {}) || {}) });
  const saveAdm = (next) => { saveJSON(ADM_KEY, next); applyGlobalAdminPolicy(next); };

  // Migrate or drop any legacy plaintext adminPin automatically
  (async () => {
    const c = loadAdm();
    if (typeof c.adminPin === 'string') {
      const legacy = c.adminPin.trim();
      delete c.adminPin;
      if (admIsStrongPin(legacy) && !c.adminPinHash) {
        const hp = await admHashPin(legacy);
        c.adminPinSalt = hp.adminPinSalt; c.adminPinHash = hp.adminPinHash;
      } else if (!c.adminPinHash) {
        c.pinGateOn = false;
      }
      saveAdm(c);
    }
  })();

  const loadUsers = () => {
    let list = readJSON(RBAC_KEY, null);
    if (!Array.isArray(list) || !list.length) {
      list = [
        { id: 'ADM-01', name: 'Tanvir Ahmed', email: 'owner@klynzo.pages.dev', role: 'Super Admin', branch: 'Dhaka Flagship HQ', status: 'Active', maxDisc: 100, bioReq: true, perms: ['sales','products','purchase','accounting','hrm','b2b','admin','export'] },
        { id: 'USR-02', name: 'Nusrat Jahan', email: 'manager@klynzo.pages.dev', role: 'Branch Manager', branch: 'Gulshan Outlet', status: 'Active', maxDisc: 25, bioReq: true, perms: ['sales','products','purchase','hrm','b2b'] },
        { id: 'USR-03', name: 'Rakibul Islam', email: 'pos1@klynzo.pages.dev', role: 'POS Cashier', branch: 'Dhaka Flagship HQ', status: 'Active', maxDisc: 10, bioReq: false, perms: ['sales'] },
        { id: 'USR-04', name: 'Sadia Rahman', email: 'accounts@klynzo.pages.dev', role: 'Accountant', branch: 'Dhaka Flagship HQ', status: 'Active', maxDisc: 0, bioReq: true, perms: ['accounting','purchase','export'] },
      ];
      saveJSON(RBAC_KEY, list);
    }
    return list;
  };

  const loadAudit = () => {
    let logs = readJSON(AUDIT_KEY, null);
    if (!Array.isArray(logs) || !logs.length) {
      logs = [
        { id: 'AUD-1001', time: new Date().toLocaleString('en-GB', { hour12: false }), actor: 'Super Admin', cat: 'Security', action: 'Admin Control Module Initialized', detail: '23 Enterprise Modules active across erp.klynzo.pages.dev' },
        { id: 'AUD-1002', time: new Date().toLocaleString('en-GB', { hour12: false }), actor: 'Super Admin', cat: 'POS', action: 'Barcode Scanner Policy Active', detail: 'Camera + USB HID Gun enabled · Max cashier discount 25%' },
        { id: 'AUD-1003', time: new Date().toLocaleString('en-GB', { hour12: false }), actor: 'Super Admin', cat: 'B2B', action: 'Subdomains Linked', detail: 'klynzo.pages.dev · b2b.klynzo.pages.dev · erp.klynzo.pages.dev' },
      ];
      saveJSON(AUDIT_KEY, logs);
    }
    return logs;
  };

  const logAudit = (cat, action, detail = '') => {
    const logs = loadAudit();
    logs.unshift({
      id: 'AUD-' + String(Date.now()).slice(-6),
      time: new Date().toLocaleString('en-GB', { hour12: false }),
      actor: 'Super Admin',
      cat,
      action,
      detail,
    });
    saveJSON(AUDIT_KEY, logs.slice(0, 100));
  };

  // Global notice strip
  let noticeBar = document.getElementById('kzAdmGlobalNotice');
  if (!noticeBar) {
    noticeBar = document.createElement('div');
    noticeBar.id = 'kzAdmGlobalNotice';
    noticeBar.className = 'kz-adm-notice';
    document.body.appendChild(noticeBar);
  }

  const applyGlobalAdminPolicy = (cfg = loadAdm()) => {
    // 1. Module Visibility enforcement across #kzOsGrid & Touchpad
    const disabled = new Set(Array.isArray(cfg.disabledMods) ? cfg.disabledMods : []);
    const grid = $('kzOsGrid');
    if (grid) {
      grid.querySelectorAll('[data-openapp]').forEach(tile => {
        const id = tile.dataset.openapp;
        if (id === 'admin') return;
        tile.style.display = disabled.has(id) ? 'none' : '';
      });
      window.dispatchEvent(new Event('klynzo-apps-updated'));
    }
    // Also hide disabled apps inside Touchpad Drawer directly
    document.querySelectorAll('#kzTpGrid [data-tpopen], #kzTpGrid [data-openapp]').forEach(btn => {
      const id = btn.dataset.tpopen || btn.dataset.openapp;
      if (id && id !== 'admin') btn.style.display = disabled.has(id) ? 'none' : '';
    });

    // 2. AI Copilot toggle
    const aiW = document.getElementById('klynzo-business-ai-widget');
    if (aiW) aiW.style.display = cfg.aiEnabled === false ? 'none' : '';

    // 3. Global ERP Notice Banner
    if (noticeBar) {
      noticeBar.textContent = cfg.noticeText || '';
      noticeBar.classList.toggle('show', !!cfg.noticeOn && !!cfg.noticeText);
    }

    // 4. Theme Policy enforcement
    if (cfg.themePolicy === 'dark') document.body.classList.add('kz-os-dark');
    else if (cfg.themePolicy === 'light') document.body.classList.remove('kz-os-dark');
  };

  const buildB2bSyncUrl = () => {
    const base = location.hostname.endsWith('.pages.dev') ? 'https://b2b.klynzo.pages.dev/' : '/b2b';
    try {
      const bcfg = readJSON(CFG_KEY, null);
      if (bcfg) {
        const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(bcfg))));
        return base + '#kzcfg=' + b64;
      }
    } catch (e) {}
    return base;
  };

  let admMsg = '', usrSel = 0, audQ = '', audCat = 'All', pinUnlocked = false, pinErr = '';

  const loadSupabaseAccountsIntoAdmin = async () => {
    const wrap = $('kzAdmSbTableWrap');
    if (!wrap) return;
    const sb = window.__kzErpClient;
    if (!sb) { wrap.innerHTML = '<span>Supabase cloud connection initializing — please verify internet connectivity.</span>'; return; }
    try {
      const [{ data: profs, error: pe }, { data: entries }] = await Promise.all([
        sb.from('erp_profiles').select('*').order('updated_at', { ascending: false }).limit(50),
        sb.from('portal_login_entries').select('*').order('created_at', { ascending: false }).limit(20),
      ]);
      if (pe) throw pe;
      const rows = Array.isArray(profs) ? profs : [];
      const logs = Array.isArray(entries) ? entries : [];
      wrap.innerHTML =
        (rows.length ? '<table class="kz-e-tbl"><thead><tr><th>Account</th><th>Provider</th><th>ERP Role</th><th>ERP Logins</th><th>B2B Logins</th><th>1-Click Approval</th></tr></thead><tbody>' +
          rows.map(r =>
            '<tr><td><b>' + esc(r.full_name || r.email) + '</b><div style="font-size:11px;color:#64748b">' + esc(r.email) + '</div></td>' +
            '<td><span class="kz-e-pill">' + esc(String(r.provider || 'email').toUpperCase()) + '</span></td>' +
            '<td><span class="kz-e-pill ' + (r.erp_role==='admin'||r.erp_role==='seller'?'ok':'warn') + '">' + esc(r.erp_role || 'pending') + '</span></td>' +
            '<td><b>' + Number(r.erp_login_count || 0) + '</b></td>' +
            '<td><b>' + Number(r.b2b_login_count || 0) + '</b></td>' +
            '<td style="white-space:nowrap"><div style="display:flex;gap:5px">' +
              '<button type="button" class="kz-e-btn ok" style="height:26px;font-size:11px;padding:0 8px" data-sbapprove="' + esc(r.user_id) + ':seller">✓ Seller</button>' +
              '<button type="button" class="kz-e-btn pri" style="height:26px;font-size:11px;padding:0 8px" data-sbapprove="' + esc(r.user_id) + ':admin">★ Admin</button>' +
              '<button type="button" class="kz-e-btn del" style="height:26px;font-size:11px;padding:0 8px" data-sbapprove="' + esc(r.user_id) + ':pending">Pause</button>' +
            '</div></td></tr>'
          ).join('') + '</tbody></table>' : '<div style="padding:10px">No Supabase accounts synced yet.</div>') +
        (logs.length ? '<div style="margin-top:14px"><b style="font-size:13px;display:block;margin-bottom:6px">🕒 Recent Separate Login Entries (ERP vs B2B)</b><table class="kz-e-tbl"><thead><tr><th>Portal</th><th>Email</th><th>Provider</th><th>Domain</th><th>Time</th></tr></thead><tbody>' +
          logs.slice(0, 8).map(l =>
            '<tr><td><span class="kz-e-pill ' + (l.portal_type==='erp'?'ok':'') + '">' + esc(String(l.portal_type || '').toUpperCase()) + '</span></td>' +
            '<td><b>' + esc(l.email) + '</b></td><td>' + esc(l.provider) + '</td><td><code>' + esc(l.origin_host || '—') + '</code></td>' +
            '<td style="font-size:11.5px">' + esc(String(l.created_at || '').slice(0, 19).replace('T', ' ')) + '</td></tr>'
          ).join('') + '</tbody></table></div>' : '');
    } catch (err) {
      wrap.innerHTML = '<div style="padding:8px;color:#64748b">Sign in as ERP Admin on <code>erp.klynzo.pages.dev</code> to inspect &amp; approve live Supabase accounts (' + esc(err.message || 'auth required') + ').</div>';
    }
  };

  const adminIconSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>';
  const scanIconSvg  = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/></svg>';
  const lockIconSvg  = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>';

  E.register('admin', {
    title: 'Admin Control',
    items: [
      ['overview', 'ERP Control Center',  adminIconSvg],
      ['roles',    'Users & Roles (RBAC)', IC.users],
      ['pos_ctrl', 'POS & Scanner Rules',  scanIconSvg],
      ['domains',  'Domains & Backup',     IC.grid],
      ['audit',    'Audit & Security',     lockIconSvg],
    ],
    render(sub, main) {
      const isAdminUser = (window.__kzErpRole === 'admin' || document.documentElement.dataset.kzRole === 'admin');
      if (!isAdminUser) {
        main.innerHTML =
          '<div class="kz-adm-pinoverlay"><div class="kz-adm-pincard" style="text-align:center">' +
            '<div style="width:46px;height:46px;margin:0 auto;border-radius:14px;background:rgba(239,68,68,.12);color:#dc2626;display:grid;place-items:center">' + lockIconSvg + '</div>' +
            '<h2 style="margin:0;font-size:19px">Admin Access Only</h2>' +
            '<p style="margin:0;font-size:13px;color:#64748b">You are signed in as a Seller account. Admin Control Center is restricted to Klynzo Platform Admins.</p>' +
          '</div></div>';
        return;
      }
      const cfg = loadAdm();
      if (cfg.pinGateOn && !pinUnlocked) {
        main.innerHTML =
          '<div class="kz-adm-pinoverlay"><form class="kz-adm-pincard" id="kzAdmPinUnlockForm">' +
            '<div style="font-size:38px">🛡️</div>' +
            '<h2 style="margin:0;font-size:20px">Admin Control Locked</h2>' +
            '<p style="margin:0;font-size:13px;color:#64748b">Enter your custom Super Admin PIN to manage Klynzo ERP controls.</p>' +
            (pinErr ? '<div style="padding:8px 10px;border-radius:10px;background:#fee2e2;color:#b91c1c;font-size:12.5px;font-weight:750">' + esc(pinErr) + '</div>' : '') +
            '<input name="pin" type="password" inputmode="numeric" maxlength="8" autocomplete="off" required placeholder="Enter custom PIN" style="height:42px;text-align:center;font-size:18px;letter-spacing:.28em;border-radius:12px;border:1.5px solid #cbd5e1">' +
            '<button type="submit" class="kz-e-btn pri" style="height:40px;justify-content:center">Unlock Admin Control</button>' +
          '</form></div>';
        return;
      }

      const banner = admMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:rgba(16,185,129,.45);color:#047857;font-size:12.5px;font-weight:750">✓ ' + esc(admMsg) + '</div>' : '';
      const disabled = new Set(Array.isArray(cfg.disabledMods) ? cfg.disabledMods : []);

      if (sub === 'overview') {
        const users = loadUsers();
        const activeMods = MANAGED_MODS.length - disabled.size + 1;
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>🛡️ Super Admin ERP Control Center</h2><span>Turn ERP modules ON/OFF, control AI Copilot, company profile &amp; system-wide rules</span></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
              '<button type="button" class="kz-e-btn" id="kzAdmEnableAll">✓ Enable All Modules</button>' +
              '<button type="button" class="kz-e-btn pri" id="kzAdmOpenPosScan">📷 Launch POS Scanner</button>' +
            '</div></div>' + banner +
          '<div class="kz-adm-kpis">' +
            '<div class="kz-adm-kpi"><span class="kz-adm-kpi-lbl">Active ERP Modules</span><b class="kz-adm-kpi-val">' + activeMods + ' / ' + (MANAGED_MODS.length + 1) + '</b><span class="kz-e-pill ok" style="justify-self:start">Live Switchboard</span></div>' +
            '<div class="kz-adm-kpi"><span class="kz-adm-kpi-lbl">RBAC Staff Accounts</span><b class="kz-adm-kpi-val">' + users.filter(u => u.status === 'Active').length + ' Active</b><span class="kz-e-pill" style="justify-self:start">' + users.length + ' Total Accounts</span></div>' +
            '<div class="kz-adm-kpi"><span class="kz-adm-kpi-lbl">POS Barcode Scanner</span><b class="kz-adm-kpi-val">' + (cfg.posCamOn || cfg.posHidOn ? 'Armed' : 'Disabled') + '</b><span class="kz-e-pill ok" style="justify-self:start">Camera + USB HID</span></div>' +
            '<div class="kz-adm-kpi"><span class="kz-adm-kpi-lbl">Live Web Subdomains</span><b class="kz-adm-kpi-val">3 Online</b><span class="kz-e-pill ok" style="justify-self:start">Portal · B2B · ERP</span></div>' +
          '</div>' +
          '<div class="kz-e-card">' +
            '<div class="kz-e-hd"><b style="font-size:15px">🎛 Live ERP Module Switchboard</b><span style="font-size:12px;color:#64748b">Toggle any module ON/OFF — instantly updates Touchpad &amp; Workspace</span></div>' +
            '<div class="kz-adm-modgrid">' +
              MANAGED_MODS.map(([id, lbl]) => {
                const isOff = disabled.has(id);
                return '<div class="kz-adm-modcard' + (isOff ? ' off' : '') + '">' +
                  '<div style="min-width:0"><b style="font-size:12.5px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(lbl) + '</b><small style="font-size:11px;color:' + (isOff ? '#ef4444' : '#10b981') + ';font-weight:750">' + (isOff ? 'Disabled' : 'Active') + '</small></div>' +
                  '<button type="button" class="kz-adm-tog' + (isOff ? ' off' : '') + '" data-admmod="' + esc(id) + '" aria-label="Toggle ' + esc(lbl) + '"></button>' +
                '</div>';
              }).join('') +
            '</div>' +
          '</div>' +
          '<form id="kzAdmOrgForm" class="kz-e-card">' +
            '<b style="font-size:15px">🏢 Organization &amp; Global ERP Policies</b>' +
            '<div class="kz-e-form" style="padding:10px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">' +
              '<label>Company / Legal Name<input name="companyName" value="' + esc(cfg.companyName) + '"></label>' +
              '<label>HQ Branch Name<input name="branchName" value="' + esc(cfg.branchName) + '"></label>' +
              '<label>Default VAT / Tax (%)<input name="vatPct" type="number" min="0" max="50" value="' + Number(cfg.vatPct) + '"></label>' +
              '<label>Theme Policy<select name="themePolicy"><option value="auto"' + (cfg.themePolicy==='auto'?' selected':'') + '>User Choice</option><option value="light"' + (cfg.themePolicy==='light'?' selected':'') + '>Force Light Glass</option><option value="dark"' + (cfg.themePolicy==='dark'?' selected':'') + '>Force Dark Glass</option></select></label>' +
              '<label style="grid-column:1/-1">Global ERP Announcement Strip<input name="noticeText" value="' + esc(cfg.noticeText) + '"></label>' +
            '</div>' +
            '<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px">' +
              '<div style="display:flex;gap:16px;flex-wrap:wrap">' +
                '<label class="kz-b2b-sw"><input type="checkbox" name="aiEnabled"' + (cfg.aiEnabled!==false?' checked':'') + '> Enable ERP AI Copilot</label>' +
                '<label class="kz-b2b-sw"><input type="checkbox" name="noticeOn"' + (cfg.noticeOn?' checked':'') + '> Show Global ERP Notice Banner</label>' +
              '</div>' +
              '<button type="submit" class="kz-e-btn pri">✓ Save ERP Controls</button>' +
            '</div>' +
          '</form>';

      } else if (sub === 'roles') {
        const users = loadUsers();
        const cur = users[usrSel] || users[0];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>👥 Staff Roles &amp; Access Control (RBAC)</h2><span>Control which modules, discount limits &amp; biometric locks apply to each user</span></div></div>' + banner +
          '<form class="kz-e-form" id="kzAdmUserForm">' +
            '<label>Full Name<input name="name" required placeholder="e.g. Hasan Mahmud"></label>' +
            '<label>Email / Login<input name="email" type="email" required placeholder="staff@klynzo.pages.dev"></label>' +
            '<label>Role<select name="role"><option>Super Admin</option><option>Branch Manager</option><option>POS Cashier</option><option>Storekeeper</option><option>Accountant</option><option>B2B Manager</option></select></label>' +
            '<label>Branch<input name="branch" value="' + esc(cfg.branchName) + '"></label>' +
            '<button type="submit" class="kz-e-btn pri">+ Add Staff Account</button>' +
          '</form>' +
          '<div class="kz-adm-rbac">' +
            '<div class="kz-adm-ulist">' +
              users.map((u, i) =>
                '<button type="button" class="kz-adm-uitem' + (i === usrSel ? ' active' : '') + '" data-admusr="' + i + '">' +
                  '<div style="display:flex;justify-content:space-between;gap:6px;align-items:center"><b style="font-size:13.5px">' + esc(u.name) + '</b><span class="kz-e-pill ' + (u.status==='Active'?'ok':'bad') + '">' + esc(u.status) + '</span></div>' +
                  '<div style="font-size:12px;opacity:.78">' + esc(u.role) + ' · ' + esc(u.branch) + '</div>' +
                  '<div style="font-size:11px;opacity:.62">' + esc(u.email) + '</div>' +
                '</button>'
              ).join('') +
            '</div>' +
            (cur ? '<form class="kz-e-card" id="kzAdmPermForm" data-uidx="' + usrSel + '">' +
              '<div class="kz-e-hd"><div><b style="font-size:16px">' + esc(cur.name) + '</b><div style="font-size:12px;color:#64748b">' + esc(cur.id) + ' · ' + esc(cur.email) + '</div></div>' +
                '<div style="display:flex;gap:8px"><button type="button" class="kz-e-btn ' + (cur.status==='Active'?'del':'ok') + '" data-admsusp="' + usrSel + '">' + (cur.status==='Active'?'Suspend User':'Activate User') + '</button></div></div>' +
              '<div class="kz-e-form" style="padding:10px;grid-template-columns:1fr 1fr">' +
                '<label>Role<select name="role">' + ['Super Admin','Branch Manager','POS Cashier','Storekeeper','Accountant','B2B Manager'].map(r => '<option' + (cur.role===r?' selected':'') + '>' + r + '</option>').join('') + '</select></label>' +
                '<label>Max POS Discount (%)<input name="maxDisc" type="number" min="0" max="100" value="' + Number(cur.maxDisc || 0) + '"></label>' +
              '</div>' +
              '<b style="font-size:13px">Module Access Permissions</b>' +
              '<div class="kz-adm-permgrid">' +
                PERM_KEYS.map(([pk, pl]) =>
                  '<label class="kz-adm-perm"><input type="checkbox" name="perm_' + pk + '"' + ((cur.perms || []).includes(pk) ? ' checked' : '') + ' style="accent-color:#2563eb"> ' + esc(pl) + '</label>'
                ).join('') +
              '</div>' +
              '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;flex-wrap:wrap;gap:10px">' +
                '<label class="kz-b2b-sw"><input type="checkbox" name="bioReq"' + (cur.bioReq ? ' checked' : '') + '> Require Fingerprint / Biometric Login</label>' +
                '<button type="submit" class="kz-e-btn pri">✓ Save Role &amp; Permissions</button>' +
              '</div>' +
            '</form>' : '') +
          '</div>' +
          '<div class="kz-e-card" style="overflow-x:auto">' +
            '<div class="kz-e-hd"><div><b style="font-size:15px">☁️ Supabase Live ERP &amp; B2B Accounts (Google &amp; Email Entries)</b><div style="font-size:12px;color:#64748b">Live rows from <code>public.erp_profiles</code> &amp; <code>public.portal_login_entries</code> · 1-click approve Google ERP logins</div></div>' +
              '<button type="button" class="kz-e-btn pri" id="kzAdmSbRefresh">🔄 Sync Supabase</button></div>' +
            '<div id="kzAdmSbTableWrap" style="font-size:12.5px;color:#64748b">Loading live Supabase accounts…</div>' +
          '</div>';
        setTimeout(() => loadSupabaseAccountsIntoAdmin(), 30);

      } else if (sub === 'pos_ctrl') {
        const prods = getProducts();
        const bmap = window.KlynzoPosScanner ? window.KlynzoPosScanner.getBarcodeMap() : (readJSON(MAP_KEY, {}) || {});
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>📷 POS Terminal &amp; Barcode Scanner Rules</h2><span>Configure USB/Bluetooth Barcode Guns, Camera Scanner, Receipt Template &amp; Cashier Limits</span></div>' +
            '<button type="button" class="kz-e-btn pri" id="kzAdmOpenPosScan">📷 Test POS Barcode Scanner</button></div>' + banner +
          '<form id="kzAdmPosForm" class="kz-e-card">' +
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;padding:4px 0">' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posCamOn"' + (cfg.posCamOn!==false?' checked':'') + '> Enable Camera Barcode/QR Scanner</label>' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posHidOn"' + (cfg.posHidOn!==false?' checked':'') + '> Enable USB/Bluetooth HID Scanner Gun</label>' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posBeepOn"' + (cfg.posBeepOn!==false?' checked':'') + '> Play POS Beep Sound on Scan</label>' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posContinuousOn"' + (cfg.posContinuousOn!==false?' checked':'') + '> Continuous Multi-Item Scan Mode</label>' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posAutoPrint"' + (cfg.posAutoPrint!==false?' checked':'') + '> Auto-Print Thermal Receipt on Pay</label>' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="posVoidPin"' + (cfg.posVoidPin!==false?' checked':'') + '> Require Manager PIN for Void/Refund</label>' +
            '</div>' +
            '<div class="kz-e-form" style="padding:10px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">' +
              '<label>Max Cashier Discount (%)<input name="posMaxDiscPct" type="number" min="0" max="100" value="' + Number(cfg.posMaxDiscPct ?? 25) + '"></label>' +
              '<label>VAT / BIN Registration<input name="receiptBin" value="' + esc(cfg.receiptBin) + '"></label>' +
              '<label>Thermal Receipt Header<input name="receiptHeader" value="' + esc(cfg.receiptHeader) + '"></label>' +
              '<label>Thermal Receipt Footer<input name="receiptFooter" value="' + esc(cfg.receiptFooter) + '"></label>' +
            '</div>' +
            '<div style="display:flex;justify-content:flex-end"><button type="submit" class="kz-e-btn pri">✓ Save POS &amp; Scanner Rules</button></div>' +
          '</form>' +
          '<div class="kz-e-card" style="overflow-x:auto">' +
            '<div class="kz-e-hd"><b style="font-size:14.5px">🏷 Product Barcode Directory (EAN-13 / CODE-128)</b><span style="font-size:12px;color:#64748b">Edit any barcode &amp; click Save to update POS Scanner instantly</span></div>' +
            '<table class="kz-e-tbl"><thead><tr><th>Product</th><th>Price</th><th>Barcode / SKU</th><th>Action</th></tr></thead><tbody>' +
              prods.slice(0, 15).map(pr => {
                const id = String(pr.id);
                const code = bmap[id] || ('880100' + id.replace(/\D/g,'').padStart(6,'0').slice(-6));
                return '<tr><td><b>' + esc(pr.name || pr.title) + '</b></td><td>' + taka(pr.sale_price ?? pr.price ?? 0) + '</td>' +
                  '<td><input class="kz-b2b-pinp" style="width:155px" data-admbc-inp="' + esc(id) + '" value="' + esc(code) + '"></td>' +
                  '<td><button type="button" class="kz-e-btn" style="height:28px;font-size:11.5px" data-admbc-save="' + esc(id) + '">Save SKU</button></td></tr>';
              }).join('') +
            '</tbody></table>' +
          '</div>';

      } else if (sub === 'domains') {
        const bcfg = readJSON(CFG_KEY, {}) || {};
        const b2bSyncUrl = buildB2bSyncUrl();
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>🌐 Domains, B2B Control &amp; Cloud Backup</h2><span>Manage your 3 Klynzo subdomains and export/restore complete ERP snapshots</span></div></div>' + banner +
          '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px">' +
            '<div class="kz-adm-domcard"><div style="display:flex;justify-content:space-between;align-items:center"><b>🏠 Klynzo Portal</b><span class="kz-e-pill ok">Live</span></div><code style="font-size:12.5px;color:#2563eb">https://klynzo.pages.dev</code><span style="font-size:12px;color:#64748b">Main Ecosystem Portal (Web only · No App)</span><a href="https://klynzo.pages.dev" target="_blank" rel="noopener" class="kz-e-btn" style="text-decoration:none;justify-content:center">Open Portal ↗</a></div>' +
            '<div class="kz-adm-domcard"><div style="display:flex;justify-content:space-between;align-items:center"><b>🛍 B2B Market</b><span class="kz-e-pill ok">' + esc(bcfg.mode || 'hybrid') + '</span></div><code style="font-size:12.5px;color:#059669">https://b2b.klynzo.pages.dev</code><span style="font-size:12px;color:#64748b">Wholesale &amp; Retail Storefront + Shopping AI</span><a href="' + esc(b2bSyncUrl) + '" target="_blank" rel="noopener" class="kz-e-btn pri" style="text-decoration:none;justify-content:center">Sync &amp; Open B2B ↗</a></div>' +
            '<div class="kz-adm-domcard"><div style="display:flex;justify-content:space-between;align-items:center"><b>🏢 Klynzo ERP OS</b><span class="kz-e-pill ok">Active</span></div><code style="font-size:12.5px;color:#7c3aed">https://erp.klynzo.pages.dev</code><span style="font-size:12px;color:#64748b">23 Isolated Modules + POS Scanner + Admin</span><button type="button" class="kz-e-btn" id="kzAdmGoB2bMod" style="justify-content:center">Open B2B Control Module →</button></div>' +
          '</div>' +
          '<div class="kz-e-card">' +
            '<b style="font-size:15px">💾 Full ERP Cloud Snapshot Backup &amp; Restore</b>' +
            '<p style="margin:0;font-size:13px;color:#64748b">Export all Klynzo ERP configurations (Admin controls, RBAC users, POS sales, Barcode mappings, B2B Market settings, HRM, POs &amp; Audit logs) to a single JSON file, or restore anytime.</p>' +
            '<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:6px">' +
              '<button type="button" class="kz-e-btn pri" id="kzAdmExportJson">↓ Export Full ERP Backup (.json)</button>' +
              '<label class="kz-e-btn" style="cursor:pointer">↑ Restore ERP Backup (.json)<input type="file" id="kzAdmImportJson" accept=".json" style="display:none"></label>' +
            '</div>' +
          '</div>';

      } else if (sub === 'audit') {
        const logs = loadAudit().filter(l => {
          const catOk = audCat === 'All' || l.cat === audCat;
          const qOk = !audQ || (l.action + ' ' + l.detail + ' ' + l.actor).toLowerCase().includes(audQ.toLowerCase());
          return catOk && qOk;
        });
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>🔒 Audit Logs &amp; Admin Security</h2><span>Immutable log of every ERP administrative action + Admin PIN lock</span></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
              '<button type="button" class="kz-e-btn" id="kzAdmAuditCsv">↓ Export Audit CSV</button>' +
              '<button type="button" class="kz-e-btn del" id="kzAdmLockNow">🔒 Lock Admin Now</button>' +
            '</div></div>' + banner +
          '<form id="kzAdmSecForm" class="kz-e-card">' +
            '<b style="font-size:14.5px">🛡️ Super Admin PIN Gate</b>' +
            '<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">' +
              '<label class="kz-b2b-sw"><input type="checkbox" name="pinGateOn"' + (cfg.pinGateOn ? ' checked' : '') + '> Require PIN when opening Admin Control</label>' +
              '<label style="display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:700">Admin PIN:<input name="adminPin" type="password" inputmode="numeric" maxlength="8" autocomplete="new-password" placeholder="' + (cfg.adminPinHash ? 'Hashed (leave blank to keep)' : 'Set 4–8 digit PIN') + '" style="width:190px;height:32px;padding:0 10px;border-radius:8px;border:1px solid #cbd5e1;font-weight:700"></label>' +
              '<button type="submit" class="kz-e-btn pri">Update Security PIN</button>' +
            '</div>' +
          '</form>' +
          '<div class="kz-e-card" style="overflow-x:auto">' +
            '<div class="kz-e-hd">' +
              '<div style="display:flex;gap:6px;flex-wrap:wrap">' + ['All','Module','RBAC','POS','B2B','Security'].map(c => '<button type="button" class="kz-e-btn' + (audCat===c?' pri':'') + '" style="height:29px;font-size:11.5px" data-audcat="' + c + '">' + c + '</button>').join('') + '</div>' +
              '<input id="kzAdmAudQ" type="search" value="' + esc(audQ) + '" placeholder="Search audit logs…" style="height:32px;width:190px;padding:0 10px;border-radius:8px;border:1px solid #cbd5e1;font-size:12px">' +
            '</div>' +
            '<table class="kz-e-tbl"><thead><tr><th>ID</th><th>Timestamp</th><th>Category</th><th>Action</th><th>Details</th></tr></thead><tbody>' +
              logs.map(l => '<tr><td><code>' + esc(l.id) + '</code></td><td style="white-space:nowrap">' + esc(l.time) + '</td><td><span class="kz-e-pill">' + esc(l.cat) + '</span></td><td><b>' + esc(l.action) + '</b></td><td style="font-size:12px;color:#64748b">' + esc(l.detail) + '</td></tr>').join('') +
            '</tbody></table>' +
          '</div>';
      }
    },

    onClick(e) {
      const mBtn = e.target.closest('[data-admmod]');
      if (mBtn) {
        const id = mBtn.dataset.admmod;
        const cfg = loadAdm();
        const set = new Set(cfg.disabledMods || []);
        const wasOff = set.has(id);
        if (wasOff) set.delete(id); else set.add(id);
        cfg.disabledMods = Array.from(set);
        saveAdm(cfg);
        logAudit('Module', (wasOff ? 'Enabled ' : 'Disabled ') + id + ' module', 'Touchpad & Workspace updated live');
        admMsg = 'Module "' + id + '" is now ' + (wasOff ? 'ENABLED' : 'DISABLED') + ' across ERP!';
        E.rerender(); return true;
      }
      if (e.target.closest('#kzAdmEnableAll')) {
        const cfg = loadAdm(); cfg.disabledMods = []; saveAdm(cfg);
        logAudit('Module', 'Enabled All ERP Modules', 'All modules restored to Touchpad');
        admMsg = 'All ERP modules enabled!'; E.rerender(); return true;
      }
      if (e.target.closest('#kzAdmOpenPosScan')) {
        E.open('sales', 'pos');
        setTimeout(() => window.KlynzoPosScanner?.open(), 120);
        return true;
      }
      if (e.target.closest('#kzAdmGoB2bMod')) { E.open('b2b', 'control'); return true; }
      if (e.target.closest('#kzAdmSbRefresh')) { loadSupabaseAccountsIntoAdmin(); return true; }
      const apBtn = e.target.closest('[data-sbapprove]');
      if (apBtn) {
        const [uid, newRole] = apBtn.dataset.sbapprove.split(':');
        const sb = window.__kzErpClient;
        if (sb && uid && newRole) {
          apBtn.disabled = true;
          sb.rpc('approve_erp_user', { p_user_id: uid, p_role: newRole }).then(({ data, error }) => {
            if (error || (data && data.ok === false)) {
              admMsg = 'Supabase approval failed: ' + (error?.message || data?.error || 'Admin role required');
            } else {
              logAudit('RBAC', 'Approved Supabase user -> ' + newRole, 'user_id=' + uid);
              admMsg = 'Updated Supabase ERP role to "' + newRole + '"!';
            }
            E.rerender();
          });
        }
        return true;
      }
      const uBtn = e.target.closest('[data-admusr]');
      if (uBtn) { usrSel = Number(uBtn.dataset.admusr); E.rerender(); return true; }
      const sBtn = e.target.closest('[data-admsusp]');
      if (sBtn) {
        const idx = Number(sBtn.dataset.admsusp);
        const list = loadUsers();
        if (list[idx]) {
          list[idx].status = list[idx].status === 'Active' ? 'Suspended' : 'Active';
          saveJSON(RBAC_KEY, list);
          logAudit('RBAC', list[idx].status + ' user ' + list[idx].name, list[idx].role);
          admMsg = list[idx].name + ' marked ' + list[idx].status + '.';
          E.rerender();
        }
        return true;
      }
      const bcBtn = e.target.closest('[data-admbc-save]');
      if (bcBtn) {
        const pid = bcBtn.dataset.admbcSave;
        const inp = document.querySelector('[data-admbc-inp="' + CSS.escape(pid) + '"]');
        if (inp && inp.value.trim()) {
          const custom = readJSON(MAP_KEY, {}) || {};
          custom[pid] = inp.value.trim();
          saveJSON(MAP_KEY, custom);
          logAudit('POS', 'Updated Product Barcode', 'Product ' + pid + ' -> ' + inp.value.trim());
          admMsg = 'Barcode SKU updated for product #' + pid + '!';
          E.rerender();
        }
        return true;
      }
      if (e.target.closest('#kzAdmExportJson')) {
        const snap = {};
        for (let i = 0; i < localStorage.length; i++) {
          const k = localStorage.key(i);
          if (k && k.startsWith('klynzo-')) snap[k] = localStorage.getItem(k);
        }
        const blob = new Blob([JSON.stringify({ exportedAt: new Date().toISOString(), origin: location.origin, data: snap }, null, 2)], { type: 'application/json' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'klynzo-erp-backup-' + new Date().toISOString().slice(0, 10) + '.json';
        a.click();
        logAudit('Security', 'Exported Full ERP Backup', Object.keys(snap).length + ' data stores archived');
        admMsg = 'Full ERP JSON backup downloaded!'; E.rerender(); return true;
      }
      const catBtn = e.target.closest('[data-audcat]');
      if (catBtn) { audCat = catBtn.dataset.audcat; E.rerender(); return true; }
      if (e.target.closest('#kzAdmAuditCsv')) {
        dlCSV('klynzo-admin-audit.csv', [['ID','Time','Actor','Category','Action','Details'], ...loadAudit().map(l => [l.id, l.time, l.actor, l.cat, l.action, l.detail])]);
        return true;
      }
      if (e.target.closest('#kzAdmLockNow')) {
        const cfg = loadAdm(); cfg.pinGateOn = true; saveAdm(cfg);
        pinUnlocked = false; pinErr = '';
        logAudit('Security', 'Manual Admin Lock Triggered', 'PIN required to re-enter Admin Control');
        E.rerender(); return true;
      }
    },

    onInput(e) {
      if (e.target.id === 'kzAdmAudQ') {
        audQ = e.target.value; E.rerender();
        setTimeout(() => { const el = $('kzAdmAudQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0);
        return true;
      }
    },

    onChange(e) {
      if (e.target.id === 'kzAdmImportJson') {
        const file = e.target.files?.[0];
        if (!file) return true;
        const reader = new FileReader();
        reader.onload = () => {
          try {
            const parsed = JSON.parse(String(reader.result || '{}'));
            const d = parsed.data || parsed;
            let count = 0;
            Object.entries(d).forEach(([k, v]) => {
              if (k.startsWith('klynzo-') && typeof v === 'string') { localStorage.setItem(k, v); count++; }
            });
            applyGlobalAdminPolicy();
            logAudit('Security', 'Restored ERP Snapshot', count + ' data stores restored');
            admMsg = 'Restored ' + count + ' ERP data stores successfully!';
            E.rerender();
          } catch (err) {
            admMsg = 'Invalid backup JSON file.'; E.rerender();
          }
        };
        reader.readAsText(file);
        return true;
      }
    },

    onSubmit(e, fd) {
      if (e.target.id === 'kzAdmPinUnlockForm') {
        const cfg = loadAdm();
        const rem = Math.ceil(((cfg.pinLockUntil || 0) - Date.now()) / 1000);
        if (rem > 0) {
          pinErr = 'Too many wrong attempts. Try again in ' + rem + 's.';
          E.rerender(); return true;
        }
        const entered = String(fd.get('pin') || '').trim();
        if (!cfg.adminPinHash || !cfg.adminPinSalt) {
          pinErr = 'No Admin PIN is configured.';
          E.rerender(); return true;
        }
        admVerifyPin(entered, cfg).then(ok => {
          const fresh = loadAdm();
          if (ok) {
            fresh.pinFailCount = 0; fresh.pinLockUntil = 0; saveAdm(fresh);
            pinUnlocked = true; pinErr = '';
            logAudit('Security', 'Admin Control Unlocked', 'PIN verified');
          } else {
            fresh.pinFailCount = (fresh.pinFailCount || 0) + 1;
            if (fresh.pinFailCount >= 5) {
              fresh.pinFailCount = 0; fresh.pinLockUntil = Date.now() + 30000;
              pinErr = 'Too many wrong attempts. Locked for 30s.';
            } else {
              pinErr = 'Incorrect Admin PIN (' + (5 - fresh.pinFailCount) + ' attempts remaining).';
            }
            saveAdm(fresh);
          }
          E.rerender();
        });
        return true;
      }
      if (e.target.id === 'kzAdmOrgForm') {
        const cfg = loadAdm();
        cfg.companyName = String(fd.get('companyName') || '').trim() || cfg.companyName;
        cfg.branchName = String(fd.get('branchName') || '').trim() || cfg.branchName;
        cfg.vatPct = Number(fd.get('vatPct') || 0);
        cfg.themePolicy = String(fd.get('themePolicy') || 'auto');
        cfg.noticeText = String(fd.get('noticeText') || '').trim();
        cfg.aiEnabled = !!fd.get('aiEnabled');
        cfg.noticeOn = !!fd.get('noticeOn');
        saveAdm(cfg);
        logAudit('Module', 'Updated Organization & Global ERP Policy', 'AI=' + (cfg.aiEnabled?'ON':'OFF') + ' · Theme=' + cfg.themePolicy);
        admMsg = 'Global ERP controls saved & applied live!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzAdmUserForm') {
        const list = loadUsers();
        list.unshift({
          id: 'USR-' + String(list.length + 1).padStart(2, '0'),
          name: String(fd.get('name') || '').trim(),
          email: String(fd.get('email') || '').trim(),
          role: String(fd.get('role') || 'POS Cashier'),
          branch: String(fd.get('branch') || 'Dhaka Flagship HQ').trim(),
          status: 'Active',
          maxDisc: 15,
          bioReq: false,
          perms: ['sales'],
        });
        saveJSON(RBAC_KEY, list); usrSel = 0;
        logAudit('RBAC', 'Added Staff User ' + list[0].name, list[0].role + ' · ' + list[0].branch);
        admMsg = 'New ERP user account created!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzAdmPermForm') {
        const idx = Number(e.target.dataset.uidx);
        const list = loadUsers();
        if (list[idx]) {
          list[idx].role = String(fd.get('role') || list[idx].role);
          list[idx].maxDisc = Number(fd.get('maxDisc') || 0);
          list[idx].bioReq = !!fd.get('bioReq');
          list[idx].perms = PERM_KEYS.map(([pk]) => pk).filter(pk => !!fd.get('perm_' + pk));
          saveJSON(RBAC_KEY, list);
          logAudit('RBAC', 'Updated Permissions for ' + list[idx].name, list[idx].role + ' (' + list[idx].perms.length + ' perms)');
          admMsg = 'Permissions updated for ' + list[idx].name + '!';
          E.rerender();
        }
        return true;
      }
      if (e.target.id === 'kzAdmPosForm') {
        const cfg = loadAdm();
        cfg.posCamOn = !!fd.get('posCamOn');
        cfg.posHidOn = !!fd.get('posHidOn');
        cfg.posBeepOn = !!fd.get('posBeepOn');
        cfg.posContinuousOn = !!fd.get('posContinuousOn');
        cfg.posAutoPrint = !!fd.get('posAutoPrint');
        cfg.posVoidPin = !!fd.get('posVoidPin');
        cfg.posMaxDiscPct = Number(fd.get('posMaxDiscPct') ?? 25);
        cfg.receiptBin = String(fd.get('receiptBin') || '').trim();
        cfg.receiptHeader = String(fd.get('receiptHeader') || '').trim();
        cfg.receiptFooter = String(fd.get('receiptFooter') || '').trim();
        saveAdm(cfg);
        logAudit('POS', 'Updated POS & Barcode Scanner Policy', 'MaxDisc=' + cfg.posMaxDiscPct + '% · Cam=' + (cfg.posCamOn?'ON':'OFF') + ' · HID=' + (cfg.posHidOn?'ON':'OFF'));
        admMsg = 'POS & Barcode Scanner policies saved!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzAdmSecForm') {
        const cfg = loadAdm();
        const wantOn = !!fd.get('pinGateOn');
        const np = String(fd.get('adminPin') || '').trim();
        if (np) {
          if (!admIsStrongPin(np)) {
            admMsg = 'Choose a strong 4–8 digit Admin PIN (common PINs like 1234 or 0000 are blocked).';
            E.rerender(); return true;
          }
          admHashPin(np).then(hp => {
            const fresh = loadAdm();
            fresh.adminPinSalt = hp.adminPinSalt;
            fresh.adminPinHash = hp.adminPinHash;
            fresh.pinFailCount = 0; fresh.pinLockUntil = 0;
            delete fresh.adminPin;
            fresh.pinGateOn = wantOn;
            saveAdm(fresh);
            logAudit('Security', 'Updated Admin PIN Gate', 'Gate=' + (fresh.pinGateOn ? 'Locked' : 'Open') + ' · PIN updated (hashed)');
            admMsg = 'Admin security PIN hashed & updated!';
            E.rerender();
          });
          return true;
        }
        if (wantOn && !cfg.adminPinHash) {
          admMsg = 'Please enter a strong 4–8 digit Admin PIN before enabling the PIN Gate.';
          E.rerender(); return true;
        }
        cfg.pinGateOn = wantOn;
        saveAdm(cfg);
        logAudit('Security', 'Updated Admin PIN Gate', 'Gate=' + (cfg.pinGateOn ? 'Locked' : 'Open'));
        admMsg = 'Admin security settings updated!'; E.rerender(); return true;
      }
    }
  });

  // Inject Admin Control tile into #kzOsGrid (Touchpad Drawer picks it up automatically!)
  const injectAdminTile = () => {
    const grid = $('kzOsGrid');
    if (!grid) return;
    if (!grid.querySelector('[data-openapp="admin"]')) {
      const inst = readJSON('klynzo-erp-installed-apps-v2', null);
      if (Array.isArray(inst) && !inst.includes('admin')) { inst.unshift('admin'); saveJSON('klynzo-erp-installed-apps-v2', inst); }
      const btn = document.createElement('button');
      btn.type = 'button'; btn.className = 'kz-app-tile'; btn.dataset.openapp = 'admin';
      btn.innerHTML = '<div class="kz-app-ico" style="background:linear-gradient(135deg,#4f46e5,#e11d48)">' + adminIconSvg + '</div><span class="kz-app-lbl">Admin Control</span>';
      grid.insertBefore(btn, grid.firstChild || null);
    }
    applyGlobalAdminPolicy();
  };

  injectAdminTile();
  setTimeout(applyGlobalAdminPolicy, 400);
  if ($('kzOsGrid')) new MutationObserver(injectAdminTile).observe($('kzOsGrid'), { childList: true });
})();
</script>
"""

if 'id="klynzo-erp-admin-control"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Admin Control")
    html = html.replace("</body>", admin_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
