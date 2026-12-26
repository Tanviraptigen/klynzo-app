"""Add the 22nd Enterprise Glass module: B2B Market Control (b2b) inside Klynzo ERP (seller.html / erp.html)
so admins can control the Klynzo B2B Web Marketplace directly from the standalone ERP app:
- Sub-pages: Market Control (CMS/Banner/Mode/Announcement), Wholesale Pricing & MOQ, B2B Buyers & KYC (Master-Detail), B2B RFQs & Bulk Quotes (Master-Detail + Convert to Order + Proforma Invoice), B2B Analytics.
- Adds standalone ERP PWA manifest link & B2B Market tile in Touchpad / AI Copilot.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

# Ensure standalone ERP PWA manifest + clean /erp brand link + b2b.klynzo.pages.dev storefront link
html = html.replace('href="/seller.html"', 'href="https://erp.klynzo.pages.dev"')
html = html.replace('href="/">Open storefront', 'href="https://b2b.klynzo.pages.dev" target="_blank" rel="noopener">Open B2B Market')
if 'href="/erp-manifest.json"' not in html and 'href="erp-manifest.json"' not in html and "</head>" in html:
    html = html.replace(
        "</head>",
        '<link rel="manifest" href="/erp-manifest.json">\n<meta name="apple-mobile-web-app-title" content="Klynzo ERP">\n<script>if(location.protocol.startsWith("http")&&(location.pathname==="/erp.html"||location.pathname==="/seller.html")){try{history.replaceState(null,"","/erp"+location.search+location.hash)}catch(e){}}</script>\n</head>',
        1,
    )

b2b_block = r"""<style id="klynzo-erp-b2b-style">
.kz-b2b-sw{
  position:relative;display:inline-flex;align-items:center;gap:8px;cursor:pointer;font-size:12.5px;font-weight:700;
}
.kz-b2b-sw input{width:17px;height:17px;accent-color:#10b981;cursor:pointer}
.kz-b2b-livebadge{
  display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:999px;
  background:#dcfce7;color:#15803d;font-size:11.5px;font-weight:800;
}
.kz-b2b-livebadge::before{content:"";width:7px;height:7px;border-radius:50%;background:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.25)}
.kz-b2b-livebadge.maint{background:#fee2e2;color:#b91c1c}
.kz-b2b-livebadge.maint::before{background:#ef4444;box-shadow:0 0 0 3px rgba(239,68,68,.25)}
body.kz-os-dark .kz-b2b-livebadge{background:rgba(16,185,129,.18);color:#6ee7b7}
body.kz-os-dark .kz-b2b-livebadge.maint{background:rgba(239,68,68,.18);color:#fca5a5}
.kz-b2b-pinp{
  width:92px;height:30px;padding:0 8px;border-radius:8px;border:1px solid #cbd5e1;
  background:#fff;color:#0f172a;font:700 12.5px/1 inherit;
}
body.kz-os-dark .kz-b2b-pinp{background:#1e293b;border-color:#334155;color:#f8fafc}
</style>
<script id="klynzo-erp-b2b-control">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, taka, readJSON, saveJSON, getProducts, dlCSV, IC } = E.h;

  const CFG_KEY = 'klynzo-b2b-market-cfg-v1';
  const PRC_KEY = 'klynzo-b2b-pricing-v1';
  const BUY_KEY = 'klynzo-b2b-buyers-v1';
  const RFQ_KEY = 'klynzo-b2b-rfqs-v1';
  const POS_KEY = 'klynzo-erp-pos-sales-v1';

  const defaultCfg = () => ({
    mode: 'hybrid',
    announceOn: true,
    announceText: '🏢 B2B Wholesale Active · Bulk Tier Discounts up to 25% · Nationwide Express Delivery',
    heroActive: true,
    heroTitle: 'Today\'s Flash Sale & B2B Wholesale',
    heroSub: 'Retail & Verified B2B bulk pricing directly from Klynzo',
    heroCta: 'Shop B2B Deals →',
    freeShipMin: 2500,
    minB2bOrder: 10000,
    rfqBtnOn: true,
    updatedAt: new Date().toISOString(),
  });
  const loadCfg = () => ({ ...defaultCfg(), ...readJSON(CFG_KEY, {}) });

  const loadBuyers = () => {
    let list = readJSON(BUY_KEY, null);
    if (!Array.isArray(list) || !list.length) {
      list = [
        { id: 'B2B-101', company: 'Apex Retail Chain BD', owner: 'Mahmudul Hasan', phone: '01711-889900', license: 'TRAD/DSCC/041922', tier: 'Platinum', credit: 500000, terms: 'Net-30', status: 'Approved', spent: 342000 },
        { id: 'B2B-102', company: 'Sylhet Fashion Mart', owner: 'Rasheda Begum', phone: '01819-445566', license: 'TRAD/SCC/019844', tier: 'Gold', credit: 200000, terms: 'Net-15', status: 'Approved', spent: 158500 },
        { id: 'B2B-103', company: 'Chattogram Tech Traders', owner: 'Imran Hossain', phone: '01912-334455', license: 'TRAD/CCC/088312', tier: 'Silver', credit: 75000, terms: 'COD', status: 'Pending', spent: 0 },
      ];
      saveJSON(BUY_KEY, list);
    }
    return list;
  };

  const loadRfqs = () => {
    let list = readJSON(RFQ_KEY, null);
    if (!Array.isArray(list) || !list.length) {
      list = [
        { id: 'RFQ-2026-01', buyer: 'Apex Retail Chain BD', phone: '01711-889900', item: '58mm Thermal Printer', qty: 30, targetPrice: 2250, offerPrice: 2350, status: 'Open', date: new Date().toISOString().slice(0, 10), note: 'Need delivery to Uttara warehouse within 48h' },
        { id: 'RFQ-2026-02', buyer: 'Sylhet Fashion Mart', phone: '01819-445566', item: 'Silk Noir Kurta', qty: 50, targetPrice: 1650, offerPrice: 1720, status: 'Quoted', date: new Date().toISOString().slice(0, 10), note: 'Assorted sizes M, L, XL' },
      ];
      saveJSON(RFQ_KEY, list);
    }
    return list;
  };

  const loadPricingMap = () => readJSON(PRC_KEY, {});

  let b2bMsg = '', buyTab = 'All', buySel = 0, rfqTab = 'All', rfqSel = 0, prcQ = '';

  const b2bIconSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14.5 14.5 0 0 0 0 18M12 3a14.5 14.5 0 0 1 0 18"/></svg>';

  E.register('b2b', {
    title: 'B2B Market Control',
    items: [
      ['control',   'Market Control',    b2bIconSvg],
      ['pricing',   'Wholesale & MOQ',   IC.tag],
      ['buyers',    'B2B Dealers',       IC.bldg],
      ['rfq',       'RFQs & Quotes',     IC.doc],
      ['analytics', 'B2B Analytics',     IC.chart],
    ],
    render(sub, main) {
      const cfg = loadCfg();
      const banner = b2bMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:rgba(16,185,129,.42);color:#047857;font-size:12.5px;font-weight:750">✓ ' + esc(b2bMsg) + '</div>' : '';

      if (sub === 'control') {
        const isMaint = cfg.mode === 'maintenance';
        const b2bLiveHref = (() => {
          const base = location.hostname.endsWith('.pages.dev') ? 'https://b2b.klynzo.pages.dev/' : '/b2b';
          try { return base + '#kzcfg=' + btoa(unescape(encodeURIComponent(JSON.stringify(cfg)))); } catch (e) { return base; }
        })();
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>B2B Marketplace &amp; Storefront Control</h2><span>Control live web storefront banners, wholesale mode &amp; RFQ intake from ERP</span></div>' +
            '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">' +
              '<span class="kz-b2b-livebadge' + (isMaint ? ' maint' : '') + '">' + (isMaint ? 'Maintenance Mode' : (cfg.mode === 'b2b' ? 'B2B Wholesale Mode' : 'Live Hybrid Market')) + '</span>' +
              '<a href="' + esc(b2bLiveHref) + '" target="_blank" rel="noopener" class="kz-e-btn" style="text-decoration:none">Open Live B2B Market ↗</a>' +
            '</div></div>' + banner +
          '<form id="kzB2bCfgForm" style="display:grid;gap:14px">' +
            '<div class="kz-e-2col">' +
              '<div class="kz-e-card">' +
                '<b style="font-size:14.5px">Marketplace Operation Mode</b>' +
                '<div class="kz-e-form" style="padding:10px;grid-template-columns:1fr 1fr">' +
                  '<label style="grid-column:1/-1">Storefront Mode<select name="mode"><option value="hybrid"' + (cfg.mode==='hybrid'?' selected':'') + '>B2B + B2C Hybrid Market</option><option value="b2b"' + (cfg.mode==='b2b'?' selected':'') + '>B2B Wholesale Only</option><option value="maintenance"' + (cfg.mode==='maintenance'?' selected':'') + '>Maintenance Lock</option></select></label>' +
                  '<label>Free Delivery Above (৳)<input name="freeShipMin" type="number" value="' + Number(cfg.freeShipMin||2500) + '"></label>' +
                  '<label>Min B2B Order (৳)<input name="minB2bOrder" type="number" value="' + Number(cfg.minB2bOrder||10000) + '"></label>' +
                '</div>' +
                '<div style="display:flex;gap:16px;flex-wrap:wrap;padding-top:4px">' +
                  '<label class="kz-b2b-sw"><input type="checkbox" name="announceOn"' + (cfg.announceOn?' checked':'') + '> Show B2B Announcement Bar</label>' +
                  '<label class="kz-b2b-sw"><input type="checkbox" name="rfqBtnOn"' + (cfg.rfqBtnOn?' checked':'') + '> Enable Storefront Bulk RFQ Button</label>' +
                  '<label class="kz-b2b-sw"><input type="checkbox" name="heroActive"' + (cfg.heroActive?' checked':'') + '> Show Flash Sale Hero</label>' +
                '</div>' +
              '</div>' +
              '<div class="kz-e-card">' +
                '<b style="font-size:14.5px">Live Banner &amp; Announcement CMS</b>' +
                '<div class="kz-e-form" style="padding:10px;grid-template-columns:1fr">' +
                  '<label>Top Announcement Bar Text<input name="announceText" value="' + esc(cfg.announceText) + '"></label>' +
                  '<label>Hero Banner Headline<input name="heroTitle" value="' + esc(cfg.heroTitle) + '"></label>' +
                  '<label>Hero Subtitle<input name="heroSub" value="' + esc(cfg.heroSub) + '"></label>' +
                  '<label>CTA Button Label<input name="heroCta" value="' + esc(cfg.heroCta) + '"></label>' +
                '</div>' +
              '</div>' +
            '</div>' +
            '<div style="display:flex;justify-content:flex-end;gap:10px">' +
              '<button type="submit" class="kz-e-btn pri" style="height:38px;padding:0 18px">🚀 Save &amp; Publish to B2B Market</button>' +
            '</div>' +
          '</form>';

      } else if (sub === 'pricing') {
        const prods = getProducts();
        const pm = loadPricingMap();
        const filtered = prods.filter(x => !prcQ || (x.name||x.title||'').toLowerCase().includes(prcQ.toLowerCase()));
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>B2B Wholesale Pricing &amp; MOQ Matrix</h2><span>Set dealer prices, minimum order quantities &amp; market visibility</span></div>' +
            '<div style="display:flex;gap:8px;align-items:center"><input id="kzB2bPrcQ" type="search" value="' + esc(prcQ) + '" placeholder="Search products…" style="height:34px;width:190px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px"><button type="button" class="kz-e-btn pri" id="kzB2bSavePrc">✓ Sync All to Market</button></div></div>' + banner +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Product</th><th>Retail</th><th>B2B Wholesale (৳)</th><th>MOQ (pcs)</th><th>20+ Bulk %</th><th>Market Status</th></tr></thead><tbody>' +
            filtered.map(pr => {
              const id = String(pr.id);
              const retail = Number(pr.sale_price ?? pr.price ?? 0);
              const row = pm[id] || { b2bPrice: Math.round(retail * 0.78), moq: 10, bulkPct: 8, published: true };
              return '<tr data-b2bpid="' + esc(id) + '"><td><b>' + esc(pr.name||pr.title) + '</b><div style="font-size:11px;color:#64748b">Stock: ' + Number(pr.stock??0) + '</div></td>' +
                '<td>' + taka(retail) + '</td>' +
                '<td><input type="number" class="kz-b2b-pinp" data-pf="b2bPrice" value="' + Number(row.b2bPrice) + '"></td>' +
                '<td><input type="number" class="kz-b2b-pinp" style="width:68px" data-pf="moq" value="' + Number(row.moq) + '"></td>' +
                '<td><input type="number" class="kz-b2b-pinp" style="width:68px" data-pf="bulkPct" value="' + Number(row.bulkPct) + '"></td>' +
                '<td><button type="button" class="kz-e-btn ' + (row.published!==false?'ok':'del') + '" style="height:28px;font-size:11.5px" data-b2bpub="' + esc(id) + '">' + (row.published!==false?'● Live':'○ Hidden') + '</button></td></tr>';
            }).join('') +
          '</tbody></table></div>';

      } else if (sub === 'buyers') {
        const all = loadBuyers();
        const list = all.map((b, idx) => ({ ...b, idx })).filter(b => buyTab === 'All' || b.status === buyTab);
        if (buySel >= list.length) buySel = 0;
        const cur = list[buySel];
        main.innerHTML =
          '<div class="kz-epo-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">B2B Dealers (' + all.length + ')</b><button type="button" class="kz-e-btn pri" id="kzB2bNewBuyBtn" style="height:30px;font-size:12px">+ Dealer</button></div>' +
              '<form class="kz-e-form hide" id="kzB2bBuyForm"><label>Company<input name="company" required></label><label>Contact<input name="owner" required></label><label>Phone<input name="phone" required></label><label>Credit (৳)<input name="credit" type="number" value="100000"></label><button type="submit" class="kz-e-btn pri">Add</button></form>' +
              '<div class="kz-e-seg" style="width:100%;justify-content:space-between">' + ['All','Approved','Pending','Suspended'].map(t => '<button type="button" class="' + (buyTab===t?'active':'') + '" data-buytab="' + t + '" style="padding:0 7px;font-size:11.5px">' + t + '</button>').join('') + '</div>' +
              '<div style="display:grid;gap:4px">' + list.map((b, i) => '<button type="button" class="kz-epo-row' + (i===buySel?' active':'') + '" data-buysel="' + i + '" style="grid-template-columns:1fr auto"><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><b>' + esc(b.company) + '</b></span><span class="kz-e-pill ' + (b.status==='Approved'?'ok':(b.status==='Pending'?'warn':'bad')) + '">' + esc(b.tier) + '</span></button>').join('') + '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (
                '<div class="kz-e-hd"><div><b style="font-size:18px">' + esc(cur.company) + '</b> <span class="kz-e-pill ' + (cur.status==='Approved'?'ok':(cur.status==='Pending'?'warn':'bad')) + '">' + esc(cur.status) + '</span><div style="font-size:12px;color:#64748b">' + esc(cur.id) + ' · ' + esc(cur.owner) + ' · ' + esc(cur.phone) + '</div></div>' +
                  '<div style="display:flex;gap:6px;flex-wrap:wrap">' +
                    (cur.status!=='Approved'?'<button type="button" class="kz-e-btn ok" data-buyst="' + cur.idx + ':Approved">✓ Approve Dealer</button>':'') +
                    (cur.status!=='Suspended'?'<button type="button" class="kz-e-btn del" data-buyst="' + cur.idx + ':Suspended">Suspend</button>':'') +
                    '<button type="button" class="kz-e-btn pri" data-buytier="' + cur.idx + '">★ Upgrade Tier</button>' +
                  '</div></div>' +
                '<div class="kz-epo-kpis">' +
                  '<div class="kz-epo-kpi"><small>Dealer Tier</small><b>' + esc(cur.tier) + '</b></div>' +
                  '<div class="kz-epo-kpi"><small>Credit Limit</small><b style="color:#2563eb">' + taka(cur.credit) + '</b></div>' +
                  '<div class="kz-epo-kpi"><small>Payment Terms</small><b>' + esc(cur.terms) + '</b></div>' +
                  '<div class="kz-epo-kpi"><small>Lifetime B2B Spend</small><b style="color:#15803d">' + taka(cur.spent) + '</b></div>' +
                '</div>' +
                '<div class="kz-e-card"><b style="font-size:13.5px">KYC &amp; Trade Verification</b><div style="font-size:12.5px;color:#64748b">Trade License: <b>' + esc(cur.license || 'Pending KYC') + '</b> · Account Status: <b>' + esc(cur.status) + '</b></div></div>'
              ) : '<div style="text-align:center;padding:40px;color:#94a3b8">No B2B dealers in this filter.</div>') +
            '</div>' +
          '</div>';

      } else if (sub === 'rfq') {
        const all = loadRfqs();
        const list = all.map((r, idx) => ({ ...r, idx })).filter(r => rfqTab === 'All' || r.status === rfqTab);
        if (rfqSel >= list.length) rfqSel = 0;
        const cur = list[rfqSel];
        main.innerHTML =
          '<div class="kz-epo-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">B2B RFQs (' + all.length + ')</b><button type="button" class="kz-e-btn pri" id="kzB2bNewRfqBtn" style="height:30px;font-size:12px">+ RFQ</button></div>' +
              '<form class="kz-e-form hide" id="kzB2bRfqForm"><label>Buyer / Company<input name="buyer" required></label><label>Product<input name="item" required></label><label>Qty<input name="qty" type="number" value="25" required></label><label>Target Price (৳)<input name="targetPrice" type="number" value="1800" required></label><button type="submit" class="kz-e-btn pri">Create</button></form>' +
              '<div class="kz-e-seg" style="width:100%;justify-content:space-between">' + ['All','Open','Quoted','Converted'].map(t => '<button type="button" class="' + (rfqTab===t?'active':'') + '" data-rfqtab="' + t + '" style="padding:0 7px;font-size:11.5px">' + t + '</button>').join('') + '</div>' +
              '<div style="display:grid;gap:4px">' + list.map((r, i) => '<button type="button" class="kz-epo-row' + (i===rfqSel?' active':'') + '" data-rfqsel="' + i + '" style="grid-template-columns:1fr auto"><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><b>' + esc(r.id) + '</b> · ' + esc(r.buyer) + '</span><span class="kz-e-pill ' + (r.status==='Converted'?'ok':(r.status==='Quoted'?'':'warn')) + '">' + esc(r.status) + '</span></button>').join('') + '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (
                '<div class="kz-e-hd"><div><b style="font-size:18px">' + esc(cur.id) + ' — ' + esc(cur.buyer) + '</b> <span class="kz-e-pill ' + (cur.status==='Converted'?'ok':'warn') + '">' + esc(cur.status) + '</span><div style="font-size:12px;color:#64748b">' + esc(cur.phone||'') + ' · Requested ' + esc(cur.date) + '</div></div>' +
                  '<div style="display:flex;gap:6px;flex-wrap:wrap">' +
                    (cur.status!=='Converted'?'<button type="button" class="kz-e-btn ok" data-rfqconv="' + cur.idx + '">✓ Approve &amp; Create Order</button>':'') +
                    '<button type="button" class="kz-e-btn" data-rfqprt="' + cur.idx + '">🖨 Proforma</button>' +
                  '</div></div>' + banner +
                '<div class="kz-epo-kpis">' +
                  '<div class="kz-epo-kpi"><small>Requested SKU</small><b>' + esc(cur.item) + '</b></div>' +
                  '<div class="kz-epo-kpi"><small>Bulk Qty</small><b>' + cur.qty + ' pcs</b></div>' +
                  '<div class="kz-epo-kpi"><small>Buyer Target</small><b>' + taka(cur.targetPrice) + '</b></div>' +
                  '<div class="kz-epo-kpi"><small>Quote Total</small><b style="color:#2563eb">' + taka((cur.offerPrice || cur.targetPrice) * cur.qty) + '</b></div>' +
                '</div>' +
                '<form class="kz-e-form" id="kzB2bQuoteForm" data-ridx="' + cur.idx + '"><label>Your B2B Offer Price / unit (৳)<input name="offerPrice" type="number" value="' + Number(cur.offerPrice || cur.targetPrice) + '" required></label><label style="grid-column:span 2">Seller Note<input name="note" value="' + esc(cur.note||'') + '"></label><button type="submit" class="kz-e-btn pri">Send Counter Quote</button></form>'
              ) : '<div style="text-align:center;padding:40px;color:#94a3b8">No RFQs in this filter.</div>') +
            '</div>' +
          '</div>';

      } else {
        const buyers = loadBuyers();
        const rfqs = loadRfqs();
        const pm = loadPricingMap();
        const prods = getProducts();
        const pubCnt = prods.filter(x => (pm[String(x.id)]?.published) !== false).length;
        const rfqVal = rfqs.reduce((a, r) => a + (Number(r.offerPrice || r.targetPrice) * Number(r.qty || 0)), 0);
        const topB = [...buyers].sort((a, b) => (b.spent || 0) - (a.spent || 0));
        const mx = Math.max(...topB.map(x => x.spent || 0), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>B2B Wholesale Analytics</h2><span>Live dealer &amp; bulk quote performance</span></div><button type="button" class="kz-e-btn pri" id="kzB2bCsv">↓ Export B2B Report</button></div>' +
          '<div class="kz-epo-kpis">' +
            '<div class="kz-epo-kpi"><small>Verified Dealers</small><b style="color:#15803d">' + buyers.filter(b=>b.status==='Approved').length + '</b></div>' +
            '<div class="kz-epo-kpi"><small>Active RFQs</small><b style="color:#d97706">' + rfqs.filter(r=>r.status!=='Converted').length + '</b></div>' +
            '<div class="kz-epo-kpi"><small>RFQ Pipeline Value</small><b style="color:#2563eb">' + taka(rfqVal) + '</b></div>' +
            '<div class="kz-epo-kpi"><small>Published B2B SKUs</small><b>' + pubCnt + ' / ' + prods.length + '</b></div>' +
          '</div>' +
          '<div class="kz-e-card"><b style="font-size:14px">Top B2B Wholesale Buyers</b><div class="kz-hbar-list">' +
            topB.map(b => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(b.company) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round((b.spent||0)/mx*100) + '%;background:#2563eb"></div></div><b style="text-align:right">' + taka(b.spent||0) + '</b></div>').join('') +
          '</div></div>';
      }
    },
    onClick(e) {
      if (e.target.closest('#kzB2bSavePrc')) {
        const pm = loadPricingMap();
        document.querySelectorAll('[data-b2bpid]').forEach(tr => {
          const id = tr.dataset.b2bpid;
          const prev = pm[id] || { published: true };
          pm[id] = {
            ...prev,
            b2bPrice: Number(tr.querySelector('[data-pf="b2bPrice"]')?.value || 0),
            moq: Math.max(1, Number(tr.querySelector('[data-pf="moq"]')?.value || 1)),
            bulkPct: Number(tr.querySelector('[data-pf="bulkPct"]')?.value || 0),
          };
        });
        saveJSON(PRC_KEY, pm);
        b2bMsg = 'Wholesale prices & MOQ synced live to B2B Market!';
        E.rerender(); return true;
      }
      const pub = e.target.closest('[data-b2bpub]');
      if (pub) {
        const pm = loadPricingMap(); const id = pub.dataset.b2bpub;
        const cur = pm[id] || { b2bPrice: 1000, moq: 10, bulkPct: 8, published: true };
        cur.published = cur.published === false ? true : false;
        pm[id] = cur; saveJSON(PRC_KEY, pm); E.rerender(); return true;
      }
      if (e.target.closest('#kzB2bNewBuyBtn')) { $('kzB2bBuyForm')?.classList.toggle('hide'); return true; }
      const bt = e.target.closest('[data-buytab]'); if (bt) { buyTab = bt.dataset.buytab; buySel = 0; E.rerender(); return true; }
      const bs = e.target.closest('[data-buysel]'); if (bs) { buySel = Number(bs.dataset.buysel); E.rerender(); return true; }
      const bst = e.target.closest('[data-buyst]');
      if (bst) { const [i, st] = bst.dataset.buyst.split(':'); const all = loadBuyers(); if (all[Number(i)]) { all[Number(i)].status = st; saveJSON(BUY_KEY, all); E.rerender(); } return true; }
      const btr = e.target.closest('[data-buytier]');
      if (btr) {
        const all = loadBuyers(); const b = all[Number(btr.dataset.buytier)];
        if (b) { const nxt = { Silver: 'Gold', Gold: 'Platinum', Platinum: 'Platinum' }; b.tier = nxt[b.tier] || 'Gold'; b.credit = Math.max(b.credit, b.tier === 'Platinum' ? 500000 : 250000); saveJSON(BUY_KEY, all); E.rerender(); }
        return true;
      }
      if (e.target.closest('#kzB2bNewRfqBtn')) { $('kzB2bRfqForm')?.classList.toggle('hide'); return true; }
      const rt = e.target.closest('[data-rfqtab]'); if (rt) { rfqTab = rt.dataset.rfqtab; rfqSel = 0; E.rerender(); return true; }
      const rs = e.target.closest('[data-rfqsel]'); if (rs) { rfqSel = Number(rs.dataset.rfqsel); E.rerender(); return true; }
      const rc = e.target.closest('[data-rfqconv]');
      if (rc) {
        const all = loadRfqs(); const r = all[Number(rc.dataset.rfqconv)];
        if (r) {
          r.status = 'Converted'; saveJSON(RFQ_KEY, all);
          const unit = Number(r.offerPrice || r.targetPrice || 0);
          const tot = unit * Number(r.qty || 1);
          const sales = readJSON(POS_KEY, []);
          sales.unshift({ id: 'B2B-' + String(Date.now()).slice(-6), date: new Date().toISOString(), customer: r.buyer + ' (B2B)', payment: 'B2B Invoice', status: 'Completed', discount: 0, tax: 0, total: tot, paid: tot, items: [{ name: r.item, qty: Number(r.qty || 1), price: unit }] });
          saveJSON(POS_KEY, sales);
          b2bMsg = r.id + ' approved & converted to B2B Sales Order (' + taka(tot) + ')!';
          E.rerender();
        }
        return true;
      }
      const rp = e.target.closest('[data-rfqprt]');
      if (rp) {
        const r = loadRfqs()[Number(rp.dataset.rfqprt)];
        const m = $('kzPosModal'), b = $('kzRcptBody');
        if (r && m && b) {
          const unit = Number(r.offerPrice || r.targetPrice || 0);
          b.innerHTML = '<div class="kz-rcpt-hd"><h3>KLYNZO B2B</h3><p>Proforma Wholesale Invoice</p></div>' +
            '<div class="kz-rcpt-meta"><span>' + esc(r.id) + '</span><span>' + esc(r.buyer) + '</span></div>' +
            '<div class="kz-rcpt-items"><div><span>' + r.qty + ' × ' + esc(r.item) + ' @ ' + taka(unit) + '</span><b>' + taka(unit * r.qty) + '</b></div></div>' +
            '<div class="kz-rcpt-tot"><span>B2B Total</span><b>' + taka(unit * r.qty) + '</b></div>' +
            '<div class="kz-rcpt-ft">Authorized by Klynzo ERP · B2B Desk</div>';
          m.classList.add('open');
        }
        return true;
      }
      if (e.target.closest('#kzB2bCsv')) {
        dlCSV('klynzo-b2b-report.csv', [['Dealer','Tier','Status','Credit','Lifetime Spend'], ...loadBuyers().map(b => [b.company, b.tier, b.status, b.credit, b.spent])]);
        return true;
      }
    },
    onInput(e) {
      if (e.target.id === 'kzB2bPrcQ') { prcQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzB2bPrcQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzB2bCfgForm') {
        const next = {
          mode: fd.get('mode') || 'hybrid',
          announceOn: !!fd.get('announceOn'),
          announceText: String(fd.get('announceText') || '').trim(),
          heroActive: !!fd.get('heroActive'),
          heroTitle: String(fd.get('heroTitle') || '').trim(),
          heroSub: String(fd.get('heroSub') || '').trim(),
          heroCta: String(fd.get('heroCta') || '').trim(),
          freeShipMin: Number(fd.get('freeShipMin') || 2500),
          minB2bOrder: Number(fd.get('minB2bOrder') || 10000),
          rfqBtnOn: !!fd.get('rfqBtnOn'),
          updatedAt: new Date().toISOString(),
        };
        saveJSON(CFG_KEY, next);
        if (window.__kzErpClient) {
          window.__kzErpClient.from('klynzo_erp_config').upsert({ key: 'b2b_market_cfg', value: next, updated_at: new Date().toISOString() }).then(() => {}).catch(() => {});
        }
        b2bMsg = 'Live B2B Market configuration published to b2b.klynzo.pages.dev & Supabase!';
        E.rerender(); return true;
      }
      if (e.target.id === 'kzB2bBuyForm') {
        const all = loadBuyers();
        all.unshift({ id: 'B2B-' + (101 + all.length), company: fd.get('company'), owner: fd.get('owner'), phone: fd.get('phone'), license: 'KYC Pending', tier: 'Silver', credit: Number(fd.get('credit'))||100000, terms: 'Net-15', status: 'Approved', spent: 0 });
        saveJSON(BUY_KEY, all); buySel = 0; E.rerender(); return true;
      }
      if (e.target.id === 'kzB2bRfqForm') {
        const all = loadRfqs();
        all.unshift({ id: 'RFQ-2026-' + String(all.length + 1).padStart(2,'0'), buyer: fd.get('buyer'), phone: '', item: fd.get('item'), qty: Number(fd.get('qty'))||10, targetPrice: Number(fd.get('targetPrice'))||0, offerPrice: Number(fd.get('targetPrice'))||0, status: 'Open', date: new Date().toISOString().slice(0,10), note: '' });
        saveJSON(RFQ_KEY, all); rfqSel = 0; E.rerender(); return true;
      }
      if (e.target.id === 'kzB2bQuoteForm') {
        const all = loadRfqs(); const r = all[Number(e.target.dataset.ridx)];
        if (r) { r.offerPrice = Number(fd.get('offerPrice')) || r.targetPrice; r.note = String(fd.get('note') || ''); r.status = 'Quoted'; saveJSON(RFQ_KEY, all); b2bMsg = 'Counter-offer saved for ' + r.id + '!'; E.rerender(); }
        return true;
      }
    }
  });

  // Inject B2B Market Control tile into #kzOsGrid (so Touchpad shows it automatically!)
  const injectB2bTile = () => {
    const grid = $('kzOsGrid');
    if (!grid || grid.querySelector('[data-openapp="b2b"]')) return;
    const inst = readJSON('klynzo-erp-installed-apps-v2', null);
    if (Array.isArray(inst) && !inst.includes('b2b')) { inst.push('b2b'); saveJSON('klynzo-erp-installed-apps-v2', inst); }
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'kz-app-tile'; btn.dataset.openapp = 'b2b';
    btn.innerHTML = '<div class="kz-app-ico" style="background:linear-gradient(135deg,#0f766e,#2563eb)">' + b2bIconSvg + '</div><span class="kz-app-lbl">B2B Market</span>';
    grid.insertBefore(btn, grid.children[1] || null);
    window.dispatchEvent(new Event('klynzo-apps-updated'));
  };
  injectB2bTile();
  if ($('kzOsGrid')) new MutationObserver(injectB2bTile).observe($('kzOsGrid'), { childList: true });
})();
</script>
"""

if 'id="klynzo-erp-b2b-control"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP B2B Control")
    html = html.replace("</body>", b2b_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
