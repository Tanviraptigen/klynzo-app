/* Klynzo Ecosystem Portal — Interactive 8-View SPA + Bangla/English + Light/Dark */
(() => {
  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  let lang = localStorage.getItem('klynzo-portal-lang') || 'bn';
  let view = (location.hash.replace('#', '') || 'home');
  if (!['home','erp','b2b','ai','hardware','solutions','pricing','careers'].includes(view)) view = 'home';

  let heroIdx = 0, prevTab = 0, orbitIdx = 0, erpPlat = 'Windows', aiTab = 0, hwTab = 0;
  let jobQ = '', jobType = 'all', jobDept = 'all', jobLoc = 'all';

  const t = (bn, en) => lang === 'en' ? en : bn;

  const I18N_NAV = {
    nav_modules: ['মডিউল', 'Modules'],
    nav_erp:     ['ইআরপি', 'ERP'],
    nav_b2b:     ['বি২বি মার্কেট', 'B2B Market'],
    nav_hw:      ['হার্ডওয়্যার', 'Hardware'],
    nav_sol:     ['সলিউশন', 'Solutions'],
    nav_price:   ['মূল্য', 'Pricing'],
    nav_dl:      ['ডাউনলোড', 'Download'],
    dock_home:   ['হোম', 'Home'],
    dock_contact:['যোগাযোগ', 'Contact'],
    dock_careers:['ক্যারিয়ার', 'Careers'],
    m_contact_title: ['Klynzo টিমের সাথে কথা বলুন', 'Talk to the Klynzo Team'],
    m_send:      ['পাঠিয়ে দিন →', 'Send Inquiry →'],
  };

  // Crisp SVG icons
  const SVG = {
    users: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-5 6-5s6 1.7 6 5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 15c2.2 0 4 1.2 4 4"/></svg>',
    pos:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/></svg>',
    box:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/></svg>',
    acc:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>',
    chat:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    shop:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 9l2-5h14l2 5"/><path d="M4 9v10a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9"/><path d="M9 21v-6h6v6"/></svg>',
    cart:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="20" r="1"/><circle cx="18" cy="20" r="1"/><path d="M2 3h3l2.6 12a2 2 0 0 0 2 1.5h8.7a2 2 0 0 0 2-1.6L22 7H6"/></svg>',
    grid:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    cpu:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/></svg>',
    code:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m8 6-6 6 6 6M16 6l6 6-6 6M14 4l-4 16"/></svg>',
    ai:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z"/></svg>',
    truck: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M1 3h15v13H1zM16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
    fp:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 10a2 2 0 0 0-2 2c0 1.2-.1 2.6-.3 4M14 13c0 2.4 0 6.2-1 8.5M2 12a10 10 0 0 1 18-6M5 19c.6-1.5 1-4 1-7a6 6 0 0 1 12 0v2"/></svg>',
    gear:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 0 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 0 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 0 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 0 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 0 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3h.1a1.6 1.6 0 0 0 1-1.5V3a2 2 0 0 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 0 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8v.1a1.6 1.6 0 0 0 1.5 1H21a2 2 0 0 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1Z"/></svg>',
    note:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
  };

  // Shared Marquee + Footer
  const renderMarqueeAndFooter = () => {
    const items = ['Klynzo ERP', 'বিক্রয় ও পিওএস', 'এইচআর ও বেতন', 'স্টোর ও গুদাম', 'হিসাবরক্ষণ', 'ক্রয়', 'বি২বি মার্কেট', 'শিপমেন্ট ও ফ্লিট', 'টিম চ্যাট', 'হার্ডওয়্যার', 'Klynzo AI'];
    const row = items.map(x => `<span>${x}</span><span>•</span>`).join('');
    return `
      <div class="kz-marquee"><div class="kz-mq-track">${row}${row}</div></div>
      <footer class="kz-footer">
        <div class="kz-wrap">
          <div class="kz-foot-grid">
            <div style="display:grid;gap:12px;align-content:start">
              <div class="kz-logo" data-view="home"><span class="kz-logo-mark">K</span><span>Klynzo</span></div>
              <h3 style="margin:0;font-size:20px;line-height:1.25">${t('এমন একটি ইআরপি চান, যা আপনার ব্যবসা চালাবে?', 'Want an ERP that actually runs your business?')}</h3>
              <p style="margin:0;font-size:13.5px;color:var(--muted)">${t('ব্যবসা চালানোর ইআরপি, বি২বি মার্কেটপ্লেস, এআই কোপাইলট আর হার্ডওয়্যার ইন্টিগ্রেশন — সব এক প্ল্যাটফর্মে।', 'Enterprise ERP, B2B Marketplace, Autonomous AI Copilot, and POS hardware integration in one ecosystem.')}</p>
              <div><a class="kz-btn pri" style="height:40px;font-size:13.5px" href="/erp">${t('লাইভ অ্যাপ দেখুন', 'Open Live ERP')}</a></div>
            </div>
            <div class="kz-foot-col">
              <h4>${t('প্রোডাক্ট', 'Products')}</h4>
              <button type="button" data-view="erp">Klynzo ERP</button>
              <button type="button" data-view="b2b">${t('বি২বি মার্কেট', 'B2B Market')}</button>
              <button type="button" data-view="ai">Klynzo AI Copilot</button>
              <button type="button" data-view="hardware">${t('হার্ডওয়্যার ইন্টিগ্রেশন', 'Hardware Integration')}</button>
              <button type="button" data-view="solutions">${t('সলিউশন', 'Solutions')}</button>
              <button type="button" data-view="pricing">${t('মূল্য', 'Pricing')}</button>
            </div>
            <div class="kz-foot-col">
              <h4>${t('অ্যাপস ও কোম্পানি', 'Apps & Company')}</h4>
              <a href="/erp">${t('ওয়েব ইআরপি (/erp)', 'Web ERP (/erp)')}</a>
              <a href="/b2b">${t('লাইভ বি২বি মার্কেট (/b2b)', 'Live B2B Market (/b2b)')}</a>
              <a href="/downloads">${t('অ্যাপ ডাউনলোড (ERP ও B2B)', 'Download Apps (ERP & B2B)')}</a>
              <button type="button" data-view="careers">${t('ক্যারিয়ার', 'Careers')}</button>
            </div>
            <div class="kz-foot-col">
              <h4>${t('যোগাযোগ', 'Contact')}</h4>
              <span style="font-size:13.5px;color:var(--muted)">📍 ${t('গুলশান, ঢাকা ১২১২, বাংলাদেশ', 'Gulshan, Dhaka 1212, Bangladesh')}</span>
              <a href="tel:+8801700000000">📞 +880 1700-000000</a>
              <a href="mailto:support@klynzo.com">✉ support@klynzo.com</a>
            </div>
          </div>
          <div style="margin-top:30px;padding-top:18px;border-top:1px solid var(--line);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12.5px;color:var(--subtle)">
            <span>© 2026 Klynzo. ${t('ব্যবসা চালানোর স্মার্ট অপারেটিং সিস্টেম।', 'Smart operating system for modern business.')}</span>
            <span>${t('গোপনীয়তা নীতি · ব্যবহারের শর্তাবলি', 'Privacy Policy · Terms of Service')}</span>
          </div>
        </div>
      </footer>`;
  };

  // 4-Column Mega Dropdown (IMG_4096)
  const renderMegaMenu = () => {
    $('kzMegaMenu').innerHTML = `
      <div class="kz-mega-grid">
        <div class="kz-mega-col">
          <h4>${t('অপারেশনস', 'Operations')}</h4>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#2563eb">${SVG.users}</span>${t('এইচআর ম্যানেজমেন্ট', 'HR Management')}</button>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#ec4899">${SVG.acc}</span>${t('হিসাবরক্ষণ', 'Accounting & P&L')}</button>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#7c3aed">${SVG.cart}</span>${t('ক্রয় (Purchase)', 'Purchase Orders')}</button>
        </div>
        <div class="kz-mega-col">
          <h4>${t('কমার্স', 'Commerce')}</h4>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#0891b2">${SVG.pos}</span>${t('বিক্রয় ও পিওএস', 'Sales & Multi-Tab POS')}</button>
          <button type="button" class="kz-mega-item" data-view="b2b"><span class="kz-mico" style="background:#059669">${SVG.shop}</span>${t('বি২বি মার্কেট কন্ট্রোল', 'B2B Market Control')}</button>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#0284c7">${SVG.truck}</span>${t('শিপমেন্ট ও কুরিয়ার', 'Shipment & Fleet')}</button>
        </div>
        <div class="kz-mega-col">
          <h4>${t('সাপ্লাই ও হার্ডওয়্যার', 'Supply & Hardware')}</h4>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#10b981">${SVG.box}</span>${t('স্টোর ও গুদাম', 'Store & Inventory')}</button>
          <button type="button" class="kz-mega-item" data-view="hardware"><span class="kz-mico" style="background:#f59e0b">${SVG.cpu}</span>${t('পিওএস ও ফিঙ্গারপ্রিন্ট', 'POS & Fingerprint')}</button>
          <button type="button" class="kz-mega-item" data-view="b2b"><span class="kz-mico" style="background:#0f172a">${SVG.grid}</span>${t('বি২বি পোর্টাল', 'B2B Wholesale Portal')}</button>
        </div>
        <div class="kz-mega-col accent">
          <h4>${t('সহযোগিতা ও AI', 'AI & Collaboration')}</h4>
          <button type="button" class="kz-mega-item" data-view="ai"><span class="kz-mico" style="background:#6366f1">${SVG.ai}</span>${t('Klynzo AI সহকারী', 'Klynzo AI Copilot')}</button>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#1e293b">${SVG.chat}</span>${t('টিম চ্যাট ও সাপোর্ট', 'Team Chat & Desk')}</button>
          <button type="button" class="kz-mega-item" data-view="erp"><span class="kz-mico" style="background:#f97316">${SVG.note}</span>${t('নোট ও কানবান', 'Notes & Kanban')}</button>
        </div>
      </div>
      <div class="kz-mega-foot">
        <span>📖 ${t('মোট ২২টি ইন্টিগ্রেটেড ERP মডিউল + লাইভ বি২বি মার্কেট', '22 Integrated ERP Modules + Live B2B Marketplace')}</span>
        <div style="display:flex;gap:16px">
          <a href="/erp" style="color:var(--brand)">${t('লাইভ ERP খুলুন ↗', 'Open Live ERP ↗')}</a>
          <a href="/b2b" style="color:var(--emerald)">${t('বি২বি মার্কেট খুলুন ↗', 'Open B2B Market ↗')}</a>
        </div>
      </div>`;
  };

  // ═══════════════════════════════════════════════════════════
  // VIEW 1: HOME (IMG_4028 – IMG_4045)
  // ═══════════════════════════════════════════════════════════
  const HERO_SLIDES = [
    { caption: ['ক্যাশ ড্রয়ার ও থার্মাল প্রিন্টারসহ পিওএস কাউন্টার', 'Complete POS Counter with Thermal Printer & Cash Drawer'], badge: 'POS TERMINAL · 80mm', title: 'Klynzo Counter POS', sub: 'Multi-Tab Checkout · Barcode Scan · bKash / Card / Cash', metric: '৳1,48,200 Today' },
    { caption: ['এক ক্লিকে বি২বি মার্কেট কন্ট্রোল ও হোলসেল RFQ', 'Live B2B Wholesale Marketplace Synced to ERP'], badge: 'B2B MARKETPLACE', title: 'Klynzo B2B Wholesale', sub: 'Dealer Tiers · MOQ Matrix · Instant Bulk Quotes', metric: '25% Bulk Tier' },
    { caption: ['ভয়েস ও চ্যাটে স্বয়ংক্রিয় Klynzo AI কোপাইলট', 'Autonomous Voice & Chat AI Copilot Across 22 Modules'], badge: 'KLYNZO AI v2.0', title: 'Voice + CFO + Actions', sub: 'Bangla & English Gemini Neural Voice · Auto PO & P&L', metric: '6 Neural Voices' },
    { caption: ['বায়োমেট্রিক ফিঙ্গারপ্রিন্ট হাজিরা ও বেতন শিট', 'Biometric Fingerprint Attendance & Auto Payroll'], badge: 'HRM & BIOMETRICS', title: 'Touch ID & Scanner', sub: 'WebAuthn Lock · Live Shift Roster · 1-Click Payroll', metric: '98% On-Time' },
  ];

  const PREV_VIEWS = [
    {
      lbl: ['বিক্রির বিশ্লেষণ', 'Sales Analytics'], ico: '📈',
      html: `<div class="kz-kpi5">
        ${[['Total Orders','1,284','#2563eb'],['Completed','1,190','#10b981'],['Pending','58','#f59e0b'],['Revenue','৳4,75,140','#059669'],['Clients','312','#6366f1']].map(([l,v,c]) => `<div style="padding:12px;border-radius:14px;border:1px solid var(--line);background:var(--surface-2)"><small style="color:var(--subtle);font-size:11px;display:block">${l}</small><b style="font-size:18px;color:${c}">${v}</b></div>`).join('')}
      </div>
      <div class="kz-win-2col">
        <div style="padding:16px;border-radius:16px;border:1px solid var(--line)">
          <b style="font-size:13.5px">Revenue Analysis (6 Months)</b>
          <div style="display:flex;align-items:flex-end;gap:14px;height:145px;padding-top:18px">
            ${[42,64,78,92,100,86].map((h,i) => `<div style="flex:1;display:grid;gap:4px;justify-items:center"><div style="width:100%;max-width:26px;height:${h}px;border-radius:8px;background:linear-gradient(180deg,#f59e0b,#ea580c)"></div><small style="font-size:10.5px;color:var(--subtle)">${['Jun','Jul','Aug','Sep','Oct','Nov'][i]}</small></div>`).join('')}
          </div>
        </div>
        <div style="padding:16px;border-radius:16px;border:1px solid var(--line)">
          <b style="font-size:13.5px">Daily Sales Trend</b>
          <svg viewBox="0 0 280 120" style="width:100%;height:130px;margin-top:8px"><defs><linearGradient id="kzPG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#10b981" stop-opacity=".3"/><stop offset="100%" stop-color="#10b981" stop-opacity="0"/></linearGradient></defs><polygon points="10,110 10,85 50,45 90,72 135,28 180,55 225,22 270,38 270,110" fill="url(#kzPG)"/><polyline fill="none" stroke="#10b981" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="10,85 50,45 90,72 135,28 180,55 225,22 270,38"/></svg>
        </div>
      </div>`
    },
    {
      lbl: ['পিওএস টার্মিনাল', 'POS Terminal'], ico: '🛒',
      html: `<div class="kz-win-2col">
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px">
          ${[['58mm Printer','৳2,800','68 in stock'],['Fingerprint 507','৳2,900','28 in stock'],['Barcode Scanner','৳700','41 in stock'],['Thermal Rolls','৳350','98 in stock'],['Silk Kurta','৳2,150','16 in stock'],['Leather Tote','৳3,890','12 in stock']].map(([n,p,s]) => `<div style="padding:12px;border-radius:14px;border:1px solid var(--line);background:var(--surface-2)"><b style="font-size:12.5px;display:block">${n}</b><span style="color:var(--brand);font-weight:800;font-size:13.5px">${p}</span><div style="height:4px;background:#10b981;border-radius:99px;margin-top:8px"></div><small style="font-size:10px;color:var(--subtle)">${s}</small></div>`).join('')}
        </div>
        <div style="padding:16px;border-radius:16px;border:1px solid var(--line);display:flex;flex-direction:column;justify-content:space-between">
          <div><b style="font-size:14px">Sale 1 · Walk-in Customer</b><div style="margin-top:10px;font-size:13px;display:grid;gap:6px"><div style="display:flex;justify-content:space-between"><span>1 × 58mm Printer</span><b>৳2,800</b></div><div style="display:flex;justify-content:space-between"><span>2 × Thermal Rolls</span><b>৳700</b></div></div></div>
          <div style="border-top:1px dashed var(--line);padding-top:12px"><div style="display:flex;justify-content:space-between;font-size:18px;font-weight:900;color:var(--brand)"><span>Total</span><span>৳3,500</span></div><a href="/erp" class="kz-btn pri" style="width:100%;height:38px;margin-top:10px;font-size:13px">Open Live POS →</a></div>
        </div>
      </div>`
    },
    {
      lbl: ['শিপমেন্ট ট্র্যাকিং', 'Shipment Tracking'], ico: '🚚',
      html: `<div class="kz-win-2col">
        <div style="display:grid;gap:8px">${[['KZ-SHP-8801','Steadfast · Gulshan','In Transit','৳4,300'],['KZ-SHP-8802','Pathao · Banani','Delivered','৳2,800'],['KZ-SHP-8803','RedX · Chattogram','Pending','৳6,500']].map(([id,c,s,a],i) => `<div style="padding:12px;border-radius:13px;border:1px solid ${i===0?'var(--brand)':'var(--line)'};background:${i===0?'var(--brand-soft)':'var(--surface-2)'}"><div style="display:flex;justify-content:space-between"><b>${id}</b><b style="color:var(--brand)">${a}</b></div><small style="color:var(--subtle)">${c} · ${s}</small></div>`).join('')}</div>
        <div style="padding:18px;border-radius:16px;border:1.5px dashed var(--line);text-align:center;display:grid;place-items:center;gap:8px"><b style="letter-spacing:.08em;font-size:12px;color:var(--subtle)">KLYNZO EXPRESS WAYBILL</b><b style="font-size:20px">KZ-SHP-8801 · Steadfast</b><div style="height:44px;width:220px;background:repeating-linear-gradient(90deg,var(--ink) 0 3px,transparent 3px 6px,var(--ink) 6px 8px,transparent 8px 12px)"></div><small style="color:var(--subtle)">COD ৳4,300 · Auto-synced with Orders</small></div>
      </div>`
    },
    {
      lbl: ['অনলাইন লিস্টিং', 'B2B Listing'], ico: '🛍',
      html: `<div class="kz-win-2col">
        <div style="padding:16px;border-radius:16px;border:1px solid var(--line)"><b>ERP → B2B Market Live Sync</b><p style="font-size:13px;color:var(--muted)">Control banners, wholesale pricing tiers, MOQ, dealer KYC, and bulk RFQs directly from Klynzo ERP.</p><a href="/b2b" class="kz-btn pri" style="height:36px;font-size:12.5px">Open B2B Market ↗</a></div>
        <div style="padding:16px;border-radius:16px;border:1px solid var(--line);display:grid;gap:8px"><div style="display:flex;justify-content:space-between"><b>Apex Retail Chain</b><span style="color:#10b981;font-weight:800">Platinum · ৳5L Credit</span></div><div style="display:flex;justify-content:space-between"><b>RFQ-2026-01 (30 pcs)</b><span style="color:var(--brand);font-weight:800">৳70,500</span></div><div style="display:flex;justify-content:space-between"><b>Store Stock Sync</b><span style="color:#10b981;font-weight:800">100% Live ✓</span></div></div>
      </div>`
    },
    {
      lbl: ['Klynzo AI', 'Klynzo AI'], ico: '✦',
      html: `<div class="kz-win-2col" style="align-items:center;padding:8px">
        <div style="text-align:center"><div class="kz-p-orb" style="width:110px;height:110px"></div><b style="font-size:15px">Gemini Neural Voice · 6 Voices</b><div style="font-size:12px;color:var(--subtle)">Bangla &amp; English Autonomous Copilot</div></div>
        <div style="display:grid;gap:10px;font-size:13px">
          <div style="background:var(--brand);color:#fff;padding:10px 14px;border-radius:14px;justify-self:end">"Create PO for low stock items"</div>
          <div style="background:var(--surface-2);padding:10px 14px;border-radius:14px;border:1px solid var(--line)"><b>✓ Auto-Reorder PO Created:</b> PO-2026-0005 for 2 low-stock SKUs synced to Purchase Management.</div>
        </div>
      </div>`
    },
  ];

  const ORBIT_ITEMS = [
    { ico: '🛒', num: '01', tag: ['বিক্রয় ও পিওএস', 'Sales & POS'], title: ['কাউন্টারে আরও দ্রুত বিক্রি করুন', 'Sell faster at every counter'], pts: [['বারকোড, নগদ, কার্ড বা মোবাইল পে দিয়ে কয়েক সেকেন্ডে বিলিং', 'Instant billing with barcode, cash, card, bKash & Nagad'], ['প্রতিটি বিক্রি নিজে থেকেই স্টক ও হিসাব আপডেট করে', 'Every sale auto-syncs stock & P&L in real time']] },
    { ico: '🏪', num: '02', tag: ['বি২বি মার্কেট', 'B2B Market'], title: ['আপনার ERP থেকেই হোলসেল মার্কেট চালান', 'Control your B2B market from ERP'], pts: [['হোলসেল প্রাইস, MOQ ও ডিলার ক্রেডিট লিমিট নিয়ন্ত্রণ করুন', 'Manage wholesale tiers, MOQ & dealer credit limits'], ['ক্রেতার বাল্ক RFQ সরাসরি ERP অর্ডারে রূপান্তর করুন', 'Convert buyer RFQs into verified ERP orders in 1 click']] },
    { ico: '👥', num: '03', tag: ['এইচআর ও হাজিরা', 'HRM & Biometrics'], title: ['ফিঙ্গারপ্রিন্ট হাজিরা ও স্বয়ংক্রিয় বেতন', 'Fingerprint attendance & auto payroll'], pts: [['ওয়েবঅথন ও ফিঙ্গারপ্রিন্ট স্ক্যানারে তাৎক্ষণিক পাঞ্চ', 'Instant biometric punch-in synced to daily roster'], ['মাস শেষে এক ক্লিকে সবার পে-স্লিপ ও বেতন হিসাব', 'Monthly payroll sheet generated automatically']] },
    { ico: '📦', num: '04', tag: ['স্টোর ও ইনভেন্টরি', 'Store & Inventory'], title: ['কম স্টক ও বারকোড লেবেল স্টুডিও', 'Low-stock radar & barcode studio'], pts: [['স্টক কমে এলেই এক ক্লিকে সাপ্লায়ার PO তৈরি করুন', '1-click auto-reorder PO directly from low-stock alerts'], ['যেকোনো পণ্যের জন্য প্রিন্টযোগ্য SVG বারকোড ট্যাগ', 'Printable retail SVG barcode labels built-in']] },
    { ico: '💳', num: '05', tag: ['হিসাবরক্ষণ ও P&L', 'Accounting & P&L'], title: ['লাইভ লাভ-ক্ষতি ও ক্যাশফ্লো স্টেটমেন্ট', 'Live P&L & cashflow visibility'], pts: [['বিক্রি, ক্রয় আর খরচ থেকে অটোমেটিক লাভ-ক্ষতির হিসাব', 'Automatic gross & net profit from sales, POs & OpEx'], ['সাপ্লায়ার বকেয়া ও কুরিয়ার COD এক স্ক্রিনে ট্র্যাক করুন', 'Track supplier payables and courier COD in one screen']] },
    { ico: '✦', num: '06', tag: ['Klynzo AI', 'Klynzo AI Copilot'], title: ['ভয়েস ও চ্যাটে ব্যবসা পরিচালনা করুন', 'Run your ERP by voice or chat'], pts: [['বাংলা বা ইংরেজিতে বললেই খরচ, PO বা কুপন তৈরি হয়', 'Speak in Bangla or English to log expenses, POs or coupons'], ['৬টি Gemini Neural ভয়েস ও ৩০ দিনের রেভিনিউ ফোরকাস্ট', '6 Gemini Neural voices & 30-day CFO revenue forecasts']] },
  ];

  const FAQS = [
    ['দাম কীভাবে ঠিক হয়?', 'How does pricing work?', 'আপনি শুধু যে মডিউল ব্যবহার করবেন, তার জন্যই পেমেন্ট করবেন। বেশিরভাগ কোর ও প্রোডাক্টিভিটি মডিউল একদম ফ্রি — আর পেইড মডিউল মাত্র ৳২০০ থেকে শুরু।', 'You only pay for the paid modules you activate. Most core & productivity modules are completely free, and paid modules start at just ৳200/month.'],
    ['টাকা ছাড়া কিছু পাওয়া যায়?', 'Is there a free plan?', 'হ্যাঁ! ড্যাশবোর্ড, ক্রয়, ক্যালকুলেটর, এক্সেল, নোট, টিম চ্যাট, সাপোর্ট, মার্কেটিং ও শিপমেন্ট সম্পূর্ণ ফ্রি — এছাড়া প্রথম পেইড মডিউলে ৬ মাস ১০০% ফ্রি ওয়েলকাম অফার!', 'Yes! Dashboard, Purchase, Excel, Notes, Team Chat, Support, Marketing & Shipment are free forever — plus a 6-month 100% free welcome offer on your first paid module.'],
    ['বি২বি মার্কেট আর ইআরপি কি আলাদা অ্যাপ?', 'Are B2B Market and ERP separate apps?', 'হ্যাঁ! Klynzo B2B Market (/b2b) এবং Klynzo ERP (/erp) দুটির জন্য আলাদা Android APK ও Desktop অ্যাপ আছে — আর ERP থেকেই আপনি লাইভ বি২বি মার্কেট নিয়ন্ত্রণ করতে পারবেন।', 'Yes! Klynzo B2B Market (/b2b) and Klynzo ERP (/erp) each have their own separate Android & Desktop apps, while ERP controls the B2B marketplace live.'],
    ['কীভাবে পেমেন্ট করব?', 'How can I pay?', 'bKash, Nagad, ব্যাংক ট্রান্সফার বা কার্ড — বাংলাদেশের যেকোনো পেমেন্ট মাধ্যম সাপোর্ট করে।', 'We support bKash, Nagad, bank transfer, and debit/credit cards across Bangladesh.'],
    ['ইন্টারনেট ছাড়া চলে?', 'Does it work offline?', 'হ্যাঁ! POS কাউন্টার, ক্যাশ ড্রয়ার, ক্যালকুলেটর, নোট ও লোকাল সিঙ্ক অফলাইনেও কাজ চালিয়ে যায় এবং নেট ফিরলেই সিঙ্ক হয়।', 'Yes! POS checkout, local records, and receipt printing continue smoothly and sync automatically.'],
    ['কোন কোন ডিভাইসে ব্যবহার করা যায়?', 'Which devices are supported?', 'ওয়েব ব্রাউজার (/erp ও /b2b), Windows (.exe), macOS (.dmg), Linux (.AppImage), Android APK এবং iPhone/iPad PWA — সব ডিভাইসে চলে।', 'Web browser, Windows, macOS, Linux, Android APK, and iPhone/iPad PWA are all supported.'],
    ['একাধিক শাখা চালানো যায়?', 'Can I manage multiple branches?', 'হ্যাঁ! স্টোর মডিউল থেকে একাধিক আউটলেট, শাখাভিত্তিক স্টক ট্রান্সফার এবং প্রতি শাখার সেলস রিপোর্ট দেখা যায়।', 'Yes! Manage unlimited branches, inter-branch stock transfers, and per-branch performance from the Store module.'],
  ];

  const renderHome = () => {
    const sl = HERO_SLIDES[heroIdx];
    const orb = ORBIT_ITEMS[orbitIdx];
    const pv = PREV_VIEWS[prevTab];
    const cloudMods = [
      ['Dashboard','#2563eb',SVG.grid], ['HRM','#f97316',SVG.users], ['Purchase','#10b981',SVG.cart], ['Sales & POS','#06b6d4',SVG.pos],
      ['B2B Market','#0f766e',SVG.shop], ['Settings','#64748b',SVG.gear], ['Inventory','#ef4444',SVG.box], ['Accounting','#059669',SVG.acc],
      ['Marketing','#ec4899',SVG.ai], ['Shipment','#2563eb',SVG.truck], ['Work Mgmt','#7c3aed',SVG.grid], ['Klynzo AI','#4f46e5',SVG.ai],
    ];
    return `
      <!-- 1. HERO (IMG_4028) -->
      <section class="kz-hero">
        <div class="kz-wrap kz-hero-grid">
          <div>
            <h1>${t('আপনার<br>ব্যবসাকে<br><span class="hl">Klynzo</span>-<br>এ যুক্ত করুন!', 'Connect your<br>business to<br><span class="hl">Klynzo</span><br>today!')}</h1>
            <div class="kz-hero-acts">
              <a class="kz-btn pri" href="/erp">${t('লাইভ অ্যাপ দেখুন →', 'Open Live ERP →')}</a>
              <a class="kz-btn outline" href="/downloads">↓ ${t('ডাউনলোড', 'Download')}</a>
              <a class="kz-btn" href="/b2b">🛍 ${t('বি২বি মার্কেট', 'B2B Market')}</a>
            </div>
          </div>
          <div class="kz-car-card">
            <div class="kz-car-stage">
              <div style="text-align:left;max-width:390px;display:grid;gap:10px">
                <span style="display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;background:rgba(255,255,255,.15);font-size:11px;font-weight:800;width:fit-content">✦ ${sl.badge}</span>
                <h3 style="margin:0;font-size:28px;line-height:1.15">${sl.title}</h3>
                <p style="margin:0;opacity:.85;font-size:14px">${sl.sub}</p>
                <div style="display:inline-flex;align-items:center;gap:10px;margin-top:8px">
                  <span style="padding:7px 14px;border-radius:12px;background:rgba(16,185,129,.22);border:1px solid rgba(52,211,153,.4);color:#6ee7b7;font-weight:800;font-size:13px">${sl.metric}</span>
                  <a href="/erp" style="color:#fff;font-size:13px;font-weight:700;text-decoration:underline">${t('লাইভ দেখুন →', 'Launch →')}</a>
                </div>
              </div>
            </div>
            <div class="kz-car-foot">
              <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${t(sl.caption[0], sl.caption[1])}</span>
              <div style="display:flex;align-items:center;gap:10px">
                <div class="kz-car-dots">${HERO_SLIDES.map((_,i) => `<button type="button" class="kz-car-dot${i===heroIdx?' active':''}" data-hdot="${i}"></button>`).join('')}</div>
                <div class="kz-car-nav"><button type="button" id="kzHeroPrev">‹</button><button type="button" id="kzHeroNext">›</button></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 2. FREE ERP LAPTOP (IMG_4029) -->
      <section class="kz-sec">
        <div class="kz-wrap kz-free-grid">
          <div>
            <div class="kz-free-big">${t('ফ্রি', 'FREE')}</div>
            <h2 style="font-size:clamp(24px,3.2vw,34px);line-height:1.25;margin:0 0 22px">${t('Klynzo ইআরপিতে ফ্রিতে আপনার ব্যবসা চালানো শুরু করুন।', 'Start running your business for free on Klynzo ERP.')}</h2>
            <a class="kz-btn pri" href="/erp">${t('ফ্রিতে শুরু করুন →', 'Start Free →')}</a>
          </div>
          <div class="kz-mbp">
            <div class="kz-laptop">
              <span class="kz-mbp-cam" aria-hidden="true"></span>
              <div class="kz-laptop-scr">
                <div class="kz-l-top"><span>● Klynzo ERP</span><span>Klynzo Workspace</span><span>🔔 বাংলা</span></div>
                <div class="kz-l-body">
                  <div class="kz-l-wgrid">
                    <div class="kz-lw"><b>2:34 PM</b><div style="opacity:.6">Dhaka · 28°C</div></div>
                    <div class="kz-lw dark"><b>25 Dec</b><div style="opacity:.7">Friday 2026</div></div>
                    <div class="kz-lw note"><b>Note</b><div>Restock 58mm rolls &amp; check Branch 2</div></div>
                    <div class="kz-lw"><b style="color:#059669">100% Synced</b><div style="opacity:.65">● Online Live</div></div>
                  </div>
                  <div class="kz-l-clock"><small style="opacity:.8">শুক্রবার ২৫ ডিসেম্বর</small><b>২:৩৪</b><small style="opacity:.75">22 Isolated Glass Modules</small></div>
                </div>
                <div class="kz-l-dock">▦ 🏠 ⚙️ 👤</div>
              </div>
              <span class="kz-mbp-chin" aria-hidden="true">MacBook Pro</span>
            </div>
            <div class="kz-mbp-hinge" aria-hidden="true"></div>
            <div class="kz-mbp-base" aria-hidden="true"></div>
          </div>
        </div>
      </section>

      <!-- 3. iPHONE 18 PRO MAX & iPHONE DUO SHOWCASE -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd">
            <h2>${t('আপনার ফোনে Klynzo ERP', 'Klynzo ERP on Your Phone')}</h2>
          </div>
          <div class="kz-grid2" style="max-width:860px;margin:0 auto 26px">
            <div style="display:flex;gap:14px;align-items:flex-start"><span class="kz-mico" style="background:var(--brand-soft);color:var(--brand);width:44px;height:44px;border-radius:14px">${SVG.box}</span><div><b style="font-size:16px">${t('আপনার স্টোর আপনার পকেটে', 'Your store in your pocket')}</b><p style="margin:4px 0 0;font-size:14px;color:var(--muted)">${t('স্টকের মূল্য, কম স্টক, পারচেজ অর্ডার আর বি২বি কন্ট্রোল — যেখানেই থাকুন।', 'Stock value, low stock alerts, purchase orders & B2B control anywhere.')}</p></div></div>
            <div style="display:flex;gap:14px;align-items:flex-start"><span class="kz-mico" style="background:var(--brand-soft);color:var(--brand);width:44px;height:44px;border-radius:14px">${SVG.ai}</span><div><b style="font-size:16px">${t('Klynzo AI-এর সাথে কথা বলুন', 'Speak with Klynzo AI')}</b><p style="margin:4px 0 0;font-size:14px;color:var(--muted)">${t('বিক্রি, স্টক বা কর্মীদের নিয়ে বাংলা বা ইংরেজিতে মুখে জিজ্ঞেস করুন, উত্তর শুনে নিন।', 'Ask about sales, stock, or staff in Bangla or English and hear Gemini Neural answers.')}</p></div></div>
          </div>
          <div style="text-align:center"><a class="kz-btn pri" href="/downloads">↓ ${t('অ্যান্ড্রয়েড ও iOS অ্যাপ ডাউনলোড করুন', 'Download Mobile App')}</a></div>
          <div class="kz-phones">
            <div class="kz-iphone-wrap">
              <div class="kz-phone ti-desert">
                <div class="kz-phone-scr">
                  <div>
                    <div class="kz-ios-bar"><span>9:41</span><div class="kz-notch"></div><span class="ios-r">5G <span class="kz-ios-bat"><i></i></span></span></div>
                    <div style="font-size:11px;display:flex;justify-content:space-between;opacity:.88;margin:8px 0 10px"><b>Klynzo ERP</b><span>✦ 🔔</span></div>
                    <div class="kz-p-grid">${['HRM','Purchase','Sales','B2B','POS','Market','Finance','Chat','Notes'].map(m => `<div class="kz-p-tile"><span>●</span><span>${m}</span></div>`).join('')}</div>
                  </div>
                  <div><div style="font-size:10px;text-align:center;opacity:.55">Klynzo ERP Mobile</div><div class="kz-ios-home"></div></div>
                </div>
              </div>
              <span class="kz-iphone-cap">iPhone 18 Pro Max · Desert Titanium</span>
            </div>

            <div class="kz-iphone-wrap">
              <div class="kz-phone is-duo">
                <div class="kz-phone-scr">
                  <div class="kz-ios-bar"><span>9:41</span><div class="kz-notch"></div><span class="ios-r">5G <span class="kz-ios-bat"><i></i></span></span></div>
                  <div>
                    <div class="kz-p-orb"></div>
                    <div style="text-align:center"><b style="font-size:14px">Listening…</b><p style="font-size:11.5px;opacity:.74;margin:6px 0 0">"Ajker total sales ar low stock dekhao"</p></div>
                  </div>
                  <div><div style="font-size:10px;text-align:center;opacity:.5">Tap orb to interrupt</div><div class="kz-ios-home"></div></div>
                </div>
              </div>
              <span class="kz-iphone-cap">iPhone Duo · Black Titanium</span>
            </div>

            <div class="kz-iphone-wrap">
              <div class="kz-phone ti-natural light-p">
                <div class="kz-phone-scr">
                  <div>
                    <div class="kz-ios-bar"><span>9:41</span><div class="kz-notch"></div><span class="ios-r">5G <span class="kz-ios-bat"><i></i></span></span></div>
                    <div style="background:linear-gradient(135deg,#0b6bcb,#2563eb);color:#fff;padding:12px;border-radius:14px;margin-top:6px"><small style="opacity:.82;font-size:10px">Stock Value</small><b style="display:block;font-size:19px">৳4,19,980</b></div>
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px;font-size:11px">
                      <div style="padding:9px;border-radius:10px;background:#fff;border:1px solid #e2e8f0"><b>2</b><div style="color:#64748b">Low Stock</div></div>
                      <div style="padding:9px;border-radius:10px;background:#fff;border:1px solid #e2e8f0"><b>3</b><div style="color:#64748b">Open RFQs</div></div>
                      <div style="padding:9px;border-radius:10px;background:#fff;border:1px solid #e2e8f0"><b>1</b><div style="color:#64748b">Pending PO</div></div>
                      <div style="padding:9px;border-radius:10px;background:#fff;border:1px solid #e2e8f0"><b>Live</b><div style="color:#10b981">B2B Sync</div></div>
                    </div>
                  </div>
                  <div><div style="font-size:10px;text-align:center;color:#64748b">Klynzo Store</div><div class="kz-ios-home"></div></div>
                </div>
              </div>
              <span class="kz-iphone-cap">iPhone 18 Pro Max · Natural Titanium</span>
            </div>

            <div class="kz-iphone-wrap">
              <div class="kz-phone ti-cosmic is-duo">
                <div class="kz-phone-scr">
                  <div class="kz-ios-bar"><span>9:41</span><div class="kz-notch"></div><span class="ios-r">5G <span class="kz-ios-bat"><i></i></span></span></div>
                  <div>
                    <div class="kz-p-orb violet"></div>
                    <div style="text-align:center"><b style="font-size:14px">Speaking · Aoede</b><p style="font-size:11.5px;opacity:.76;margin:6px 0 0">"I created PO-2026-0005 for your low-stock items and updated inventory."</p></div>
                  </div>
                  <div><div style="font-size:10px;text-align:center;opacity:.5">Gemini Neural TTS</div><div class="kz-ios-home"></div></div>
                </div>
              </div>
              <span class="kz-iphone-cap">iPhone Duo · Cosmic Blue</span>
            </div>
          </div>
        </div>
      </section>

      <!-- 4. FLOATING TOUCHPAD MACBOOK PRO -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-touch-stage">
            <div class="kz-float-badge f1"><span class="kz-mico" style="background:#10b981">${SVG.cart}</span><div><b>Purchase order approved</b><div style="font-size:11px;color:var(--subtle)">PO-1042 · 24 items received</div></div></div>
            <div class="kz-float-badge f2"><span class="kz-mico" style="background:#06b6d4">${SVG.chat}</span><div><b>১২টি নতুন মেসেজ</b><div style="font-size:11px;color:var(--subtle)">HR team: Shift roster is ready</div></div></div>
            <div class="kz-float-badge f3"><small style="color:var(--subtle)">Sales this week</small><div style="display:flex;align-items:center;gap:8px"><b style="font-size:18px">1,284 orders</b><span style="background:#dcfce7;color:#15803d;font-size:11px;font-weight:800;padding:2px 7px;border-radius:99px">+18%</span></div></div>
            <div class="kz-mbp">
              <div class="kz-laptop">
                <span class="kz-mbp-cam" aria-hidden="true"></span>
                <div class="kz-laptop-scr" style="background:radial-gradient(circle at 50% 40%,#1e3a8a,#0b1325)">
                  <div style="margin:4px auto 0;padding:6px 26px;border-radius:99px;background:rgba(255,255,255,.1);font-size:11.5px;opacity:.8">🔍 Search 22 modules…</div>
                  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:12px 24px;text-align:center;font-size:11px">
                    ${[['Dashboard','#2563eb'],['HRM','#f97316'],['Purchase','#10b981'],['Sales','#06b6d4'],['B2B Market','#0f766e'],['Inventory','#ef4444'],['Finance','#6366f1'],['Chat','#0ea5e9'],['Excel','#16a34a'],['Shipment','#2563eb'],['Support','#ec4899'],['Settings','#64748b']].map(([n,c]) => `<div style="display:grid;gap:5px;justify-items:center"><div style="width:40px;height:40px;border-radius:11px;background:${c}"></div><span>${n}</span></div>`).join('')}
                  </div>
                  <div class="kz-l-dock">▦ 🏠 ⚙️ 👤</div>
                </div>
                <span class="kz-mbp-chin" aria-hidden="true">MacBook Pro</span>
              </div>
              <div class="kz-mbp-hinge" aria-hidden="true"></div>
              <div class="kz-mbp-base" aria-hidden="true"></div>
            </div>
          </div>
        </div>
      </section>

      <!-- 5. FEATURED 6 MODULES (IMG_4032) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-mod6">
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#0b6bcb">${SVG.users}</div><h3>${t('এইচআর ম্যানেজমেন্ট', 'HR Management')}</h3><p>${t('নিয়োগ থেকে ফিঙ্গারপ্রিন্ট হাজিরা ও পে-স্লিপ পর্যন্ত কর্মীর পুরো যাত্রা', 'From hiring and fingerprint punch-in to monthly payroll slips')}</p></div>
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#ea580c">${SVG.pos}</div><h3>${t('বিক্রয় ও পিওএস', 'Sales & POS')}</h3><p>${t('মাল্টি-ট্যাব কাউন্টার বিক্রি, ইনভয়েস আর পেমেন্ট সংগ্রহ', 'Multi-tab POS billing, thermal receipts & live analytics')}</p></div>
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#db2777">${SVG.box}</div><h3>${t('স্টোর ও গুদাম', 'Store & Warehouse')}</h3><p>${t('ক্যাটালগ, বারকোড স্টুডিও, গুদাম আর স্টকের প্রতিটি নড়াচড়া', 'Catalog, barcode studio, branches & every stock movement')}</p></div>
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#059669">${SVG.acc}</div><h3>${t('হিসাবরক্ষণ', 'Accounting & P&L')}</h3><p>${t('লাইভ লাভ-ক্ষতি, খরচ আর সাপ্লায়ার বকেয়া যা নিজে থেকেই পূরণ হয়', 'Live Profit & Loss, OpEx ledger & supplier payables')}</p></div>
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#7c3aed">${SVG.chat}</div><h3>${t('টিম চ্যাট ও কাজ', 'Team Chat & Kanban')}</h3><p>${t('মেসেজ, অ্যানাউন্সমেন্ট, কানবান বোর্ড আর হেল্পডেস্ক টিকিট', 'Channels, announcements, Kanban tasks & support tickets')}</p></div>
            <div class="kz-mod-card"><div class="kz-sq-ico" style="background:#0891b2">${SVG.shop}</div><h3>${t('বি২বি মার্কেট', 'B2B Marketplace')}</h3><p>${t('পাইকারি মূল্য, MOQ, ডিলার KYC আর সরাসরি বাল্ক কোট (RFQ)', 'Wholesale pricing, MOQ, dealer KYC & direct bulk RFQs')}</p></div>
          </div>
          <div style="text-align:center;margin-top:26px">
            <button type="button" class="kz-btn" data-view="erp" style="font-size:17px;height:50px;padding:0 28px">${t('+১৬ টি আরও মডিউল দেখুন →', '+16 More Modules →')}</button>
          </div>
        </div>
      </section>

      <!-- 6. LIVE INTERACTIVE ERP PREVIEW (IMG_4033–4034) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd">
            <h2>${t('Klynzo কাজ করছে, দেখুন', 'See Klynzo in Action')}</h2>
            <p>${t('আয়, অর্ডার, পিওএস, শিপমেন্ট আর এআই — এক নজরে লাইভ প্রিভিউ।', 'Explore Sales Analytics, POS, Shipment, B2B Listing & Klynzo AI.')}</p>
          </div>
          <div class="kz-win">
            <div class="kz-win-bar">
              <div class="kz-dots"><i style="background:#ef4444"></i><i style="background:#f59e0b"></i><i style="background:#10b981"></i></div>
              <div class="kz-url-pill">klynzo.pages.dev/erp</div>
              <a href="/erp" style="font-size:12px;font-weight:800;color:var(--brand)">Open Live ↗</a>
            </div>
            <div class="kz-win-body">${pv.html}</div>
          </div>
          <div class="kz-prev-tabs">
            ${PREV_VIEWS.map((x, i) => `<button type="button" class="kz-ptab${i===prevTab?' active':''}" data-ptab="${i}"><span style="font-size:20px">${x.ico}</span><span>${t(x.lbl[0], x.lbl[1])}</span></button>`).join('')}
          </div>
        </div>
      </section>

      <!-- 7. ORBIT DIAGRAM (IMG_4035) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd">
            <h2>${t('যেখানেই কাজ করুন, সব সেখানেই আছে', 'Wherever you work, everything stays synced')}</h2>
            <p>${t('আপনার ব্যবসার প্রতিটি অংশ একটি অ্যাপে চলে, তাই কিছুই দুবার লিখতে হয় না।', 'Every department shares one live dataset — zero double entry.')}</p>
          </div>
          <div class="kz-orbit-grid">
            <div class="kz-orbit">
              <div class="kz-orbit-core"><span style="font-size:20px">K</span><span>Klynzo ERP</span><small style="font-size:10px;opacity:.85">${t('সব এক জায়গায়', 'All in one')}</small></div>
              ${ORBIT_ITEMS.map((o, i) => {
                const ang = (i * 60 - 30) * Math.PI / 180;
                const x = Math.round(50 + 49 * Math.cos(ang));
                const y = Math.round(50 + 49 * Math.sin(ang));
                return `<button type="button" class="kz-orb-node${i===orbitIdx?' active':''}" data-orb="${i}" style="left:${x}%;top:${y}%;transform:translate(-50%,-50%)">${o.ico}</button>`;
              }).join('')}
            </div>
            <div style="display:grid;gap:14px">
              <div style="display:flex;align-items:center;gap:12px"><b style="font-size:34px;color:var(--brand)">${orb.num}</b><span style="font-weight:800;color:var(--brand)">${orb.ico} ${t(orb.tag[0], orb.tag[1])}</span></div>
              <h3 style="margin:0;font-size:clamp(26px,3.6vw,38px);line-height:1.15">${t(orb.title[0], orb.title[1])}</h3>
              ${orb.pts.map(pt => `<div style="border-left:3px solid var(--brand);padding-left:14px;font-size:15px;color:var(--muted)">${t(pt[0], pt[1])}</div>`).join('')}
            </div>
          </div>
        </div>
      </section>

      <!-- 8. ONE PLACE PILLS + 4 PILLARS (IMG_4036–4037) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd">
            <h2>${t('আপনার পুরো ব্যবসা এক জায়গায়', 'Your entire business in one place')}</h2>
            <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin:22px 0 14px">
              ${[['🛒',t('বিক্রয়','Sales'),'#0b6bcb'],['📦',t('স্টক','Stock'),'#ea580c'],['👥',t('কর্মী','Staff'),'#db2777'],['💳',t('টাকা','Finance'),'#059669']].map(([ic,lb,c]) => `<span style="display:inline-flex;align-items:center;gap:9px;padding:7px 18px 7px 8px;border-radius:999px;background:var(--surface);border:1px solid var(--line);font-weight:800;box-shadow:var(--shadow-sm)"><span style="width:32px;height:32px;border-radius:50%;background:${c};color:#fff;display:grid;place-items:center">${ic}</span>${lb}</span>`).join('')}
            </div>
            <p>${t('আপনার টিমের সবাই প্রতিদিন লাইভ একই হিসাব দেখে।', 'Everyone on your team sees the exact same live numbers every day.')}</p>
          </div>
          <div class="kz-sec-hd" style="margin-top:54px"><h2>${t('আপনার ব্যবসার যা যা দরকার।', 'Everything your business needs.')}</h2></div>
          <div class="kz-grid4" style="text-align:center">
            <div class="kz-card" style="align-items:center"><div class="kz-sq-ico" style="background:#0b6bcb">${SVG.grid}</div><h3>Klynzo ERP</h3><p>${t('বিক্রয়, স্টক, কর্মী, হিসাব ও ২২টি মডিউল — সব এক অ্যাপে একসাথে।', 'Sales, POS, stock, HRM, finance & 22 modules in one app.')}</p><button type="button" class="kz-link" data-view="erp">${t('আরও জানুন →', 'Learn more →')}</button></div>
            <div class="kz-card" style="align-items:center"><div class="kz-sq-ico" style="background:#059669">${SVG.shop}</div><h3>${t('বি২বি মার্কেট', 'B2B Market')}</h3><p>${t('আপনার বর্তমান স্টক থেকেই অন্য ব্যবসাগুলোকে অনলাইনে পাইকারি অর্ডার দিতে দিন।', 'Let verified wholesale dealers order directly from your live stock.')}</p><button type="button" class="kz-link" style="color:#059669" data-view="b2b">${t('আরও জানুন →', 'Learn more →')}</button></div>
            <div class="kz-card" style="align-items:center"><div class="kz-sq-ico" style="background:#ea580c">${SVG.cpu}</div><h3>${t('হার্ডওয়্যার', 'Hardware')}</h3><p>${t('রসিদ প্রিন্টার, বারকোড স্ক্যানার আর ফিঙ্গারপ্রিন্ট মেশিন সরাসরি কাজ করে।', 'Thermal printers, barcode scanners & fingerprint devices plug right in.')}</p><button type="button" class="kz-link" style="color:#ea580c" data-view="hardware">${t('আরও জানুন →', 'Learn more →')}</button></div>
            <div class="kz-card" style="align-items:center"><div class="kz-sq-ico" style="background:#7c3aed">${SVG.code}</div><h3>${t('সলিউশন', 'Solutions')}</h3><p>${t('শুধু আপনার ব্যবসার জন্য কাস্টম সফটওয়্যার বা IoT দরকার? আমরাই বানিয়ে দিই।', 'Need custom web, mobile, desktop, or IoT firmware? Our team builds it.')}</p><button type="button" class="kz-link" style="color:#7c3aed" data-view="solutions">${t('আরও জানুন →', 'Learn more →')}</button></div>
          </div>
        </div>
      </section>

      <!-- 9. CLOUD MODULES STRIP (IMG_4038) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd">
            <h2>${t('আপনার দরকারি সব মডিউল, ক্লাউডে প্রস্তুত', 'Every module you need, cloud-ready')}</h2>
            <p>${t('আজ যা দরকার তা দিয়ে শুরু করুন, ব্যবসা বাড়লে আরও যোগ করুন। সবগুলো একই ডেটা ব্যবহার করে।', 'Start with what you need today and add modules as you grow.')}</p>
          </div>
          <div class="kz-cloud6">
            ${cloudMods.map(([nm,c,ic]) => `<a href="/erp" style="display:grid;gap:8px;justify-items:center;padding:14px 8px;border-radius:18px;background:var(--surface);border:1px solid var(--line);box-shadow:var(--shadow-sm)"><div class="kz-sq-ico" style="width:58px;height:58px;border-radius:16px;background:${c}">${ic}</div><span style="font-size:12.5px;font-weight:700;color:var(--muted)">${nm}</span></a>`).join('')}
          </div>
        </div>
      </section>

      <!-- 10. ONLINE STORE SYNC + LIVE B2B PRODUCTS (IMG_4039–4040) -->
      <section class="kz-sec">
        <div class="kz-wrap kz-grid2" style="align-items:center">
          <div style="display:grid;gap:14px">
            <h2 style="font-size:clamp(30px,4vw,44px);line-height:1.12;margin:0">${t('বাড়তি ঝামেলা ছাড়াই আপনার দোকান অনলাইনে', 'Your shop online without extra work')}</h2>
            <p style="margin:0;color:var(--muted)">${t('Klynzo ERP-এ রাখা আপনার পণ্যগুলোই Klynzo বি২বি মার্কেটে বিক্রি হতে পারে। আলাদা ক্যাটালগ রাখতে হয় না।', 'Products in your Klynzo ERP automatically publish to Klynzo B2B Market with zero duplicate entry.')}</p>
            <div style="display:grid;gap:8px">
              ${[['📦',t('অর্ডার এলেই স্টক নিজে থেকে কমে যায়','Stock deducts automatically on every order')],['📋',t('অনলাইন অর্ডার অন্য অর্ডারের সাথেই দেখা যায়','Online & POS orders stay in one unified queue')],['👥',t('অফিস ও দোকানের জন্য একটাই লগইন','One login for office, warehouse & shop')],['🏪',t('যেখানেই বিক্রি করুন, কী কমে আসছে দেখুন','Instant low-stock radar across all channels')]].map(([ic,tx]) => `<div style="display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;background:var(--surface);border:1px solid var(--line);font-weight:700;font-size:14px"><span>${ic}</span><span>${tx}</span></div>`).join('')}
            </div>
            <div><a class="kz-btn pri" href="/b2b">${t('মার্কেটপ্লেস দেখুন ↗', 'Visit B2B Market ↗')}</a></div>
          </div>
          <div style="display:grid;gap:14px">
            <div class="kz-card">
              <div style="display:flex;justify-content:space-between;align-items:center"><b>অর্ডার #১০৪২</b><span style="background:#dcfce7;color:#15803d;font-size:11.5px;font-weight:800;padding:3px 10px;border-radius:99px">পরিশোধিত</span></div>
              <small style="color:var(--subtle)">Klynzo মার্কেট · রহিম ট্রেডার্স</small>
              <div style="border-top:1px solid var(--line);padding-top:10px;display:grid;gap:6px;font-size:13.5px">
                <div style="display:flex;justify-content:space-between"><span>58mm Thermal Printer</span><b>× ১২</b></div>
                <div style="display:flex;justify-content:space-between"><span>Silk Noir Kurta (B2B Lot)</span><b>× ২৪</b></div>
                <div style="display:flex;justify-content:space-between"><span>Thermal Paper Rolls</span><b>× ৫০</b></div>
              </div>
              <div style="color:var(--brand);font-size:12.5px;font-weight:750">↻ দোকানের স্টক আপডেট হয়েছে</div>
            </div>
            <div class="kz-card" style="max-width:300px">
              <b style="font-size:13.5px">58mm Thermal Printer</b>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;text-align:center">
                <div style="padding:10px;border-radius:12px;background:var(--surface-2)"><b style="font-size:22px;display:block">২৮</b><small style="color:var(--subtle)">দোকানে</small></div>
                <div style="padding:10px;border-radius:12px;background:var(--surface-2)"><b style="font-size:22px;display:block">২৮</b><small style="color:var(--subtle)">অনলাইনে</small></div>
              </div>
            </div>
          </div>
        </div>

        <div class="kz-wrap" style="margin-top:58px">
          <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;margin-bottom:24px">
            <div><h2 style="font-size:clamp(26px,3.6vw,38px);margin:0 0 8px">${t('আপনার পণ্য লিস্ট করুন বা সরাসরি সোর্স করুন', 'List your products or source wholesale')}</h2><p style="margin:0;color:var(--muted)">${t('Klynzo বি২বি প্ল্যাটফর্মে অন্য ব্যবসার কাছে বিক্রি করুন, অথবা সরাসরি পাইকারি কিনুন। দাম আর স্টক লাইভ।', 'Sell wholesale on Klynzo B2B or source directly from verified suppliers.')}</p></div>
            <a class="kz-btn outline" href="/b2b">${t('বি২বি মার্কেট খুলুন ↗', 'Open B2B Market ↗')}</a>
          </div>
          <div class="kz-grid4">
            ${[['-17%','👆','Klynzo FingerPrint 507','৳2,900','৳3,500','সাশ্রয় ৳600'],['B2B','🖨','80mm Desktop Thermal Printer','৳3,800','','২টি অপশন'],['-13%','🧾','58mm Mini Portable Printer','৳2,800','৳3,200','সাশ্রয় ৳400'],['HOT','🧻','10 pcs Thermal Paper Roll','৳350','','স্টকে আছে']].map(([b,ic,nm,pr,old,sv]) => `
              <a href="/b2b" class="kz-prod-card">
                <div class="kz-prod-img"><span class="kz-disc">${b}</span><span>${ic}</span></div>
                <div class="kz-prod-body"><b style="font-size:15px">${nm}</b><div style="display:flex;align-items:baseline;gap:8px"><b style="font-size:17px">${pr}</b>${old?`<small style="text-decoration:line-through;color:var(--subtle)">${old}</small>`:''}</div><div style="display:flex;justify-content:space-between;font-size:12px"><span style="color:#059669;font-weight:700">স্টকে আছে</span><span style="color:#dc2626;font-weight:700">${sv}</span></div></div>
              </a>`).join('')}
          </div>
        </div>
      </section>

      <!-- 11. WHY KLYNZO + FAQ + THERMAL RECEIPT CTA (IMG_4041–4044) -->
      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd"><h2>${t('ব্যবসাগুলো কেন Klynzo বেছে নেয়', 'Why businesses choose Klynzo')}</h2></div>
          <div class="kz-grid3">
            ${[['▦','#0b6bcb',t('পাঁচটা নয়, একটাই অ্যাপ','One app, not five'),t('পাঁচটা অ্যাপ আর স্প্রেডশিটের বদলে সব এক জায়গায়','Replace messy spreadsheets with one unified OS')],['📱','#7c3aed',t('সব ডিভাইসে','Every device'),t('কাউন্টারে, অফিসে বা ফোনে — যেখানে খুশি ব্যবহার করুন','Desktop, Android, iOS & Web synced live')],['↻','#0891b2',t('সব জায়গায় একই হিসাব','One live ledger'),t('প্রতিটি শাখা ও প্রতিটি কর্মী একই হিসাব দেখেন','Real-time sync across every branch and staff')],['🏪','#ea580c',t('আপনার ব্যবসার সাথে মানানসই','Built for BD business'),t('দোকান, শোরুম, পাইকারি আর বাড়ন্ত প্রতিষ্ঠানের জন্য','Tailored for retail, wholesale & growing teams')],['📡','#dc2626',t('অফলাইনেও চলে','Offline resilient'),t('ইন্টারনেট চলে গেলেও কাউন্টারে কাজ চলতে থাকে','Keep billing even when internet drops')],['🛒','#059669',t('অনলাইনেও বিক্রি করুন','Sell online & B2B'),t('দুটো তালিকা না রেখেই দোকানে ও অনলাইনে বিক্রি করুন','Unified catalog across POS & B2B Market')]].map(([ic,c,hd,tx]) => `
              <div class="kz-card"><div style="width:44px;height:44px;border-radius:12px;background:${c};color:#fff;display:grid;place-items:center;font-size:19px">${ic}</div><h3>${hd}</h3><p>${tx}</p></div>`).join('')}
          </div>
        </div>
      </section>

      <!-- FAQ (IMG_4043) -->
      <section class="kz-sec">
        <div class="kz-wrap kz-faq-grid">
          <div>
            <h2 style="font-size:clamp(30px,4vw,42px);line-height:1.15;margin:0 0 12px">${t('যে প্রশ্নগুলো সবাই করেন', 'Frequently Asked Questions')}</h2>
            <p style="color:var(--muted);margin:0 0 16px">${t('দাম, পেমেন্ট আর প্রতিদিন Klynzo কীভাবে কাজ করে। উত্তর খুঁজে পাচ্ছেন না?', 'Pricing, apps, and how Klynzo works day-to-day.')}</p>
            <button type="button" class="kz-link" id="kzFaqAskBtn">${t('আমাদের টিমকে জিজ্ঞেস করুন →', 'Ask our team →')}</button>
          </div>
          <div>
            ${FAQS.map((f, i) => `<div class="kz-faq-item${i===0?' open':''}"><button type="button" class="kz-faq-q" data-faq="${i}"><span>${t(f[0], f[1])}</span><span>⌄</span></button><div class="kz-faq-a">${t(f[2], f[3])}</div></div>`).join('')}
          </div>
        </div>
      </section>

      <!-- THERMAL RECEIPT CTA (IMG_4044) -->
      <section class="kz-sec">
        <div class="kz-wrap kz-grid2" style="align-items:center">
          <div style="display:grid;gap:14px">
            <h2 style="font-size:clamp(32px,4.4vw,48px);line-height:1.1;margin:0">${t('আপনার ব্যবসার নিয়ন্ত্রণ নিতে প্রস্তুত?', 'Ready to take control of your business?')}</h2>
            <p style="font-size:17px;color:var(--muted);margin:0">${t('আরও স্মার্টভাবে চালান। আরও দ্রুত বাড়ুন। <b style="color:var(--brand)">সবকিছু সামলান Klynzo দিয়ে।</b>', 'Run smarter. Grow faster. <b style="color:var(--brand)">Manage everything with Klynzo.</b>')}</p>
            <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:6px">
              <a class="kz-btn pri" href="/erp">${t('ফ্রি ট্রায়াল শুরু করুন →', 'Start Free Trial →')}</a>
              <button type="button" class="kz-btn outline" id="kzDemoBtn">${t('ফ্রি ডেমো বুক করুন', 'Book Free Demo')}</button>
            </div>
            <div style="font-size:13.5px;color:var(--muted);display:grid;gap:6px;margin-top:6px">
              <span>✓ ${t('জটিল সেটআপ নেই, বাড়তি অ্যাপ নেই। পুরো ব্যবসার জন্য একটাই প্ল্যাটফর্ম।', 'Zero complex setup — one platform for your whole business.')}</span>
              <a href="/downloads" style="color:var(--brand);font-weight:700">↓ ${t('ডেস্কটপ বা মোবাইলের ERP ও B2B অ্যাপ ডাউনলোড করুন', 'Download Desktop & Android Apps for ERP & B2B')}</a>
            </div>
          </div>
          <div class="kz-rcpt-paper">
            <div style="text-align:center"><b style="font-size:17px">Klynzo সুপারশপ</b><div style="font-size:11.5px;color:#64748b">গুলশান ১, ঢাকা ১২১২ · বিক্রয় রসিদ</div></div>
            <div class="kz-rcpt-hr"></div>
            <div class="kz-rcpt-row"><span>ইনভয়েস INV-000217</span><span>কাউন্টার ১</span></div>
            <div class="kz-rcpt-hr"></div>
            <div class="kz-rcpt-row"><span>মিনিকেট চাল ৫ কেজি (1×420)</span><b>420</b></div>
            <div class="kz-rcpt-row"><span>সয়াবিন তেল ১ লি. (2×190)</span><b>380</b></div>
            <div class="kz-rcpt-row"><span>দুধ ১ লি. (3×95)</span><b>285</b></div>
            <div class="kz-rcpt-row"><span>ডিম, ১২টি (1×150)</span><b>150</b></div>
            <div class="kz-rcpt-row"><span>পাউরুটি (1×60)</span><b>60</b></div>
            <div class="kz-rcpt-hr"></div>
            <div class="kz-rcpt-row"><span>উপমোট</span><span>1,295</span></div>
            <div class="kz-rcpt-row"><span>ভ্যাট ৫%</span><span>65</span></div>
            <div class="kz-rcpt-row"><span>ছাড়</span><span>-20</span></div>
            <div class="kz-rcpt-row" style="font-size:18px;font-weight:900;padding-top:6px"><span>মোট</span><span>৳ 1,340</span></div>
            <div class="kz-rcpt-hr"></div>
            <div style="height:40px;background:repeating-linear-gradient(90deg,#0f172a 0 2px,transparent 2px 5px,#0f172a 5px 8px,transparent 8px 10px);margin:10px 0 6px"></div>
            <div style="text-align:center;font-size:11px;color:#64748b">INV-000217 · Klynzo POS দ্বারা চালিত</div>
          </div>
        </div>
      </section>
      ${renderMarqueeAndFooter()}`;
  };

  // ═══════════════════════════════════════════════════════════
  // VIEW 2: ERP PAGE (IMG_4046 – IMG_4053)
  // ═══════════════════════════════════════════════════════════
  const renderErpPage = () => {
    const groups = [
      [t('আপনার টিম চালান', 'Run Your Team'), t('প্রতিটি শাখার সবাইকে নিয়োগ, শিডিউল, বেতন ও পরিচালনা করুন।', 'Hiring, shifts, fingerprint attendance, payroll & workspace admin.'), [
        ['#0b6bcb', SVG.users, t('এইচআর ম্যানেজমেন্ট', 'HR Management'), t('কর্মীদের কেন্দ্র করে কাজ', 'Staff, biometric punch & payroll')],
        ['#ea580c', SVG.shop, t('স্টোর ও শাখা', 'Store & Branches'), t('প্রতিষ্ঠান পর্যায়ের ব্যবস্থাপনা', 'Multi-branch & stock transfers')],
        ['#db2777', SVG.gear, t('অ্যাডমিন ও সেটিংস', 'Admin & Settings'), t('প্রিন্টার, থিম ও ফিঙ্গারপ্রিন্ট লক', 'Printers, themes & biometric lock')],
      ]],
      [t('সব জায়গায় বিক্রি করুন', 'Sell Everywhere'), t('কাউন্টার, অনলাইন শপ বা বি২বি পাইকারি — প্রতিটি বিক্রি একই খাতায়।', 'POS counter, online orders & B2B wholesale synced in real time.'), [
        ['#059669', SVG.pos, t('বিক্রয় ও পিওএস', 'Sales & Multi-Tab POS'), t('বিক্রি করুন, ইনভয়েস দিন, টাকা পান', 'Multi-tab POS, invoices & analytics')],
        ['#0f766e', SVG.shop, t('বি২বি মার্কেট কন্ট্রোল', 'B2B Market Control'), t('পাইকারি মূল্য, MOQ ও ডিলার RFQ', 'Live storefront CMS, MOQ & RFQs')],
        ['#d97706', SVG.cart, t('অর্ডার ও মার্কেট', 'Orders & App Market'), t('সকল চ্যানেলের অর্ডার ব্যবস্থাপনা', 'Unified online & wholesale orders')],
      ]],
      [t('স্টক আর টাকার হিসাব ঠিক রাখুন', 'Keep Stock & Money Exact'), t('পারচেজ অর্ডার থেকে গুদাম হয়ে লাভ-ক্ষতির স্টেটমেন্ট — কোনো সংখ্যা দুবার লিখতে হয় না।', 'From purchase orders and warehouse stock to live Profit & Loss.'), [
        ['#ca8a04', SVG.cart, t('ক্রয় (Purchase)', 'Purchase Orders'), t('সাপ্লায়ার, SPR ও স্টক রিসিভ', 'Suppliers, SPR & stock receiving')],
        ['#dc2626', SVG.box, t('ইনভেন্টরি ও বারকোড', 'Inventory & Barcodes'), t('ক্যাটালগ, কম স্টক অ্যালার্ট ও বারকোড', 'Catalog, low-stock & barcode tags')],
        ['#4f46e5', SVG.acc, t('হিসাবরক্ষণ ও P&L', 'Accounting & P&L'), t('খরচ, বকেয়া ও লাভ-ক্ষতি স্টেটমেন্ট', 'Expenses, payables & P&L statement')],
      ]],
      [t('কাজের এক জায়গা', 'One Place for Daily Work'), t('ড্যাশবোর্ড, টিম চ্যাট, কানবান, এক্সেল আর হেল্পডেস্ক — সব সেই একই উইন্ডোতে।', 'Dashboard, Team Chat, Kanban, Multi-Sheet Excel & Support Desk.'), [
        ['#0d9488', SVG.grid, t('ড্যাশবোর্ড', 'Executive Dashboard'), t('আপনার নিয়ন্ত্রণ কেন্দ্র', 'Live 22-module command center')],
        ['#2563eb', SVG.chat, t('টিম চ্যাট ও সাপোর্ট', 'Team Chat & Support'), t('টিমের যোগাযোগ ও টিকিট ডেস্ক', 'Team channels & SLA helpdesk')],
        ['#ea580c', SVG.note, t('কানবান, এক্সেল ও নোট', 'Kanban, Excel & Notes'), t('প্রোজেক্ট বোর্ড, শিট ও ক্যালকুলেটর', 'Tasks board, spreadsheets & calc')],
      ]],
    ];
    return `
      <section class="kz-hero">
        <div class="kz-wrap kz-hero-grid">
          <div>
            <h1>${t('অপারেটিং সিস্টেম <span class="hl">আধুনিক ব্যবসার জন্য</span>', 'Operating System <span class="hl">for Modern Business</span>')}</h1>
            <p style="font-size:16px;color:var(--muted);margin:0 0 22px">${t('এইচআর, বিক্রয়, পিওএস, বি২বি মার্কেট কন্ট্রোল, স্টক ও হিসাব — এক উইন্ডোতে রিয়েল-টাইমে সিঙ্ক করা।', 'HR, Sales, Multi-Tab POS, B2B Control, Inventory & Accounting — synced live in one glass OS.')}</p>
            <div style="display:flex;gap:12px;flex-wrap:wrap">
              <a class="kz-btn pri" href="/erp">${t('লাইভ ERP দেখুন ↗', 'Launch Live ERP ↗')}</a>
              <a class="kz-btn outline" href="/downloads">↓ ${t('ডাউনলোড করুন', 'Download for')} ${erpPlat}</a>
            </div>
            <div style="display:inline-flex;gap:4px;padding:4px;border-radius:12px;border:1px solid var(--line);background:var(--surface);margin-top:16px;flex-wrap:wrap">
              ${['Windows','macOS','Linux','Android'].map(pl => `<button type="button" data-eplat="${pl}" style="border:0;padding:7px 14px;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer;background:${erpPlat===pl?'var(--brand-soft)':'transparent'};color:${erpPlat===pl?'var(--brand)':'var(--muted)'}">${pl}</button>`).join('')}
            </div>
          </div>
          <div class="kz-mbp">
            <div class="kz-laptop">
              <span class="kz-mbp-cam" aria-hidden="true"></span>
              <div class="kz-laptop-scr" style="background:radial-gradient(circle at 50% 35%,#1e3a8a,#060c18)"><div class="kz-l-top"><span>Klynzo ERP OS</span><span>22 Isolated Modules</span><span>✦ AI</span></div><div style="text-align:center;padding:34px 10px"><b style="font-size:24px;display:block;margin-bottom:8px">Enterprise Glass Workspace</b><span style="opacity:.8;font-size:13px">Dedicated Desktop &amp; Android ERP App · Web /erp</span></div><div class="kz-l-dock">▦ 🛒 📦 💳 ✦</div></div>
              <span class="kz-mbp-chin" aria-hidden="true">MacBook Pro</span>
            </div>
            <div class="kz-mbp-hinge" aria-hidden="true"></div>
            <div class="kz-mbp-base" aria-hidden="true"></div>
          </div>
        </div>
      </section>

      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd"><h2>${t('প্রতিটি বিভাগের জন্য তৈরি।', 'Built for every department.')}</h2><p>${t('প্রতিটি মডিউল একটি পূর্ণাঙ্গ সমাধান, ছোটখাটো প্লাগইন নয় — আর সবগুলো নিজে থেকেই লাইভ ডেটা শেয়ার করে।', 'Every module is a full isolated multi-subpage app sharing live data.')}</p></div>
          ${groups.map(([title, sub, mods]) => `
            <div style="margin-bottom:54px">
              <div style="text-align:center;margin-bottom:26px"><h3 style="font-size:28px;margin:0 0 6px">${title}</h3><p style="margin:0;color:var(--muted)">${sub}</p></div>
              <div class="kz-mod6">${mods.map(([c, ic, nm, ds]) => `
                <div class="kz-mod-card"><div class="kz-sq-ico" style="background:${c}">${ic}</div><h3>${nm}</h3><p>${ds}</p>
                  <div style="display:flex;gap:8px;margin-top:8px"><a class="kz-btn pri" style="height:36px;padding:0 15px;font-size:12.5px" href="/erp">↓ ${t('চালু করুন', 'Open')}</a><button type="button" class="kz-btn" style="height:36px;padding:0 14px;font-size:12.5px" data-view="pricing">${t('মূল্য ›', 'Pricing ›')}</button></div>
                </div>`).join('')}</div>
            </div>`).join('')}

          <div class="kz-sec-hd" style="margin-top:20px"><h2>${t('কেন Klynzo ERP', 'Why Klynzo ERP')}</h2></div>
          <div class="kz-grid4">
            ${[['⚡',t('রিয়েল-টাইম সিঙ্ক','Real-Time Sync'),t('একটি বিক্রি সাথে সাথে স্টক আর P&L আপডেট করে।','Every sale immediately updates stock & P&L.')],['🔒',t('বায়োমেট্রিক নিরাপত্তা','Biometric Lock'),t('ফিঙ্গারপ্রিন্ট লক স্ক্রিন ও রোল অনুযায়ী অ্যাক্সেস।','WebAuthn Fingerprint lock & role access.')],['💻',t('ওয়েব, ডেস্কটপ ও Android','Web, Desktop & Android'),t('klynzo.pages.dev/erp এবং আলাদা Desktop ও Android ERP অ্যাপ।','Dedicated standalone ERP app on every OS.')],['🤖',t('Autonomous AI Copilot','Autonomous AI Copilot'),t('ভয়েস ও চ্যাটে PO, খরচ, কুপন ও ফোরকাস্ট তৈরি।','Create POs, expenses & forecasts via voice.')]].map(([ic,h,d]) => `<div class="kz-card"><span style="font-size:24px">${ic}</span><h3>${h}</h3><p>${d}</p></div>`).join('')}
          </div>
        </div>
      </section>
      ${renderMarqueeAndFooter()}`;
  };

  // ═══════════════════════════════════════════════════════════
  // VIEW 3: B2B MARKET INFO PAGE (IMG_4055 – IMG_4060)
  // ═══════════════════════════════════════════════════════════
  const renderB2bPage = () => `
    <section class="kz-hero">
      <div class="kz-wrap kz-hero-grid">
        <div>
          <h1>${t('আজই আপনার স্টোরের পণ্য <span class="hl">Klynzo বি২বি</span> প্ল্যাটফর্মের সাথে যুক্ত করুন', 'Connect your store to <span class="hl">Klynzo B2B</span> Market today')}</h1>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin:18px 0">
            ${[['🔄',t('স্টোরের সাথে সিঙ্ক','Synced to Store')],['🏷',t('পাইকারি দাম ও MOQ','Wholesale & MOQ')],['⚡',t('অর্ডার আপনার ইআরপিতে','Orders in Your ERP')]].map(([ic,tx]) => `<span style="padding:7px 14px;border-radius:999px;background:var(--surface);border:1px solid var(--line);font-size:13px;font-weight:750">${ic} ${tx}</span>`).join('')}
          </div>
          <div class="kz-hero-acts">
            <a class="kz-btn pri" href="/erp">${t('আপনার স্টোর যুক্ত করুন →', 'Connect from ERP →')}</a>
            <a class="kz-btn outline" href="/b2b">${t('মার্কেট খুলুন ↗', 'Open Live B2B Market ↗')}</a>
          </div>
        </div>
        <div class="kz-win">
          <div class="kz-win-bar"><div class="kz-dots"><i style="background:#ef4444"></i><i style="background:#f59e0b"></i><i style="background:#10b981"></i></div><div class="kz-url-pill">klynzo.pages.dev/b2b</div><span></span></div>
          <div class="kz-win-body" style="display:grid;gap:14px">
            <div style="padding:14px;border-radius:14px;background:linear-gradient(120deg,#064e3b,#0f766e);color:#fff"><b>🏢 Klynzo B2B Wholesale Live</b><div style="font-size:12.5px;opacity:.85">Controlled directly from Klynzo ERP · Bulk Quote (RFQ) Active</div></div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
              <div style="padding:12px;border-radius:12px;background:var(--surface-2)"><b>Wholesale Pricing</b><div style="font-size:12px;color:var(--subtle)">Custom dealer price &amp; MOQ per SKU</div></div>
              <div style="padding:12px;border-radius:12px;background:var(--surface-2)"><b>Shopping AI Pro</b><div style="font-size:12px;color:var(--subtle)">Budget finder, Visual Match &amp; 6 Voices</div></div>
            </div>
            <a href="/b2b" class="kz-btn pri" style="width:100%">${t('লাইভ বি২বি মার্কেটে প্রবেশ করুন ↗', 'Enter Live B2B Market ↗')}</a>
          </div>
        </div>
      </div>
    </section>

    <section class="kz-sec">
      <div class="kz-wrap">
        <div class="kz-sec-hd"><h2>${t('খুচরা থেকে আলাদা', 'Built differently from retail')}</h2><p>${t('ব্যবসায়ী ক্রেতাদের আলাদা দাম, ডিলার অ্যাকাউন্ট আর বাল্ক কোট দরকার — তাই বি২বি অর্ডার আলাদাভাবে চলে।', 'Business buyers need wholesale tiers, credit terms & RFQ quotes.')}</p></div>
        <div class="kz-grid4">
          ${[['🏢',t('পার্টনার অ্যাকাউন্ট','Partner Accounts'),t('পাইকারি ক্রেতারা আলাদা ডিলার টিয়ার, ক্রেডিট লিমিট ও অর্ডার হিস্ট্রি পান।','Dedicated dealer tiers, credit limits & order history.')],['📦',t('বি২বি অর্ডারের ধাপ','Bulk RFQ Checkout'),t('বড় ও বারবার দেওয়া পাইকারি অর্ডারের জন্য সরাসরি কোটেশন ও প্রফর্মা ইনভয়েস।','Bulk RFQ quotes with counter-offers & proforma invoices.')],['↻',t('ERP-এর সাথে সিঙ্ক করা','Live ERP Sync'),t('লিস্টিং, ব্যানার, দাম আর স্টক আসে ERP-এর B2B কন্ট্রোল মডিউল থেকে।','Banners, pricing & stock flow live from ERP B2B Control.')],['✓',t('যাচাই করা বিক্রেতা','Verified Dealers'),t('ট্রেড লাইসেন্স KYC যাচাই করে নিরাপদ বি২বি লেনদেন নিশ্চিত করুন।','Trade-license KYC approval for trusted wholesale trade.')]].map(([ic,h,d]) => `<div class="kz-card"><span style="font-size:24px">${ic}</span><h3>${h}</h3><p>${d}</p></div>`).join('')}
        </div>

        <!-- Blue App CTA Banner (IMG_4057) -->
        <div class="kz-b2b-cta-box">
          <div>
            <h2 style="font-size:clamp(28px,4vw,42px);margin:0 0 12px">Klynzo Market ${t('অ্যাপ নিন', 'App')}</h2>
            <p style="margin:0 0 22px;opacity:.9;font-size:15.5px">${t('ফোন থেকেই পাইকারি পণ্য দেখুন, অর্ডার দিন আর ট্র্যাক করুন। আলাদা Android ও Desktop অ্যাপ।', 'Browse wholesale catalogs, request quotes & track deliveries on Android & Desktop.')}</p>
            <div style="display:flex;gap:12px;flex-wrap:wrap">
              <a class="kz-btn" style="background:#fff;color:#0b6bcb;border:0" href="/downloads">↓ ${t('ডাউনলোড করুন Android', 'Download Android APK')}</a>
              <a class="kz-btn" style="background:rgba(255,255,255,.15);color:#fff;border-color:rgba(255,255,255,.35)" href="/b2b">${t('ওয়েবে ব্যবহার করুন ↗', 'Open on Web ↗')}</a>
            </div>
          </div>
          <div style="text-align:center;font-size:84px">📱</div>
        </div>

        <div class="kz-sec-hd"><h2>${t('যেভাবে কাজ করে', 'How It Works')}</h2></div>
        <div class="kz-grid4">
          ${[['1',t('বিক্রেতারা ERP-এ পণ্য তালিকাভুক্ত করেন','List products in ERP'),t('পণ্য, পাইকারি দাম ও MOQ সেট করা হয় ERP-তে।','Set wholesale price & MOQ in ERP.')],['2',t('ক্রেতারা পার্টনার অ্যাকাউন্ট খোলেন','Buyers join as Partners'),t('পাইকারি ক্রেতারা KYC ভেরিফাইড ডিলার হন।','Wholesale dealers get approved & tiered.')],['3',t('পার্টনাররা অর্ডার বা RFQ দেন','Submit Bulk Orders / RFQs'),t('বাল্ক কোটেশন বা সরাসরি অর্ডার প্লেস করেন।','Send bulk quote requests directly from /b2b.')],['4',t('ERP সবসময় হালনাগাদ থাকে','ERP stays live synced'),t('অর্ডার, স্টক ও ইনভয়েস সাথে সাথে ERP-তে যুক্ত হয়।','Orders, stock & P&L update instantly.')]].map(([n,h,d]) => `<div class="kz-card"><span style="width:32px;height:32px;border-radius:50%;background:var(--brand-soft);color:var(--brand);display:grid;place-items:center;font-weight:900">${n}</span><h3>${h}</h3><p>${d}</p></div>`).join('')}
        </div>
      </div>
    </section>
    ${renderMarqueeAndFooter()}`;

  // ═══════════════════════════════════════════════════════════
  // VIEW 4: KLYNZO AI PAGE (IMG_4061 – IMG_4066)
  // ═══════════════════════════════════════════════════════════
  const AI_CAPS = [
    { ico:'👥', title:'People & HRM', pts:['Check today attendance & biometric punches','View department headcount & monthly payroll','Add staff records or follow-up tasks'], qs:['"Who is absent today?"','"What is this month\'s payroll total?"'] },
    { ico:'📦', title:'Store & Inventory', pts:['Detect low-stock SKUs across all branches','Calculate live total inventory valuation','Jump straight to Barcode Label Studio'], qs:['"Which products are low on stock?"','"Show inventory capital risk"'] },
    { ico:'🛒', title:'Purchase & POs', pts:['Auto-generate supplier POs for low-stock items','Track pending POs and supplier payables','Open Purchase Analytics with 1 command'], qs:['"Create PO for low stock items"','"Show supplier payables"'] },
    { ico:'💳', title:'Sales, CFO & Accounts', pts:['Instant P&L breakdown & net margin analysis','30-day revenue forecast with sparkline chart','Log OpEx expenses directly by voice or text'], qs:['"Add expense 4500 for Store Rent"','"Project 30-day revenue forecast"'] },
    { ico:'📣', title:'Growth & B2B Market', pts:['Generate Bangla + English FB/IG Ad Copy','Draft WhatsApp VIP promo broadcasts','Create live promo coupons & open B2B RFQs'], qs:['"Create coupon EID25 25% off"','"Open B2B Market Control"'] },
    { ico:'🎙', title:'Gemini Neural Voice', pts:['6 Studio Gemini Neural Voices (Aoede, Kore, Puck, Charon, Zephyr, Leda)','Hands-free Bangla & English auto-listen loop','Tap orb anytime to interrupt and speak'], qs:['"POS khulo"','"Ajker sales koto?"'] },
  ];

  const renderAiPage = () => {
    const cap = AI_CAPS[aiTab];
    return `
      <section class="kz-hero">
        <div class="kz-wrap kz-hero-grid">
          <div>
            <h1>${t('কথা বলুন <span class="hl">Klynzo AI</span>-এর সাথে,<br>ব্যবসা সামলাবে নিজেই', 'Meet <span class="hl">Klynzo AI</span>,<br>the Copilot that runs your ERP')}</h1>
            <div style="display:flex;gap:8px;flex-wrap:wrap;margin:18px 0">
              ${[['🔊','Speaks with you'],['📝','Creates records'],['✏️','Edits your data'],['📈','Gives CFO forecasts']].map(([ic,lb]) => `<span style="padding:7px 14px;border-radius:999px;background:var(--surface);border:1px solid var(--line);font-size:13px;font-weight:750">${ic} ${lb}</span>`).join('')}
            </div>
            <div class="kz-hero-acts">
              <a class="kz-btn pri" href="/erp">${t('Klynzo AI চালু করুন →', 'Try Klynzo AI Live →')}</a>
              <a class="kz-btn outline" href="/b2b">${t('শপিং AI দেখুন', 'Try Shopping AI')}</a>
            </div>
          </div>
          <div style="text-align:center">
            <div style="width:260px;height:260px;margin:0 auto;border-radius:50%;background:radial-gradient(circle at 35% 30%,#60a5fa,#4f46e5 55%,#0f172a);display:grid;place-items:center;box-shadow:0 0 0 24px rgba(59,130,246,.1),0 28px 60px -16px rgba(79,70,229,.7);color:#fff">
              <div style="text-align:center"><div style="font-size:66px">✦</div><b style="font-size:18px;letter-spacing:.04em">KLYNZO AI</b><div style="font-size:12px;opacity:.8">6 Gemini Neural Voices</div></div>
            </div>
          </div>
        </div>
      </section>

      <section class="kz-sec">
        <div class="kz-wrap">
          <div class="kz-sec-hd"><h2>${t('বলুন, Klynzo AI করে দেবে', 'Say it, and Klynzo AI does it')}</h2></div>
          <div class="kz-grid4">
            ${[['🔊','Speaks with you','Press the orb and talk in Bangla or English. Klynzo AI replies aloud with Gemini Neural TTS.','"Ajker total sales koto?"'],['📝','Creates records','Create Purchase Orders, Expenses, Coupons, or Kanban Tasks just by saying it.','"Add expense 4500 for Store Rent"'],['⚡','Navigates 22 modules','Jump instantly to POS, P&L, Barcode Studio, B2B Control, or Dark Mode.','"POS khulo"'],['📈','CFO Forecasts','Reads live sales, POs, stock & OpEx to compute your Business Health Score & 30d forecast.','"Show 30-day revenue forecast"']].map(([ic,h,d,q]) => `<div class="kz-card"><span style="font-size:24px">${ic}</span><h3>${h}</h3><p>${d}</p><div style="margin-top:auto;padding-top:10px;font-size:12.5px;color:var(--brand);font-style:italic">🎙 ${q}</div></div>`).join('')}
          </div>

          <div class="kz-sec-hd" style="margin-top:64px"><h2>${t('আপনার ERP-তে Klynzo AI যা করতে পারে', 'What Klynzo AI can do in your ERP')}</h2></div>
          <div class="kz-split-ai">
            <div style="display:grid;gap:8px;align-content:start">
              ${AI_CAPS.map((c, i) => `<button type="button" data-aitab="${i}" style="display:flex;align-items:center;gap:12px;padding:13px 16px;border-radius:14px;border:1.5px solid ${i===aiTab?'var(--brand)':'var(--line)'};background:${i===aiTab?'var(--brand-soft)':'var(--surface)'};color:var(--ink);font-weight:750;font-size:14px;cursor:pointer;text-align:left"><span>${c.ico}</span><span>${c.title}</span></button>`).join('')}
            </div>
            <div class="kz-card" style="padding:28px;justify-content:space-between">
              <div>
                <div style="display:flex;align-items:center;gap:10px;margin-bottom:16px"><span style="font-size:26px">${cap.ico}</span><h3 style="font-size:22px">${cap.title}</h3><span style="padding:4px 10px;border-radius:99px;background:var(--brand-soft);color:var(--brand);font-size:11.5px;font-weight:800">Ask &amp; Execute</span></div>
                <div style="display:grid;gap:10px;margin-bottom:20px">${cap.pts.map(pt => `<div style="font-size:15px;color:var(--muted)">✓ ${pt}</div>`).join('')}</div>
              </div>
              <div style="display:flex;gap:10px;flex-wrap:wrap">${cap.qs.map(q => `<span style="padding:10px 14px;border-radius:12px;background:var(--brand-soft);color:var(--brand);font-size:13px;font-weight:700">🎙 ${q}</span>`).join('')}</div>
            </div>
          </div>

          <!-- 3 Steps (IMG_4066) -->
          <div class="kz-sec-hd" style="margin-top:64px"><h2>${t('তিন ধাপে প্রস্তুত', 'Ready in three steps')}</h2></div>
          <div class="kz-grid3">
            ${[['ধাপ ১','Open Klynzo ERP','Sign in on Web (/erp), Desktop, or Android ERP app.'],['ধাপ ২','Tap ✦ Business AI','Choose Copilot, CFO Analyst, Growth Studio, or Live Voice mode.'],['ধাপ ৩','Speak or Type','Ask in Bangla or English — Klynzo AI executes actions live across all 22 modules.']].map(([s,h,d]) => `<div class="kz-card"><span class="kz-eyebrow">${s}</span><h3>${h}</h3><p>${d}</p></div>`).join('')}
          </div>
        </div>
      </section>
      ${renderMarqueeAndFooter()}`;
  };

  // ═══════════════════════════════════════════════════════════
  // VIEW 5: HARDWARE PAGE (IMG_4067 – IMG_4080)
  // ═══════════════════════════════════════════════════════════
  const HW_STACKS = [
    ['মাইক্রোকন্ট্রোলার', ['ESP32','ESP32-S3','ESP8266','STM32','Arduino','Raspberry Pi','Raspberry Pi Pico','nRF52840','ATmega328P','RP2040']],
    ['সেন্সর ও বায়োমেট্রিক', ['R307 Optical Fingerprint','WebAuthn Touch ID','Face ID / Hello','RFID 13.56 MHz','1D/2D QR Imager','Cash Drawer Pulse']],
    ['কানেক্টিভিটি', ['WebUSB Direct','Bluetooth BLE','LAN Port 9100','Wi-Fi TCP/IP','Serial / RS-232','MQTT Cloud']],
    ['পেরিফেরাল', ['80mm Thermal ESC/POS','58mm Portable Printer','10" / 15" Customer Display','Touch POS Terminal','Barcode Label Printer','Door Access Relay']],
  ];

  const renderHardwarePage = () => `
    <section class="kz-hero">
      <div class="kz-wrap kz-hero-grid">
        <div>
          <h1>${t('যে ডিভাইসগুলো সরাসরি যুক্ত হয় <span class="hl">আপনার ইআরপির সাথে</span>', 'Devices that plug <span class="hl">straight into your ERP</span>')}</h1>
          <p style="font-size:15.5px;color:var(--muted);margin:0 0 20px">${t('পিওএস টার্মিনাল, ফিঙ্গারপ্রিন্ট মেশিন, বারকোড রিডার আর থার্মাল রসিদ প্রিন্টার — লাগিয়ে দিলেই Klynzo-র সাথে সাথে কাজ শুরু করে।', 'POS terminals, fingerprint scanners, barcode readers & thermal receipt printers work out-of-the-box with Klynzo ERP.')}</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px">
            <button type="button" class="kz-btn pri" id="kzHwTalk">${t('ডিভাইস সম্পর্কে জানতে চান →', 'Talk to Hardware Team →')}</button>
            <a class="kz-btn outline" href="/erp">${t('প্রিন্টার সেটিংস খুলুন', 'Open Printer Manager')}</a>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">${['USB','Wi-Fi','Bluetooth','LAN 9100','Serial / RS-232'].map(p => `<span style="padding:5px 12px;border-radius:999px;border:1px solid var(--line);background:var(--surface);font-size:12px;font-weight:700">${p}</span>`).join('')}</div>
        </div>
        <div class="kz-grid2">
          ${[['🖥',t('পুরো কাউন্টার সেট','Full Counter POS'),t('বিক্রয় ও পিওএস','Sales & POS')],['👆',t('ফিঙ্গারপ্রিন্ট ইউনিট','Fingerprint Scanner'),t('এইচআর হাজিরা','HRM Attendance')],['🔫',t('বারকোড স্ক্যানার','Barcode Scanner'),t('স্টোর ও স্টক','Store & Stock')],['🧾',t('রসিদ প্রিন্টার 80mm','80mm Receipt Printer'),t('বিক্রয়ের রসিদ','Thermal Receipts')]].map(([ic,nm,tg]) => `<div class="kz-card" style="text-align:center;align-items:center"><div style="font-size:44px">${ic}</div><b>${nm}</b><span style="font-size:11.5px;padding:3px 10px;border-radius:99px;background:var(--brand-soft);color:var(--brand);font-weight:750">↔ ${tg}</span></div>`).join('')}
        </div>
      </div>
    </section>

    <section class="kz-sec">
      <div class="kz-wrap">
        <div class="kz-sec-hd"><span class="kz-eyebrow">${t('সামঞ্জস্যপূর্ণ ডিভাইস', 'COMPATIBLE HARDWARE')}</span><h2>${t('হার্ডওয়্যার সাপোর্ট আগে থেকেই আছে।', 'Hardware support built right in.')}</h2><p>${t('কোনো আলাদা ড্রাইভার বা মিডলওয়্যার লাগে না — WebUSB, BLE বা LAN দিয়ে সরাসরি সেটআপ করুন।', 'No extra middleware — plug in via WebUSB, BLE, or LAN 9100.')}</p></div>
        <div class="kz-grid2">
          ${[[t('পয়েন্ট অফ সেল','POS'),t('পিওএস টার্মিনাল','POS Terminal'),t('অ্যান্ড্রয়েড ও উইন্ডোজ পিওএস, থার্মাল রসিদ প্রিন্টার, ক্যাশ ড্রয়ার খোলার সুবিধা এবং কাস্টমার ডিসপ্লে।','Android & Windows POS bundle with thermal printer, cash drawer pulse & customer display.')],[t('বায়োমেট্রিক','BIOMETRIC'),t('ফিঙ্গারপ্রিন্ট স্ক্যানার','Fingerprint Scanner'),t('R307 অপটিক্যাল সেন্সর, ESP32 Wi-Fi/BLE এবং WebAuthn — এক ছোঁয়ায় হাজিরা সরাসরি বেতনে সিঙ্ক হয়।','R307 optical sensor, ESP32 & WebAuthn — instant attendance synced directly to payroll.')],[t('স্ক্যানিং','SCANNING'),t('বারকোড ও কিউআর স্ক্যানার','Barcode & QR Scanner'),t('1D / 2D / QR তারযুক্ত USB ও ব্লুটুথ স্ক্যানার — লাগালেই চালু, ইনভেন্টরি ও POS-এ তাৎক্ষণিক স্ক্যান।','Wired USB & wireless Bluetooth 1D/2D/QR scanners connected straight to Inventory & POS.')],[t('প্রিন্টিং','PRINTING'),t('80mm ও 58mm রসিদ প্রিন্টার','80mm & 58mm Receipt Printer'),t('অটো কাটার, USB · LAN · Wi-Fi · Bluetooth ESC/POS এবং রসিদে নিজের লোগো ছাপানোর সুবিধা।','Auto-cutter, USB/LAN/BLE ESC/POS with custom business logo & receipt footer.')],[t('ডিসপ্লে','DISPLAY'),t('কাস্টমার ডিসপ্লে 10" ও 15"','Customer Display 10" & 15"'),t('ক্রেতার দিকে রাখা দ্বিতীয় স্ক্রিন যেখানে অর্ডারের মোট দাম, পণ্যের বিবরণ আর অফার দেখা যায়।','Customer-facing second display showing live cart totals & promotional offers.')],[t('অ্যাক্সেস কন্ট্রোল','ACCESS CONTROL'),t('দরজার অ্যাক্সেস প্যানেল','RFID & PIN Door Access'),t('RFID 13.56 MHz ও পিন কিপ্যাড — শিফট অনুযায়ী প্রবেশের অনুমতি আর রিয়েল-টাইম অ্যাক্সেস লগ।','RFID 13.56 MHz + PIN door controller synced with shift schedules.')]].map(([ey,hd,ds]) => `<div class="kz-card"><span class="kz-eyebrow">${ey}</span><h3>${hd}</h3><p>${ds}</p></div>`).join('')}
        </div>

        <!-- Hardware Tech Matrix (IMG_4076) -->
        <div style="margin-top:60px">
          <span class="kz-eyebrow">${t('আমরা যা দিয়ে তৈরি করি', 'WHAT WE BUILD WITH')}</span>
          <h2 style="font-size:clamp(26px,3.6vw,38px);margin:0 0 18px">${t('যে হার্ডওয়্যার আমরা ভালোভাবে চিনি, তা দিয়েই তৈরি।', 'Built on battle-tested hardware platforms.')}</h2>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px">
            ${HW_STACKS.map(([nm], i) => `<button type="button" data-hwtab="${i}" class="kz-btn${i===hwTab?' pri':''}" style="height:40px;font-size:13px">${nm}</button>`).join('')}
          </div>
          <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:18px;overflow:hidden">
            ${HW_STACKS[hwTab][1].map(item => `<div style="background:var(--surface);padding:34px 16px;text-align:center;font-size:18px;font-weight:800;color:var(--subtle)">${item}</div>`).join('')}
          </div>
        </div>

        <!-- 4 Steps (IMG_4078) -->
        <div class="kz-sec-hd" style="margin-top:60px"><span class="kz-eyebrow">${t('যেভাবে কাজ করে', 'HOW IT WORKS')}</span><h2>${t('চার ধাপে চালু।', 'Live in four steps.')}</h2></div>
        <div class="kz-grid4">
          ${[['01',t('ডিভাইসটি লাগান','Plug it in'),t('USB, LAN, Bluetooth বা Wi-Fi দিয়ে যুক্ত করুন।','Connect via USB, LAN, Bluetooth or Wi-Fi.')],['02',t('সেটিংসে সেটআপ করুন','Configure in Settings'),t('Klynzo ERP → Settings → POS Printers / Biometrics খুলুন।','Open Settings → POS Printers or Biometrics.')],['03',t('মডিউলের সাথে যুক্ত করুন','Bind to Module'),t('প্রিন্টার POS-এর সাথে, ফিঙ্গারপ্রিন্ট HRM-এর সাথে যুক্ত করুন।','Bind printer to POS and scanner to HRM.')],['04',t('চালু ও সিঙ্কড','Live & Synced'),t('রসিদ, হাজিরা ও স্টক সাথে সাথে অডিট ট্রেইলসহ সিঙ্ক হয়।','Receipts, attendance & stock sync instantly.')]].map(([n,h,d]) => `<div class="kz-card"><b style="font-size:28px;color:var(--line)">${n}</b><h3>${h}</h3><p>${d}</p></div>`).join('')}
        </div>
      </div>
    </section>
    ${renderMarqueeAndFooter()}`;

  // ═══════════════════════════════════════════════════════════
  // VIEW 6: SOLUTIONS PAGE (IMG_4081 – IMG_4089)
  // ═══════════════════════════════════════════════════════════
  const renderSolutionsPage = () => `
    <section class="kz-hero">
      <div class="kz-wrap kz-hero-grid">
        <div>
          <h1>${t('সময়মতো ডেলিভারি হওয়া <span class="hl">সফটওয়্যার</span>, ঠিকঠাক চলা <span class="hl">হার্ডওয়্যার</span>', 'Software delivered on time, <span class="hl">hardware</span> that works')}</h1>
          <p style="font-size:15.5px;color:var(--muted);margin:0 0 22px">${t('ওয়েব, মোবাইল, ডেস্কটপ, ফার্মওয়্যার আর রোবটিক্স — একটি Klynzo টিমই ডিজাইন করে, তৈরি করে ও চালায়। প্রতি সপ্তাহে ডেমো আর হোস্টিং সাথেই থাকে।', 'Web, mobile, desktop, embedded firmware & robotics — designed, built & hosted by one engineering team.')}</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap">
            <button type="button" class="kz-btn pri" id="kzSolStart">🚀 ${t('প্রজেক্ট শুরু করুন', 'Start a Project')}</button>
            <a class="kz-btn outline" href="/erp">${t('আমাদের লাইভ ERP দেখুন →', 'See Our Live ERP →')}</a>
          </div>
        </div>
        <div class="kz-sol3">
          ${[['৩ সপ্তাহ',t('শুরু থেকে প্রথম লাইভ ভার্সন','Kickoff to first live release')],['প্রতি সপ্তাহে',t('আসল ভার্সনে ডেমো','Weekly live working demos')],['সাথেই থাকে',t('হোস্টিং, মনিটরিং ও সাপোর্ট','Hosting, monitoring & support')]].map(([b,s]) => `<div class="kz-card"><b style="font-size:24px;color:var(--brand)">${b}</b><small style="color:var(--muted)">${s}</small></div>`).join('')}
        </div>
      </div>
    </section>

    <section class="kz-sec">
      <div class="kz-wrap">
        <div class="kz-sec-hd"><span class="kz-eyebrow">${t('আমরা যা বানাই', 'WHAT WE BUILD')}</span><h2>${t('এক টিম, সব প্ল্যাটফর্ম।', 'One team, every platform.')}</h2></div>
        <div class="kz-grid3">
          ${[['</>','ওয়েব, মোবাইল ও ডেস্কটপ',t('সফটওয়্যার','Software'),t('ক্লাউড API, ওয়েব অ্যাপ, নেটিভ মোবাইল অ্যাপ ও ক্রস-প্ল্যাটফর্ম Electron ডেস্কটপ অ্যাপ।','Cloud APIs, web apps, native mobile & cross-platform Electron desktop apps.'),['React','TypeScript','Electron','Supabase','Node.js']],['🔌','ফার্মওয়্যার ও IoT হার্ডওয়্যার',t('এমবেডেড','Embedded & IoT'),t('রিয়েল-টাইম ফার্মওয়্যার, সেন্সর ইন্টিগ্রেশন, ব্যাটারি-অপ্টিমাইজড BLE/MQTT ক্লাউড ডিভাইস।','Real-time firmware, sensor integration & MQTT/BLE cloud-connected hardware.'),['C / C++','Rust','FreeRTOS','ESP32 / STM32','MQTT']],['🤖','মোশন, ভিশন ও অটোমেশন',t('রোবটিক্স','Robotics'),t('মোশন কন্ট্রোল, কম্পিউটার ভিশন, সেন্সর ফিউশন এবং ইন্ডাস্ট্রিয়াল PLC ইন্টিগ্রেশন।','Motion control, computer vision, sensor fusion & industrial PLC integration.'),['ROS 2','OpenCV','PLC','Simulation','Edge AI']]].map(([ic,ey,hd,ds,tags]) => `
            <div class="kz-card">
              <div style="width:44px;height:44px;border-radius:12px;background:var(--brand-soft);color:var(--brand);display:grid;place-items:center;font-weight:900">${ic}</div>
              <span class="kz-eyebrow" style="margin:6px 0 0">${ey}</span><h3>${hd}</h3><p>${ds}</p>
              <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px">${tags.map(tg => `<span style="padding:4px 10px;border-radius:99px;border:1px solid var(--line);font-size:11.5px;font-weight:700">${tg}</span>`).join('')}</div>
            </div>`).join('')}
        </div>

        <div class="kz-sec-hd" style="margin-top:60px"><h2>${t('দারুণ গতির জন্য তৈরি।', 'Engineered for speed.')}</h2></div>
        <div class="kz-grid4">
          ${[['5x',t('আমাদের নিজস্ব ইঞ্জিনিয়ারিং টুলের কারণে দ্রুত ডেলিভারি','Faster delivery with our own tooling')],['<200ms',t('API-এর গড় রেসপন্স টাইম','Average API response time')],['99.95%',t('চালু থাকা সিস্টেমগুলোর আপটাইম','Production system uptime')],['24/7',t('মাঠে বসানো ডিভাইসগুলো সঙ্গে সঙ্গে মনিটর করা হয়','Continuous device monitoring')]].map(([n,d]) => `<div class="kz-card"><b style="font-size:32px;color:var(--brand)">${n}</b><p>${d}</p></div>`).join('')}
        </div>

        <div style="margin-top:56px">
          <span class="kz-eyebrow">${t('আমাদের স্ট্যাক', 'OUR STACK')}</span>
          <h2 style="font-size:clamp(26px,3.6vw,38px);margin:0 0 18px">${t('আসল টুল, ফাঁকা বুলি নয়।', 'Real tools, zero fluff.')}</h2>
          <div class="kz-price-tbl">
            ${[['</> ফ্রন্টএন্ড','Next.js / React / TypeScript / Tailwind CSS / Cloudflare Pages'],['🗄 ব্যাকএন্ড','Node.js / Go / Supabase / Edge Functions / REST'],['📱 মোবাইল','Capacitor / Flutter / Android APK & AAB / iOS PWA'],['💻 ডেস্কটপ','Electron / Windows NSIS / macOS DMG / Linux AppImage'],['☁ ডেটা ও ইনফ্রা','PostgreSQL / Cloudflare Edge / Docker / GitHub Actions CI/CD'],['🔌 এমবেডেড ও IoT','C / C++ / Rust / FreeRTOS / ESP32 / STM32 / MQTT']].map(([k,v]) => `<div class="kz-prow" style="flex-wrap:wrap;gap:12px"><span>${k}</span><span style="color:var(--muted);font-weight:600;font-size:14px">${v}</span></div>`).join('')}
          </div>
        </div>

        <div style="margin-top:48px;padding:64px 28px;border-radius:28px;background:linear-gradient(135deg,#07142b,#1e293b);color:#fff;text-align:center">
          <span style="font-size:12.5px;opacity:.75">${t('কেন আমাদের বেছে নেবেন', 'WHY US')}</span>
          <h2 style="font-size:clamp(28px,4.5vw,48px);margin:12px auto 22px;max-width:740px">${t('আমরা কয়েক সপ্তাহে ডেলিভারি দিই, কয়েক মাসে নয়।', 'We ship in weeks, not months.')}</h2>
          <button type="button" class="kz-btn pri" id="kzSolCta2">${t('আমাদের সাথে কথা বলুন →', 'Talk to Us →')}</button>
        </div>
      </div>
    </section>
    ${renderMarqueeAndFooter()}`;

  // ═══════════════════════════════════════════════════════════
  // VIEW 7: PRICING PAGE (IMG_4091 – IMG_4095)
  // ═══════════════════════════════════════════════════════════
  const renderPricingPage = () => `
    <section class="kz-sec" style="padding-top:34px">
      <div class="kz-wrap">
        <div class="kz-shd" style="margin-bottom:24px">
          <div class="kz-pill">${t('স্বচ্ছ ও সাশ্রয়ী মূল্য', 'TRANSPARENT PRICING')}</div>
          <h1>${t('যতটুকু প্রয়োজন, ঠিক ততটুকুই', 'Pay only for what you use')}</h1>
          <p>${t('কোনো লুকানো চার্জ নেই। আজই বিনামূল্যে শুরু করুন এবং ব্যবসা বাড়ার সাথে সাথে মডিউল যোগ করুন।', 'No hidden fees. Start free today and activate more ERP modules as your business grows.')}</p>
        </div>
        <div style="padding:20px 24px;border-radius:18px;background:var(--brand-soft);border:1.5px solid rgba(37,99,235,.28);margin-bottom:36px">
          <b style="font-size:16px;color:var(--brand);display:block;margin-bottom:4px">✦ ${t('স্বাগতম অফার: 100% ছাড় আপনার প্রথম পেইড মডিউলে, ৬ মাস', 'Welcome Offer: 100% OFF your first paid module for 6 months')}</b>
          <span style="font-size:13px;color:var(--muted)">${t('প্রযোজ্য: ড্যাশবোর্ড, HRM, ক্রয়, বিক্রয়, পিওএস, বি২বি মার্কেট, হিসাবরক্ষণ, CRM, চ্যাট, নোট, স্টোর, এক্সেল, ক্যালকুলেটর, Marketing, Shipment, সাপোর্ট', 'Applies to Dashboard, HRM, Purchase, Sales & POS, B2B Market, Accounting, CRM, Chat, Notes, Store, Excel, Calculator, Marketing, Shipment & Support')}</span>
        </div>

        <h2 style="font-size:32px;margin:0 0 18px">${t('বান্ডেল', 'Bundles')}</h2>
        <div class="kz-grid3" style="margin-bottom:46px">
          <div class="kz-card"><h3>Complete Buy Sell</h3><div style="font-size:34px;font-weight:900;color:var(--brand);border-bottom:1px solid var(--line);padding-bottom:12px">${t('ফ্রি', 'Free')}</div><div style="display:grid;gap:7px;font-size:14px;color:var(--muted)"><span>✓ ক্রয় (Purchase)</span><span>✓ বিক্রয় ও পিওএস</span><span>✓ হিসাবরক্ষণ ও P&L</span><span>✓ স্টোর ও ইনভেন্টরি</span></div><a href="/erp" class="kz-btn pri" style="margin-top:12px">${t('ফ্রিতে শুরু করুন →', 'Start Free →')}</a></div>
          <div class="kz-card"><h3>Corporate Task</h3><div style="font-size:34px;font-weight:900;color:var(--brand);border-bottom:1px solid var(--line);padding-bottom:12px">${t('ফ্রি', 'Free')}</div><div style="display:grid;gap:7px;font-size:14px;color:var(--muted)"><span>✓ HRM ও বায়োমেট্রিক</span><span>✓ টিম চ্যাট</span><span>✓ নোট ও কানবান</span><span>✓ এক্সেল ও ক্যালকুলেটর</span></div><a href="/erp" class="kz-btn pri" style="margin-top:12px">${t('ফ্রিতে শুরু করুন →', 'Start Free →')}</a></div>
          <div class="kz-card" style="border-color:var(--brand)"><h3>B2B Wholesale Suite</h3><div style="font-size:34px;font-weight:900;color:#059669;border-bottom:1px solid var(--line);padding-bottom:12px">${t('ফ্রি', 'Free')}</div><div style="display:grid;gap:7px;font-size:14px;color:var(--muted)"><span>✓ B2B মার্কেট কন্ট্রোল</span><span>✓ পাইকারি মূল্য ও MOQ</span><span>✓ ডিলার KYC ও বাল্ক RFQ</span><span>✓ Klynzo AI Copilot v2</span></div><a href="/erp" class="kz-btn pri" style="margin-top:12px">${t('চালু করুন →', 'Activate →')}</a></div>
        </div>

        <h2 style="font-size:30px;margin:0 0 16px">${t('মডিউল অনুযায়ী মূল্য', 'Per-Module Pricing')}</h2>
        <div class="kz-price-tbl">
          <div class="kz-pcat">Finance</div>
          <div class="kz-prow"><span>হিসাবরক্ষণ (Accounting &amp; P&amp;L)</span><span style="text-align:right"><b>৳200</b><small style="display:block;font-size:11px;color:var(--subtle)">প্রতি মাসে</small></span></div>
          <div class="kz-pcat">Productivity</div>
          <div class="kz-prow"><span>ক্যালকুলেটর (Calculator &amp; EMI)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>এক্সেল (Multi-Sheet Excel)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>নোট ও চেকলিস্ট (Notes)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>Work Management (Kanban)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-pcat">Platform &amp; B2B</div>
          <div class="kz-prow"><span>টিম চ্যাট (Team Chat)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>স্টোর ও শাখা (Store &amp; Branches)</span><span style="text-align:right"><b>৳350</b><small style="display:block;font-size:11px;color:var(--subtle)">প্রতি মাসে</small></span></div>
          <div class="kz-prow"><span>সাপোর্ট হেল্পডেস্ক (Support Desk)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>বি২বি মার্কেট কন্ট্রোল (B2B Market)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-pcat">Core</div>
          <div class="kz-prow"><span>ড্যাশবোর্ড (Executive Dashboard)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-pcat">অপারেশনস (Operations)</div>
          <div class="kz-prow"><span>HRM ও বায়োমেট্রিক হাজিরা</span><span style="text-align:right"><b>৳500</b><small style="display:block;font-size:11px;color:var(--subtle)">প্রতি মাসে</small></span></div>
          <div class="kz-prow"><span>মার্কেটিং ও কুপন (Marketing)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>ক্রয় ও সাপ্লায়ার (Purchase)</span><span style="color:#059669">ফ্রি</span></div>
          <div class="kz-prow"><span>বিক্রয় ও পিওএস (Sales &amp; POS)</span><span style="text-align:right"><b>৳350</b><small style="display:block;font-size:11px;color:var(--subtle)">প্রতি মাসে</small></span></div>
          <div class="kz-prow"><span>শিপমেন্ট ও কুরিয়ার (Shipment)</span><span style="color:#059669">ফ্রি</span></div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px;flex-wrap:wrap;gap:12px">
          <span style="color:var(--muted)">${t('কোন মডিউল দরকার, নিশ্চিত নন?', 'Not sure which modules you need?')}</span>
          <button type="button" class="kz-link" data-view="erp">${t('প্রতিটি মডিউল কী করে দেখুন ↗', 'See what every module does ↗')}</button>
        </div>
      </div>
    </section>
    ${renderMarqueeAndFooter()}`;

  // ═══════════════════════════════════════════════════════════
  // VIEW 8: CAREERS JOB BOARD (IMG_4097 – IMG_4100)
  // ═══════════════════════════════════════════════════════════
  const JOBS = [
    { id: 'J1', badge: 'KZ', bg: '#ea580c', title: 'Delivery Rider', company: 'Klynzo Logistics', loc: 'Gulshan & Baridhara, Dhaka', dept: 'Delivery & Shipment', type: 'Contract', salary: '৳15,000 – 25,000', slots: '২ টি পদ খালি', desc: 'ঢাকার গুলশান ও বারিধারা এলাকায় পার্ট-টাইম বা ফুল-টাইম ডেলিভারি রাইডার নিয়োগ চলছে। নিজস্ব বাইক বা সাইকেল থাকলে অগ্রাধিকার।' },
    { id: 'J2', badge: 'KZ', bg: '#2563eb', title: 'POS & Counter Sales Executive', company: 'Klynzo Retail Flagship', loc: 'Dhanmondi, Dhaka', dept: 'Sales & POS', type: 'Full-Time', salary: '৳18,000 – 28,000', slots: '৩ টি পদ খালি', desc: 'Klynzo POS টার্মিনাল পরিচালনা, কাস্টমার সার্ভিস এবং দৈনিক স্টক ও ইনভয়েস ব্যবস্থাপনা।' },
    { id: 'J3', badge: 'B2', bg: '#059669', title: 'B2B Wholesale Account Manager', company: 'Klynzo B2B Market', loc: 'Banani, Dhaka', dept: 'B2B Operations', type: 'Full-Time', salary: '৳30,000 – 45,000', slots: '১ টি পদ খালি', desc: 'ভেরিফায়েড পাইকারি ডিলার অনবোর্ডিং, বাল্ক RFQ নেগোসিয়েশন এবং B2B গ্রোথ পরিচালনা।' },
  ];

  const renderCareersPage = () => {
    const list = JOBS.filter(j =>
      (!jobQ || (j.title + ' ' + j.company + ' ' + j.loc).toLowerCase().includes(jobQ.toLowerCase())) &&
      (jobType === 'all' || j.type === jobType) &&
      (jobDept === 'all' || j.dept === jobDept) &&
      (jobLoc === 'all' || j.loc.includes(jobLoc))
    );
    return `
      <div class="kz-wrap">
        <section class="kz-car-hero">
          <small style="opacity:.75;font-weight:700">${t('Klynzo-এ ক্যারিয়ার', 'Careers on Klynzo')}</small>
          <h1 style="font-size:clamp(32px,5vw,54px);margin:10px 0 12px">${t('আপনার পরের চাকরিটি খুঁজে নিন', 'Find your next career role')}</h1>
          <p style="opacity:.82;max-width:560px;margin:0 auto">${t('Klynzo ব্যবহার করে এমন প্রতিষ্ঠানের খালি পদ — শোরুম, হোলসেল, ডেলিভারি আর টেক টিম।', 'Open roles at businesses running on Klynzo — retail, wholesale, logistics & tech.')}</p>
          <div class="kz-car-search">
            <input id="kzJobSearch" value="${esc(jobQ)}" placeholder="${t('পদের নাম, প্রতিষ্ঠান বা শহর', 'Role, company or city')}">
            <button type="button" class="kz-btn pri" style="height:40px;border-radius:11px" id="kzJobFindBtn">${t('খুঁজুন', 'Search')}</button>
          </div>
          <div style="font-size:13px;opacity:.78">${list.length} ${t('টি খালি পদ · লাইভ নিয়োগ চলছে', 'open positions · actively hiring')}</div>
        </section>

        <section class="kz-sec" style="padding-top:40px">
          <h2 style="font-size:28px;margin:0 0 14px">${list.length} ${t('টি চাকরি এখন খালি', 'Jobs Open Now')}</h2>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:24px">
            ${[['all',t('সব ধরন','All Types')],['Full-Time','Full-Time'],['Contract','Contract']].map(([v,l]) => `<button type="button" data-jtype="${v}" class="kz-btn${jobType===v?' pri':''}" style="height:36px;font-size:13px">${l}</button>`).join('')}
          </div>
          <div class="kz-split-car">
            <div class="kz-card" style="gap:12px">
              <b>🎛 ${t('ফিল্টার', 'Filters')}</b>
              <label style="display:grid;gap:5px;font-size:12.5px;font-weight:700">${t('বিভাগ', 'Department')}<select id="kzJDept" style="padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink)"><option value="all">${t('সব', 'All')}</option><option${jobDept==='Delivery & Shipment'?' selected':''}>Delivery &amp; Shipment</option><option${jobDept==='Sales & POS'?' selected':''}>Sales &amp; POS</option><option${jobDept==='B2B Operations'?' selected':''}>B2B Operations</option></select></label>
              <label style="display:grid;gap:5px;font-size:12.5px;font-weight:700">${t('লোকেশন', 'Location')}<select id="kzJLoc" style="padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink)"><option value="all">${t('সব', 'All')}</option><option value="Dhaka"${jobLoc==='Dhaka'?' selected':''}>Dhaka</option><option value="Gulshan"${jobLoc==='Gulshan'?' selected':''}>Gulshan / Baridhara</option><option value="Dhanmondi"${jobLoc==='Dhanmondi'?' selected':''}>Dhanmondi</option></select></label>
            </div>
            <div style="display:grid;gap:14px">
              ${list.length ? list.map(j => `
                <div class="kz-card" style="flex-direction:row;align-items:flex-start;gap:16px;flex-wrap:wrap">
                  <div style="width:48px;height:48px;border-radius:13px;background:${j.bg};color:#fff;display:grid;place-items:center;font-weight:900;flex-shrink:0">${j.badge}</div>
                  <div style="flex:1;min-width:220px;display:grid;gap:6px">
                    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><b style="font-size:18px">${j.title}</b><button type="button" class="kz-btn pri" style="height:34px;padding:0 14px;font-size:12.5px" data-japply="${esc(j.title)}">${t('আবেদন করুন ↗', 'Apply ↗')}</button></div>
                    <small style="color:var(--subtle)">${j.company} · 📍 ${j.loc}</small>
                    <p style="font-size:13.5px;margin:4px 0">${j.desc}</p>
                    <div style="display:flex;gap:8px;flex-wrap:wrap;font-size:12px;font-weight:750">
                      <span style="padding:4px 10px;border-radius:99px;background:var(--surface-2)">⏱ ${j.type}</span>
                      <span style="padding:4px 10px;border-radius:99px;background:var(--surface-2)">🏢 ${j.dept}</span>
                      <span style="padding:4px 10px;border-radius:99px;background:#dcfce7;color:#15803d">💳 ${j.salary}</span>
                      <span style="padding:4px 10px;border-radius:99px;background:var(--brand-soft);color:var(--brand)">💼 ${j.slots}</span>
                    </div>
                  </div>
                </div>`).join('') : `<div class="kz-card" style="text-align:center;color:var(--subtle)">কোনো পদ পাওয়া যায়নি।</div>`}
            </div>
          </div>

          <div class="kz-sec-hd" style="margin-top:58px"><span class="kz-eyebrow">${t('যেভাবে কাজ করে', 'HOW IT WORKS')}</span><h2>${t('কয়েক মিনিটেই আবেদন করুন', 'Apply in minutes')}</h2></div>
          <div class="kz-grid3">
            ${[['ধাপ ১',t('পদ খুঁজুন','Find a Role'),t('পদের নাম, প্রতিষ্ঠান বা শহর দিয়ে খুঁজুন এবং ফিল্টার করুন।','Search by role, company, or location.')],['ধাপ ২',t('সরাসরি আবেদন করুন','Apply Directly'),t('আপনার তথ্য আর সিভি লিংক পাঠান — সরাসরি নিয়োগ টিমের কাছে যায়।','Submit your info directly to the hiring team.')],['ধাপ ৩',t('উত্তর পান','Get a Response'),t('প্রতিষ্ঠান Klynzo HRM-এ আবেদন দেখে ফোন বা ইমেইলে যোগাযোগ করে।','Employers review applications in Klynzo HRM.')]].map(([s,h,d]) => `<div class="kz-card"><span class="kz-eyebrow">${s}</span><h3>${h}</h3><p>${d}</p></div>`).join('')}
          </div>

          <div style="margin-top:46px;padding:38px 32px;border-radius:26px;background:linear-gradient(135deg,#07142b,#11254d);color:#fff;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap">
            <div style="max-width:560px"><h2 style="margin:0 0 8px;font-size:clamp(22px,3.2vw,32px)">${t('লোক নিচ্ছেন? Klynzo HR-এ একটি পদ প্রকাশ করুন, সেটি এখানে দেখা যাবে।', 'Hiring? Post a role in Klynzo HR and publish it here.')}</h2><p style="margin:0;opacity:.8;font-size:14px">${t('HRM থেকে সরাসরি চাকরির পোস্ট দিন এবং আবেদনগুলো পরিচালনা করুন।', 'Manage applicants directly inside Klynzo ERP HRM.')}</p></div>
            <a class="kz-btn pri" href="/erp">${t('চাকরির পোস্ট দিন →', 'Post a Job in ERP →')}</a>
          </div>
        </section>
      </div>
      ${renderMarqueeAndFooter()}`;
  };

  // ─── RENDER ROUTER & GLOBAL STATE SYNC ─────────────────────
  const syncI18nChrome = () => {
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const pair = I18N_NAV[el.dataset.i18n];
      if (pair) el.textContent = lang === 'en' ? pair[1] : pair[0];
    });
    const ll = $('kzLangLbl'); if (ll) ll.textContent = lang === 'en' ? 'EN' : 'বাং';
    document.documentElement.lang = lang === 'en' ? 'en' : 'bn';
  };

  const render = () => {
    syncI18nChrome();
    renderMegaMenu();
    document.querySelectorAll('.kz-nbtn[data-view], .kz-bd-btn[data-view]').forEach(b => {
      b.classList.toggle('active', b.dataset.view === view);
    });
    const root = $('kzViewRoot');
    if (view === 'home') root.innerHTML = renderHome();
    else if (view === 'erp') root.innerHTML = renderErpPage();
    else if (view === 'b2b') root.innerHTML = renderB2bPage();
    else if (view === 'ai') root.innerHTML = renderAiPage();
    else if (view === 'hardware') root.innerHTML = renderHardwarePage();
    else if (view === 'solutions') root.innerHTML = renderSolutionsPage();
    else if (view === 'pricing') root.innerHTML = renderPricingPage();
    else if (view === 'careers') root.innerHTML = renderCareersPage();
    if (location.hostname.endsWith('.pages.dev')) {
      document.querySelectorAll('a[href="/erp"]').forEach(a => a.setAttribute('href', 'https://erp.klynzo.pages.dev'));
      document.querySelectorAll('a[href="/b2b"]').forEach(a => a.setAttribute('href', 'https://b2b.klynzo.pages.dev'));
    }
  };

  const goView = v => {
    view = v;
    try { history.replaceState(null, '', v === 'home' ? '/' : '/#' + v); } catch (e) {}
    $('kzMegaMenu').classList.remove('open');
    $('kzMobModal').classList.remove('open');
    render();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Theme Init
  if (localStorage.getItem('klynzo-portal-theme') === 'dark') document.documentElement.classList.add('dark');

  // Event Delegation
  document.addEventListener('click', e => {
    const vbtn = e.target.closest('[data-view]');
    if (vbtn) { goView(vbtn.dataset.view); return; }

    if (e.target.closest('#kzModDropBtn')) {
      $('kzMegaMenu').classList.toggle('open');
      return;
    }
    if (!e.target.closest('#kzMegaMenu')) $('kzMegaMenu').classList.remove('open');

    if (e.target.closest('#kzLangBtn')) {
      lang = lang === 'bn' ? 'en' : 'bn';
      localStorage.setItem('klynzo-portal-lang', lang);
      render(); return;
    }
    if (e.target.closest('#kzThemeBtn')) {
      const dark = document.documentElement.classList.toggle('dark');
      localStorage.setItem('klynzo-portal-theme', dark ? 'dark' : 'light');
      return;
    }
    if (e.target.closest('#kzMobBtn') || e.target.closest('#kzAppsBtn')) {
      $('kzMobModal').classList.add('open'); return;
    }
    if (e.target.closest('#kzContactBtn') || e.target.closest('#kzDemoBtn') || e.target.closest('#kzFaqAskBtn') || e.target.closest('#kzHwTalk') || e.target.closest('#kzSolStart') || e.target.closest('#kzSolCta2')) {
      $('kzContactOk').style.display = 'none';
      $('kzContactModal').classList.add('open'); return;
    }
    if (e.target.closest('#kzCallBtn')) { $('kzCallModal').classList.add('open'); return; }
    if (e.target.closest('#kzCopyNum')) {
      navigator.clipboard?.writeText('+8801700000000').catch(()=>{});
      e.target.closest('#kzCopyNum').querySelector('span:last-child').textContent = '✓';
      return;
    }
    if (e.target.closest('.kz-mclose') || e.target.classList.contains('kz-modal')) {
      document.querySelectorAll('.kz-modal.open').forEach(m => m.classList.remove('open'));
      return;
    }

    // Home Carousel, Preview Tabs, Orbit, FAQ
    const hd = e.target.closest('[data-hdot]'); if (hd) { heroIdx = Number(hd.dataset.hdot); render(); return; }
    if (e.target.closest('#kzHeroPrev')) { heroIdx = (heroIdx + HERO_SLIDES.length - 1) % HERO_SLIDES.length; render(); return; }
    if (e.target.closest('#kzHeroNext')) { heroIdx = (heroIdx + 1) % HERO_SLIDES.length; render(); return; }
    const pt = e.target.closest('[data-ptab]'); if (pt) { prevTab = Number(pt.dataset.ptab); render(); return; }
    const ob = e.target.closest('[data-orb]'); if (ob) { orbitIdx = Number(ob.dataset.orb); render(); return; }
    const fq = e.target.closest('[data-faq]'); if (fq) { fq.closest('.kz-faq-item').classList.toggle('open'); return; }

    // ERP Platform, AI Tabs, Hardware Tabs, Careers
    const ep = e.target.closest('[data-eplat]'); if (ep) { erpPlat = ep.dataset.eplat; render(); return; }
    const at = e.target.closest('[data-aitab]'); if (at) { aiTab = Number(at.dataset.aitab); render(); return; }
    const ht = e.target.closest('[data-hwtab]'); if (ht) { hwTab = Number(ht.dataset.hwtab); render(); return; }
    const jt = e.target.closest('[data-jtype]'); if (jt) { jobType = jt.dataset.jtype; render(); return; }
    if (e.target.closest('#kzJobFindBtn')) { jobQ = $('kzJobSearch')?.value || ''; render(); return; }
    const ja = e.target.closest('[data-japply]');
    if (ja) {
      $('kzJobModalTitle').textContent = t('আবেদন করুন: ', 'Apply for: ') + ja.dataset.japply;
      $('kzJobOk').style.display = 'none';
      $('kzJobModal').classList.add('open');
      return;
    }
  });

  document.addEventListener('change', e => {
    if (e.target.id === 'kzJDept') { jobDept = e.target.value; render(); }
    if (e.target.id === 'kzJLoc') { jobLoc = e.target.value; render(); }
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      $('kzMegaMenu').classList.remove('open');
      document.querySelectorAll('.kz-modal.open').forEach(m => m.classList.remove('open'));
    }
    if (e.key === 'Enter' && e.target.id === 'kzJobSearch') { jobQ = e.target.value; render(); }
  });

  $('kzContactForm')?.addEventListener('submit', e => {
    e.preventDefault();
    const ok = $('kzContactOk');
    ok.style.display = 'block';
    ok.textContent = t('✓ ধন্যবাদ! Klynzo টিম শীঘ্রই আপনার সাথে যোগাযোগ করবে।', '✓ Thank you! The Klynzo team will contact you shortly.');
    e.target.reset();
    setTimeout(() => $('kzContactModal').classList.remove('open'), 1500);
  });
  $('kzJobForm')?.addEventListener('submit', e => {
    e.preventDefault();
    const ok = $('kzJobOk');
    ok.style.display = 'block';
    ok.textContent = t('✓ আপনার আবেদন Klynzo HR-এ জমা হয়েছে!', '✓ Application submitted to Klynzo HR!');
    e.target.reset();
    setTimeout(() => $('kzJobModal').classList.remove('open'), 1500);
  });

  // Gentle auto-advance on hero carousel while on Home
  setInterval(() => {
    if (view === 'home' && !document.hidden && !document.querySelector('.kz-modal.open')) {
      heroIdx = (heroIdx + 1) % HERO_SLIDES.length;
      const stage = document.querySelector('.kz-car-card');
      if (stage) render();
    }
  }, 6500);

  render();
})();
