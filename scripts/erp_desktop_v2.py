import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
desk_block = r"""
<style id="klynzo-erp-desktop-v2-style">
/* Clean Widget-Only Home Desktop (modules live inside Touchpad overlay) */
body.kz-os-launchpad #kzOsHome{grid-template-columns:320px!important;justify-content:start!important;padding:18px 8px 18px!important}
body.kz-os-launchpad #kzOsHome .kz-os-appspane{display:none!important}
body.kz-os-active.kz-os-bg-img{background-image:var(--kz-bg-img)!important;background-size:cover!important;background-position:center!important;background-attachment:fixed!important}

/* Additional Named Themes (Horizon / Quartz / Contrast) */
body.kz-theme-horizon-light{background:radial-gradient(900px 560px at 16% 12%,rgba(56,189,248,.22),transparent 62%),radial-gradient(840px 520px at 86% 84%,rgba(167,139,250,.20),transparent 62%),linear-gradient(155deg,#e9eef6,#dde6f0 55%,#edf2f7)!important}
body.kz-theme-horizon-dark{background:radial-gradient(920px 560px at 78% 24%,rgba(30,64,175,.28),transparent 60%),radial-gradient(860px 520px at 18% 85%,rgba(15,118,110,.20),transparent 60%),linear-gradient(160deg,#050914,#091220 55%,#04070f)!important}
body.kz-theme-contrast-black{background:#000000!important}
body.kz-theme-contrast-white{background:linear-gradient(160deg,#f8fafc,#e2e8f0)!important}
body.kz-theme-quartz-light{background:radial-gradient(880px 520px at 20% 15%,rgba(16,185,129,.18),transparent 60%),linear-gradient(155deg,#f0fdf4,#ecfeff 55%,#f8fafc)!important}
body.kz-theme-quartz-dark{background:radial-gradient(880px 520px at 80% 20%,rgba(52,211,153,.14),transparent 60%),linear-gradient(160deg,#0f1419,#151b23 55%,#0b0f14)!important}
body.kz-theme-emerald-glass{background:radial-gradient(900px 540px at 16% 12%,rgba(16,185,129,.24),transparent 62%),radial-gradient(820px 520px at 88% 82%,rgba(200,162,88,.18),transparent 62%),linear-gradient(155deg,#e7f1ed,#dce9e4 55%,#edf0e8)!important}
body.kz-theme-royal-violet{background:radial-gradient(900px 540px at 18% 14%,rgba(139,92,246,.28),transparent 60%),radial-gradient(840px 520px at 84% 82%,rgba(236,72,153,.20),transparent 60%),linear-gradient(155deg,#1e1b4b,#312e81 55%,#1e1b4b)!important}

/* Full-Screen Frosted-Glass Touchpad / Launchpad App Drawer */
#kzTouchpad{
  position:fixed;inset:52px 0 0 0;z-index:2147480550;display:none;
  flex-direction:column;align-items:center;padding:28px 24px 104px;overflow-y:auto;
  background:rgba(15,23,42,.46);backdrop-filter:blur(28px) saturate(160%);-webkit-backdrop-filter:blur(28px) saturate(160%);
  animation:kzPadIn .18s ease-out;
}
body:not(.kz-os-dark) #kzTouchpad{background:rgba(241,245,249,.62)}
#kzTouchpad.open{display:flex}
@keyframes kzPadIn{from{opacity:0;transform:scale(.98)}to{opacity:1;transform:scale(1)}}
.kz-tp-inner{width:100%;max-width:980px;display:grid;gap:24px}
.kz-tp-head{display:flex;align-items:center;justify-content:center;gap:10px}
.kz-tp-head input{
  width:100%;max-width:440px;height:44px;padding:0 18px;border-radius:14px;
  border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.82);
  color:#0f172a;font-family:inherit;font-size:14.5px;outline:none;
  box-shadow:0 12px 30px -16px rgba(15,23,42,.35);
}
body.kz-os-dark .kz-tp-head input{background:rgba(15,23,42,.82);color:#f8fafc;border-color:rgba(148,163,184,.28)}
.kz-tp-close{
  width:40px;height:40px;border-radius:12px;border:1px solid rgba(255,255,255,.25);
  background:rgba(255,255,255,.72);color:#0f172a;font-size:20px;font-weight:700;cursor:pointer;flex-shrink:0;
}
body.kz-os-dark .kz-tp-close{background:rgba(30,41,59,.85);color:#f8fafc;border-color:rgba(148,163,184,.25)}
#kzTouchpadGrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:22px 14px;justify-items:center}
body.kz-os-dark #kzTouchpadGrid .kz-app-lbl{color:#f8fafc!important;text-shadow:0 1px 4px rgba(0,0,0,.5)}

/* Preferences Slide-Over Drawer (IMG_4022 style) */
#kzThemePop{display:none!important}
#kzPrefDrawer{
  position:fixed;top:56px;right:12px;bottom:12px;z-index:2147480720;width:360px;max-width:calc(100vw - 24px);
  display:none;flex-direction:column;border-radius:18px;overflow:hidden;
  background:rgba(241,245,249,.86);backdrop-filter:blur(26px) saturate(160%);-webkit-backdrop-filter:blur(26px) saturate(160%);
  border:1px solid rgba(255,255,255,.45);box-shadow:0 24px 56px -18px rgba(15,23,42,.45);
  color:#0f172a;font-family:"DM Sans",Inter,system-ui,sans-serif;
}
body.kz-os-dark #kzPrefDrawer{background:rgba(30,41,59,.84);border-color:rgba(148,163,184,.28);color:#f8fafc}
#kzPrefDrawer.open{display:flex}
.kz-pf-hd{display:flex;align-items:center;justify-content:space-between;padding:13px 16px;border-bottom:1px solid rgba(148,163,184,.25);font-size:15px;font-weight:750}
.kz-pf-body{flex:1;overflow-y:auto;padding:14px;display:grid;gap:14px;align-content:start}
.kz-pf-card{border:1px solid rgba(148,163,184,.3);border-radius:14px;padding:12px;display:grid;gap:10px;background:rgba(255,255,255,.28)}
body.kz-os-dark .kz-pf-card{background:rgba(15,23,42,.38);border-color:rgba(148,163,184,.22)}
.kz-pf-title{display:flex;justify-content:space-between;align-items:center;font-size:12.5px;font-weight:750;opacity:.85}
.kz-pf-tgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.kz-pf-tbtn{
  padding:11px 8px;border-radius:11px;border:1.5px solid rgba(148,163,184,.35);
  background:rgba(255,255,255,.45);color:inherit;cursor:pointer;
  display:flex;flex-direction:column;align-items:center;gap:7px;font-family:inherit;font-size:12px;font-weight:650;
  transition:border-color .14s,background .14s;
}
body.kz-os-dark .kz-pf-tbtn{background:rgba(30,41,59,.6)}
.kz-pf-tbtn.active{border-color:var(--kz-accent);background:var(--kz-accent-soft)}
.kz-pf-orb{width:30px;height:30px;border-radius:999px;border:1.5px solid rgba(255,255,255,.7);box-shadow:0 3px 8px rgba(0,0,0,.22)}
.kz-pf-seg{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.kz-pf-seg button{height:36px;border-radius:10px;border:1.5px solid rgba(148,163,184,.35);background:rgba(255,255,255,.42);color:inherit;font-family:inherit;font-size:13px;font-weight:700;cursor:pointer}
body.kz-os-dark .kz-pf-seg button{background:rgba(30,41,59,.6)}
.kz-pf-seg button.active{border-color:var(--kz-accent);background:var(--kz-accent-soft);color:var(--kz-accent)}
.kz-pf-bgprev{height:92px;border-radius:10px;border:1px solid rgba(148,163,184,.3);background:rgba(148,163,184,.18);background-size:cover;background-position:center;display:grid;place-items:center;font-size:12px;opacity:.85}

/* Select Background Modal (IMG_4023 style) */
#kzBgModal{
  position:fixed;inset:0;z-index:2147480900;background:rgba(15,23,42,.56);backdrop-filter:blur(10px);
  display:none;align-items:center;justify-content:center;padding:18px;
}
#kzBgModal.open{display:flex}
.kz-bg-box{
  width:100%;max-width:780px;max-height:84vh;display:flex;flex-direction:column;border-radius:20px;overflow:hidden;
  background:rgba(241,245,249,.94);backdrop-filter:blur(26px);border:1px solid rgba(255,255,255,.45);
  box-shadow:0 28px 64px -18px rgba(15,23,42,.5);color:#0f172a;
}
body.kz-os-dark .kz-bg-box{background:rgba(15,23,42,.92);border-color:rgba(148,163,184,.28);color:#f8fafc}
.kz-bg-hd{display:flex;align-items:center;justify-content:space-between;padding:14px 18px;border-bottom:1px solid rgba(148,163,184,.22)}
.kz-bg-drop{
  margin:14px 18px 0;padding:14px 16px;border:1.5px dashed rgba(148,163,184,.55);border-radius:14px;
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;
}
.kz-bg-grid{flex:1;overflow-y:auto;padding:16px 18px;display:grid;grid-template-columns:repeat(auto-fill,minmax(148px,1fr));gap:12px}
.kz-bg-item{
  position:relative;height:96px;border-radius:12px;border:2px solid transparent;overflow:hidden;cursor:pointer;
  background-size:cover;background-position:center;display:flex;align-items:flex-end;padding:7px 8px;
}
.kz-bg-item.sel{border-color:var(--kz-accent);box-shadow:0 0 0 3px var(--kz-accent-soft)}
.kz-bg-item span{font-size:11px;font-weight:750;color:#fff;text-shadow:0 1px 4px rgba(0,0,0,.7)}
.kz-bg-del{position:absolute;top:5px;right:5px;width:22px;height:22px;border-radius:999px;border:0;background:rgba(15,23,42,.65);color:#fff;font-size:12px;cursor:pointer}
.kz-bg-ft{display:flex;justify-content:space-between;align-items:center;padding:12px 18px;border-top:1px solid rgba(148,163,184,.22)}

/* Account Popover (IMG_4024 style) */
#kzOsAvatar{
  width:32px;height:32px;border-radius:10px;border:1px solid rgba(2,132,199,.3);
  background:#e0f2fe;color:#0284c7;font-family:inherit;font-size:13.5px;font-weight:800;cursor:pointer;flex-shrink:0;
}
#kzAccPop{
  position:fixed;top:56px;right:14px;z-index:2147480730;width:265px;border-radius:16px;overflow:hidden;
  display:none;flex-direction:column;background:rgba(241,245,249,.9);backdrop-filter:blur(24px);
  border:1px solid rgba(255,255,255,.45);box-shadow:0 22px 48px -16px rgba(15,23,42,.42);color:#0f172a;
}
body.kz-os-dark #kzAccPop{background:rgba(30,41,59,.9);border-color:rgba(148,163,184,.28);color:#f8fafc}
#kzAccPop.open{display:flex}
.kz-ap-hd{padding:11px 14px;border-bottom:1px solid rgba(148,163,184,.24);font-size:13.5px;font-weight:750}
.kz-ap-user{margin:12px;padding:10px 12px;border-radius:12px;border:1px solid rgba(148,163,184,.28);display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.35)}
body.kz-os-dark .kz-ap-user{background:rgba(15,23,42,.45)}
.kz-ap-av{width:38px;height:38px;border-radius:999px;background:#e0f2fe;color:#0284c7;display:grid;place-items:center;font-weight:800;font-size:15px;flex-shrink:0}
.kz-ap-links{display:grid;gap:4px;padding:0 12px 14px}
.kz-ap-links button{height:34px;border:0;border-radius:9px;background:transparent;color:var(--kz-accent);font-family:inherit;font-size:13px;font-weight:700;cursor:pointer}
.kz-ap-links button:hover{background:var(--kz-accent-soft)}
</style>
<script id="klynzo-erp-desktop-v2">
(() => {
  if (document.getElementById('kzTouchpad')) return;
  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const PREF_KEY = 'klynzo-erp-pref-v2';
  const BG_FILES_KEY = 'klynzo-erp-bg-files-v1';

  const THEMES = [
    { id:'horizon-light',  name:'Horizon light',          dark:false, orb:'radial-gradient(circle at 30% 30%,#fff,#dbeafe 65%,#93c5fd)' },
    { id:'horizon-dark',   name:'Horizon dark',           dark:true,  orb:'radial-gradient(circle at 30% 30%,#334155,#0f172a 70%,#020617)' },
    { id:'contrast-black', name:'Horizon contrast black', dark:true,  orb:'radial-gradient(circle at 35% 30%,#eab308,#713f12 65%,#09090b)' },
    { id:'contrast-white', name:'Horizon contrast white', dark:false, orb:'radial-gradient(circle at 30% 30%,#f8fafc,#94a3b8 65%,#334155)' },
    { id:'quartz-light',   name:'Quartz light',           dark:false, orb:'radial-gradient(circle at 30% 30%,#fff,#d1fae5 70%,#a7f3d0)' },
    { id:'quartz-dark',    name:'Quartz dark',            dark:true,  orb:'radial-gradient(circle at 30% 30%,#3f3f46,#18181b 70%,#09090b)' },
    { id:'emerald-glass',  name:'Emerald glass',          dark:false, orb:'radial-gradient(circle at 30% 30%,#34d399,#059669 70%,#064e3b)' },
    { id:'royal-violet',   name:'Royal violet',           dark:true,  orb:'radial-gradient(circle at 30% 30%,#a78bfa,#4f46e5 70%,#1e1b4b)' },
  ];
  const PRESET_BGS = [
    { id:'preset-obsidian', name:'Midnight Nebula', css:'radial-gradient(900px 560px at 78% 24%,rgba(37,99,235,.32),transparent 60%),linear-gradient(160deg,#050914,#0b1325 55%,#04070f)' },
    { id:'preset-aurora',   name:'Aurora Glass',    css:'radial-gradient(900px 540px at 15% 15%,rgba(56,189,248,.28),transparent 62%),radial-gradient(820px 520px at 86% 80%,rgba(167,139,250,.24),transparent 60%),linear-gradient(155deg,#e9eef6,#dde6f0)' },
    { id:'preset-emerald',  name:'Klynzo Emerald',  css:'radial-gradient(900px 540px at 20% 15%,rgba(16,185,129,.3),transparent 62%),linear-gradient(155deg,#064e3b,#0f172a)' },
    { id:'preset-sunset',   name:'Warm Sunset',     css:'radial-gradient(900px 540px at 20% 18%,rgba(251,146,60,.35),transparent 60%),linear-gradient(155deg,#fff7ed,#fce7f3)' },
  ];

  const getPref = () => ({ theme:'horizon-dark', density:'cozy', bgImg:'', ...readJSON(PREF_KEY, {}) });
  const applyPref = pr => {
    saveJSON(PREF_KEY, pr);
    const th = THEMES.find(x => x.id === pr.theme) || THEMES[1];
    THEMES.forEach(x => document.body.classList.remove('kz-theme-' + x.id));
    if (document.body.classList.contains('kz-os-active')) {
      document.body.classList.add('kz-theme-' + th.id);
    }
    document.body.classList.toggle('kz-os-dark', !!th.dark);
    document.body.classList.toggle('kz-os-compact', pr.density === 'compact');
    if (pr.bgImg && document.body.classList.contains('kz-os-active')) {
      const bgVal = pr.bgImg.startsWith('data:') ? 'url("' + pr.bgImg + '")' : pr.bgImg;
      document.documentElement.style.setProperty('--kz-bg-img', bgVal);
      document.body.classList.add('kz-os-bg-img');
    } else {
      document.body.classList.remove('kz-os-bg-img');
    }
    // Sync Preferences UI
    document.querySelectorAll('[data-pftheme]').forEach(b => b.classList.toggle('active', b.dataset.pftheme === th.id));
    document.querySelectorAll('[data-pfdens]').forEach(b => b.classList.toggle('active', b.dataset.pfdens === pr.density));
    const prev = $('kzPfBgPrev');
    if (prev) {
      if (pr.bgImg) {
        prev.style.backgroundImage = pr.bgImg.startsWith('data:') ? 'url("' + pr.bgImg + '")' : pr.bgImg;
        prev.textContent = '';
      } else {
        prev.style.backgroundImage = '';
        prev.textContent = 'Default theme background';
      }
    }
  };

  // 1. Build Full-Screen Touchpad Overlay (#kzTouchpad) and sync app tiles from #kzOsGrid
  const pad = document.createElement('div');
  pad.id = 'kzTouchpad';
  pad.innerHTML =
    '<div class="kz-tp-inner">' +
      '<div class="kz-tp-head">' +
        '<input id="kzPadSearch" type="search" placeholder="Search apps & modules…">' +
        '<button type="button" class="kz-tp-close" id="kzPadClose" aria-label="Close Launchpad">×</button>' +
      '</div>' +
      '<div id="kzTouchpadGrid"></div>' +
    '</div>';
  document.body.appendChild(pad);

  const syncTouchpadGrid = () => {
    const src = $('kzOsGrid');
    const dst = $('kzTouchpadGrid');
    if (!src || !dst) return;
    const q = ($('kzPadSearch')?.value || '').trim().toLowerCase();
    const inst = readJSON('klynzo-erp-installed-apps-v2', null);
    const instSet = Array.isArray(inst) ? new Set(inst) : null;
    dst.innerHTML = src.innerHTML;
    dst.querySelectorAll('.kz-app-tile').forEach(t => {
      const id = t.dataset.openapp;
      const okInst = !instSet || !id || instSet.has(id);
      const okQ = !q || t.textContent.toLowerCase().includes(q);
      t.style.display = (okInst && okQ) ? '' : 'none';
    });
  };
  const openTouchpad = () => { syncTouchpadGrid(); pad.classList.add('open'); setTimeout(() => $('kzPadSearch')?.focus(), 30); };
  const closeTouchpad = () => pad.classList.remove('open');
  const toggleTouchpad = () => pad.classList.contains('open') ? closeTouchpad() : openTouchpad();

  const origGrid = $('kzOsGrid');
  if (origGrid) new MutationObserver(syncTouchpadGrid).observe(origGrid, { childList: true });
  window.addEventListener('klynzo-apps-updated', syncTouchpadGrid);
  $('kzPadSearch').addEventListener('input', syncTouchpadGrid);
  $('kzPadClose').addEventListener('click', closeTouchpad);
  pad.addEventListener('click', e => {
    const tile = e.target.closest('[data-openapp]');
    if (tile) {
      const appId = tile.dataset.openapp;
      closeTouchpad();
      const origTile = $('kzOsGrid')?.querySelector('[data-openapp="' + appId + '"]');
      if (origTile) origTile.click();
      return;
    }
    if (e.target === pad) closeTouchpad();
  });

  // Make Dock Launchpad button (first button data-dk="launchpad") toggle the Touchpad overlay!
  const dock = $('kzOsDock');
  if (dock) {
    dock.addEventListener('click', e => {
      const b = e.target.closest('[data-dk="launchpad"]');
      if (b) {
        e.stopImmediatePropagation();
        toggleTouchpad();
      } else if (e.target.closest('[data-dk]')) {
        closeTouchpad();
      }
    }, true);
  }
  // Topbar home buttons close touchpad cleanly
  ['kzOsBack','kzOsHomeBtn','kzOsDockHome'].forEach(id => $(id)?.addEventListener('click', closeTouchpad));

  // 2. Preferences Slide-Over Drawer (IMG_4022)
  const drawer = document.createElement('aside');
  drawer.id = 'kzPrefDrawer';
  drawer.innerHTML =
    '<div class="kz-pf-hd"><span>Preferences</span><button type="button" id="kzPfClose" style="border:0;background:transparent;color:inherit;font-size:19px;cursor:pointer">×</button></div>' +
    '<div class="kz-pf-body">' +
      '<div class="kz-pf-card">' +
        '<div class="kz-pf-title"><span>Theme</span><span style="opacity:.65;font-weight:600">Glass OS</span></div>' +
        '<div class="kz-pf-tgrid">' +
          THEMES.map(t => '<button type="button" class="kz-pf-tbtn" data-pftheme="' + t.id + '"><span class="kz-pf-orb" style="background:' + t.orb + '"></span><span>' + esc(t.name) + '</span></button>').join('') +
        '</div>' +
      '</div>' +
      '<div class="kz-pf-card">' +
        '<div class="kz-pf-title"><span>Density</span></div>' +
        '<div class="kz-pf-seg"><button type="button" data-pfdens="cozy">Cozy</button><button type="button" data-pfdens="compact">Compact</button></div>' +
      '</div>' +
      '<div class="kz-pf-card">' +
        '<div class="kz-pf-title"><span>Background</span><span style="display:flex;gap:10px;align-items:center"><button type="button" id="kzPfSelectBg" style="border:0;background:transparent;color:var(--kz-accent);font-weight:750;cursor:pointer;font-size:12.5px">Select</button><button type="button" id="kzPfClearBg" title="Clear background" style="border:0;background:transparent;color:var(--kz-accent);cursor:pointer;font-size:14px">🗑</button></span></div>' +
        '<div class="kz-pf-bgprev" id="kzPfBgPrev">Default theme background</div>' +
      '</div>' +
    '</div>';
  document.body.appendChild(drawer);

  // 3. Select Background Modal (IMG_4023)
  const bgModal = document.createElement('div');
  bgModal.id = 'kzBgModal';
  bgModal.innerHTML =
    '<div class="kz-bg-box">' +
      '<div class="kz-bg-hd"><div><b style="font-size:15.5px">Select Background</b><div style="font-size:11.5px;opacity:.7" id="kzBgCount">4 presets</div></div><button type="button" id="kzBgClose" style="border:0;background:transparent;color:inherit;font-size:20px;cursor:pointer">×</button></div>' +
      '<div class="kz-bg-drop"><span style="font-size:13px;opacity:.85">☁️ Upload a custom wallpaper from your device (PNG / JPG / WebP)</span><label class="kz-po-btn pri" style="display:inline-flex;align-items:center;cursor:pointer">⬆ Choose files<input type="file" id="kzBgFile" accept="image/*" style="display:none"></label></div>' +
      '<div class="kz-bg-grid" id="kzBgGrid"></div>' +
      '<div class="kz-bg-ft"><span style="font-size:12px;opacity:.7">Click a wallpaper to select, then press Use selected</span><div style="display:flex;gap:8px"><button type="button" class="kz-po-btn" id="kzBgCancel">Close</button><button type="button" class="kz-po-btn pri" id="kzBgUse">Use selected</button></div></div>' +
    '</div>';
  document.body.appendChild(bgModal);

  let selBgVal = '';
  const renderBgGallery = () => {
    const uploads = readJSON(BG_FILES_KEY, []);
    const items = [
      ...uploads.map((u, idx) => ({ id: 'up-' + idx, name: u.name, val: u.data, isUpload: true, idx })),
      ...PRESET_BGS.map(b => ({ id: b.id, name: b.name, val: b.css, isUpload: false })),
    ];
    $('kzBgCount').textContent = uploads.length + ' uploaded · ' + PRESET_BGS.length + ' presets';
    $('kzBgGrid').innerHTML = items.map(it => {
      const bgStyle = it.val.startsWith('data:') ? 'background-image:url(' + it.val + ')' : 'background:' + it.val;
      return '<div class="kz-bg-item' + (selBgVal === it.val ? ' sel' : '') + '" data-bgpick="' + esc(it.id) + '" style="' + bgStyle + '">' +
        (it.isUpload ? '<button type="button" class="kz-bg-del" data-bgdel="' + it.idx + '">×</button>' : '') +
        '<span>' + esc(it.name) + '</span></div>';
    }).join('');
    $('kzBgGrid')._items = items;
  };
  $('kzBgFile').addEventListener('change', e => {
    const file = e.target.files?.[0]; if (!file) return;
    const reader = new FileReader();
    reader.onload = ev => {
      const img = new Image();
      img.onload = () => {
        const c = document.createElement('canvas');
        const maxW = 1280;
        const scale = Math.min(1, maxW / img.width);
        c.width = Math.round(img.width * scale); c.height = Math.round(img.height * scale);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        const data = c.toDataURL('image/jpeg', 0.78);
        const ups = readJSON(BG_FILES_KEY, []);
        ups.unshift({ name: file.name.slice(0, 22), data });
        if (ups.length > 6) ups.pop();
        saveJSON(BG_FILES_KEY, ups);
        selBgVal = data;
        renderBgGallery();
      };
      img.src = ev.target.result;
    };
    reader.readAsDataURL(file);
    e.target.value = '';
  });
  $('kzBgGrid').addEventListener('click', e => {
    const del = e.target.closest('[data-bgdel]');
    if (del) {
      const ups = readJSON(BG_FILES_KEY, []); ups.splice(Number(del.dataset.bgdel), 1); saveJSON(BG_FILES_KEY, ups); renderBgGallery(); return;
    }
    const card = e.target.closest('[data-bgpick]');
    if (card) {
      const hit = ($('kzBgGrid')._items || []).find(x => x.id === card.dataset.bgpick);
      if (hit) { selBgVal = hit.val; renderBgGallery(); }
    }
  });
  $('kzBgUse').addEventListener('click', () => {
    if (selBgVal) applyPref({ ...getPref(), bgImg: selBgVal });
    bgModal.classList.remove('open');
  });
  ['kzBgClose','kzBgCancel'].forEach(id => $(id).addEventListener('click', () => bgModal.classList.remove('open')));

  // 4. Account Avatar & Popover (IMG_4024)
  const tr = document.querySelector('#kzOsTopbar .kz-os-tr');
  if (tr && !$('kzOsAvatar')) {
    const av = document.createElement('button');
    av.id = 'kzOsAvatar'; av.type = 'button'; av.title = 'Account'; av.textContent = 'K';
    tr.appendChild(av);
  }
  const accPop = document.createElement('div');
  accPop.id = 'kzAccPop';
  accPop.innerHTML =
    '<div class="kz-ap-hd">Account</div>' +
    '<div class="kz-ap-user"><div class="kz-ap-av" id="kzApAv">K</div><div style="min-width:0"><b style="font-size:13.5px;display:block" id="kzApName">Klynzo Account</b><small style="font-size:11.5px;opacity:.7;display:block;overflow:hidden;text-overflow:ellipsis" id="kzApMail">Signed in</small></div></div>' +
    '<div class="kz-ap-links">' +
      '<button type="button" id="kzApStore">Switch / Create Workspace</button>' +
      '<button type="button" id="kzApSettings">Profile &amp; Settings</button>' +
      '<button type="button" id="kzApLogout">⏻ Sign out</button>' +
    '</div>';
  document.body.appendChild(accPop);

  $('kzApStore').addEventListener('click', () => {
    accPop.classList.remove('open');
    closeTouchpad();
    if (window.KlynzoWorkspaces && typeof window.KlynzoWorkspaces.open === 'function') {
      window.KlynzoWorkspaces.open();
    } else {
      $('kzOsGrid')?.querySelector('[data-openapp="store"]')?.click();
    }
  });
  $('kzApSettings').addEventListener('click', () => { accPop.classList.remove('open'); closeTouchpad(); $('kzOsGrid')?.querySelector('[data-openapp="settings"]')?.click(); });
  $('kzApLogout').addEventListener('click', () => { accPop.classList.remove('open'); $('kzOsLogout')?.click(); });

  // Wire Theme Palette button to Preferences Drawer + Avatar to Account Popover
  document.addEventListener('click', e => {
    if (e.target.closest('#kzOsThemeBtn')) {
      e.stopImmediatePropagation();
      accPop.classList.remove('open');
      drawer.classList.toggle('open');
      return;
    }
    if (e.target.closest('#kzPfClose')) { drawer.classList.remove('open'); return; }
    if (e.target.closest('#kzPfSelectBg')) { selBgVal = getPref().bgImg || ''; renderBgGallery(); bgModal.classList.add('open'); return; }
    if (e.target.closest('#kzPfClearBg')) { applyPref({ ...getPref(), bgImg: '' }); return; }
    const pt = e.target.closest('[data-pftheme]');
    if (pt) { applyPref({ ...getPref(), theme: pt.dataset.pftheme }); return; }
    const pd = e.target.closest('[data-pfdens]');
    if (pd) { applyPref({ ...getPref(), density: pd.dataset.pfdens }); return; }
    if (e.target.closest('#kzOsAvatar')) {
      drawer.classList.remove('open');
      const idTxt = (document.getElementById('identity')?.textContent || '').trim();
      const idEmail = idTxt.includes('@') ? idTxt.split('·')[0].trim() : '';
      const who = window.__kzErpUser?.email || idEmail || document.getElementById('sellerEmail')?.textContent?.trim() || 'Klynzo Seller';
      const roleLbl = (window.__kzErpRole === 'admin' || document.documentElement.dataset.kzRole === 'admin') ? 'Admin' : 'Seller';
      const nm = window.__kzErpUser?.user_metadata?.full_name || window.__kzErpUser?.user_metadata?.name || who.split('@')[0];
      $('kzApMail').textContent = who + ' · ' + roleLbl;
      $('kzApName').textContent = nm;
      $('kzApAv').textContent = (nm[0] || 'K').toUpperCase();
      $('kzOsAvatar').textContent = (nm[0] || 'K').toUpperCase();
      accPop.classList.toggle('open');
      return;
    }
    if (accPop.classList.contains('open') && !e.target.closest('#kzAccPop')) accPop.classList.remove('open');
    if (drawer.classList.contains('open') && !e.target.closest('#kzPrefDrawer') && !e.target.closest('#kzBgModal')) drawer.classList.remove('open');
  }, true);

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { closeTouchpad(); drawer.classList.remove('open'); bgModal.classList.remove('open'); accPop.classList.remove('open'); }
  });

  const portal = $('portalView');
  if (portal) new MutationObserver(() => {
    if (!portal.classList.contains('hide')) { applyPref(getPref()); syncTouchpadGrid(); }
  }).observe(portal, { attributes: true, attributeFilter: ['class'] });
  applyPref(getPref());
  syncTouchpadGrid();
})();
</script>
"""
if 'id="klynzo-erp-desktop-v2"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Desktop v2")
    html = html.replace("</body>", desk_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
