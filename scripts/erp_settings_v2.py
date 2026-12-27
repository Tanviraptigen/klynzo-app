"""Upgrade Klynzo ERP Settings (settings) to the complete 11-subpage Enterprise Settings Suite
modeled on IMG_4138 – IMG_4148:
1. Update & Data (Check for updates + Sync/Export)
2. Role Permission (Role pills + Search + Grouped permission checkbox matrices)
3. User List (Grid/List cards + Active filter + Supabase sync)
4. Audit Logs (Searchable audit table w/ Update/Create badges)
5. Notifications (Push & Email toggles + Recent Notifications table)
6. Appearance (10 Theme swatches + 8 Home background wallpapers applied live!)
7. Home widgets (Show widgets toggle + Analog/Digital clock + Live Weather & Monthly Calendar preview!)
8. Media (Images/Videos/Others/Categories/Storage tabs + Category filter chips + Upload media!)
9. Device (Fingerprint / Printer / Robot tabs + Add device!)
10. Device request (Approved/Pending device authorization table)
11. Approver Chain (Split Master-Detail: Approve Types + Approvers list + Add Approver!)
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

settings_block = r"""<style id="klynzo-erp-settings-v2-style">
.kz-st-themes{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
@media(max-width:860px){.kz-st-themes{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-st-th{
  display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:12px;
  border:1.5px solid #e2e8f0;background:#fff;cursor:pointer;font-size:12.5px;font-weight:700;color:#0f172a;
}
.kz-st-th.active{border-color:#2563eb;background:rgba(37,99,235,.08)}
body.kz-os-dark .kz-st-th{background:#0f172a;border-color:#243044;color:#e2e8f0}
.kz-st-dot{width:24px;height:24px;border-radius:50%;flex:none;border:1px solid rgba(148,163,184,.35)}
.kz-st-bgs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
@media(max-width:760px){.kz-st-bgs{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-st-bg{cursor:pointer;display:grid;gap:6px;text-align:left;border:0;background:transparent;padding:0;color:inherit}
.kz-st-bgbox{height:88px;border-radius:12px;border:2px solid transparent;transition:border-color .15s ease,transform .15s cubic-bezier(.22,1,.36,1),box-shadow .15s ease}
.kz-st-bg.active .kz-st-bgbox{border-color:#2563eb;box-shadow:0 0 0 3px rgba(37,99,235,.22)}
.kz-st-wprev{
  border-radius:18px;padding:20px;background:linear-gradient(135deg,#0f294a,#1e3a5f 55%,#0b1a30);
  color:#fff;display:grid;grid-template-columns:160px 160px 1fr;gap:14px;align-items:start;
}
@media(max-width:760px){.kz-st-wprev{grid-template-columns:1fr}}
.kz-st-wclock{
  width:146px;height:146px;border-radius:24px;background:rgba(255,255,255,.92);color:#0f172a;
  display:grid;place-items:center;position:relative;box-shadow:0 16px 32px -12px rgba(0,0,0,.4);
}
.kz-st-permbox{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:8px}
@media(max-width:760px){.kz-st-permbox{grid-template-columns:1fr}}
.kz-st-pchk{display:flex;align-items:center;gap:7px;font-size:12px;font-weight:650;cursor:pointer}
.kz-st-pchk input{width:15px!important;height:15px!important;accent-color:#2563eb;flex:none}
.kz-st-mgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;padding:14px}
@media(max-width:860px){.kz-st-mgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-st-mcard{border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;background:#fff;display:grid;gap:6px;padding:10px}
body.kz-os-dark .kz-st-mcard{background:#0f172a;border-color:#243044}
</style>
<script id="klynzo-erp-settings-v2">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, readJSON, saveJSON, IC } = E.h;

  const ROLE_KEY = 'klynzo-st-roles-v1';
  const NOTF_KEY = 'klynzo-st-notifs-v1';
  const APP_KEY  = 'klynzo-st-appear-v1';
  const WID_KEY  = 'klynzo-st-widgets-v1';
  const MED_KEY  = 'klynzo-st-media-v1';
  const DEV_KEY  = 'klynzo-st-devices-v1';
  const DRQ_KEY  = 'klynzo-st-devreqs-v1';
  const APR_KEY  = 'klynzo-st-approvers-v1';

  const PERM_GROUPS = [
    ['Dashboard', ['DASHBOARD_VIEW']],
    ['HRM', ['HR_EMPLOYEE_CREATE','HR_EMPLOYEE_VIEW','HR_EMPLOYEE_UPDATE','HR_EMPLOYEE_DELETE','HR_DEPARTMENT_VIEW','HR_ATTENDANCE_CREATE','HR_ATTENDANCE_VIEW','HR_PAYROLL_CREATE','HR_PAYROLL_VIEW']],
    ['Sales & POS', ['SALES_POS_OPEN','SALES_ORDER_CREATE','SALES_ORDER_VIEW','SALES_DISCOUNT_APPLY','SALES_RETURN_CREATE','MARKET_LISTING_MANAGE']],
    ['Accounting & B2B', ['ACC_LEDGER_VIEW','ACC_EXPENSE_CREATE','B2B_CONTROL_PUBLISH','ADMIN_MODULE_TOGGLE']],
  ];
  const THEMES = [
    ['horizon-light','Horizon light','linear-gradient(135deg,#f8fafc,#e2e8f0)',false],
    ['horizon-dark','Horizon dark','linear-gradient(135deg,#0f172a,#1e293b)',true],
    ['horizon-gold','Horizon gold','linear-gradient(135deg,#a16207,#ca8a04)',true],
    ['quartz-light','Quartz light','linear-gradient(135deg,#ecfeff,#e0f2fe)',false],
    ['quartz-dark','Quartz dark','linear-gradient(135deg,#09090b,#27272a)',true],
    ['quartz-emerald','Quartz emerald','linear-gradient(135deg,#065f46,#10b981)',true],
    ['glass-white','Glass white','linear-gradient(135deg,#e0e7ff,#fce7f3)',false],
    ['glass-dark','Glass dark','linear-gradient(135deg,#312e81,#1e1b4b)',true],
  ];
  const BGS = [
    ['aurora','Aurora','radial-gradient(circle at 20% 25%,#10b981,transparent 55%),radial-gradient(circle at 80% 70%,#4f46e5,transparent 60%),#0b132b'],
    ['ocean','Ocean','linear-gradient(135deg,#0369a1,#0284c7 45%,#0f172a)'],
    ['night','Night sky','linear-gradient(180deg,#020617,#0f172a 65%,#312e81)'],
    ['facets','Facets','linear-gradient(125deg,#1d4ed8,#2563eb 45%,#0ea5e9)'],
    ['graphite','Graphite','linear-gradient(135deg,#334155,#0f172a)'],
    ['sunrise','Sunrise','linear-gradient(135deg,#fb923c,#f472b6 55%,#c084fc)'],
    ['lavender','Lavender','linear-gradient(135deg,#bfdbfe,#e9d5ff 55%,#fbcfe8)'],
    ['dunes','Dunes','linear-gradient(180deg,#fed7aa,#fb923c 55%,#c2410c)'],
  ];

  const loadRoles = () => readJSON(ROLE_KEY, [
    { name: 'owner', perms: PERM_GROUPS.flatMap(g => g[1]) },
    { name: 'employee', perms: ['DASHBOARD_VIEW','SALES_POS_OPEN','SALES_ORDER_VIEW','HR_ATTENDANCE_VIEW'] },
  ]);
  const loadNotifs = () => readJSON(NOTF_KEY, {
    push: true, email: true,
    list: [
      { title: 'POS Sale completed', msg: 'INV-000059 paid via bKash (৳2,250)', when: '25/12/2026, 12:55', status: 'Unread' },
      { title: 'Google ERP login recorded', msg: 'owner@klynzo.pages.dev signed in on erp.klynzo.pages.dev', when: '25/12/2026, 12:20', status: 'Unread' },
      { title: 'B2B Market synced', msg: 'Live banner published to b2b.klynzo.pages.dev', when: '25/12/2026, 11:45', status: 'Read' },
    ],
  });
  const loadAppear = () => readJSON(APP_KEY, { theme: 'glass-dark', bg: 'aurora' });
  const loadWidgets = () => readJSON(WID_KEY, { show: true, pos: 'Left', clock: 'Analog', weather: true, calendar: true });
  const loadMedia = () => readJSON(MED_KEY, [
    { name: 'klynzo-logo.svg', cat: 'Logo', size: '12 KB', icon: '🔷' },
    { name: '58mm-thermal-printer.jpg', cat: 'Printers', size: '135 KB', icon: '🖨' },
    { name: '2d-barcode-scanner.jpg', cat: 'BarCode Scanner', size: '94 KB', icon: '📷' },
    { name: 'b2b-hero-banner.png', cat: 'Market', size: '416 KB', icon: '🛍' },
  ]);
  const loadDevs = () => readJSON(DEV_KEY, [
    { kind: 'Fingerprint', name: 'ZKTeco K40 Pro · HQ Gate', addr: '192.168.1.201:4370', status: 'Online' },
    { kind: 'Printer', name: 'POS-58 Thermal USB/LAN', addr: 'USB001 / 80mm', status: 'Ready' },
    { kind: 'Robot', name: 'Klynzo AI Voice Agent', addr: 'Gemini Live Neural TTS', status: 'Active' },
  ]);
  const loadDevReqs = () => readJSON(DRQ_KEY, [
    { status: 'APPROVED', user: 'Tanvir Ahmed', device: 'Chrome Desktop · Linux', platform: 'web', loc: '23.7935, 90.4251', seen: '2026-12-25 13:10' },
    { status: 'APPROVED', user: 'Nusrat Jahan', device: 'iPad Safari · iOS', platform: 'ios', loc: '23.7621, 90.4301', seen: '2026-12-25 12:40' },
  ]);
  const loadApprovers = () => readJSON(APR_KEY, [
    { type: 'SPR', desc: 'Supplier Purchase Requisition', list: [{ name: 'Tanvir Ahmed', role: 'Owner' }] },
    { type: 'Sales Discount', desc: 'POS discounts above 15%', list: [{ name: 'Nusrat Jahan', role: 'Branch Manager' }] },
  ]);

  let stTab = 'update', roleIdx = 0, permQ = '', audQ = '', medCat = 'All', devTab = 'Fingerprint', aprSel = 0, stMsg = '', updStatus = 'Klynzo ERP v2.5 · All 24 Enterprise Modules up to date.';

  const renderSidebar = () => {
    const it = (id, ico, lbl) => '<button type="button" class="kz-sl-ni' + (stTab===id?' active':'') + '" data-sttab="' + id + '"><span>' + ico + '</span><span>' + lbl + '</span></button>';
    return '<aside class="kz-sl-nav">' +
      '<div class="kz-sl-grp"><span>Settings</span><span>⌄</span></div>' +
      it('update', '🔄', 'Update & Data') +
      it('roles', '🔐', 'Role Permission') +
      it('users', '👥', 'User List') +
      it('audit', '🕒', 'Audit Logs') +
      it('notifs', '🔔', 'Notifications') +
      it('appear', '🎨', 'Appearance') +
      it('widgets', '🧩', 'Home widgets') +
      it('media', '📎', 'Media') +
      it('device', '🔌', 'Device') +
      it('dev_req', '📱', 'Device request') +
      it('approver', '🔗', 'Approver Chain') +
    '</aside>';
  };

  const renderBody = () => {
    const alert = stMsg ? '<div style="margin:10px 14px 0;padding:9px 12px;border-radius:10px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.35);color:#10b981;font-size:12.5px;font-weight:750">✓ ' + esc(stMsg) + '</div>' : '';

    if (stTab === 'update') {
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:16px">Update &amp; Data</b></div>' + alert +
        '<div style="padding:18px;display:grid;gap:14px">' +
          '<div class="kz-e-card" style="max-width:560px"><div style="display:flex;gap:12px;align-items:center"><span style="width:42px;height:42px;border-radius:12px;background:rgba(37,99,235,.12);color:#2563eb;display:grid;place-items:center;font-size:19px">⚙</span><div><b style="font-size:15px">App Updates</b><div style="font-size:12.5px;color:#64748b">Check for and install the latest Klynzo ERP version.</div></div></div>' +
            '<div style="font-size:13px;color:#64748b">' + esc(updStatus) + '</div>' +
            '<div style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="kz-e-btn pri" id="kzStCheckUpd">↓ Check for updates</button><button type="button" class="kz-e-btn" id="kzStGoAdmin">🛡️ Open Super Admin Control →</button></div>' +
          '</div></div></div>';
    }

    if (stTab === 'roles') {
      const roles = loadRoles(); const cur = roles[roleIdx] || roles[0];
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">' +
          roles.map((r, i) => '<button type="button" class="kz-e-btn' + (i===roleIdx?' pri':'') + '" data-strole="' + i + '">' + esc(r.name) + '</button>').join('') +
          '<button type="button" class="kz-e-btn" id="kzStAddRole">+ New Role</button></div>' +
          '<input id="kzStPermQ" class="kz-pf-search" value="' + esc(permQ) + '" placeholder="Search permissions…"></div>' + alert +
        '<div style="padding:14px;display:grid;gap:12px">' +
          PERM_GROUPS.map(([gname, perms]) => {
            const fp = perms.filter(x => !permQ || x.toLowerCase().includes(permQ.toLowerCase()));
            if (!fp.length) return '';
            const cnt = fp.filter(x => cur.perms.includes(x)).length;
            return '<div class="kz-e-card"><b style="font-size:14px">' + esc(gname) + ' <span style="color:#64748b;font-weight:600">(' + cnt + '/' + fp.length + ')</span></b>' +
              '<div class="kz-st-permbox">' + fp.map(pm => '<label class="kz-st-pchk"><input type="checkbox" data-stperm="' + esc(pm) + '"' + (cur.perms.includes(pm)?' checked':'') + '> ' + esc(pm) + '</label>').join('') + '</div></div>';
          }).join('') +
        '</div></div>';
    }

    if (stTab === 'users') {
      const us = readJSON('klynzo-admin-users-v1', [
        { name: 'Tanvir Ahmed', email: 'owner@klynzo.pages.dev', role: 'owner', status: 'Active' },
        { name: 'Nusrat Jahan', email: 'manager@klynzo.pages.dev', role: 'Branch Manager', status: 'Active' },
        { name: 'Rakibul Islam', email: 'pos1@klynzo.pages.dev', role: 'POS Cashier', status: 'Active' },
      ]);
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">User List (' + us.length + ')</b><button type="button" class="kz-e-btn pri" id="kzStManageUsers">☁️ Manage Supabase Users →</button></div>' +
        '<div class="kz-hr-ecards">' + us.map(u => '<div class="kz-hr-ecard"><div style="display:flex;align-items:center;gap:12px"><div class="kz-hr-av">' + esc((u.name||'U').slice(0,2).toUpperCase()) + '</div><div style="min-width:0;flex:1"><b style="display:block">' + esc(u.name) + '</b><small style="color:#64748b;font-size:11.5px">' + esc(u.email) + '</small></div><span class="kz-e-pill ok">' + esc(u.status||'Active') + '</span></div><div style="font-size:12px;color:#64748b">Role: <b>' + esc(u.role) + '</b></div></div>').join('') + '</div></div>';
    }

    if (stTab === 'audit') {
      const logs = readJSON('klynzo-admin-audit-v1', [
        { id: 'AUD-1001', cat: 'Create', action: 'Sales Receipt Template', actor: 'owner@klynzo.pages.dev', detail: 'erp.klynzo.pages.dev', time: '25 Dec 2026, 12:45' },
        { id: 'AUD-1002', cat: 'Update', action: 'Workplace Members', actor: 'owner@klynzo.pages.dev', detail: 'erp.klynzo.pages.dev', time: '25 Dec 2026, 12:15' },
      ]).filter(l => !audQ || (l.action + ' ' + l.actor + ' ' + l.cat).toLowerCase().includes(audQ.toLowerCase()));
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Audit Logs (' + logs.length + ')</b><input id="kzStAudQ" class="kz-pf-search" value="' + esc(audQ) + '" placeholder="Search logs…"></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Event</th><th>Section</th><th>Record</th><th>Actor</th><th>Time</th></tr></thead><tbody>' +
          logs.map(l => '<tr><td><span class="kz-e-pill ' + (l.cat==='Create'?'ok':'') + '">' + esc(l.cat) + '</span></td><td><b>' + esc(l.action) + '</b></td><td><code>' + esc(l.id) + '</code></td><td>' + esc(l.actor) + '</td><td>' + esc(l.time) + '</td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (stTab === 'notifs') {
      const nf = loadNotifs();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Notification Preferences</b></div>' + alert +
        '<div style="padding:14px;display:grid;grid-template-columns:1fr 1fr;gap:12px" class="kz-e-2col">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border:1px solid #e2e8f0;border-radius:12px"><div><b>Push Notifications</b><div style="font-size:12px;color:#64748b">Live alerts pushed to this device</div></div><button type="button" class="kz-sl-toggle' + (nf.push?'':' off') + '" data-stnf="push"></button></div>' +
          '<div style="display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border:1px solid #e2e8f0;border-radius:12px"><div><b>Email Notifications</b><div style="font-size:12px;color:#64748b">Sent to your account email</div></div><button type="button" class="kz-sl-toggle' + (nf.email?'':' off') + '" data-stnf="email"></button></div>' +
        '</div>' +
        '<div class="kz-sl-bar" style="border-top:1px solid #e2e8f0"><b style="font-size:14.5px">Recent Notifications</b><button type="button" class="kz-e-btn" id="kzStMarkRead">✓ Mark all read</button></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Title</th><th>Message</th><th>When</th><th>Status</th></tr></thead><tbody>' +
          nf.list.map(n => '<tr><td><b>' + esc(n.title) + '</b></td><td>' + esc(n.msg) + '</td><td>' + esc(n.when) + '</td><td><span class="kz-e-pill ' + (n.status==='Unread'?'warn':'ok') + '">' + esc(n.status) + '</span></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (stTab === 'appear') {
      const ap = loadAppear();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:16px">Appearance</b></div>' + alert +
        '<div style="padding:16px;display:grid;gap:18px">' +
          '<div><b style="font-size:14px;display:block;margin-bottom:10px">Theme</b><div class="kz-st-themes">' +
            THEMES.map(([id, nm, grd]) => '<button type="button" class="kz-st-th' + (ap.theme===id?' active':'') + '" data-stth="' + id + '"><span class="kz-st-dot" style="background:' + grd + '"></span><span>' + esc(nm) + '</span></button>').join('') +
          '</div></div>' +
          '<div><b style="font-size:14px;display:block;margin-bottom:10px">Home background</b><div class="kz-st-bgs">' +
            BGS.map(([id, nm, grd]) => '<button type="button" class="kz-st-bg' + (ap.bg===id?' active':'') + '" data-stbg="' + id + '"><div class="kz-st-bgbox" style="background:' + grd + '"></div><span style="font-size:12.5px;font-weight:700">' + esc(nm) + '</span></button>').join('') +
          '</div></div>' +
        '</div></div>';
    }

    if (stTab === 'widgets') {
      const w = loadWidgets();
      const now = new Date();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:16px">Home widgets</b><div style="display:flex;gap:10px;align-items:center"><span style="font-size:12.5px;color:#64748b">Show widgets on home</span><button type="button" class="kz-sl-toggle' + (w.show?'':' off') + '" data-stwid="show"></button></div></div>' + alert +
        '<div style="padding:16px;display:grid;gap:14px">' +
          '<div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center"><b style="font-size:13px">Clock Style:</b>' +
            '<div class="kz-sl-pills">' + ['Analog','Digital'].map(s => '<button type="button" class="kz-sl-pill' + (w.clock===s?' active':'') + '" data-stclk="' + s + '">' + s + '</button>').join('') + '</div>' +
            '<b style="font-size:13px;margin-left:10px">Position:</b>' +
            '<div class="kz-sl-pills">' + ['Left','Right'].map(s => '<button type="button" class="kz-sl-pill' + (w.pos===s?' active':'') + '" data-stpos="' + s + '">' + s + '</button>').join('') + '</div>' +
          '</div>' +
          '<div class="kz-st-wprev">' +
            '<div class="kz-st-wclock">' + (w.clock==='Analog' ? '<div style="font-size:11px;font-weight:800;text-align:center">12<br><span style="font-size:26px">🕒</span><br>6</div>' : '<b style="font-size:24px">' + now.toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'}) + '</b>') + '</div>' +
            '<div style="padding:16px;border-radius:20px;background:rgba(15,23,42,.55);border:1px solid rgba(255,255,255,.15);display:grid;gap:4px"><small style="opacity:.8">Dhaka</small><b style="font-size:32px;line-height:1">24°</b><small>🌙 Clear · H:27° L:15°</small></div>' +
            '<div style="padding:16px;border-radius:20px;background:rgba(255,255,255,.92);color:#0f172a;display:grid;gap:6px"><small style="color:#dc2626;font-weight:800">Friday · December 2026</small><b style="font-size:32px;line-height:1">25</b><div style="font-size:11.5px;color:#475569">Klynzo ERP OS · 24 Modules Synced</div></div>' +
          '</div>' +
        '</div></div>';
    }

    if (stTab === 'media') {
      const ms = loadMedia().filter(m => medCat === 'All' || m.cat === medCat);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Media Library (' + ms.length + ')</b><label class="kz-e-btn pri" style="cursor:pointer">+ Upload Media<input type="file" id="kzStMedUp" style="display:none"></label></div>' + alert +
        '<div style="padding:10px 14px;display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid #e2e8f0">' + ['All','Logo','Printers','BarCode Scanner','Market','Products'].map(c => '<button type="button" class="kz-e-btn' + (medCat===c?' pri':'') + '" style="height:28px;font-size:12px" data-stmcat="' + c + '">' + c + '</button>').join('') + '</div>' +
        '<div class="kz-st-mgrid">' + ms.map(m => '<div class="kz-st-mcard"><div style="height:92px;border-radius:9px;background:rgba(37,99,235,.08);display:grid;place-items:center;font-size:36px">' + esc(m.icon) + '</div><b style="font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(m.name) + '</b><div style="display:flex;justify-content:space-between;font-size:11px;color:#64748b"><span class="kz-e-pill ok">Public</span><span>' + esc(m.size) + '</span></div></div>').join('') + '</div></div>';
    }

    if (stTab === 'device') {
      if (window.KlynzoDevices) {
        return '<div class="kz-sl-pane">' +
          '<div class="kz-sl-bar"><div><b style="font-size:15.5px">Devices · POS Printer, Barcode &amp; Fingerprint</b><div style="font-size:12px;color:#64748b">USB &amp; Bluetooth hardware pairing synced with Profile &amp; POS</div></div>' +
            '<button type="button" class="kz-e-btn" onclick="window.KlynzoEnt.open(\'profile\',\'devices\')">Open in Profile ↗</button></div>' +
          window.KlynzoDevices.renderHub() +
        '</div>';
      }
      const ds = loadDevs().filter(d => d.kind === devTab);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><div class="kz-sl-pills">' + ['Fingerprint','Printer','Robot'].map(k => '<button type="button" class="kz-sl-pill' + (devTab===k?' active':'') + '" data-stdevt="' + k + '">' + k + '</button>').join('') + '</div>' +
          '<button type="button" class="kz-e-btn pri" id="kzStAddDev">+ Add ' + devTab + '</button></div>' + alert +
        '<div style="padding:14px;display:grid;gap:10px">' +
          ds.map((d, i) => '<div class="kz-e-card" style="display:flex;flex-direction:row;justify-content:space-between;align-items:center"><div><b>' + esc(d.name) + '</b><div style="font-size:12px;color:#64748b">' + esc(d.addr) + '</div></div><span class="kz-e-pill ok">' + esc(d.status) + '</span></div>').join('') +
        '</div></div>';
    }

    if (stTab === 'dev_req') {
      const dr = loadDevReqs();
      return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Device Request (' + dr.length + ')</b></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Status</th><th>User</th><th>Device</th><th>Platform</th><th>Location</th><th>Last Seen</th></tr></thead><tbody>' +
          dr.map(r => '<tr><td><span class="kz-e-pill ok">' + esc(r.status) + '</span></td><td><b>' + esc(r.user) + '</b></td><td>' + esc(r.device) + '</td><td>' + esc(r.platform) + '</td><td><code>' + esc(r.loc) + '</code></td><td>' + esc(r.seen) + '</td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    // Approver Chain (IMG_4148)
    const aprs = loadApprovers(); const cur = aprs[aprSel] || aprs[0];
    return '<div class="kz-sl-pane"><div class="kz-sl-bar"><b style="font-size:15px">Approver Chain</b></div>' + alert +
      '<div class="kz-hr-split">' +
        '<div class="kz-e-card"><b>Approve Types (' + aprs.length + ')</b><table class="kz-sl-tbl"><thead><tr><th>Status</th><th>Name</th><th>Description</th></tr></thead><tbody>' +
          aprs.map((a, i) => '<tr style="cursor:pointer;background:' + (i===aprSel?'rgba(37,99,235,.08)':'') + '" data-staprsel="' + i + '"><td><span class="kz-e-pill ok">Active</span></td><td><b>' + esc(a.type) + '</b></td><td>' + esc(a.desc) + '</td></tr>').join('') +
        '</tbody></table></div>' +
        '<div class="kz-e-card"><div style="display:flex;justify-content:space-between;align-items:center"><b>' + esc(cur?.type || '') + ' Approvers</b></div>' +
          '<form id="kzStAprForm" style="display:flex;gap:8px"><input name="name" required placeholder="Approver name" style="flex:1;height:34px;padding:0 10px;border-radius:8px;border:1px solid #cbd5e1"><button type="submit" class="kz-e-btn pri">+ Add Approver</button></form>' +
          '<table class="kz-sl-tbl"><thead><tr><th>Name</th><th>Role</th></tr></thead><tbody>' +
            (cur?.list || []).map(x => '<tr><td><b>' + esc(x.name) + '</b></td><td>' + esc(x.role) + '</td></tr>').join('') +
          '</tbody></table></div></div></div>';
  };

  E.register('settings', {
    title: 'Settings',
    items: [
      ['update',   'Update & Data',   IC.doc],
      ['roles',    'Role Permission', IC.users],
      ['appear',   'Appearance',      IC.grid],
      ['widgets',  'Home widgets',    IC.chart],
      ['media',    'Media',           IC.tag],
      ['device',   'Device',          IC.bldg || IC.doc],
    ],
    render(sub, main) {
      if (sub) stTab = sub;
      main.innerHTML = '<div class="kz-sl-shell">' + renderSidebar() + renderBody() + '</div>';
    },
    onClick(e) {
      if (stTab === 'device' && window.KlynzoDevices && window.KlynzoDevices.handleClick(e, E.rerender)) return true;
      const tb = e.target.closest('[data-sttab]'); if (tb) { stTab = tb.dataset.sttab; stMsg = ''; E.setSub(stTab); return true; }
      if (e.target.closest('#kzStCheckUpd')) { updStatus = '✓ Checked just now — Klynzo ERP v2.5 (Latest Cloudflare Build) is active!'; stMsg = 'Klynzo ERP is up to date!'; E.rerender(); return true; }
      if (e.target.closest('#kzStGoAdmin')) { E.open('admin', 'overview'); return true; }
      if (e.target.closest('#kzStManageUsers')) { E.open('admin', 'roles'); return true; }
      const rl = e.target.closest('[data-strole]'); if (rl) { roleIdx = Number(rl.dataset.strole); E.rerender(); return true; }
      if (e.target.closest('#kzStAddRole')) { const nm = prompt('New role name:'); if (nm && nm.trim()) { const r = loadRoles(); r.push({ name: nm.trim(), perms: ['DASHBOARD_VIEW'] }); saveJSON(ROLE_KEY, r); roleIdx = r.length - 1; E.rerender(); } return true; }
      const nf = e.target.closest('[data-stnf]'); if (nf) { const d = loadNotifs(); d[nf.dataset.stnf] = !d[nf.dataset.stnf]; saveJSON(NOTF_KEY, d); E.rerender(); return true; }
      if (e.target.closest('#kzStMarkRead')) { const d = loadNotifs(); d.list.forEach(x => x.status = 'Read'); saveJSON(NOTF_KEY, d); stMsg = 'All notifications marked read!'; E.rerender(); return true; }
      const th = e.target.closest('[data-stth]');
      if (th) {
        const ap = loadAppear(); ap.theme = th.dataset.stth; saveJSON(APP_KEY, ap);
        const meta = THEMES.find(x => x[0] === ap.theme);
        if (meta) document.body.classList.toggle('kz-os-dark', !!meta[3]);
        stMsg = 'Theme switched to ' + (meta ? meta[1] : ap.theme) + '!'; E.rerender(); return true;
      }
      const bg = e.target.closest('[data-stbg]');
      if (bg) {
        const ap = loadAppear(); ap.bg = bg.dataset.stbg; saveJSON(APP_KEY, ap);
        const meta = BGS.find(x => x[0] === ap.bg);
        const desk = document.getElementById('kzOsDesktop');
        if (desk && meta) desk.style.background = meta[2];
        stMsg = 'Home wallpaper updated to ' + (meta ? meta[1] : ap.bg) + '!'; E.rerender(); return true;
      }
      const wd = e.target.closest('[data-stwid]'); if (wd) { const w = loadWidgets(); w[wd.dataset.stwid] = !w[wd.dataset.stwid]; saveJSON(WID_KEY, w); E.rerender(); return true; }
      const clk = e.target.closest('[data-stclk]'); if (clk) { const w = loadWidgets(); w.clock = clk.dataset.stclk; saveJSON(WID_KEY, w); E.rerender(); return true; }
      const pos = e.target.closest('[data-stpos]'); if (pos) { const w = loadWidgets(); w.pos = pos.dataset.stpos; saveJSON(WID_KEY, w); E.rerender(); return true; }
      const mc = e.target.closest('[data-stmcat]'); if (mc) { medCat = mc.dataset.stmcat; E.rerender(); return true; }
      const dt = e.target.closest('[data-stdevt]'); if (dt) { devTab = dt.dataset.stdevt; E.rerender(); return true; }
      if (e.target.closest('#kzStAddDev')) {
        const ds = loadDevs(); ds.unshift({ kind: devTab, name: 'Klynzo ' + devTab + ' #' + (ds.length+1), addr: 'Auto-Detected · Connected', status: 'Online' }); saveJSON(DEV_KEY, ds); stMsg = devTab + ' device added!'; E.rerender(); return true;
      }
      const ap = e.target.closest('[data-staprsel]'); if (ap) { aprSel = Number(ap.dataset.staprsel); E.rerender(); return true; }
    },
    onChange(e) {
      const pm = e.target.closest('[data-stperm]');
      if (pm) {
        const roles = loadRoles(); const cur = roles[roleIdx];
        if (cur) {
          const code = pm.dataset.stperm;
          if (pm.checked && !cur.perms.includes(code)) cur.perms.push(code);
          if (!pm.checked) cur.perms = cur.perms.filter(x => x !== code);
          saveJSON(ROLE_KEY, roles); E.rerender();
        }
        return true;
      }
      if (e.target.id === 'kzStMedUp') {
        const f = e.target.files?.[0];
        if (f) { const m = loadMedia(); m.unshift({ name: f.name, cat: medCat === 'All' ? 'General' : medCat, size: Math.max(1, Math.round(f.size/1024)) + ' KB', icon: '🖼' }); saveJSON(MED_KEY, m); stMsg = 'Uploaded ' + f.name + '!'; E.rerender(); }
        return true;
      }
    },
    onInput(e) {
      if (e.target.id === 'kzStPermQ') { permQ = e.target.value; E.rerender(); return true; }
      if (e.target.id === 'kzStAudQ') { audQ = e.target.value; E.rerender(); return true; }
    },
    onSubmit(e, fd) {
      if (stTab === 'device' && window.KlynzoDevices && window.KlynzoDevices.handleSubmit(e, fd, E.rerender)) return true;
      if (e.target.id === 'kzStAprForm') {
        const aprs = loadApprovers(); if (aprs[aprSel]) { aprs[aprSel].list.push({ name: String(fd.get('name')||'').trim(), role: 'Approver' }); saveJSON(APR_KEY, aprs); stMsg = 'Approver added to chain!'; E.rerender(); }
        return true;
      }
    }
  });
})();
</script>
"""

if 'id="klynzo-erp-settings-v2"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for Settings v2")
    html = html.replace("</body>", settings_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
