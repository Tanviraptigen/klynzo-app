import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
ops_block = r"""
<script id="klynzo-erp-ops-modules">
(() => {
  const E = window.KlynzoEnt;
  if (!E || document.documentElement.dataset.kzOpsEnt) return;
  document.documentElement.dataset.kzOpsEnt = '1';
  const { $, esc, taka, readJSON, saveJSON, getProducts, getAllSales, liveOrders, loadPOs, dlCSV, makeBarcodeSvg, IC } = E.h;

  // ═══════════════════════════════════════════════════════════
  // 1. EXECUTIVE DASHBOARD (overview)
  // ═══════════════════════════════════════════════════════════
  E.register('overview', {
    title: 'Executive Dashboard',
    items: [
      ['executive', 'Executive Overview', IC.chart],
      ['activity',  'Activity Feed',      IC.list],
      ['alerts',    'Smart Alerts',       IC.bell],
      ['reports',   'Export Reports',     IC.doc],
    ],
    render(sub, main) {
      const sales = getAllSales();
      const pos = loadPOs();
      const prods = getProducts();
      const staff = readJSON('klynzo-erp-hrm-v1', []);
      const exps = readJSON('klynzo-erp-expenses-v1', []);
      const shps = readJSON('klynzo-erp-shipments-v1', []);
      const tkts = readJSON('klynzo-erp-tickets-v1', []);
      const rev = sales.reduce((a, s) => a + s.total, 0);
      const poCost = pos.reduce((a, o) => a + o.items.reduce((s, it) => s + it.qty * it.price, 0), 0);
      const expTot = exps.reduce((a, x) => a + (Number(x.amount) || 0), 0);
      const net = rev - poCost - expTot;
      const invVal = prods.reduce((a, pr) => a + (Number(pr.stock ?? 0) * Number(pr.sale_price ?? pr.price ?? 0)), 0);
      const lowProds = prods.filter(pr => Number(pr.stock ?? 0) <= 10);
      const pendShp = shps.filter(x => x.status !== 'Delivered').length;
      const openPOs = pos.filter(o => o.status !== 'Received').length;
      const openTkts = tkts.filter(t => t.status !== 'Resolved').length;
      const custCnt = new Set(sales.map(s => s.customer)).size;

      if (sub === 'executive') {
        const maxBar = Math.max(rev, poCost, expTot, 1000);
        const topProds = [...prods].sort((a, b) => (Number(b.stock ?? 0) * Number(b.price ?? 0)) - (Number(a.stock ?? 0) * Number(a.price ?? 0))).slice(0, 5);
        const mxP = Math.max(...topProds.map(x => Number(x.stock ?? 0) * Number(x.price ?? 0)), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Executive Command Center</h2><span>Live across all 21 ERP modules</span></div><div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="kz-e-btn pri" data-jump="sales:pos">+ Quick POS</button><button type="button" class="kz-e-btn" data-jump="purchase:orders">Purchase POs</button><button type="button" class="kz-e-btn" data-subnav="reports">↓ Reports</button></div></div>' +
          '<div class="kz-kpi-matrix">' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.cash + '</div><div><small>Total Revenue</small><b>' + taka(rev) + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.cart + '</div><div><small>Total Orders</small><b>' + sales.length + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.chart + '</div><div><small>Net Profit</small><b style="color:' + (net >= 0 ? '#15803d' : '#dc2626') + '">' + taka(net) + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.box + '</div><div><small>Inventory Value</small><b>' + taka(invVal) + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.users + '</div><div><small>Team Members</small><b>' + staff.length + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.truck + '</div><div><small>Active Shipments</small><b>' + pendShp + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.bell + '</div><div><small>Low Stock SKUs</small><b style="color:' + (lowProds.length ? '#d97706' : '#15803d') + '">' + lowProds.length + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.inv + '</div><div><small>Pending POs</small><b>' + openPOs + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.help + '</div><div><small>Open Tickets</small><b>' + openTkts + '</b></div></div>' +
            '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.users + '</div><div><small>Active Buyers</small><b>' + custCnt + '</b></div></div>' +
          '</div>' +
          '<div class="kz-e-2col">' +
            '<div class="kz-e-card"><b style="font-size:14px">Financial Pulse (Revenue vs Cost)</b><div class="kz-hbar-list">' +
              '<div class="kz-hbar-row"><span class="kz-hbar-name">Sales Revenue</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(rev / maxBar * 100) + '%;background:#2563eb"></div></div><b style="text-align:right">' + taka(rev) + '</b></div>' +
              '<div class="kz-hbar-row"><span class="kz-hbar-name">Procurement (PO)</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(poCost / maxBar * 100) + '%;background:#f59e0b"></div></div><b style="text-align:right">' + taka(poCost) + '</b></div>' +
              '<div class="kz-hbar-row"><span class="kz-hbar-name">OpEx Expenses</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(expTot / maxBar * 100) + '%;background:#ef4444"></div></div><b style="text-align:right">' + taka(expTot) + '</b></div>' +
            '</div></div>' +
            '<div class="kz-e-card"><b style="font-size:14px">Top Inventory Assets</b><div class="kz-hbar-list">' +
              topProds.map(pr => {
                const v = Number(pr.stock ?? 0) * Number(pr.price ?? 0);
                return '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(pr.name || pr.title) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(v / mxP * 100) + '%;background:#10b981"></div></div><b style="text-align:right">' + taka(v) + '</b></div>';
              }).join('') +
            '</div></div>' +
          '</div>';
      } else if (sub === 'activity') {
        const events = [
          ...sales.slice(0, 6).map(s => ({ type: 'Sale', badge: 'ok', text: s.id + ' · ' + s.customer + ' (' + s.payment + ')', val: taka(s.total), date: String(s.date).slice(0, 10) })),
          ...pos.slice(0, 4).map(o => ({ type: 'PO', badge: '', text: o.id + ' · ' + o.supplier + ' (' + o.status + ')', val: taka(o.items.reduce((a, i) => a + i.qty * i.price, 0)), date: o.date })),
          ...shps.slice(0, 4).map(x => ({ type: 'Shipment', badge: 'warn', text: x.id + ' · ' + x.courier + ' → ' + x.dest, val: x.status, date: 'Live' })),
        ];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Live Activity Feed</h2><span>Recent operations across ERP</span></div></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Module</th><th>Description</th><th>Date</th><th>Value</th></tr></thead><tbody>' +
            events.map(ev => '<tr><td><span class="kz-e-pill ' + ev.badge + '">' + ev.type + '</span></td><td><b>' + esc(ev.text) + '</b></td><td>' + esc(ev.date) + '</td><td><b>' + esc(ev.val) + '</b></td></tr>').join('') +
          '</tbody></table></div>';
      } else if (sub === 'alerts') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Smart Alerts Center</h2><span>Actionable warnings</span></div></div>' +
          '<div class="kz-e-2col">' +
            '<div class="kz-e-card"><div class="kz-e-hd"><b>Low Stock Products (' + lowProds.length + ')</b><button type="button" class="kz-e-btn" data-jump="inventory:lowstock">View All →</button></div>' +
              (lowProds.length ? lowProds.map(pr => '<div style="display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:1px solid rgba(148,163,184,.2)"><span>' + esc(pr.name || pr.title) + '</span><span class="kz-e-pill bad">' + pr.stock + ' left</span></div>').join('') : '<span style="color:#15803d;font-size:13px">All products are well stocked ✓</span>') +
            '</div>' +
            '<div class="kz-e-card"><div class="kz-e-hd"><b>Operational Queue</b></div>' +
              '<div style="display:grid;gap:8px;font-size:13px">' +
                '<div style="display:flex;justify-content:space-between"><span>Pending Purchase Orders</span><b>' + openPOs + '</b></div>' +
                '<div style="display:flex;justify-content:space-between"><span>Shipments In Transit / Pending</span><b>' + pendShp + '</b></div>' +
                '<div style="display:flex;justify-content:space-between"><span>Open Support Tickets</span><b>' + openTkts + '</b></div>' +
              '</div></div>' +
          '</div>';
      } else {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Executive Reports &amp; CSV Exports</h2><span>Download live business spreadsheets</span></div></div>' +
          '<div class="kz-e-2col">' +
            [['sales', 'Sales Ledger CSV', 'All POS & Online orders with payment method and totals'],
             ['inventory', 'Inventory Valuation CSV', 'All products, stock count, unit price, and total value'],
             ['purchase', 'Purchase Orders CSV', 'Supplier POs, paid vs due amounts, and status'],
             ['expenses', 'Accounting Expenses CSV', 'All recorded OpEx entries by category']].map(([k, t, d]) =>
              '<div class="kz-e-card"><b style="font-size:14.5px">' + t + '</b><span style="font-size:12.5px;color:#64748b">' + d + '</span><div><button type="button" class="kz-e-btn pri" data-expcsv="' + k + '">↓ Download CSV</button></div></div>'
            ).join('') +
          '</div>';
      }
    },
    onClick(e) {
      const jmp = e.target.closest('[data-jump]');
      if (jmp) { const [m, s] = jmp.dataset.jump.split(':'); E.open(m, s); return true; }
      const ex = e.target.closest('[data-expcsv]');
      if (ex) {
        const k = ex.dataset.expcsv;
        if (k === 'sales') dlCSV('klynzo-sales.csv', [['Invoice','Date','Channel','Customer','Payment','Status','Total'], ...getAllSales().map(s => [s.id, s.date, s.channel, s.customer, s.payment, s.status, s.total])]);
        if (k === 'inventory') dlCSV('klynzo-inventory.csv', [['Product','Category','Stock','Price','Value'], ...getProducts().map(pr => [pr.name||pr.title, pr.category, pr.stock, pr.price, (pr.stock||0)*(pr.price||0)])]);
        if (k === 'purchase') dlCSV('klynzo-purchase.csv', [['PO','Supplier','Date','Status','Total','Paid'], ...loadPOs().map(o => [o.id, o.supplier, o.date, o.status, o.items.reduce((a,i)=>a+i.qty*i.price,0), o.paid||0])]);
        if (k === 'expenses') dlCSV('klynzo-expenses.csv', [['Title','Category','Date','Amount'], ...readJSON('klynzo-erp-expenses-v1', []).map(x => [x.title, x.cat, x.date, x.amount])]);
        return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 2. PRODUCTS & CATALOG STUDIO (products)
  // ═══════════════════════════════════════════════════════════
  let prodQ = '', prodCat = 'All', bcSelId = '';
  E.register('products', {
    title: 'Products & Catalog',
    items: [
      ['catalog',    'Product Catalog',  IC.box],
      ['categories', 'Categories',       IC.tag],
      ['barcodes',   'Barcode Labels',   IC.code],
      ['manage',     'Supabase Editor',  IC.doc],
    ],
    render(sub, main) {
      const prods = getProducts();
      const cats = ['All', ...new Set(prods.map(pr => pr.category || 'General'))];
      if (sub === 'catalog') {
        const list = prods.filter(pr => {
          const nm = String(pr.name || pr.title || '').toLowerCase();
          return (!prodQ || nm.includes(prodQ.toLowerCase())) && (prodCat === 'All' || (pr.category || 'General') === prodCat);
        });
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Product Catalog</h2><span>' + prods.length + ' active SKUs</span></div><button type="button" class="kz-e-btn pri" data-subnav="manage">+ Add / Edit Live Product</button></div>' +
          '<div class="kz-epos-searchrow"><input id="kzProdQ" type="search" value="' + esc(prodQ) + '" placeholder="Search products or SKU…">' +
            cats.map(c => '<button type="button" class="kz-epos-cat' + (prodCat === c ? ' active' : '') + '" data-prcat="' + esc(c) + '">' + esc(c) + '</button>').join('') +
          '</div>' +
          '<div class="kz-epos-grid">' +
            list.map(pr => {
              const nm = pr.name || pr.title || 'Product';
              const price = Number(pr.sale_price ?? pr.price ?? 0);
              const stk = Number(pr.stock ?? 0);
              const img = pr.image || (Array.isArray(pr.images) && pr.images[0]) || '';
              return '<div class="kz-epos-card" data-prbc="' + esc(pr.id) + '">' +
                '<div class="kz-epos-pic">' + (img ? '<img src="' + esc(img) + '" alt="">' : '<div class="kz-epos-mono">' + esc(nm.slice(0,2).toUpperCase()) + '</div>') +
                '<span class="kz-epos-stk">' + stk + ' in stock</span><span class="kz-epos-price">' + taka(price) + '</span></div>' +
                '<div class="kz-epos-name" title="' + esc(nm) + '">' + esc(nm) + '</div>' +
                '<div class="kz-epos-meta"><span>' + esc(pr.category || 'General') + '</span><span>' + esc(pr.sku || ('SKU-' + pr.id)) + '</span></div>' +
              '</div>';
            }).join('') +
          '</div>';
      } else if (sub === 'categories') {
        const cm = {};
        prods.forEach(pr => {
          const c = pr.category || 'General';
          if (!cm[c]) cm[c] = { cnt: 0, units: 0, val: 0 };
          cm[c].cnt++; cm[c].units += Number(pr.stock ?? 0); cm[c].val += Number(pr.stock ?? 0) * Number(pr.sale_price ?? pr.price ?? 0);
        });
        const rows = Object.entries(cm).sort((a, b) => b[1].val - a[1].val);
        const mx = Math.max(...rows.map(r => r[1].val), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Category Analytics</h2><span>' + rows.length + ' product categories</span></div></div>' +
          '<div class="kz-e-card"><div class="kz-hbar-list">' +
            rows.map(([c, d]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(c) + ' (' + d.cnt + ')</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(d.val / mx * 100) + '%;background:#6366f1"></div></div><b style="text-align:right">' + taka(d.val) + '</b></div>').join('') +
          '</div></div>';
      } else if (sub === 'barcodes') {
        const sel = prods.find(pr => String(pr.id) === String(bcSelId)) || prods[0];
        const sku = sel ? (sel.sku || ('KZ-' + sel.id)) : 'KZ-101';
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Barcode Label Studio</h2><span>Generate shelf &amp; hang-tag SVG barcodes</span></div><button type="button" class="kz-e-btn pri" id="kzBcPrint">🖨 Print Label</button></div>' +
          '<div class="kz-e-2col">' +
            '<div class="kz-e-card"><b style="font-size:14px">Select Product</b><div style="display:grid;gap:6px;max-height:360px;overflow-y:auto">' +
              prods.map(pr => '<button type="button" class="kz-epo-row' + (sel && String(pr.id) === String(sel.id) ? ' active' : '') + '" data-bcsel="' + esc(pr.id) + '" style="grid-template-columns:1fr auto"><span>' + esc(pr.name || pr.title) + '</span><b>' + taka(pr.sale_price ?? pr.price ?? 0) + '</b></button>').join('') +
            '</div></div>' +
            '<div class="kz-e-card" style="justify-items:center;text-align:center;padding:28px">' +
              '<div style="background:#fff;color:#0f172a;border:2px dashed #94a3b8;border-radius:14px;padding:18px 24px;min-width:240px;display:grid;gap:6px">' +
                '<small style="font-weight:800;letter-spacing:.1em;color:#64748b">KLYNZO RETAIL TAG</small>' +
                '<b style="font-size:15px;color:#0f172a">' + esc(sel ? (sel.name || sel.title) : 'Product') + '</b>' +
                '<div style="font-size:20px;font-weight:900;color:#0f172a">' + taka(sel ? (sel.sale_price ?? sel.price ?? 0) : 0) + '</div>' +
                makeBarcodeSvg(sku, 200) +
                '<span style="font-size:11.5px;font-weight:800;letter-spacing:.16em;color:#334155">' + esc(sku) + '</span>' +
              '</div>' +
            '</div>' +
          '</div>';
      } else {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Supabase Product Manager</h2><span>Live synced with Klynzo Storefront</span></div><button type="button" class="kz-e-btn pri" id="kzOpenNativeProd">Open Full Supabase Product Form →</button></div>' +
          '<div class="kz-e-card"><p style="margin:0;font-size:13.5px;color:#64748b">Use the live Supabase Product Editor to upload images, publish new products directly to <b>klynzo.pages.dev</b>, or update prices in real time.</p></div>';
      }
    },
    onClick(e) {
      const c = e.target.closest('[data-prcat]'); if (c) { prodCat = c.dataset.prcat; E.rerender(); return true; }
      const b = e.target.closest('[data-bcsel]'); if (b) { bcSelId = b.dataset.bcsel; E.rerender(); return true; }
      const p = e.target.closest('[data-prbc]'); if (p) { bcSelId = p.dataset.prbc; E.setSub('barcodes'); return true; }
      if (e.target.closest('#kzBcPrint')) { window.print(); return true; }
      if (e.target.closest('#kzOpenNativeProd')) { E.exit(); document.querySelector('#moduleNav [data-module="products"]')?.click(); return true; }
    },
    onInput(e) {
      if (e.target.id === 'kzProdQ') { prodQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzProdQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 3. INVENTORY & STOCK CONTROL (inventory)
  // ═══════════════════════════════════════════════════════════
  const INV_LOG_KEY = 'klynzo-erp-stock-moves-v1';
  E.register('inventory', {
    title: 'Inventory & Stock',
    items: [
      ['overview',  'Stock Overview',   IC.chart],
      ['adjust',    'Stock Movements',  IC.list],
      ['lowstock',  'Low Stock Queue',  IC.bell],
      ['valuation', 'Valuation & CSV',  IC.cash],
    ],
    render(sub, main) {
      const prods = getProducts();
      const moves = readJSON(INV_LOG_KEY, [{ date: new Date().toISOString().slice(0,10), item: '58mm Thermal Printer', type: 'Stock In', qty: 20, note: 'Opening batch' }]);
      const totUnits = prods.reduce((a, pr) => a + Number(pr.stock ?? 0), 0);
      const totVal = prods.reduce((a, pr) => a + Number(pr.stock ?? 0) * Number(pr.sale_price ?? pr.price ?? 0), 0);
      const low = prods.filter(pr => Number(pr.stock ?? 0) > 0 && Number(pr.stock ?? 0) <= 10);
      const out = prods.filter(pr => Number(pr.stock ?? 0) <= 0);
      if (sub === 'overview') {
        const mx = Math.max(...prods.map(pr => Number(pr.stock ?? 0)), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Inventory Health</h2><span>Real-time stock levels</span></div><button type="button" class="kz-e-btn pri" data-subnav="adjust">+ Adjust Stock</button></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Total SKUs</small><b>' + prods.length + '</b></div><div class="kz-epo-kpi"><small>Total Units</small><b>' + totUnits + '</b></div><div class="kz-epo-kpi"><small>Stock Value</small><b style="color:#15803d">' + taka(totVal) + '</b></div><div class="kz-epo-kpi"><small>Low / Out of Stock</small><b style="color:' + ((low.length+out.length)?'#d97706':'#15803d') + '">' + (low.length + out.length) + '</b></div></div>' +
          '<div class="kz-e-card"><b style="font-size:14px">Stock Levels by Product</b><div class="kz-hbar-list">' +
            prods.map(pr => {
              const s = Number(pr.stock ?? 0);
              const col = s <= 5 ? '#ef4444' : (s <= 15 ? '#f59e0b' : '#22c55e');
              return '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(pr.name || pr.title) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(s / mx * 100) + '%;background:' + col + '"></div></div><b style="text-align:right">' + s + ' pcs</b></div>';
            }).join('') +
          '</div></div>';
      } else if (sub === 'adjust') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Stock Movements &amp; Adjustments</h2><span>Log restocks, damages &amp; audits</span></div></div>' +
          '<form class="kz-e-form" id="kzInvMoveForm"><label>Product<select name="item">' + prods.map(pr => '<option>' + esc(pr.name || pr.title) + '</option>').join('') + '</select></label><label>Type<select name="type"><option>Stock In</option><option>Stock Out</option><option>Damaged</option></select></label><label>Qty<input name="qty" type="number" min="1" value="5" required></label><label>Note<input name="note" placeholder="Supplier batch / audit"></label><button type="submit" class="kz-e-btn pri">+ Log Movement</button></form>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Date</th><th>Product</th><th>Type</th><th>Qty</th><th>Note</th></tr></thead><tbody>' +
            moves.map(m => '<tr><td>' + esc(m.date) + '</td><td><b>' + esc(m.item) + '</b></td><td><span class="kz-e-pill ' + (m.type==='Stock In'?'ok':'warn') + '">' + esc(m.type) + '</span></td><td><b>' + m.qty + '</b></td><td>' + esc(m.note || '—') + '</td></tr>').join('') +
          '</tbody></table></div>';
      } else if (sub === 'lowstock') {
        const list = [...out, ...low];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Low Stock &amp; Auto-Reorder</h2><span>Items with 10 or fewer units</span></div></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Product</th><th>Category</th><th>Remaining</th><th>Unit Price</th><th>Action</th></tr></thead><tbody>' +
            (list.length ? list.map(pr => '<tr><td><b>' + esc(pr.name||pr.title) + '</b></td><td>' + esc(pr.category||'General') + '</td><td><span class="kz-e-pill bad">' + pr.stock + ' left</span></td><td>' + taka(pr.sale_price ?? pr.price ?? 0) + '</td><td><button type="button" class="kz-e-btn pri" style="height:28px;font-size:11.5px" data-reord="' + esc(pr.name||pr.title) + ':' + (pr.price||500) + '">Create PO →</button></td></tr>').join('') : '<tr><td colspan="5" style="text-align:center;color:#15803d">No low-stock items right now ✓</td></tr>') +
          '</tbody></table></div>';
      } else {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Stock Valuation</h2><span>Total Asset Value: ' + taka(totVal) + '</span></div><button type="button" class="kz-e-btn pri" id="kzInvCsv">↓ Export CSV</button></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Product</th><th>Category</th><th>Qty</th><th>Unit Price</th><th>Total Value</th></tr></thead><tbody>' +
            prods.map(pr => { const u = Number(pr.sale_price ?? pr.price ?? 0); const s = Number(pr.stock ?? 0); return '<tr><td><b>' + esc(pr.name||pr.title) + '</b></td><td>' + esc(pr.category||'General') + '</td><td>' + s + '</td><td>' + taka(u) + '</td><td><b>' + taka(u * s) + '</b></td></tr>'; }).join('') +
          '</tbody></table></div>';
      }
    },
    onClick(e) {
      const ro = e.target.closest('[data-reord]');
      if (ro) {
        const [nm, pr] = ro.dataset.reord.split(':');
        const all = loadPOs();
        all.unshift({ id: 'PO-2026-' + String(all.length+1).padStart(4,'0'), spr: 'AUTO-LOW', supplier: 'Dhaka Wholesale Hub', date: new Date().toISOString().slice(0,10), expected: '—', status: 'Pending', paid: 0, items: [{ name: nm, qty: 20, received: 0, price: Math.round(Number(pr) * 0.7) || 300 }] });
        saveJSON('klynzo-erp-purchase-orders-v1', all);
        E.open('purchase', 'orders');
        return true;
      }
      if (e.target.closest('#kzInvCsv')) {
        dlCSV('klynzo-inventory-valuation.csv', [['Product','Category','Qty','Unit','Value'], ...getProducts().map(pr => [pr.name||pr.title, pr.category, pr.stock, pr.price, (pr.stock||0)*(pr.price||0)])]);
        return true;
      }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzInvMoveForm') {
        const moves = readJSON(INV_LOG_KEY, []);
        moves.unshift({ date: new Date().toISOString().slice(0,10), item: fd.get('item'), type: fd.get('type'), qty: Number(fd.get('qty'))||1, note: fd.get('note') });
        saveJSON(INV_LOG_KEY, moves); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 4. ORDERS MANAGEMENT — MASTER-DETAIL (orders)
  // ═══════════════════════════════════════════════════════════
  let ordTab = 'All', ordQ = '', ordSelId = null, ordLoaded = false, ordLoading = false, ordBusy = false, ordMsg = '', ordErr = '';
  const ordFetch = async () => {
    ordLoading = true; ordErr = '';
    const { error } = await liveOrders.fetch();
    ordLoading = false; ordLoaded = true;
    if (error) ordErr = 'Could not load online orders: ' + (error.message || error);
    E.rerender();
  };
  const ordUpdateStatus = async (rawId, dbStatus, isOnline, label) => {
    if (ordBusy) return;
    ordMsg = ''; ordErr = '';
    if (!isOnline) {
      const lblMap = { pending: 'Pending', confirmed: 'Confirmed', processing: 'Processing', shipped: 'Shipping', completed: 'Completed', cancelled: 'Cancelled' };
      liveOrders.updatePosStatus(rawId, lblMap[dbStatus] || 'Pending');
      ordMsg = 'POS order ' + rawId + ' updated to ' + label + '!';
      E.rerender();
      return;
    }
    ordBusy = true; E.rerender();
    const { error } = await liveOrders.update(rawId, { status: dbStatus });
    ordBusy = false;
    if (error) ordErr = 'Update failed: ' + (error.message || error);
    else ordMsg = 'Order #' + String(rawId).slice(0, 8).toUpperCase() + ' updated to ' + label + '!';
    E.rerender();
  };
  const ordUpdatePatch = async (rawId, patch, okMsg) => {
    if (ordBusy) return;
    ordBusy = true; ordMsg = ''; ordErr = ''; E.rerender();
    const { error } = await liveOrders.update(rawId, patch);
    ordBusy = false;
    if (error) ordErr = 'Update failed: ' + (error.message || error);
    else ordMsg = okMsg;
    E.rerender();
  };
  E.register('orders', {
    title: 'Orders Management',
    items: [
      ['all',       'All Orders',   IC.inv],
      ['analytics', 'Fulfillment',  IC.chart],
      ['cod',       'COD Tracker',  IC.cash],
    ],
    render(sub, main) {
      if (!ordLoaded && !ordLoading) ordFetch();
      const all = getAllSales();
      if (sub === 'all') {
        const q = ordQ.trim().toLowerCase();
        const list = all.filter(o => {
          if (ordTab !== 'All' && o.status !== ordTab) return false;
          if (q && !(String(o.id) + ' ' + String(o.rawId || '') + ' ' + String(o.customer) + ' ' + String(o.phone || '')).toLowerCase().includes(q)) return false;
          return true;
        });
        let cur = list.find(o => String(o.rawId || o.id) === String(ordSelId)) || list[0] || null;
        if (cur && String(cur.rawId || cur.id) !== String(ordSelId)) ordSelId = cur.rawId || cur.id;
        const pendCnt = all.filter(o => o.status === 'Pending').length;
        const filters = [['All','All'],['Pending','Pending (' + pendCnt + ')'],['Confirmed','Confirmed'],['Processing','Processing'],['Shipping','Shipping'],['Completed','Delivered'],['Cancelled','Cancelled']];
        const banner = (ordMsg ? '<div style="padding:9px 12px;border-radius:10px;background:#dcfce7;border:1px solid #86efac;color:#15803d;font-size:12.5px;font-weight:750">' + esc(ordMsg) + '</div>' : '') +
          (ordErr ? '<div style="padding:9px 12px;border-radius:10px;background:#fee2e2;border:1px solid #fca5a5;color:#b91c1c;font-size:12.5px;font-weight:750">' + esc(ordErr) + '</div>' : '');
        const dis = ordBusy ? ' disabled' : '';
        main.innerHTML =
          banner +
          '<div class="kz-epo-split kz-ord-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">Orders (' + all.length + ')</b><div style="display:flex;gap:6px"><button type="button" class="kz-e-btn" style="height:30px;font-size:12px" id="kzOrdRefresh">Refresh</button><button type="button" class="kz-e-btn pri" style="height:30px;font-size:12px" data-ordpos="1">+ New POS</button></div></div>' +
              '<div class="kz-e-seg" style="width:100%;flex-wrap:wrap">' + filters.map(([k, lbl]) => '<button type="button" class="' + (ordTab===k?'active':'') + '" data-ordtab="' + k + '">' + lbl + '</button>').join('') + '</div>' +
              '<input id="kzOrdQ" type="search" value="' + esc(ordQ) + '" placeholder="Search order ID, name, phone…" style="height:36px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;font-size:13px">' +
              '<div style="display:grid;gap:6px;max-height:560px;overflow-y:auto">' +
                (list.length ? list.map(o => {
                  const key = String(o.rawId || o.id);
                  const active = cur && String(cur.rawId || cur.id) === key;
                  const pCls = liveOrders.pillClass(o.status);
                  const sLbl = liveOrders.displayLabel(o.status);
                  return '<div class="kz-epo-row' + (active?' active':'') + '" data-ordsel="' + esc(key) + '" role="button" tabindex="0" style="grid-template-columns:1fr auto;gap:4px;text-align:left;cursor:pointer">' +
                    '<div style="min-width:0;display:flex;align-items:center;gap:6px;flex-wrap:wrap"><b>' + esc(o.id) + '</b><span class="kz-e-pill ' + pCls + '" style="font-size:10px;padding:2px 7px">' + esc(sLbl) + '</span></div>' +
                    '<b>' + taka(o.total) + '</b>' +
                    '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:12px;opacity:.85">' + esc(o.customer) + ' · ' + esc(o.channel) + '</span>' +
                    (o.status === 'Pending'
                      ? '<button type="button" class="kz-ord-inline-cf" data-ordst="' + esc(key) + ':confirmed:' + (o.isOnline ? 'online' : 'pos') + '"' + dis + '>Confirm</button>'
                      : '<span style="font-size:11px;opacity:.7">' + esc(o.paymentStatus === 'paid' ? 'PAID' : 'UNPAID') + '</span>') +
                  '</div>';
                }).join('') : '<div style="text-align:center;padding:24px;color:#94a3b8;font-size:13px">' + (ordLoading ? 'Loading orders…' : 'No orders match this filter.') + '</div>') +
              '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (() => {
                const key = String(cur.rawId || cur.id);
                const kind = cur.isOnline ? 'online' : 'pos';
                const pCls = liveOrders.pillClass(cur.status);
                const sLbl = liveOrders.displayLabel(cur.status);
                const isPaid = cur.paymentStatus === 'paid';
                return '<div class="kz-e-hd" style="flex-wrap:wrap;gap:8px"><div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-size:18px">' + esc(cur.id) + '</b><span class="kz-e-pill ' + pCls + '">' + esc(sLbl) + '</span><span class="kz-e-pill ' + (isPaid?'ok':'warn') + '">' + (isPaid?'Paid':'Unpaid') + '</span><span class="kz-e-pill">' + esc(cur.channel) + '</span></div>' +
                  '<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="kz-e-btn pri" data-ordship="' + esc(key) + '">Send to Shipment</button><button type="button" class="kz-e-btn" data-ordprt="' + esc(key) + '">Invoice</button></div></div>' +
                '<div class="kz-e-card" style="display:grid;gap:8px">' +
                  '<b style="font-size:12.5px">Order Status Controls' + (cur.isOnline ? ' (Live to Customer App)' : ' (POS Local)') + '</b>' +
                  '<div class="kz-ord-actbar">' +
                    '<button type="button" class="kz-ord-btn conf" data-ordst="' + esc(key) + ':confirmed:' + kind + '"' + (dis || (cur.status==='Confirmed'?' disabled':'')) + '>Confirm Order</button>' +
                    '<button type="button" class="kz-ord-btn proc" data-ordst="' + esc(key) + ':processing:' + kind + '"' + (dis || (cur.status==='Processing'?' disabled':'')) + '>Processing</button>' +
                    '<button type="button" class="kz-ord-btn ship" data-ordst="' + esc(key) + ':shipped:' + kind + '"' + (dis || (cur.status==='Shipping'?' disabled':'')) + '>Mark Shipping</button>' +
                    '<button type="button" class="kz-ord-btn deliv" data-ordst="' + esc(key) + ':completed:' + kind + '"' + (dis || (cur.status==='Completed'?' disabled':'')) + '>Mark Delivered</button>' +
                    '<button type="button" class="kz-ord-btn canc" data-ordst="' + esc(key) + ':cancelled:' + kind + '"' + (dis || (cur.status==='Cancelled'?' disabled':'')) + '>Cancel</button>' +
                    (cur.isOnline ? '<button type="button" class="kz-ord-btn pay" data-ordpay="' + esc(key) + ':' + (isPaid?'unpaid':'paid') + '"' + dis + '>' + (isPaid?'Mark Unpaid':'Mark Paid') + '</button>' : '') +
                  '</div>' +
                  (cur.isOnline ? '<form id="kzOrdTrackForm" data-oid="' + esc(key) + '" style="display:flex;gap:8px;flex-wrap:wrap"><input name="tracking_note" value="' + esc(cur.trackingNote || '') + '" placeholder="Courier / Tracking note (e.g. SteadFast #SF12345 · With rider)" style="flex:1 1 200px;height:34px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px"><button type="submit" class="kz-e-btn pri" style="height:34px"' + dis + '>Save Note</button></form>' : '') +
                '</div>' +
                '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Customer</small><b style="font-size:15px">' + esc(cur.customer) + '</b><div style="font-size:11.5px;color:#64748b">' + esc(cur.phone || '—') + '</div></div><div class="kz-epo-kpi"><small>Payment</small><b style="font-size:15px">' + esc(cur.payment) + '</b><div style="font-size:11.5px;color:#64748b">' + (isPaid?'Paid':'Unpaid') + '</div></div><div class="kz-epo-kpi"><small>Order Date</small><b style="font-size:15px">' + esc(String(cur.date).slice(0,10)) + '</b></div><div class="kz-epo-kpi"><small>Total</small><b>' + taka(cur.total) + '</b></div></div>' +
                (cur.address ? '<div style="font-size:12.5px;color:#64748b;padding:0 2px"><b>Delivery Address:</b> ' + esc(cur.address) + '</div>' : '') +
                '<div style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Item</th><th>Qty</th><th>Unit Price</th><th>Line Total</th></tr></thead><tbody>' +
                  (cur.items.length ? cur.items.map(it => {
                    const qty = Number(it.quantity ?? it.qty ?? 1);
                    const up = Number(it.unit_price ?? it.price ?? 0);
                    return '<tr><td><b>' + esc(it.name || 'Item') + '</b></td><td>' + qty + '</td><td>' + taka(up) + '</td><td><b>' + taka(qty * up) + '</b></td></tr>';
                  }).join('') : '<tr><td colspan="4">Order summary: ' + taka(cur.total) + '</td></tr>') +
                '</tbody></table></div>';
              })() : '<div style="text-align:center;padding:40px;color:#94a3b8">No orders match this filter.</div>') +
            '</div>' +
          '</div>';
      } else if (sub === 'analytics') {
        const comp = all.filter(o => o.status === 'Completed').length;
        const rate = all.length ? Math.round(comp / all.length * 100) : 0;
        const rev = all.reduce((a, o) => a + o.total, 0);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Fulfillment Analytics</h2><span>Order processing health</span></div></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Total Orders</small><b>' + all.length + '</b></div><div class="kz-epo-kpi"><small>Fulfillment Rate</small><b style="color:#15803d">' + rate + '%</b></div><div class="kz-epo-kpi"><small>Pending Orders</small><b style="color:#d97706">' + all.filter(o=>o.status==='Pending').length + '</b></div><div class="kz-epo-kpi"><small>Order Volume</small><b>' + taka(rev) + '</b></div></div>';
      } else {
        const cods = all.filter(o => o.paid < o.total || o.payment === 'COD');
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>COD &amp; Pending Payments</h2><span>' + cods.length + ' orders awaiting settlement</span></div></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Order</th><th>Customer</th><th>Payment</th><th>Total</th><th>Due</th></tr></thead><tbody>' +
            (cods.length ? cods.map(o => '<tr><td><b>' + esc(o.id) + '</b></td><td>' + esc(o.customer) + '</td><td>' + esc(o.payment) + '</td><td>' + taka(o.total) + '</td><td><b style="color:#dc2626">' + taka(Math.max(0, o.total - o.paid)) + '</b></td></tr>').join('') : '<tr><td colspan="5" style="text-align:center;color:#15803d">No pending COD payments ✓</td></tr>') +
          '</tbody></table></div>';
      }
    },
    onClick(e) {
      if (e.target.closest('[data-ordpos]')) { E.open('sales', 'pos'); return true; }
      if (e.target.closest('#kzOrdRefresh')) { ordMsg = ''; ordErr = ''; ordFetch(); return true; }
      const stBtn = e.target.closest('[data-ordst]');
      if (stBtn) {
        const parts = String(stBtn.dataset.ordst || '').split(':');
        const rawId = parts[0], dbSt = parts[1], kind = parts[2];
        const lbl = liveOrders.displayLabel(dbSt);
        if (rawId && dbSt) {
          ordSelId = rawId;
          ordUpdateStatus(rawId, dbSt, kind === 'online', lbl);
        }
        return true;
      }
      const payBtn = e.target.closest('[data-ordpay]');
      if (payBtn) {
        const parts = String(payBtn.dataset.ordpay || '').split(':');
        const rawId = parts[0], ps = parts[1];
        if (rawId && ps) {
          ordUpdatePatch(rawId, { payment_status: ps, paid_at: ps === 'paid' ? new Date().toISOString() : null }, 'Payment marked ' + ps.toUpperCase() + '!');
        }
        return true;
      }
      const t = e.target.closest('[data-ordtab]'); if (t) { ordTab = t.dataset.ordtab; ordSelId = null; E.rerender(); return true; }
      const s = e.target.closest('[data-ordsel]'); if (s) { ordSelId = s.dataset.ordsel; ordMsg = ''; ordErr = ''; E.rerender(); return true; }
      const sh = e.target.closest('[data-ordship]');
      if (sh) {
        const key = String(sh.dataset.ordship);
        const o = getAllSales().find(x => String(x.rawId || x.id) === key || String(x.id) === key);
        if (o) {
          const shps = readJSON('klynzo-erp-shipments-v1', []);
          shps.unshift({ id: 'KZ-SHP-' + (8801 + shps.length), ref: o.id, customer: o.customer, courier: 'Steadfast', dest: o.address || 'Dhaka', cod: Math.max(0, o.total - o.paid), status: 'Pending' });
          saveJSON('klynzo-erp-shipments-v1', shps);
          E.open('shipment', 'tracking');
        }
        return true;
      }
      const pr = e.target.closest('[data-ordprt]');
      if (pr) {
        const key = String(pr.dataset.ordprt);
        const o = getAllSales().find(x => String(x.rawId || x.id) === key || String(x.id) === key);
        const m = $('kzPosModal'), b = $('kzRcptBody');
        if (o && m && b) {
          b.innerHTML = '<div class="kz-rcpt-hd"><h3>Klynzo</h3><p>Order Invoice</p></div><div class="kz-rcpt-meta"><span>' + esc(o.id) + '</span><span>' + esc(o.customer) + '</span></div><div class="kz-rcpt-items"><div><span>Total Items</span><b>' + taka(o.total) + '</b></div></div><div class="kz-rcpt-tot"><span>Total</span><b>' + taka(o.total) + '</b></div>';
          m.classList.add('open');
        }
        return true;
      }
    },
    onInput(e) {
      if (e.target.id === 'kzOrdQ') {
        const pos = e.target.selectionStart;
        ordQ = e.target.value;
        E.rerender();
        setTimeout(() => { const el = $('kzOrdQ'); if (el) { el.focus(); try { el.setSelectionRange(pos, pos); } catch {} } }, 0);
        return true;
      }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzOrdTrackForm') {
        const oid = e.target.dataset.oid;
        const note = String(fd.get('tracking_note') || '').trim() || null;
        if (oid) ordUpdatePatch(oid, { tracking_note: note }, 'Courier / tracking note saved!');
        return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 5. CRM & CUSTOMERS PIPELINE (customers)
  // ═══════════════════════════════════════════════════════════
  const CRM_LEADS_KEY = 'klynzo-erp-crm-leads-v1';
  let crmSel = 0, crmQ = '';
  E.register('customers', {
    title: 'CRM & Customers',
    items: [
      ['directory', 'Customer Directory', IC.users],
      ['segments',  'Loyalty Segments',   IC.chart],
      ['leads',     'Sales Pipeline',     IC.board],
    ],
    render(sub, main) {
      const custs = readJSON('klynzo-erp-customers-v1', [
        { name: 'Dedar Ahmed', phone: '01711-000111', email: 'dedar@mail.com', group: 'VIP', city: 'Dhaka' },
        { name: 'Shaharia Afroz', phone: '01812-222333', email: 'shaharia@mail.com', group: 'Retail', city: 'Chattogram' },
        { name: 'Rahim Uddin', phone: '01911-444555', email: 'rahim@mail.com', group: 'Wholesale', city: 'Sylhet' },
      ]);
      const sales = getAllSales();
      if (sub === 'directory') {
        const list = custs.filter(c => !crmQ || (c.name + ' ' + (c.phone || '')).toLowerCase().includes(crmQ.toLowerCase()));
        if (crmSel >= list.length) crmSel = 0;
        const cur = list[crmSel];
        const csales = cur ? sales.filter(s => s.customer === cur.name) : [];
        const ltv = csales.reduce((a, s) => a + s.total, 0);
        main.innerHTML =
          '<div class="kz-epo-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">Customers (' + custs.length + ')</b><button type="button" class="kz-e-btn pri" id="kzCrmNewBtn" style="height:30px;font-size:12px">+ Add</button></div>' +
              '<form class="kz-e-form hide" id="kzCrmAddForm"><label>Name<input name="name" required></label><label>Phone<input name="phone"></label><label>Group<select name="group"><option>Retail</option><option>VIP</option><option>Wholesale</option></select></label><button type="submit" class="kz-e-btn pri">Save</button></form>' +
              '<input id="kzCrmQ" type="search" value="' + esc(crmQ) + '" placeholder="Search customers…" style="height:36px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;font-size:13px">' +
              '<div style="display:grid;gap:4px">' +
                list.map((c, i) => '<button type="button" class="kz-epo-row' + (i===crmSel?' active':'') + '" data-crmsel="' + i + '" style="grid-template-columns:1fr auto"><span>' + esc(c.name) + '</span><span class="kz-e-pill">' + esc(c.group || 'Retail') + '</span></button>').join('') +
              '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (
                '<div class="kz-e-hd"><b style="font-size:18px">' + esc(cur.name) + '</b><span class="kz-e-pill ok">' + esc(cur.group || 'Retail') + '</span></div>' +
                '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Lifetime Spend</small><b style="color:#15803d">' + taka(ltv) + '</b></div><div class="kz-epo-kpi"><small>Total Orders</small><b>' + csales.length + '</b></div><div class="kz-epo-kpi"><small>Phone</small><b style="font-size:14px">' + esc(cur.phone || '—') + '</b></div><div class="kz-epo-kpi"><small>City</small><b style="font-size:14px">' + esc(cur.city || 'Dhaka') + '</b></div></div>' +
                '<b style="font-size:13.5px">Order History</b>' +
                '<table class="kz-e-tbl"><thead><tr><th>Invoice</th><th>Date</th><th>Payment</th><th>Total</th></tr></thead><tbody>' +
                  (csales.length ? csales.map(s => '<tr><td><b>' + esc(s.id) + '</b></td><td>' + esc(String(s.date).slice(0,10)) + '</td><td>' + esc(s.payment) + '</td><td><b>' + taka(s.total) + '</b></td></tr>').join('') : '<tr><td colspan="4" style="text-align:center;color:#94a3b8">No orders yet for this customer.</td></tr>') +
                '</tbody></table>'
              ) : '<div style="text-align:center;padding:40px;color:#94a3b8">Select a customer on the left.</div>') +
            '</div>' +
          '</div>';
      } else if (sub === 'segments') {
        const segs = ['VIP', 'Wholesale', 'Retail'];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Customer Loyalty Segments</h2><span>Group breakdown</span></div></div>' +
          '<div class="kz-e-card"><div class="kz-hbar-list">' +
            segs.map(g => {
              const cnt = custs.filter(c => (c.group || 'Retail') === g).length;
              return '<div class="kz-hbar-row"><span class="kz-hbar-name">' + g + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(cnt / Math.max(custs.length, 1) * 100) + '%;background:#8b5cf6"></div></div><b style="text-align:right">' + cnt + ' buyers</b></div>';
            }).join('') +
          '</div></div>';
      } else {
        let leads = readJSON(CRM_LEADS_KEY, null);
        if (!Array.isArray(leads)) {
          leads = [
            { title: 'Corporate Gift Order (50 sets)', client: 'Apex Group', value: 45000, stage: 'New Lead' },
            { title: 'POS Hardware Bundle (3 outlets)', client: 'FreshMart BD', value: 28500, stage: 'Proposal' },
            { title: 'Wholesale Kurta Lot', client: 'Sylhet Fashion', value: 62000, stage: 'Won' },
          ];
          saveJSON(CRM_LEADS_KEY, leads);
        }
        const stages = ['New Lead', 'Contacted', 'Proposal', 'Won'];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>CRM Sales Pipeline</h2><span>Total Pipeline: ' + taka(leads.reduce((a, l) => a + l.value, 0)) + '</span></div></div>' +
          '<form class="kz-e-form" id="kzLeadForm"><label>Deal Title<input name="title" required placeholder="e.g. Bulk POS setup"></label><label>Client<input name="client" required placeholder="Company name"></label><label>Est. Value (৳)<input name="value" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">+ Add Deal</button></form>' +
          '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px">' +
            stages.map((st, si) => {
              const items = leads.map((l, idx) => ({ ...l, idx })).filter(l => l.stage === st);
              return '<div class="kz-kb-col"><div class="kz-kb-colhd"><span>' + st + '</span><span class="kz-kb-cnt">' + items.length + '</span></div>' +
                items.map(l => '<div class="kz-kb-card"><b>' + esc(l.title) + '</b><div class="kz-kb-meta"><span>🏢 ' + esc(l.client) + '</span><b style="color:#15803d">' + taka(l.value) + '</b></div><div class="kz-kb-acts">' +
                  (si > 0 ? '<button type="button" data-lmv="' + l.idx + ':' + stages[si-1] + '">←</button>' : '') +
                  (si < 3 ? '<button type="button" data-lmv="' + l.idx + ':' + stages[si+1] + '">→</button>' : '') +
                  '<button type="button" data-ldel="' + l.idx + '">×</button></div></div>').join('') +
              '</div>';
            }).join('') +
          '</div>';
      }
    },
    onClick(e) {
      if (e.target.closest('#kzCrmNewBtn')) { $('kzCrmAddForm')?.classList.toggle('hide'); return true; }
      const s = e.target.closest('[data-crmsel]'); if (s) { crmSel = Number(s.dataset.crmsel); E.rerender(); return true; }
      const mv = e.target.closest('[data-lmv]');
      if (mv) { const [idx, st] = mv.dataset.lmv.split(':'); const all = readJSON(CRM_LEADS_KEY, []); if (all[Number(idx)]) { all[Number(idx)].stage = st; saveJSON(CRM_LEADS_KEY, all); E.rerender(); } return true; }
      const del = e.target.closest('[data-ldel]');
      if (del) { const all = readJSON(CRM_LEADS_KEY, []); all.splice(Number(del.dataset.ldel), 1); saveJSON(CRM_LEADS_KEY, all); E.rerender(); return true; }
    },
    onInput(e) {
      if (e.target.id === 'kzCrmQ') { crmQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzCrmQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzCrmAddForm') {
        const all = readJSON('klynzo-erp-customers-v1', []); all.unshift({ name: fd.get('name'), phone: fd.get('phone'), group: fd.get('group'), city: 'Dhaka' }); saveJSON('klynzo-erp-customers-v1', all); E.rerender(); return true;
      }
      if (e.target.id === 'kzLeadForm') {
        const all = readJSON(CRM_LEADS_KEY, []); all.unshift({ title: fd.get('title'), client: fd.get('client'), value: Number(fd.get('value'))||0, stage: 'New Lead' }); saveJSON(CRM_LEADS_KEY, all); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 6. MULTI-STORE & TRANSFERS (store)
  // ═══════════════════════════════════════════════════════════
  const TRF_KEY = 'klynzo-erp-stock-transfers-v1';
  E.register('store', {
    title: 'Store & Branch Management',
    items: [
      ['branches',    'Branches & Warehouses', IC.store],
      ['transfers',   'Stock Transfers',       IC.truck],
      ['performance', 'Store Performance',     IC.chart],
    ],
    render(sub, main) {
      let stores = readJSON('klynzo-erp-stores-v1', null);
      if (!Array.isArray(stores) || !stores.length) {
        stores = [
          { name: 'Klynzo Main Store — Dhaka', type: 'Retail Branch', city: 'Dhanmondi, Dhaka', manager: 'Tanvir Ahmed', phone: '01700-000000', active: true },
          { name: 'Uttara Central Warehouse', type: 'Main Warehouse', city: 'Uttara, Dhaka', manager: 'Kamrul Hasan', phone: '01811-223344', active: true },
        ];
        saveJSON('klynzo-erp-stores-v1', stores);
      }
      if (sub === 'branches') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Branches &amp; Warehouses</h2><span>' + stores.length + ' locations</span></div></div>' +
          '<form class="kz-e-form" id="kzEstForm"><label>Store Name<input name="name" required placeholder="Banani Outlet"></label><label>Type<select name="type"><option>Retail Branch</option><option>Main Warehouse</option><option>Pickup Hub</option></select></label><label>City<input name="city" required placeholder="Dhaka"></label><label>Manager<input name="manager" placeholder="Manager name"></label><button type="submit" class="kz-e-btn pri">+ Add Branch</button></form>' +
          '<div class="kz-e-2col">' +
            stores.map((s, i) => '<div class="kz-e-card"><div class="kz-e-hd"><b style="font-size:15px">🏪 ' + esc(s.name) + '</b><span class="kz-e-pill ' + (s.active!==false?'ok':'warn') + '">' + (s.active!==false?'Active':'Paused') + '</span></div>' +
              '<div style="font-size:12.5px;color:#64748b">' + esc(s.type) + ' · ' + esc(s.city) + '<br>Manager: <b>' + esc(s.manager || 'Admin') + '</b> · ' + esc(s.phone || '—') + '</div>' +
              '<div style="display:flex;gap:8px;justify-content:flex-end"><button type="button" class="kz-e-btn" style="height:28px;font-size:11.5px" data-sttog="' + i + '">' + (s.active!==false?'Pause':'Activate') + '</button>' + (stores.length>1?'<button type="button" class="kz-e-btn del" style="height:28px" data-stdel="' + i + '">×</button>':'') + '</div></div>').join('') +
          '</div>';
      } else if (sub === 'transfers') {
        const trfs = readJSON(TRF_KEY, [{ id: 'TRF-101', from: 'Uttara Central Warehouse', to: 'Klynzo Main Store — Dhaka', item: '58mm Thermal Printer', qty: 10, status: 'In Transit' }]);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Inter-Branch Stock Transfers</h2><span>Move inventory between outlets</span></div></div>' +
          '<form class="kz-e-form" id="kzTrfForm"><label>From<select name="from">' + stores.map(s=>'<option>'+esc(s.name)+'</option>').join('') + '</select></label><label>To<select name="to">' + stores.map(s=>'<option>'+esc(s.name)+'</option>').join('') + '</select></label><label>Item<input name="item" required placeholder="Item name"></label><label>Qty<input name="qty" type="number" min="1" value="5" required></label><button type="submit" class="kz-e-btn pri">+ Transfer</button></form>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Ref</th><th>From</th><th>To</th><th>Item</th><th>Qty</th><th>Status</th><th>Action</th></tr></thead><tbody>' +
            trfs.map((t, i) => '<tr><td><b>' + esc(t.id) + '</b></td><td>' + esc(t.from) + '</td><td>' + esc(t.to) + '</td><td>' + esc(t.item) + '</td><td><b>' + t.qty + '</b></td><td><span class="kz-e-pill ' + (t.status==='Received'?'ok':'warn') + '">' + esc(t.status) + '</span></td><td>' + (t.status!=='Received'?'<button type="button" class="kz-e-btn ok" style="height:28px;font-size:11.5px" data-trfrec="' + i + '">Mark Received</button>':'✓') + '</td></tr>').join('') +
          '</tbody></table></div>';
      } else {
        const rev = getAllSales().reduce((a, s) => a + s.total, 0);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Store Performance</h2><span>Branch revenue share</span></div></div>' +
          '<div class="kz-e-card"><div class="kz-hbar-list">' +
            stores.map((s, i) => { const share = i === 0 ? Math.round(rev * 0.72) : Math.round(rev * 0.28 / Math.max(stores.length - 1, 1)); return '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(s.name) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + (i===0?82:36) + '%;background:#e11d48"></div></div><b style="text-align:right">' + taka(share) + '</b></div>'; }).join('') +
          '</div></div>';
      }
    },
    onClick(e) {
      const t = e.target.closest('[data-sttog]'); if (t) { const s = readJSON('klynzo-erp-stores-v1', []); if (s[Number(t.dataset.sttog)]) { s[Number(t.dataset.sttog)].active = s[Number(t.dataset.sttog)].active === false; saveJSON('klynzo-erp-stores-v1', s); E.rerender(); } return true; }
      const d = e.target.closest('[data-stdel]'); if (d) { const s = readJSON('klynzo-erp-stores-v1', []); s.splice(Number(d.dataset.stdel), 1); saveJSON('klynzo-erp-stores-v1', s); E.rerender(); return true; }
      const r = e.target.closest('[data-trfrec]'); if (r) { const tr = readJSON(TRF_KEY, []); if (tr[Number(r.dataset.trfrec)]) { tr[Number(r.dataset.trfrec)].status = 'Received'; saveJSON(TRF_KEY, tr); E.rerender(); } return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEstForm') {
        const s = readJSON('klynzo-erp-stores-v1', []); s.unshift({ name: fd.get('name'), type: fd.get('type'), city: fd.get('city'), manager: fd.get('manager'), active: true }); saveJSON('klynzo-erp-stores-v1', s); E.rerender(); return true;
      }
      if (e.target.id === 'kzTrfForm') {
        const tr = readJSON(TRF_KEY, []); tr.unshift({ id: 'TRF-' + (101 + tr.length), from: fd.get('from'), to: fd.get('to'), item: fd.get('item'), qty: Number(fd.get('qty'))||1, status: 'In Transit' }); saveJSON(TRF_KEY, tr); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 7. SHIPMENT & COURIER FLEET (shipment)
  // ═══════════════════════════════════════════════════════════
  let shpTab = 'All', shpSel = 0, shpQ = '';
  E.register('shipment', {
    title: 'Shipment & Fleet',
    items: [
      ['tracking', 'Live Tracking',   IC.truck],
      ['couriers', 'Courier Partners', IC.chart],
      ['cod',      'COD Settlement',  IC.cash],
    ],
    render(sub, main) {
      let shps = readJSON('klynzo-erp-shipments-v1', null);
      if (!Array.isArray(shps) || !shps.length) {
        shps = [
          { id: 'KZ-SHP-8801', ref: 'KZ-101', customer: 'Rahim Uddin', courier: 'Steadfast', dest: 'Gulshan, Dhaka', cod: 4300, status: 'In Transit', settled: false },
          { id: 'KZ-SHP-8802', ref: 'KZ-102', customer: 'Nusrat Jahan', courier: 'Pathao', dest: 'Dhanmondi, Dhaka', cod: 3890, status: 'Pending', settled: false },
        ];
        saveJSON('klynzo-erp-shipments-v1', shps);
      }
      if (sub === 'tracking') {
        const list = shps.map((x, idx) => ({ ...x, idx })).filter(x => (shpTab === 'All' || x.status === shpTab) && (!shpQ || (x.id + ' ' + x.customer + ' ' + x.courier).toLowerCase().includes(shpQ.toLowerCase())));
        if (shpSel >= list.length) shpSel = 0;
        const cur = list[shpSel];
        main.innerHTML =
          '<div class="kz-epo-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">Shipments (' + shps.length + ')</b><button type="button" class="kz-e-btn pri" id="kzEshpNewBtn" style="height:30px;font-size:12px">+ New</button></div>' +
              '<form class="kz-e-form hide" id="kzEshpForm"><label>Order<input name="ref" required placeholder="KZ-105"></label><label>Customer<input name="customer" required></label><label>Courier<select name="courier"><option>Steadfast</option><option>Pathao</option><option>RedX</option><option>Sundarban</option></select></label><label>Destination<input name="dest" required></label><label>COD (৳)<input name="cod" type="number" value="0"></label><button type="submit" class="kz-e-btn pri">Create</button></form>' +
              '<div class="kz-e-seg" style="width:100%;justify-content:space-between">' + ['All','Pending','In Transit','Delivered'].map(t => '<button type="button" class="' + (shpTab===t?'active':'') + '" data-shptab="' + t + '" style="padding:0 8px">' + t + '</button>').join('') + '</div>' +
              '<input id="kzEshpQ" type="search" value="' + esc(shpQ) + '" placeholder="Search tracking ID or courier…" style="height:36px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;font-size:13px">' +
              '<div style="display:grid;gap:4px">' +
                list.map((x, i) => '<button type="button" class="kz-epo-row' + (i===shpSel?' active':'') + '" data-shpsel="' + i + '" style="grid-template-columns:1fr 1fr auto"><span>' + esc(x.id) + '</span><span>' + esc(x.courier) + '</span><span class="kz-e-pill ' + (x.status==='Delivered'?'ok':'warn') + '">' + esc(x.status) + '</span></button>').join('') +
              '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (
                '<div class="kz-e-hd"><div style="display:flex;align-items:center;gap:8px"><b style="font-size:18px">' + esc(cur.id) + '</b><span class="kz-e-pill ' + (cur.status==='Delivered'?'ok':'warn') + '">' + esc(cur.status) + '</span></div>' +
                  '<div style="display:flex;gap:8px">' +
                    (cur.status==='Pending' ? '<button type="button" class="kz-e-btn pri" data-shpadv="' + cur.idx + ':In Transit">Dispatch →</button>' : '') +
                    (cur.status==='In Transit' ? '<button type="button" class="kz-e-btn ok" data-shpadv="' + cur.idx + ':Delivered">Mark Delivered</button>' : '') +
                    '<button type="button" class="kz-e-btn" id="kzEshpPrint">🖨 Print Waybill</button>' +
                  '</div></div>' +
                '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Customer</small><b style="font-size:15px">' + esc(cur.customer) + '</b></div><div class="kz-epo-kpi"><small>Courier</small><b style="font-size:15px">' + esc(cur.courier) + '</b></div><div class="kz-epo-kpi"><small>Destination</small><b style="font-size:14px">' + esc(cur.dest) + '</b></div><div class="kz-epo-kpi"><small>COD Amount</small><b>' + taka(cur.cod) + '</b></div></div>' +
                '<div style="background:#fff;color:#0f172a;border:2px dashed #94a3b8;border-radius:14px;padding:16px;text-align:center;display:grid;gap:6px">' +
                  '<div style="display:flex;justify-content:space-between;font-size:12px"><b>KLYNZO EXPRESS WAYBILL</b><b style="color:#0284c7">' + esc(cur.courier) + '</b></div>' +
                  makeBarcodeSvg(cur.id, 210) +
                  '<span style="font-size:11.5px;font-weight:800;letter-spacing:.15em">' + esc(cur.id) + ' · ORDER ' + esc(cur.ref) + '</span>' +
                '</div>'
              ) : '<div style="text-align:center;padding:40px;color:#94a3b8">No shipments in this filter.</div>') +
            '</div>' +
          '</div>';
      } else if (sub === 'couriers') {
        const cm = {}; shps.forEach(x => { cm[x.courier] = (cm[x.courier] || 0) + 1; });
        const rows = Object.entries(cm).sort((a,b)=>b[1]-a[1]); const mx = Math.max(...rows.map(x=>x[1]), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Courier Partners Analytics</h2><span>Volume by carrier</span></div></div>' +
          '<div class="kz-e-card"><div class="kz-hbar-list">' +
            rows.map(([c, n]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(c) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(n/mx*100) + '%;background:#2563eb"></div></div><b style="text-align:right">' + n + ' parcels</b></div>').join('') +
          '</div></div>';
      } else {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Courier COD Settlement</h2><span>Track cash collected by courier</span></div></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Tracking</th><th>Courier</th><th>Customer</th><th>COD</th><th>Settlement</th><th>Action</th></tr></thead><tbody>' +
            shps.map((x, i) => '<tr><td><b>' + esc(x.id) + '</b></td><td>' + esc(x.courier) + '</td><td>' + esc(x.customer) + '</td><td><b>' + taka(x.cod) + '</b></td><td><span class="kz-e-pill ' + (x.settled?'ok':'warn') + '">' + (x.settled?'Settled':'Pending') + '</span></td><td><button type="button" class="kz-e-btn ' + (x.settled?'':'ok') + '" style="height:28px;font-size:11.5px" data-shpset="' + i + '">' + (x.settled?'Undo':'Mark Settled') + '</button></td></tr>').join('') +
          '</tbody></table></div>';
      }
    },
    onClick(e) {
      if (e.target.closest('#kzEshpNewBtn')) { $('kzEshpForm')?.classList.toggle('hide'); return true; }
      if (e.target.closest('#kzEshpPrint')) { window.print(); return true; }
      const t = e.target.closest('[data-shptab]'); if (t) { shpTab = t.dataset.shptab; shpSel = 0; E.rerender(); return true; }
      const s = e.target.closest('[data-shpsel]'); if (s) { shpSel = Number(s.dataset.shpsel); E.rerender(); return true; }
      const adv = e.target.closest('[data-shpadv]');
      if (adv) { const [i, st] = adv.dataset.shpadv.split(':'); const all = readJSON('klynzo-erp-shipments-v1', []); if (all[Number(i)]) { all[Number(i)].status = st; saveJSON('klynzo-erp-shipments-v1', all); E.rerender(); } return true; }
      const st = e.target.closest('[data-shpset]');
      if (st) { const all = readJSON('klynzo-erp-shipments-v1', []); if (all[Number(st.dataset.shpset)]) { all[Number(st.dataset.shpset)].settled = !all[Number(st.dataset.shpset)].settled; saveJSON('klynzo-erp-shipments-v1', all); E.rerender(); } return true; }
    },
    onInput(e) {
      if (e.target.id === 'kzEshpQ') { shpQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzEshpQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEshpForm') {
        const all = readJSON('klynzo-erp-shipments-v1', []);
        all.unshift({ id: 'KZ-SHP-' + (8801 + all.length), ref: fd.get('ref'), customer: fd.get('customer'), courier: fd.get('courier'), dest: fd.get('dest'), cod: Number(fd.get('cod'))||0, status: 'Pending', settled: false });
        saveJSON('klynzo-erp-shipments-v1', all); E.rerender(); return true;
      }
    }
  });
})();
</script>
"""
if 'id="klynzo-erp-ops-modules"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Ops Modules")
    html = html.replace("</body>", ops_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
