import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
pro_block = r"""
<style id="klynzo-erp-pro-style">
:root{--kz-accent:#0284c7;--kz-accent-soft:rgba(2,132,199,.14)}
/* Extra Wallpapers */
body.kz-os-wp-ocean{background:radial-gradient(920px 560px at 14% 12%,rgba(14,165,233,.28),transparent 62%),radial-gradient(840px 520px at 86% 80%,rgba(45,212,191,.22),transparent 60%),linear-gradient(155deg,#e0f2fe,#e6f7f5 55%,#eef6ff)!important;background-attachment:fixed!important}
body.kz-os-wp-sunset{background:radial-gradient(920px 560px at 15% 15%,rgba(251,146,60,.25),transparent 62%),radial-gradient(840px 520px at 85% 80%,rgba(244,114,182,.22),transparent 60%),linear-gradient(155deg,#fff7ed,#fdf2f8 55%,#fef3c7)!important;background-attachment:fixed!important}
body.kz-os-wp-violet{background:radial-gradient(920px 560px at 18% 14%,rgba(139,92,246,.24),transparent 62%),radial-gradient(840px 520px at 84% 82%,rgba(236,72,153,.18),transparent 60%),linear-gradient(155deg,#f5f3ff,#ede9fe 55%,#fdf4ff)!important;background-attachment:fixed!important}
body.kz-os-wp-custom{background:var(--kz-custom-bg,#e2e8f0)!important;background-attachment:fixed!important}

/* Accent Color Integration */
body.kz-os-active .kz-po-btn.pri,
body.kz-os-active .kz-mkt-get,
body.kz-os-active .kz-chat-ch.active,
body.kz-os-active .kz-chat-send button,
body.kz-os-active .kz-calc-keys button.op{background:var(--kz-accent)!important;border-color:var(--kz-accent)!important;color:#fff!important}
body.kz-os-active .kz-mkt-cat.active{background:var(--kz-accent-soft)!important;color:var(--kz-accent)!important}
body.kz-os-active .kz-wp-btn.active{border-color:var(--kz-accent)!important;box-shadow:0 0 0 3px var(--kz-accent-soft)!important}
body.kz-os-inapp #portalView .module-link.active{background:var(--kz-accent-soft)!important;color:var(--kz-accent)!important;box-shadow:inset 0 0 0 1px var(--kz-accent)!important}

/* Compact Density Mode */
body.kz-os-compact .kz-erp-mod{gap:10px!important}
body.kz-os-compact .kz-mkpi{padding:10px 12px!important}
body.kz-os-compact table td,body.kz-os-compact table th{padding:7px 9px!important;font-size:12.5px!important}
body.kz-os-compact .kz-kb-card{padding:8px 10px!important}

/* Full ERP Dark Mode */
body.kz-os-dark{color:#e2e8f0!important}
body.kz-os-dark.kz-os-wp-aurora,
body.kz-os-dark.kz-os-wp-emerald,
body.kz-os-dark.kz-os-wp-ocean,
body.kz-os-dark.kz-os-wp-sunset,
body.kz-os-dark.kz-os-wp-violet{background:radial-gradient(920px 560px at 18% 12%,rgba(56,189,248,.16),transparent 60%),radial-gradient(840px 520px at 84% 84%,rgba(139,92,246,.16),transparent 60%),linear-gradient(155deg,#0b1120,#0f172a 55%,#111827)!important}
body.kz-os-dark #kzOsTopbar{background:rgba(15,23,42,.84)!important;border-bottom-color:rgba(148,163,184,.16)!important;color:#f1f5f9!important}
body.kz-os-dark .kz-os-brand,body.kz-os-dark #kzOsTopTitle,body.kz-os-dark .kz-os-ibtn{color:#f1f5f9!important}
body.kz-os-dark .kz-os-ibtn:hover,body.kz-os-dark #kzOsBack{background:rgba(255,255,255,.1)!important;color:#f8fafc!important}
body.kz-os-dark .kz-os-center{background:rgba(255,255,255,.08)!important;color:#cbd5e1!important}
body.kz-os-dark .kz-os-pbtn{background:#1e293b!important;border-color:rgba(148,163,184,.22)!important;color:#f1f5f9!important}
body.kz-os-dark .kz-wcard,
body.kz-os-dark #kzOsSearch,
body.kz-os-dark #kzOsDock,
body.kz-os-dark.kz-os-inapp #portalView .erp-sidebar,
body.kz-os-dark.kz-os-inapp #portalView .erp-content>.panel{background:rgba(15,23,42,.86)!important;border-color:rgba(148,163,184,.18)!important;color:#e2e8f0!important}
body.kz-os-dark .kz-wcard.kz-wcard-blue{background:linear-gradient(145deg,#1d4ed8,#0284c7)!important;color:#fff!important}
body.kz-os-dark .kz-gchip,
body.kz-os-dark .kz-mod-form,
body.kz-os-dark .kz-kb-col,
body.kz-os-dark .kz-po-listpane,
body.kz-os-dark .kz-po-tabs,
body.kz-os-dark .kz-margin-box,
body.kz-os-dark .kz-chat-chs,
body.kz-os-dark .kz-chat-main,
body.kz-os-dark .kz-chat-send{background:#1e293b!important;border-color:#334155!important;color:#e2e8f0!important}
body.kz-os-dark .kz-mkpi,
body.kz-os-dark .kz-kb-card,
body.kz-os-dark .kz-po-det,
body.kz-os-dark .kz-po-kpi,
body.kz-os-dark .kz-po-row,
body.kz-os-dark .kz-mkt-card,
body.kz-os-dark .kz-bnd-card,
body.kz-os-dark .kz-cmp-card,
body.kz-os-dark .kz-chat-msg,
body.kz-os-dark .kz-wp-btn,
body.kz-os-dark .kz-xl-tbl,
body.kz-os-dark .kz-xl-tbl td.rn,
body.kz-os-dark .kz-pro-bar{background:#0f172a!important;border-color:#334155!important;color:#e2e8f0!important}
body.kz-os-dark .kz-chat-msg.me{background:#134e4a!important;border-color:#0f766e!important}
body.kz-os-dark .kz-app-lbl,
body.kz-os-dark h2,body.kz-os-dark h3,body.kz-os-dark h4,body.kz-os-dark b,
body.kz-os-dark .kz-greet-hi,body.kz-os-dark .kz-cal-big,body.kz-os-dark .kz-kb-colhd{color:#f8fafc!important}
body.kz-os-dark input,body.kz-os-dark select,body.kz-os-dark textarea{background:#0f172a!important;color:#f1f5f9!important;border-color:#334155!important}
body.kz-os-dark table th{background:#1e293b!important;color:#94a3b8!important;border-color:#334155!important}
body.kz-os-dark table td{border-color:#1e293b!important;color:#e2e8f0!important}
body.kz-os-dark .kz-po-btn:not(.pri):not(.ok){background:#1e293b!important;border-color:#334155!important;color:#e2e8f0!important}
body.kz-os-dark .kz-kb-acts button{background:#1e293b!important;border-color:#334155!important;color:#cbd5e1!important}
body.kz-os-dark .kz-chat-ch:not(.active){color:#cbd5e1!important}
body.kz-os-dark .kz-chat-ch:not(.active):hover{background:#334155!important}
body.kz-os-dark .kz-theme-pop,body.kz-os-dark .kz-cmd-box,body.kz-os-dark .kz-modal-card{background:#0f172a!important;border-color:#334155!important;color:#f1f5f9!important}
body.kz-os-dark #kzWbBody,body.kz-os-dark #kzWbBody b{color:#0f172a!important}
body.kz-os-dark .kz-cmd-item:hover,body.kz-os-dark .kz-cmd-item.active{background:#1e293b!important}

/* Floating Theme Popover */
.kz-theme-pop{
  position:fixed;top:58px;right:16px;z-index:2147480700;width:310px;max-width:calc(100vw - 24px);
  background:rgba(255,255,255,.94);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);
  border:1px solid rgba(15,23,42,.12);border-radius:18px;padding:16px;display:none;gap:14px;
  box-shadow:0 20px 44px -18px rgba(15,23,42,.35);font-family:"DM Sans",Inter,system-ui,sans-serif;
}
.kz-theme-pop.open{display:grid}
.kz-tp-sec{display:grid;gap:7px}
.kz-tp-sec small{font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#64748b}
.kz-tp-row{display:flex;gap:6px;flex-wrap:wrap}
.kz-tp-pill{height:30px;padding:0 11px;border-radius:9px;border:1px solid #cbd5e1;background:transparent;color:inherit;font-family:inherit;font-size:12px;font-weight:700;cursor:pointer}
.kz-tp-pill.active{background:var(--kz-accent);border-color:var(--kz-accent);color:#fff}
.kz-acc-dot{width:26px;height:26px;border-radius:999px;border:2px solid transparent;cursor:pointer;transition:transform .14s}
.kz-acc-dot:hover{transform:scale(1.12)}
.kz-acc-dot.active{border-color:#0f172a;box-shadow:0 0 0 2px #fff inset}
body.kz-os-dark .kz-acc-dot.active{border-color:#fff}
.kz-wp-chip{height:28px;padding:0 9px;border-radius:8px;border:1px solid #cbd5e1;background:transparent;color:inherit;font-family:inherit;font-size:11.5px;font-weight:700;cursor:pointer}
.kz-wp-chip.active{border-color:var(--kz-accent);background:var(--kz-accent-soft);color:var(--kz-accent)}

/* Global Command Palette (Ctrl+K) */
.kz-cmd-ov{position:fixed;inset:0;z-index:2147480800;background:rgba(15,23,42,.48);backdrop-filter:blur(6px);display:none;align-items:flex-start;justify-content:center;padding:12vh 14px 20px}
.kz-cmd-ov.open{display:flex}
.kz-cmd-box{width:100%;max-width:520px;background:#fff;border:1px solid #e2e8f0;border-radius:18px;overflow:hidden;box-shadow:0 24px 60px -16px rgba(15,23,42,.45);display:grid}
.kz-cmd-in{width:100%;height:50px;padding:0 16px;border:0;border-bottom:1px solid #e2e8f0;font-family:inherit;font-size:14.5px;outline:none}
.kz-cmd-list{max-height:320px;overflow-y:auto;padding:8px;display:grid;gap:3px}
.kz-cmd-item{display:flex;align-items:center;justify-content:space-between;padding:9px 12px;border-radius:10px;border:0;background:transparent;color:inherit;font-family:inherit;font-size:13.5px;font-weight:650;cursor:pointer;text-align:left}
.kz-cmd-item:hover,.kz-cmd-item.active{background:#f1f5f9}
.kz-cmd-item small{font-size:11px;color:#64748b;font-weight:600}

/* Advanced Module Toolbars, Bars, Modals */
.kz-pro-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:10px 12px;border-radius:14px;background:#f8fafc;border:1px solid #e2e8f0}
.kz-pro-bar input[type="search"]{height:34px;padding:0 12px;border-radius:9px;border:1px solid #cbd5e1;font-family:inherit;font-size:12.5px;min-width:180px;flex:1;max-width:280px}
.kz-prog-track{height:8px;border-radius:999px;background:#e2e8f0;overflow:hidden;flex:1;min-width:120px}
.kz-prog-fill{height:100%;border-radius:999px;background:var(--kz-accent);transition:width .25s ease}
.kz-bar-chart{display:grid;gap:8px;padding:14px;border-radius:16px;border:1px solid #e2e8f0;background:#f8fafc}
body.kz-os-dark .kz-bar-chart{background:#1e293b;border-color:#334155}
.kz-bc-row{display:grid;grid-template-columns:96px 1fr 78px;gap:10px;align-items:center;font-size:12.5px}
.kz-bc-track{height:10px;border-radius:999px;background:rgba(148,163,184,.25);overflow:hidden}
.kz-bc-fill{height:100%;border-radius:999px;background:var(--kz-accent)}
.kz-calc-hist{margin-top:10px;padding-top:10px;border-top:1px solid rgba(148,163,184,.22);display:grid;gap:5px;max-height:110px;overflow-y:auto}
.kz-calc-hrow{display:flex;justify-content:space-between;font-size:12px;color:#cbd5e1;background:rgba(255,255,255,.06);padding:5px 8px;border-radius:8px;cursor:pointer;border:0;font-family:inherit;text-align:left}
.kz-calc-hrow:hover{background:rgba(255,255,255,.14)}
.kz-rx-row{display:flex;gap:5px;margin-top:4px}
.kz-rx-btn{height:22px;padding:0 7px;border-radius:999px;border:1px solid #cbd5e1;background:transparent;color:inherit;font-size:11px;cursor:pointer}
.kz-modal-ov{position:fixed;inset:0;z-index:2147480850;background:rgba(15,23,42,.52);backdrop-filter:blur(5px);display:none;align-items:center;justify-content:center;padding:16px}
.kz-modal-ov.open{display:flex}
.kz-modal-card{width:100%;max-width:440px;background:#fff;border:1px solid #e2e8f0;border-radius:18px;padding:18px;display:grid;gap:12px;box-shadow:0 24px 60px -18px rgba(15,23,42,.45)}
</style>
<script id="klynzo-erp-pro">
(() => {
  if (document.getElementById('kzOsThemeBtn')) return;
  const THEME_KEY = 'klynzo-erp-theme-v1';
  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const taka = n => '৳' + Math.round(Number(n) || 0).toLocaleString('en-BD');
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };

  const ACCENTS = [
    { id:'sky',     hex:'#0284c7', soft:'rgba(2,132,199,.15)' },
    { id:'emerald', hex:'#059669', soft:'rgba(5,150,105,.15)' },
    { id:'indigo',  hex:'#4f46e5', soft:'rgba(79,70,229,.15)' },
    { id:'rose',    hex:'#e11d48', soft:'rgba(225,29,72,.15)' },
    { id:'amber',   hex:'#d97706', soft:'rgba(217,119,6,.15)' },
    { id:'violet',  hex:'#7c3aed', soft:'rgba(124,58,237,.15)' },
  ];
  const WPS = [
    ['aurora','Aurora Glass'], ['emerald','Klynzo Emerald'], ['ocean','Ocean Breeze'],
    ['sunset','Warm Sunset'],  ['violet','Royal Violet'],    ['slate','Midnight Slate'],
  ];
  const getTheme = () => ({ mode:'light', accent:'sky', wp:'aurora', density:'comfortable', customBg:'#dbeafe', ...readJSON(THEME_KEY, {}) });

  const applyTheme = t => {
    saveJSON(THEME_KEY, t);
    document.body.classList.toggle('kz-os-dark', t.mode === 'dark');
    document.body.classList.toggle('kz-os-compact', t.density === 'compact');
    ['aurora','emerald','ocean','sunset','violet','slate','custom'].forEach(w => document.body.classList.remove('kz-os-wp-' + w));
    if (document.body.classList.contains('kz-os-active')) {
      document.body.classList.add('kz-os-wp-' + (t.wp || 'aurora'));
    }
    if (t.customBg) document.documentElement.style.setProperty('--kz-custom-bg', t.customBg);
    const acc = ACCENTS.find(a => a.id === t.accent) || ACCENTS[0];
    document.documentElement.style.setProperty('--kz-accent', acc.hex);
    document.documentElement.style.setProperty('--kz-accent-soft', acc.soft);
    // Sync popover & settings UI
    document.querySelectorAll('[data-tmode]').forEach(b => b.classList.toggle('active', b.dataset.tmode === t.mode));
    document.querySelectorAll('[data-tdens]').forEach(b => b.classList.toggle('active', b.dataset.tdens === t.density));
    document.querySelectorAll('[data-tacc]').forEach(b => b.classList.toggle('active', b.dataset.tacc === t.accent));
    document.querySelectorAll('[data-twp]').forEach(b => b.classList.toggle('active', b.dataset.twp === t.wp));
    document.querySelectorAll('.kz-wp-btn[data-wp]').forEach(b => b.classList.toggle('active', b.dataset.wp === t.wp));
  };

  // 1. Add Command Palette (⌘K) + Theme Palette (🎨) buttons to OS Topbar
  const tr = document.querySelector('#kzOsTopbar .kz-os-tr');
  const aiBtn = $('kzOsAiBtn');
  if (tr && aiBtn) {
    const cmdBtn = document.createElement('button');
    cmdBtn.id = 'kzOsCmdBtn'; cmdBtn.type = 'button'; cmdBtn.className = 'kz-os-ibtn';
    cmdBtn.title = 'Quick Command (Ctrl+K)'; cmdBtn.textContent = '⌘';
    const thBtn = document.createElement('button');
    thBtn.id = 'kzOsThemeBtn'; thBtn.type = 'button'; thBtn.className = 'kz-os-ibtn';
    thBtn.title = 'Theme Studio'; thBtn.textContent = '🎨';
    tr.insertBefore(cmdBtn, aiBtn);
    tr.insertBefore(thBtn, aiBtn.nextSibling);
  }

  // 2. Floating Theme Studio Popover
  const pop = document.createElement('div');
  pop.id = 'kzThemePop'; pop.className = 'kz-theme-pop';
  pop.innerHTML =
    '<div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:14.5px">🎨 ERP Theme Studio</b><button type="button" id="kzThemeClose" style="border:0;background:transparent;font-size:18px;cursor:pointer;color:inherit">×</button></div>' +
    '<div class="kz-tp-sec"><small>Appearance Mode</small><div class="kz-tp-row"><button type="button" class="kz-tp-pill" data-tmode="light">☀️ Light</button><button type="button" class="kz-tp-pill" data-tmode="dark">🌙 Dark</button></div></div>' +
    '<div class="kz-tp-sec"><small>Accent Color</small><div class="kz-tp-row">' +
      ACCENTS.map(a => '<button type="button" class="kz-acc-dot" data-tacc="' + a.id + '" title="' + a.id + '" style="background:' + a.hex + '"></button>').join('') +
    '</div></div>' +
    '<div class="kz-tp-sec"><small>Wallpaper</small><div class="kz-tp-row">' +
      WPS.map(([id, lbl]) => '<button type="button" class="kz-wp-chip" data-twp="' + id + '">' + lbl + '</button>').join('') +
      '<label style="display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:700;cursor:pointer;padding:0 6px"><input type="color" id="kzCustomWp" value="#dbeafe" style="width:22px;height:22px;border:0;padding:0;background:none;cursor:pointer">Custom</label>' +
    '</div></div>' +
    '<div class="kz-tp-sec"><small>Interface Density</small><div class="kz-tp-row"><button type="button" class="kz-tp-pill" data-tdens="comfortable">Comfortable</button><button type="button" class="kz-tp-pill" data-tdens="compact">Compact</button></div></div>';
  document.body.appendChild(pop);

  // Also add extra wallpapers & quick Theme Studio button inside Settings view
  const wpGrid = $('kzWpGrid');
  if (wpGrid) {
    wpGrid.innerHTML = WPS.map(([id, lbl]) => '<button type="button" class="kz-wp-btn" data-wp="' + id + '" data-twp="' + id + '">' + lbl + '</button>').join('');
    const setSec = document.createElement('div');
    setSec.style.cssText = 'display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:8px';
    setSec.innerHTML =
      '<button type="button" class="kz-tp-pill" data-tmode="light">☀️ Light Mode</button>' +
      '<button type="button" class="kz-tp-pill" data-tmode="dark">🌙 Dark Mode</button>' +
      '<button type="button" class="kz-tp-pill" data-tdens="comfortable">Comfortable</button>' +
      '<button type="button" class="kz-tp-pill" data-tdens="compact">Compact</button>';
    wpGrid.parentElement.appendChild(setSec);
  }

  document.addEventListener('click', e => {
    if (e.target.closest('#kzOsThemeBtn')) { pop.classList.toggle('open'); return; }
    if (e.target.closest('#kzThemeClose')) { pop.classList.remove('open'); return; }
    const tm = e.target.closest('[data-tmode]');
    if (tm) { applyTheme({ ...getTheme(), mode: tm.dataset.tmode }); return; }
    const td = e.target.closest('[data-tdens]');
    if (td) { applyTheme({ ...getTheme(), density: td.dataset.tdens }); return; }
    const ta = e.target.closest('[data-tacc]');
    if (ta) { applyTheme({ ...getTheme(), accent: ta.dataset.tacc }); return; }
    const tw = e.target.closest('[data-twp]');
    if (tw) { applyTheme({ ...getTheme(), wp: tw.dataset.twp }); return; }
    if (pop.classList.contains('open') && !e.target.closest('#kzThemePop')) pop.classList.remove('open');
  });
  $('kzCustomWp')?.addEventListener('input', e => applyTheme({ ...getTheme(), wp: 'custom', customBg: e.target.value }));

  // Re-apply theme whenever portal activates
  const portal = $('portalView');
  if (portal) new MutationObserver(() => { if (!portal.classList.contains('hide')) applyTheme(getTheme()); }).observe(portal, { attributes: true, attributeFilter: ['class'] });

  // 3. Global Command Palette (Ctrl+K / ⌘K)
  const cmdOv = document.createElement('div');
  cmdOv.id = 'kzCmdOv'; cmdOv.className = 'kz-cmd-ov';
  cmdOv.innerHTML = '<div class="kz-cmd-box"><input id="kzCmdIn" class="kz-cmd-in" type="search" placeholder="Jump to module or run action… (Esc to close)"><div class="kz-cmd-list" id="kzCmdList"></div></div>';
  document.body.appendChild(cmdOv);

  const CMD_ITEMS = [
    ['Launchpad Home', 'Navigation', () => $('kzOsBack')?.click()],
    ['Toggle Dark / Light Mode', 'Theme', () => { const t = getTheme(); applyTheme({ ...t, mode: t.mode === 'dark' ? 'light' : 'dark' }); }],
    ['Open Theme Studio', 'Theme', () => pop.classList.add('open')],
    ['Open ERP Business AI', 'AI', () => $('kzOsAiBtn')?.click()],
    ...['overview:Dashboard','pos:POS Terminal','sales:Sales','purchase:Purchase','products:Products','inventory:Inventory','shipment:Shipment','marketing:Marketing','store:Store','hrm:HRM','accounting:Accounting','orders:Orders','customers:Customers','tasks:Work Mgmt','excel:Mini Excel','calculator:Calculator','chat:Team Chat','support:Support','notes:Notes','market:App Market','settings:Settings'].map(s => {
      const [id, name] = s.split(':');
      return [name, 'Module', () => {
        const tile = document.querySelector('[data-openapp="' + id + '"]');
        const navBtn = document.querySelector('#moduleNav [data-module="' + id + '"]');
        if (tile) tile.click(); else if (navBtn) navBtn.click();
      }];
    })
  ];
  const renderCmd = () => {
    const q = ($('kzCmdIn').value || '').trim().toLowerCase();
    const hits = CMD_ITEMS.filter(([name, cat]) => !q || name.toLowerCase().includes(q) || cat.toLowerCase().includes(q));
    $('kzCmdList').innerHTML = hits.length ? hits.map(([name, cat], i) =>
      '<button type="button" class="kz-cmd-item' + (i === 0 ? ' active' : '') + '" data-cmdi="' + CMD_ITEMS.indexOf(hits[i]) + '"><span>' + esc(name) + '</span><small>' + esc(cat) + '</small></button>'
    ).join('') : '<div style="padding:16px;text-align:center;color:#94a3b8;font-size:13px">No matching command</div>';
  };
  const openCmd = () => { cmdOv.classList.add('open'); $('kzCmdIn').value = ''; renderCmd(); setTimeout(() => $('kzCmdIn').focus(), 20); };
  const closeCmd = () => cmdOv.classList.remove('open');
  $('kzOsCmdBtn')?.addEventListener('click', openCmd);
  $('kzCmdIn').addEventListener('input', renderCmd);
  cmdOv.addEventListener('click', e => {
    if (e.target === cmdOv) return closeCmd();
    const it = e.target.closest('[data-cmdi]');
    if (it) { closeCmd(); CMD_ITEMS[Number(it.dataset.cmdi)]?.[2]?.(); }
  });
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); cmdOv.classList.contains('open') ? closeCmd() : openCmd(); return; }
    if (e.key === 'Escape') { closeCmd(); pop.classList.remove('open'); $('kzWaybillOv')?.classList.remove('open'); return; }
    if (cmdOv.classList.contains('open') && e.key === 'Enter') { e.preventDefault(); $('kzCmdList').querySelector('.kz-cmd-item')?.click(); return; }
    // Keyboard support for Calculator when active
    const cv = $('calculatorView');
    if (cv && !cv.classList.contains('hide') && !['INPUT','TEXTAREA','SELECT'].includes(document.activeElement?.tagName)) {
      const map = { Enter:'=', Backspace:'BS', Escape:'C' };
      const k = map[e.key] || (/^[0-9+\-*/.%]$/.test(e.key) ? e.key : '');
      if (k) { e.preventDefault(); document.querySelector('#kzCalcKeys [data-ck="' + k + '"]')?.click(); }
    }
  });

  // Helper CSV downloader & SVG Barcode builder
  const dlCSV = (name, rows) => {
    const csv = rows.map(r => r.map(v => '"' + String(v ?? '').replace(/"/g, '""') + '"').join(',')).join('\n');
    const a = document.createElement('a'); a.href = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv); a.download = name; a.click();
  };
  const makeBarcodeSvg = code => {
    let bars = '', x = 0;
    for (let i = 0; i < code.length; i++) {
      const c = code.charCodeAt(i);
      for (let k = 0; k < 5; k++) {
        const w = ((c >> k) & 1) ? 3 : 1.5;
        if (k % 2 === 0) bars += '<rect x="' + x + '" y="0" width="' + w + '" height="42" fill="#0f172a"/>';
        x += w + 1.5;
      }
    }
    return '<svg viewBox="0 0 ' + Math.max(90, x) + ' 42" preserveAspectRatio="none" style="width:200px;height:44px;display:block;margin:0 auto">' + bars + '</svg>';
  };

  // 4. ADVANCED WORK MANAGEMENT: Progress Bar + Search + Priority Filter + CSV Export
  const tasksView = $('tasksView');
  if (tasksView) {
    const bar = document.createElement('div'); bar.className = 'kz-pro-bar';
    bar.innerHTML =
      '<div style="display:flex;align-items:center;gap:10px;flex:1;min-width:200px"><small style="font-weight:800;white-space:nowrap" id="kzTaskProgTxt">0% Done</small><div class="kz-prog-track"><div class="kz-prog-fill" id="kzTaskProgFill" style="width:0%"></div></div></div>' +
      '<div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"><input type="search" id="kzTaskQ" placeholder="Filter tasks…"><select id="kzTaskPriF" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 8px;font-size:12.5px"><option value="all">All Priorities</option><option>High</option><option>Medium</option><option>Low</option></select><button type="button" class="kz-po-btn" id="kzTaskCsv" style="height:34px">↓ CSV</button></div>';
    tasksView.insertBefore(bar, $('kzKanban'));
    const syncTasksPro = () => {
      const tasks = readJSON('klynzo-erp-tasks-v1', []);
      const done = tasks.filter(t => t.status === 'Done').length;
      const pct = tasks.length ? Math.round((done / tasks.length) * 100) : 0;
      $('kzTaskProgTxt').textContent = pct + '% Done (' + done + '/' + tasks.length + ')';
      $('kzTaskProgFill').style.width = pct + '%';
      const q = ($('kzTaskQ').value || '').trim().toLowerCase();
      const pf = $('kzTaskPriF').value;
      $('kzKanban').querySelectorAll('.kz-kb-card').forEach(card => {
        const txt = card.textContent.toLowerCase();
        const okQ = !q || txt.includes(q);
        const okP = pf === 'all' || !!card.querySelector('.kz-pri-' + pf);
        card.style.display = (okQ && okP) ? '' : 'none';
      });
    };
    $('kzTaskQ').addEventListener('input', syncTasksPro);
    $('kzTaskPriF').addEventListener('change', syncTasksPro);
    $('kzTaskCsv').addEventListener('click', () => {
      const tasks = readJSON('klynzo-erp-tasks-v1', []);
      dlCSV('klynzo-tasks.csv', [['Title','Assignee','Priority','Due','Status'], ...tasks.map(t => [t.title, t.assignee, t.priority, t.due, t.status])]);
    });
    new MutationObserver(syncTasksPro).observe($('kzKanban'), { childList: true });
    syncTasksPro();
  }

  // 5. ADVANCED SHIPMENT: Search + Printable Waybill with SVG Barcode + CSV Manifest
  const waybillOv = document.createElement('div');
  waybillOv.id = 'kzWaybillOv'; waybillOv.className = 'kz-modal-ov';
  waybillOv.innerHTML = '<div class="kz-modal-card"><div style="display:flex;justify-content:space-between;align-items:center"><b>📦 Courier Waybill Label</b><button type="button" id="kzWbClose" style="border:0;background:transparent;font-size:18px;cursor:pointer;color:inherit">×</button></div><div id="kzWbBody"></div><div style="display:flex;gap:8px;justify-content:flex-end"><button type="button" class="kz-po-btn pri" id="kzWbPrint">🖨 Print Label</button></div></div>';
  document.body.appendChild(waybillOv);
  $('kzWbClose').addEventListener('click', () => waybillOv.classList.remove('open'));
  $('kzWbPrint').addEventListener('click', () => window.print());

  const shipmentView = $('shipmentView');
  if (shipmentView) {
    const bar = document.createElement('div'); bar.className = 'kz-pro-bar';
    bar.innerHTML = '<input type="search" id="kzShpQ" placeholder="Search tracking ID, customer, courier…"><div style="display:flex;gap:8px;align-items:center"><span id="kzShpCodSum" style="font-size:12.5px;font-weight:750"></span><button type="button" class="kz-po-btn" id="kzShpCsv" style="height:34px">↓ Manifest CSV</button></div>';
    shipmentView.insertBefore(bar, $('kzShpTabs'));
    const syncShpPro = () => {
      const all = readJSON('klynzo-erp-shipments-v1', []);
      const codPend = all.filter(x => x.status !== 'Delivered').reduce((s, x) => s + (Number(x.cod) || 0), 0);
      $('kzShpCodSum').textContent = 'Pending COD: ' + taka(codPend);
      const q = ($('kzShpQ').value || '').trim().toLowerCase();
      $('kzShpRows').querySelectorAll('tr').forEach((tr, idx) => {
        tr.style.display = (!q || tr.textContent.toLowerCase().includes(q)) ? '' : 'none';
        const act = tr.lastElementChild;
        if (act && !act.querySelector('[data-wb]') && tr.cells.length >= 7) {
          const b = document.createElement('button');
          b.type = 'button'; b.className = 'kz-po-btn'; b.style.cssText = 'height:28px;font-size:11.5px;padding:0 8px';
          b.dataset.wb = tr.cells[0].textContent.trim(); b.textContent = '🏷 Label';
          act.insertBefore(b, act.firstChild);
        }
      });
    };
    $('kzShpQ').addEventListener('input', syncShpPro);
    $('kzShpCsv').addEventListener('click', () => {
      const all = readJSON('klynzo-erp-shipments-v1', []);
      dlCSV('klynzo-shipments.csv', [['Tracking','Order','Customer','Courier','Destination','COD','Status'], ...all.map(x => [x.id, x.ref, x.customer, x.courier, x.dest, x.cod, x.status])]);
    });
    $('kzShpRows').addEventListener('click', e => {
      const wb = e.target.closest('[data-wb]'); if (!wb) return;
      const sh = readJSON('klynzo-erp-shipments-v1', []).find(x => x.id === wb.dataset.wb);
      if (!sh) return;
      $('kzWbBody').innerHTML =
        '<div style="border:2px dashed #94a3b8;border-radius:14px;padding:14px;display:grid;gap:8px;background:#fff;color:#0f172a">' +
          '<div style="display:flex;justify-content:space-between"><b>KLYNZO EXPRESS</b><span style="font-weight:800;color:#0284c7">' + esc(sh.courier) + '</span></div>' +
          '<div style="font-size:13px"><b>To:</b> ' + esc(sh.customer) + '<br><b>Address:</b> ' + esc(sh.dest) + '<br><b>Order:</b> ' + esc(sh.ref) + ' · <b>COD:</b> ' + taka(sh.cod) + '</div>' +
          '<div style="text-align:center;margin-top:4px">' + makeBarcodeSvg(sh.id) + '<div style="font-size:11.5px;font-weight:800;letter-spacing:.14em;margin-top:3px">' + esc(sh.id) + '</div></div>' +
        '</div>';
      waybillOv.classList.add('open');
    });
    new MutationObserver(syncShpPro).observe($('kzShpRows'), { childList: true });
    syncShpPro();
  }

  // 6. ADVANCED MARKETING: One-Click Copy Promo Code + Channel Filter
  const marketingView = $('marketingView');
  if (marketingView) {
    const syncMktgPro = () => {
      $('kzCmpGrid').querySelectorAll('.kz-cmp-code').forEach(el => {
        if (el.dataset.copyWired) return;
        el.dataset.copyWired = '1'; el.style.cursor = 'pointer'; el.title = 'Click to copy promo code';
        el.addEventListener('click', () => {
          const code = el.textContent.split('·')[0].trim();
          navigator.clipboard?.writeText(code).catch(() => {});
          const orig = el.textContent; el.textContent = code + ' · Copied ✓';
          setTimeout(() => { el.textContent = orig; }, 1200);
        });
      });
    };
    new MutationObserver(syncMktgPro).observe($('kzCmpGrid'), { childList: true });
    syncMktgPro();
  }

  // 7. ADVANCED ACCOUNTING: Category Expense Breakdown Bar Chart + CSV Export
  const accView = $('accountingView');
  if (accView) {
    const hd = accView.querySelector('.kz-mod-hd');
    if (hd) {
      const expBtn = document.createElement('button');
      expBtn.type = 'button'; expBtn.className = 'kz-po-btn pri'; expBtn.id = 'kzAccCsv'; expBtn.textContent = '↓ Export Ledger CSV';
      hd.appendChild(expBtn);
      expBtn.addEventListener('click', () => {
        const exps = readJSON('klynzo-erp-expenses-v1', []);
        dlCSV('klynzo-accounting.csv', [['Title','Category','Date','Amount'], ...exps.map(x => [x.title, x.cat, x.date, x.amount])]);
      });
    }
    const chart = document.createElement('div'); chart.id = 'kzAccChart'; chart.className = 'kz-bar-chart';
    accView.insertBefore(chart, $('kzAccForm'));
    const syncAccChart = () => {
      const exps = readJSON('klynzo-erp-expenses-v1', []);
      const cats = {}; exps.forEach(x => { cats[x.cat] = (cats[x.cat] || 0) + (Number(x.amount) || 0); });
      const entries = Object.entries(cats).sort((a, b) => b[1] - a[1]);
      const max = entries.length ? Math.max(...entries.map(e => e[1]), 1) : 1;
      chart.innerHTML = '<b style="font-size:12.5px">Expense Breakdown by Category</b>' +
        (entries.length ? entries.map(([c, amt]) =>
          '<div class="kz-bc-row"><span>' + esc(c) + '</span><div class="kz-bc-track"><div class="kz-bc-fill" style="width:' + Math.round((amt / max) * 100) + '%"></div></div><b style="text-align:right">' + taka(amt) + '</b></div>'
        ).join('') : '<div style="font-size:12px;color:#94a3b8">Add expenses below to see live category breakdown bars.</div>');
    };
    new MutationObserver(syncAccChart).observe($('kzAccRows'), { childList: true });
    syncAccChart();
  }

  // 8. ADVANCED CALCULATOR: History Tape
  const calcBox = document.querySelector('#calculatorView .kz-calc-box');
  if (calcBox) {
    const hist = document.createElement('div'); hist.id = 'kzCalcHist'; hist.className = 'kz-calc-hist';
    calcBox.appendChild(hist);
    const histArr = [];
    $('kzCalcKeys').addEventListener('click', e => {
      const b = e.target.closest('[data-ck="="]'); if (!b) return;
      setTimeout(() => {
        const ex = $('kzCalcExpr').textContent, val = $('kzCalcVal').textContent;
        if (ex && val) {
          histArr.unshift([ex, val]); if (histArr.length > 6) histArr.pop();
          hist.innerHTML = histArr.map(([e1, v1]) => '<button type="button" class="kz-calc-hrow" data-hval="' + esc(v1) + '"><span>' + esc(e1) + '</span><b>' + esc(v1) + '</b></button>').join('');
        }
      }, 20);
    });
    hist.addEventListener('click', e => {
      const r = e.target.closest('[data-hval]'); if (!r) return;
      document.querySelector('#kzCalcKeys [data-ck="C"]')?.click();
      for (const ch of r.dataset.hval) document.querySelector('#kzCalcKeys [data-ck="' + ch + '"]')?.click();
    });
  }

  // 9. ADVANCED MINI EXCEL: Load Store Products + Clear Sheet
  const xlAdd = $('kzXlAddRow');
  if (xlAdd && xlAdd.parentElement) {
    const loadBtn = document.createElement('button');
    loadBtn.type = 'button'; loadBtn.className = 'kz-po-btn'; loadBtn.id = 'kzXlLoadProd'; loadBtn.textContent = '↻ Load Products';
    xlAdd.parentElement.insertBefore(loadBtn, xlAdd);
    loadBtn.addEventListener('click', () => {
      const prods = (typeof products !== 'undefined' && Array.isArray(products) && products.length) ? products : [];
      if (!prods.length) return;
      const rows = prods.slice(0, 20).map(pr => [pr.name || pr.title || 'Product', pr.category || 'General', String(pr.stock ?? 0), String(pr.sale_price ?? pr.price ?? 0)]);
      saveJSON('klynzo-erp-sheet-v1', rows);
      document.querySelector('#moduleNav [data-module="excel"]')?.click();
    });
  }

  // 10. ADVANCED TEAM CHAT: Message Search + Quick Emoji Reactions
  const chatMsgs = $('kzChatMsgs');
  if (chatMsgs && chatMsgs.parentElement) {
    const sbar = document.createElement('div');
    sbar.style.cssText = 'padding:8px 10px;border-bottom:1px solid #e2e8f0';
    sbar.innerHTML = '<input type="search" id="kzChatQ" placeholder="Search messages in this channel…" style="width:100%;height:32px;padding:0 10px;border-radius:8px;border:1px solid #cbd5e1;font-size:12.5px">';
    chatMsgs.parentElement.insertBefore(sbar, chatMsgs);
    const wireChat = () => {
      const q = ($('kzChatQ').value || '').trim().toLowerCase();
      chatMsgs.querySelectorAll('.kz-chat-msg').forEach(m => {
        m.style.display = (!q || m.textContent.toLowerCase().includes(q)) ? '' : 'none';
        if (!m.querySelector('.kz-rx-row')) {
          const rx = document.createElement('div'); rx.className = 'kz-rx-row';
          rx.innerHTML = '<button type="button" class="kz-rx-btn">👍 <span>0</span></button><button type="button" class="kz-rx-btn">✅ <span>0</span></button><button type="button" class="kz-rx-btn">🔥 <span>0</span></button>';
          m.appendChild(rx);
        }
      });
    };
    $('kzChatQ').addEventListener('input', wireChat);
    chatMsgs.addEventListener('click', e => {
      const b = e.target.closest('.kz-rx-btn'); if (!b) return;
      const sp = b.querySelector('span'); sp.textContent = String((Number(sp.textContent) || 0) + 1);
    });
    new MutationObserver(wireChat).observe(chatMsgs, { childList: true });
    wireChat();
  }

  // 11. ADVANCED SUPPORT: Search + Priority Filter
  const supView = $('supportView');
  if (supView) {
    const bar = document.createElement('div'); bar.className = 'kz-pro-bar';
    bar.innerHTML = '<input type="search" id="kzTktQ" placeholder="Search tickets by customer or subject…"><select id="kzTktPriF" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 8px;font-size:12.5px"><option value="all">All Priorities</option><option>High</option><option>Normal</option><option>Low</option></select>';
    supView.insertBefore(bar, $('kzTktForm').nextSibling);
    const filterTkts = () => {
      const q = ($('kzTktQ').value || '').trim().toLowerCase();
      const pf = $('kzTktPriF').value;
      $('kzTktRows').querySelectorAll('tr').forEach(tr => {
        const okQ = !q || tr.textContent.toLowerCase().includes(q);
        const okP = pf === 'all' || !!tr.querySelector('.kz-pri-' + pf);
        tr.style.display = (okQ && okP) ? '' : 'none';
      });
    };
    $('kzTktQ').addEventListener('input', filterTkts);
    $('kzTktPriF').addEventListener('change', filterTkts);
    new MutationObserver(filterTkts).observe($('kzTktRows'), { childList: true });
  }

  // Apply saved theme immediately
  applyTheme(getTheme());
})();
</script>
"""
if 'id="klynzo-erp-pro"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Pro")
    html = html.replace("</body>", pro_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
