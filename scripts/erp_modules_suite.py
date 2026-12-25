import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
suite_block = r"""
<script id="klynzo-erp-suite-modules">
(() => {
  const E = window.KlynzoEnt;
  if (!E || document.documentElement.dataset.kzSuiteEnt) return;
  document.documentElement.dataset.kzSuiteEnt = '1';
  const { $, esc, taka, readJSON, saveJSON, getProducts, dlCSV, IC } = E.h;

  // ═══════════════════════════════════════════════════════════
  // 8. MARKETING & GROWTH STUDIO (marketing)
  // ═══════════════════════════════════════════════════════════
  const BCAST_KEY = 'klynzo-erp-broadcasts-v1';
  E.register('marketing', {
    title: 'Marketing & Growth',
    items: [
      ['campaigns', 'Campaigns',     IC.mega],
      ['coupons',   'Promo Codes',   IC.tag],
      ['broadcast', 'SMS / Broadcast', IC.chat],
    ],
    render(sub, main) {
      let camps = readJSON('klynzo-erp-marketing-v1', null);
      if (!Array.isArray(camps) || !camps.length) {
        camps = [
          { name: 'Winter Luxe Launch', channel: 'Facebook Ads', code: 'WINTER15', disc: 15, budget: 12000, active: true },
          { name: 'VIP Repeat Buyers', channel: 'Storefront Coupon', code: 'KLYNZO10', disc: 10, budget: 3500, active: true },
        ];
        saveJSON('klynzo-erp-marketing-v1', camps);
      }
      if (sub === 'campaigns') {
        const active = camps.filter(c => c.active).length;
        const budget = camps.reduce((a, c) => a + (Number(c.budget) || 0), 0);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Marketing Campaigns</h2><span>Multi-channel growth studio</span></div></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Active Campaigns</small><b style="color:#db2777">' + active + '</b></div><div class="kz-epo-kpi"><small>Total Budget</small><b>' + taka(budget) + '</b></div><div class="kz-epo-kpi"><small>Promo Codes</small><b>' + camps.filter(c => c.code).length + '</b></div><div class="kz-epo-kpi"><small>Est. Reach</small><b>' + (active * 4200).toLocaleString('en-BD') + '</b></div></div>' +
          '<form class="kz-e-form" id="kzEmktForm"><label>Campaign<input name="name" required placeholder="Eid Flash Sale"></label><label>Channel<select name="channel"><option>Facebook Ads</option><option>Instagram</option><option>SMS Blast</option><option>Storefront Coupon</option></select></label><label>Code<input name="code" placeholder="EID20"></label><label>Disc %<input name="disc" type="number" min="0" max="90" value="10"></label><label>Budget (৳)<input name="budget" type="number" value="5000"></label><button type="submit" class="kz-e-btn pri">+ Launch</button></form>' +
          '<div class="kz-e-2col">' +
            camps.map((c, i) => '<div class="kz-e-card"><div class="kz-e-hd"><b style="font-size:15px">' + esc(c.name) + '</b><span class="kz-e-pill ' + (c.active?'ok':'warn') + '">' + (c.active?'Active':'Paused') + '</span></div>' +
              '<div style="font-size:12.5px;color:#64748b">' + esc(c.channel) + ' · Budget <b>' + taka(c.budget) + '</b></div>' +
              (c.code ? '<div><span class="kz-cmp-code" data-copycode="' + esc(c.code) + '" style="cursor:pointer">' + esc(c.code) + ' · ' + c.disc + '% OFF (Click to copy)</span></div>' : '') +
              '<div style="display:flex;gap:8px;justify-content:flex-end"><button type="button" class="kz-e-btn" style="height:28px;font-size:11.5px" data-mkttog="' + i + '">' + (c.active?'Pause':'Activate') + '</button><button type="button" class="kz-e-btn del" style="height:28px" data-mktdel="' + i + '">×</button></div></div>').join('') +
          '</div>';
      } else if (sub === 'coupons') {
        const codes = camps.filter(c => c.code);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Promo Codes Manager</h2><span>Click any code to copy</span></div></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Promo Code</th><th>Campaign</th><th>Discount</th><th>Status</th><th>Action</th></tr></thead><tbody>' +
            codes.map(c => '<tr><td><span class="kz-cmp-code" data-copycode="' + esc(c.code) + '" style="cursor:pointer">' + esc(c.code) + '</span></td><td>' + esc(c.name) + '</td><td><b>' + c.disc + '% OFF</b></td><td><span class="kz-e-pill ' + (c.active?'ok':'warn') + '">' + (c.active?'Active':'Paused') + '</span></td><td><button type="button" class="kz-e-btn" style="height:28px;font-size:11.5px" data-copycode="' + esc(c.code) + '">Copy Code</button></td></tr>').join('') +
          '</tbody></table></div>';
      } else {
        const logs = readJSON(BCAST_KEY, [{ date: new Date().toISOString().slice(0,10), seg: 'VIP Buyers', msg: 'Exclusive 15% off on our new Winter collection — use WINTER15!' }]);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>SMS &amp; WhatsApp Broadcast</h2><span>Engage customer segments directly</span></div></div>' +
          '<form class="kz-e-form" id="kzBcastForm"><label>Target Segment<select name="seg"><option>All Customers</option><option>VIP Buyers</option><option>Wholesale</option><option>Retail</option></select></label><label style="grid-column:span 2">Message<input name="msg" required placeholder="Flash sale starts tonight! Use code KLYNZO10…"></label><button type="submit" class="kz-e-btn pri">Send Broadcast</button></form>' +
          '<div class="kz-e-card"><b style="font-size:14px">Sent Broadcast History</b>' +
            logs.map(l => '<div style="padding:10px 0;border-bottom:1px solid rgba(148,163,184,.2)"><div style="display:flex;justify-content:space-between;font-size:12px;color:#64748b"><span class="kz-e-pill">' + esc(l.seg) + '</span><span>' + esc(l.date) + '</span></div><div style="margin-top:5px;font-size:13.5px">' + esc(l.msg) + '</div></div>').join('') +
          '</div>';
      }
    },
    onClick(e) {
      const cp = e.target.closest('[data-copycode]');
      if (cp) { navigator.clipboard?.writeText(cp.dataset.copycode).catch(()=>{}); const orig = cp.textContent; cp.textContent = 'Copied ✓'; setTimeout(() => { cp.textContent = orig; }, 1100); return true; }
      const t = e.target.closest('[data-mkttog]'); if (t) { const c = readJSON('klynzo-erp-marketing-v1', []); if (c[Number(t.dataset.mkttog)]) { c[Number(t.dataset.mkttog)].active = !c[Number(t.dataset.mkttog)].active; saveJSON('klynzo-erp-marketing-v1', c); E.rerender(); } return true; }
      const d = e.target.closest('[data-mktdel]'); if (d) { const c = readJSON('klynzo-erp-marketing-v1', []); c.splice(Number(d.dataset.mktdel), 1); saveJSON('klynzo-erp-marketing-v1', c); E.rerender(); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEmktForm') {
        const c = readJSON('klynzo-erp-marketing-v1', []); c.unshift({ name: fd.get('name'), channel: fd.get('channel'), code: String(fd.get('code')||'').toUpperCase(), disc: Number(fd.get('disc'))||0, budget: Number(fd.get('budget'))||0, active: true }); saveJSON('klynzo-erp-marketing-v1', c); E.rerender(); return true;
      }
      if (e.target.id === 'kzBcastForm') {
        const l = readJSON(BCAST_KEY, []); l.unshift({ date: new Date().toISOString().slice(0,10), seg: fd.get('seg'), msg: fd.get('msg') }); saveJSON(BCAST_KEY, l); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 9. WORK MANAGEMENT — 4-COL KANBAN + LIST + WORKLOAD (tasks)
  // ═══════════════════════════════════════════════════════════
  let tskQ = '', tskPri = 'All';
  E.register('tasks', {
    title: 'Work Management',
    items: [
      ['board',    'Kanban Board',  IC.board],
      ['list',     'Task List',     IC.list],
      ['workload', 'Team Workload', IC.users],
    ],
    render(sub, main) {
      let tasks = readJSON('klynzo-erp-tasks-v1', null);
      if (!Array.isArray(tasks) || !tasks.length) {
        tasks = [
          { title: 'Restock 58mm Thermal Printer (50 pcs)', assignee: 'Rahim', priority: 'High', due: new Date().toISOString().slice(0,10), status: 'To Do' },
          { title: 'Prepare Winter Flash Sale creatives', assignee: 'Nadia', priority: 'Medium', due: new Date().toISOString().slice(0,10), status: 'In Progress' },
          { title: 'Review Dhaka Wholesale PO invoice', assignee: 'Admin', priority: 'High', due: new Date().toISOString().slice(0,10), status: 'Review' },
          { title: 'Reconcile weekly bKash settlement', assignee: 'Admin', priority: 'Low', due: new Date().toISOString().slice(0,10), status: 'Done' },
        ];
        saveJSON('klynzo-erp-tasks-v1', tasks);
      }
      const cols = ['To Do', 'In Progress', 'Review', 'Done'];
      const done = tasks.filter(t => t.status === 'Done').length;
      const pct = tasks.length ? Math.round(done / tasks.length * 100) : 0;
      if (sub === 'board') {
        const filtered = tasks.map((t, idx) => ({ ...t, idx })).filter(t => (!tskQ || t.title.toLowerCase().includes(tskQ.toLowerCase())) && (tskPri === 'All' || t.priority === tskPri));
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Kanban Board</h2><span>' + pct + '% complete (' + done + '/' + tasks.length + ')</span></div>' +
            '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><input id="kzEtskQ" type="search" value="' + esc(tskQ) + '" placeholder="Filter tasks…" style="height:34px;width:185px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px"><select id="kzEtskP" style="height:34px;width:auto;border-radius:9px;border:1px solid #cbd5e1;padding:0 10px;font-size:12.5px">' + ['All','High','Medium','Low'].map(p=>'<option'+(tskPri===p?' selected':'')+'>'+p+'</option>').join('') + '</select><button type="button" class="kz-e-btn" id="kzEtskCsv">↓ CSV</button></div></div>' +
          '<div class="kz-prog-track"><div class="kz-prog-fill" style="width:' + pct + '%"></div></div>' +
          '<form class="kz-e-form" id="kzEtskForm"><label>Task<input name="title" required placeholder="Add a team task…"></label><label>Assignee<input name="assignee" placeholder="Rahim"></label><label>Priority<select name="priority"><option>High</option><option selected>Medium</option><option>Low</option></select></label><label>Due<input name="due" type="date"></label><button type="submit" class="kz-e-btn pri">+ Add Task</button></form>' +
          '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">' +
            cols.map((col, ci) => {
              const items = filtered.filter(t => t.status === col);
              return '<div class="kz-kb-col"><div class="kz-kb-colhd"><span>' + col + '</span><span class="kz-kb-cnt">' + items.length + '</span></div>' +
                (items.length ? items.map(t => '<div class="kz-kb-card"><b>' + esc(t.title) + '</b><div class="kz-kb-meta"><span class="kz-pri-' + esc(t.priority) + '">' + esc(t.priority) + '</span><span>👤 ' + esc(t.assignee || 'Team') + '</span></div><div class="kz-kb-acts">' +
                  (ci > 0 ? '<button type="button" data-etmv="' + t.idx + ':' + cols[ci-1] + '">←</button>' : '') +
                  (ci < 3 ? '<button type="button" data-etmv="' + t.idx + ':' + cols[ci+1] + '">→</button>' : '') +
                  '<button type="button" data-etdel="' + t.idx + '">×</button></div></div>').join('') : '<div style="font-size:12px;color:#94a3b8;text-align:center;padding:12px">Empty</div>') +
              '</div>';
            }).join('') +
          '</div>';
      } else if (sub === 'list') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>All Tasks</h2><span>' + tasks.length + ' total</span></div><button type="button" class="kz-e-btn pri" id="kzEtskCsv">↓ Export CSV</button></div>' +
          '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Task</th><th>Assignee</th><th>Priority</th><th>Due</th><th>Status</th></tr></thead><tbody>' +
            tasks.map(t => '<tr><td><b>' + esc(t.title) + '</b></td><td>' + esc(t.assignee||'Team') + '</td><td><span class="kz-pri-' + esc(t.priority) + '">' + esc(t.priority) + '</span></td><td>' + esc(t.due||'—') + '</td><td><span class="kz-e-pill ' + (t.status==='Done'?'ok':'') + '">' + esc(t.status) + '</span></td></tr>').join('') +
          '</tbody></table></div>';
      } else {
        const wm = {}; tasks.forEach(t => { const a = t.assignee || 'Team'; wm[a] = (wm[a]||0) + 1; });
        const rows = Object.entries(wm).sort((a,b)=>b[1]-a[1]); const mx = Math.max(...rows.map(x=>x[1]), 1);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Team Workload</h2><span>Tasks per assignee</span></div></div>' +
          '<div class="kz-e-card"><div class="kz-hbar-list">' +
            rows.map(([a, c]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(a) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(c/mx*100) + '%;background:#8b5cf6"></div></div><b style="text-align:right">' + c + ' tasks</b></div>').join('') +
          '</div></div>';
      }
    },
    onClick(e) {
      const mv = e.target.closest('[data-etmv]'); if (mv) { const [i, st] = mv.dataset.etmv.split(':'); const all = readJSON('klynzo-erp-tasks-v1', []); if (all[Number(i)]) { all[Number(i)].status = st; saveJSON('klynzo-erp-tasks-v1', all); E.rerender(); } return true; }
      const d = e.target.closest('[data-etdel]'); if (d) { const all = readJSON('klynzo-erp-tasks-v1', []); all.splice(Number(d.dataset.etdel), 1); saveJSON('klynzo-erp-tasks-v1', all); E.rerender(); return true; }
      if (e.target.closest('#kzEtskCsv')) { dlCSV('klynzo-tasks.csv', [['Title','Assignee','Priority','Due','Status'], ...readJSON('klynzo-erp-tasks-v1', []).map(t=>[t.title,t.assignee,t.priority,t.due,t.status])]); return true; }
    },
    onInput(e) { if (e.target.id === 'kzEtskQ') { tskQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzEtskQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; } },
    onChange(e) { if (e.target.id === 'kzEtskP') { tskPri = e.target.value; E.rerender(); return true; } },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEtskForm') {
        const all = readJSON('klynzo-erp-tasks-v1', []); all.unshift({ title: fd.get('title'), assignee: fd.get('assignee')||'Team', priority: fd.get('priority'), due: fd.get('due'), status: 'To Do' }); saveJSON('klynzo-erp-tasks-v1', all); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 10. MULTI-SHEET EXCEL SPREADSHEET (excel)
  // ═══════════════════════════════════════════════════════════
  const XL_SHEETS_KEY = 'klynzo-erp-sheets-v2';
  let xlIdx = 0;
  const loadSheets = () => {
    let sh = readJSON(XL_SHEETS_KEY, null);
    if (!Array.isArray(sh) || !sh.length) {
      sh = [
        { name: 'Inventory Sheet', rows: [['58mm Thermal Printer','Hardware','68','2800'],['Fingerprint Scanner','Hardware','28','2900'],['Barcode Scanner','Hardware','41','700'],['','','','']] },
        { name: 'Monthly Budget', rows: [['Office Rent','Fixed','1','25000'],['Facebook Ads','Marketing','1','12000'],['Utilities & Net','Fixed','1','4500'],['','','','']] },
      ];
      saveJSON(XL_SHEETS_KEY, sh);
    }
    return sh;
  };
  E.register('excel', {
    title: 'Klynzo Spreadsheet',
    items: [
      ['sheet',     'Workbooks',  IC.grid],
      ['templates', 'Templates',  IC.doc],
    ],
    render(sub, main) {
      const sheets = loadSheets();
      if (xlIdx >= sheets.length) xlIdx = 0;
      const cur = sheets[xlIdx];
      if (sub === 'sheet') {
        let sQty = 0, sTot = 0;
        cur.rows.forEach(r => { const q = Number(r[2])||0, u = Number(r[3])||0; sQty += q; sTot += q*u; });
        main.innerHTML =
          '<div class="kz-e-hd"><div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center">' +
            sheets.map((s, i) => '<button type="button" class="kz-epos-tab' + (i===xlIdx?' active':'') + '" data-xltab="' + i + '">▦ ' + esc(s.name) + '</button>').join('') +
            '<button type="button" class="kz-e-btn" id="kzExlNew" style="height:30px;padding:0 10px">+</button></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="kz-e-btn" id="kzExlSync">↻ Sync Products</button><button type="button" class="kz-e-btn" id="kzExlRow">+ Row</button><button type="button" class="kz-e-btn pri" id="kzExlCsv">↓ CSV</button></div></div>' +
          '<div class="kz-e-card" style="padding:0;overflow-x:auto"><table class="kz-xl-tbl"><thead><tr><th style="width:36px">#</th><th>A · Item</th><th>B · Category</th><th>C · Qty</th><th>D · Unit (৳)</th><th>E · Total (৳)</th></tr></thead><tbody>' +
            cur.rows.map((r, ri) => { const t = (Number(r[2])||0)*(Number(r[3])||0); return '<tr><td class="rn">' + (ri+1) + '</td>' + [0,1,2,3].map(ci => '<td><input data-exlr="' + ri + '" data-exlc="' + ci + '" value="' + esc(r[ci]||'') + '"></td>').join('') + '<td style="padding:8px 10px;font-weight:750" id="kzExlT' + ri + '">' + (t?taka(t):'—') + '</td></tr>'; }).join('') +
          '</tbody><tfoot id="kzExlFt"><tr><td colspan="3">SUM TOTAL</td><td>' + sQty + '</td><td>—</td><td>' + taka(sTot) + '</td></tr></tfoot></table></div>';
      } else {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Business Templates</h2><span>1-click starter workbooks</span></div></div>' +
          '<div class="kz-e-2col">' +
            [['forecast', 'Sales Forecast Q1', 'Project monthly units and revenue targets'],
             ['audit', 'Stock Audit Sheet', 'Count physical vs system inventory'],
             ['quote', 'Supplier Quote Compare', 'Compare wholesale unit costs side by side']].map(([k, t, d]) =>
              '<div class="kz-e-card"><b style="font-size:15px">' + t + '</b><span style="font-size:12.5px;color:#64748b">' + d + '</span><div><button type="button" class="kz-e-btn pri" data-xltpl="' + k + '">Use Template →</button></div></div>'
            ).join('') +
          '</div>';
      }
    },
    onClick(e) {
      const tb = e.target.closest('[data-xltab]'); if (tb) { xlIdx = Number(tb.dataset.xltab); E.rerender(); return true; }
      if (e.target.closest('#kzExlNew')) { const sh = loadSheets(); sh.push({ name: 'Sheet ' + (sh.length+1), rows: [['','','',''],['','','',''],['','','','']] }); saveJSON(XL_SHEETS_KEY, sh); xlIdx = sh.length-1; E.rerender(); return true; }
      if (e.target.closest('#kzExlRow')) { const sh = loadSheets(); sh[xlIdx].rows.push(['','','','']); saveJSON(XL_SHEETS_KEY, sh); E.rerender(); return true; }
      if (e.target.closest('#kzExlSync')) { const sh = loadSheets(); sh[xlIdx].rows = getProducts().map(pr => [pr.name||pr.title, pr.category||'General', String(pr.stock??0), String(pr.sale_price??pr.price??0)]); saveJSON(XL_SHEETS_KEY, sh); E.rerender(); return true; }
      if (e.target.closest('#kzExlCsv')) { const sh = loadSheets()[xlIdx]; dlCSV(sh.name.toLowerCase().replace(/\s+/g,'-') + '.csv', [['Item','Category','Qty','Unit','Total'], ...sh.rows.map(r=>[...r,(Number(r[2])||0)*(Number(r[3])||0)])]); return true; }
      const tp = e.target.closest('[data-xltpl]');
      if (tp) {
        const sh = loadSheets();
        const presets = {
          forecast: { name: 'Sales Forecast', rows: [['January Target','Online + POS','120','1800'],['February Target','Online + POS','145','1850'],['March Target','Online + POS','180','1900']] },
          audit: { name: 'Stock Audit', rows: [['Thermal Printer','Shelf A1','68','2800'],['Barcode Scanner','Shelf A2','41','700']] },
          quote: { name: 'Supplier Quotes', rows: [['Vendor A — Thermal 80mm','Wholesale','50','1950'],['Vendor B — Thermal 80mm','Wholesale','50','2100']] },
        };
        sh.push(presets[tp.dataset.xltpl]); saveJSON(XL_SHEETS_KEY, sh); xlIdx = sh.length - 1; E.setSub('sheet'); return true;
      }
    },
    onInput(e) {
      const inp = e.target.closest('[data-exlr]');
      if (inp) {
        const sh = loadSheets(); const ri = Number(inp.dataset.exlr), ci = Number(inp.dataset.exlc);
        sh[xlIdx].rows[ri][ci] = inp.value; saveJSON(XL_SHEETS_KEY, sh);
        const r = sh[xlIdx].rows[ri]; const t = (Number(r[2])||0)*(Number(r[3])||0);
        const cell = $('kzExlT' + ri); if (cell) cell.textContent = t ? taka(t) : '—';
        let sq = 0, st = 0; sh[xlIdx].rows.forEach(x => { const q = Number(x[2])||0, u = Number(x[3])||0; sq += q; st += q*u; });
        const ft = $('kzExlFt'); if (ft) ft.innerHTML = '<tr><td colspan="3">SUM TOTAL</td><td>' + sq + '</td><td>—</td><td>' + taka(st) + '</td></tr>';
        return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 11. FINANCIAL CALCULATOR SUITE (calculator)
  // ═══════════════════════════════════════════════════════════
  let cBuf = '0', cExpr = '', cHist = [];
  const safeEval = expr => {
    const toks = (expr.match(/\d*\.?\d+|[+\-*/]/g) || []);
    if (!toks.length) return 0;
    let nums = [parseFloat(toks[0]) || 0];
    for (let i = 1; i < toks.length; i += 2) {
      const op = toks[i], n = parseFloat(toks[i + 1]);
      if (isNaN(n)) break;
      if (op === '*') nums[nums.length - 1] *= n;
      else if (op === '/') nums[nums.length - 1] = n === 0 ? 0 : nums[nums.length - 1] / n;
      else if (op === '-') nums.push(-n);
      else nums.push(n);
    }
    return Math.round(nums.reduce((a, b) => a + b, 0) * 10000) / 10000;
  };
  let mCost = 1200, mSell = 1850, mVat = 5, mQty = 10;
  let lAmt = 500000, lRate = 11, lMos = 24;
  E.register('calculator', {
    title: 'Financial Calculator',
    items: [
      ['standard', 'Calculator',       IC.calc],
      ['margin',   'Margin & VAT',     IC.pct],
      ['emi',      'Loan EMI & ROI',   IC.cash],
    ],
    render(sub, main) {
      if (sub === 'standard') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Business Calculator</h2><span>History tape + keyboard ready</span></div></div>' +
          '<div class="kz-calc-wrap">' +
            '<div class="kz-calc-box"><div class="kz-calc-disp"><div class="kz-calc-expr">' + esc(cExpr) + '</div><div class="kz-calc-val">' + esc(cBuf) + '</div></div>' +
              '<div class="kz-calc-keys">' +
                [['C','fn'],['BS','fn'],['%','fn'],['/','op'],['7',''],['8',''],['9',''],['*','op'],['4',''],['5',''],['6',''],['-','op'],['1',''],['2',''],['3',''],['+','op'],['0',''],['.',''],['=','eq']].map(([k, cls]) => '<button type="button" class="' + cls + '" data-eck="' + k + '">' + (k==='BS'?'⌫':(k==='*'?'×':(k==='/'?'÷':k))) + '</button>').join('') +
              '</div></div>' +
            '<div class="kz-e-card"><b style="font-size:14px">Calculation Tape</b>' +
              (cHist.length ? cHist.map(([ex, v]) => '<div style="display:flex;justify-content:space-between;padding:8px 10px;border-radius:10px;background:rgba(148,163,184,.12);font-size:13px"><span>' + esc(ex) + '</span><b>' + esc(v) + '</b></div>').join('') : '<span style="font-size:12.5px;color:#94a3b8">Perform calculations to build your audit tape.</span>') +
            '</div>' +
          '</div>';
      } else if (sub === 'margin') {
        const up = mSell - mCost, mg = mSell > 0 ? (up / mSell) * 100 : 0, mk = mCost > 0 ? (up / mCost) * 100 : 0, totVat = mSell * mQty * (1 + mVat / 100);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Profit Margin, Markup &amp; VAT</h2><span>Instant pricing breakdown</span></div></div>' +
          '<div class="kz-e-form"><label>Cost (৳)<input type="number" id="kzEmCost" value="' + mCost + '"></label><label>Selling Price (৳)<input type="number" id="kzEmSell" value="' + mSell + '"></label><label>VAT (%)<input type="number" id="kzEmVat" value="' + mVat + '"></label><label>Qty<input type="number" id="kzEmQty" value="' + mQty + '"></label></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Unit Profit</small><b style="color:' + (up>=0?'#15803d':'#dc2626') + '">' + taka(up) + '</b></div><div class="kz-epo-kpi"><small>Margin / Markup</small><b style="color:#2563eb">' + mg.toFixed(1) + '% / ' + mk.toFixed(0) + '%</b></div><div class="kz-epo-kpi"><small>Total Profit (' + mQty + ')</small><b style="color:#15803d">' + taka(up * mQty) + '</b></div><div class="kz-epo-kpi"><small>Total incl. VAT</small><b>' + taka(totVat) + '</b></div></div>';
      } else {
        const r = (lRate / 12) / 100;
        const emi = r > 0 ? (lAmt * r * Math.pow(1 + r, lMos)) / (Math.pow(1 + r, lMos) - 1) : (lAmt / Math.max(1, lMos));
        const totPay = emi * lMos, totInt = totPay - lAmt;
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Business Loan &amp; EMI Estimator</h2><span>Plan working capital financing</span></div></div>' +
          '<div class="kz-e-form"><label>Loan Amount (৳)<input type="number" id="kzElAmt" value="' + lAmt + '"></label><label>Interest (% / yr)<input type="number" step="0.5" id="kzElRate" value="' + lRate + '"></label><label>Tenure (Months)<input type="number" id="kzElMos" value="' + lMos + '"></label></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Monthly EMI</small><b style="color:#2563eb">' + taka(emi) + '</b></div><div class="kz-epo-kpi"><small>Total Interest</small><b style="color:#d97706">' + taka(totInt) + '</b></div><div class="kz-epo-kpi"><small>Total Payable</small><b>' + taka(totPay) + '</b></div><div class="kz-epo-kpi"><small>Tenure</small><b>' + lMos + ' mos</b></div></div>';
      }
    },
    onClick(e) {
      const k = e.target.closest('[data-eck]')?.dataset.eck;
      if (k) {
        if (k === 'C') { cBuf = '0'; cExpr = ''; }
        else if (k === 'BS') { cBuf = cBuf.length > 1 ? cBuf.slice(0,-1) : '0'; }
        else if (k === '%') { cBuf = String(Math.round((parseFloat(cBuf)||0)/100*10000)/10000); }
        else if (k === '=') { cExpr = cBuf + ' ='; cBuf = String(safeEval(cBuf)); cHist.unshift([cExpr, cBuf]); if (cHist.length > 8) cHist.pop(); }
        else { cBuf = (cBuf === '0' && !'+-*/.'.includes(k)) ? k : cBuf + k; }
        E.rerender(); return true;
      }
    },
    onInput(e) {
      if (e.target.id === 'kzEmCost') { mCost = Number(e.target.value)||0; E.rerender(); return true; }
      if (e.target.id === 'kzEmSell') { mSell = Number(e.target.value)||0; E.rerender(); return true; }
      if (e.target.id === 'kzEmVat')  { mVat = Number(e.target.value)||0; E.rerender(); return true; }
      if (e.target.id === 'kzEmQty')  { mQty = Math.max(1, Number(e.target.value)||1); E.rerender(); return true; }
      if (e.target.id === 'kzElAmt')  { lAmt = Number(e.target.value)||0; E.rerender(); return true; }
      if (e.target.id === 'kzElRate') { lRate = Number(e.target.value)||0; E.rerender(); return true; }
      if (e.target.id === 'kzElMos')  { lMos = Math.max(1, Number(e.target.value)||1); E.rerender(); return true; }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 12. TEAM CHAT & ANNOUNCEMENTS (chat)
  // ═══════════════════════════════════════════════════════════
  const ANN_KEY = 'klynzo-erp-announcements-v1';
  let eCh = 'general';
  E.register('chat', {
    title: 'Team Communication',
    items: [
      ['channels',      'Channels',      IC.chat],
      ['announcements', 'Announcements', IC.bell],
    ],
    render(sub, main) {
      let data = readJSON('klynzo-erp-chat-v1', null);
      if (!data || typeof data !== 'object') {
        data = {
          general: [{ from: 'Admin', text: 'Welcome to Klynzo Team Hub!', time: '09:30', me: true, likes: 2 }],
          sales: [{ from: 'Sales Desk', text: 'Today POS target is ৳25,000.', time: '10:15', me: false, likes: 1 }],
          warehouse: [{ from: 'Storekeeper', text: 'Thermal printers restocked on shelf A1.', time: '11:05', me: false, likes: 0 }],
          support: [{ from: 'Support', text: 'All urgent tickets answered.', time: '11:40', me: false, likes: 1 }],
        };
        saveJSON('klynzo-erp-chat-v1', data);
      }
      if (sub === 'channels') {
        const msgs = data[eCh] || [];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Team Channels</h2><span>#' + esc(eCh) + '</span></div></div>' +
          '<div class="kz-chat-wrap">' +
            '<div class="kz-chat-chs">' + Object.keys(data).map(c => '<button type="button" class="kz-chat-ch' + (c===eCh?' active':'') + '" data-ech="' + esc(c) + '"># ' + esc(c) + '</button>').join('') + '</div>' +
            '<div class="kz-chat-main"><div class="kz-chat-msgs">' +
              msgs.map((m, i) => '<div class="kz-chat-msg' + (m.me?' me':'') + '"><div style="display:flex;justify-content:space-between;font-size:11.5px;color:#64748b"><b>' + esc(m.from) + '</b><span>' + esc(m.time) + '</span></div><div style="font-size:13.5px">' + esc(m.text) + '</div><div><button type="button" class="kz-rx-btn" data-clike="' + i + '">👍 ' + (m.likes || 0) + '</button></div></div>').join('') +
            '</div><form class="kz-chat-send" id="kzEchatForm"><input name="text" required placeholder="Message #' + esc(eCh) + '…"><button type="submit">Send</button></form></div>' +
          '</div>';
      } else {
        const anns = readJSON(ANN_KEY, [{ title: 'Monthly Inventory Audit', body: 'All branch managers must verify stock counts by Friday 6 PM.', date: new Date().toISOString().slice(0,10) }]);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Company Announcements</h2><span>Pinned updates for all staff</span></div></div>' +
          '<form class="kz-e-form" id="kzAnnForm"><label>Headline<input name="title" required placeholder="Announcement title"></label><label style="grid-column:span 2">Details<input name="body" required placeholder="Share notice with team…"></label><button type="submit" class="kz-e-btn pri">📌 Post</button></form>' +
          '<div class="kz-e-2col">' + anns.map((a, i) => '<div class="kz-e-card"><div class="kz-e-hd"><b>📌 ' + esc(a.title) + '</b><button type="button" class="kz-e-btn del" style="height:26px" data-anndel="' + i + '">×</button></div><p style="margin:0;font-size:13px;color:#64748b">' + esc(a.body) + '</p><small style="opacity:.65">' + esc(a.date) + '</small></div>').join('') + '</div>';
      }
    },
    onClick(e) {
      const c = e.target.closest('[data-ech]'); if (c) { eCh = c.dataset.ech; E.rerender(); return true; }
      const lk = e.target.closest('[data-clike]'); if (lk) { const d = readJSON('klynzo-erp-chat-v1', {}); if (d[eCh]?.[Number(lk.dataset.clike)]) { d[eCh][Number(lk.dataset.clike)].likes = (d[eCh][Number(lk.dataset.clike)].likes||0)+1; saveJSON('klynzo-erp-chat-v1', d); E.rerender(); } return true; }
      const ad = e.target.closest('[data-anndel]'); if (ad) { const a = readJSON(ANN_KEY, []); a.splice(Number(ad.dataset.anndel), 1); saveJSON(ANN_KEY, a); E.rerender(); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEchatForm') {
        const d = readJSON('klynzo-erp-chat-v1', {}); if (!d[eCh]) d[eCh] = [];
        const n = new Date(); d[eCh].push({ from: 'Admin', text: fd.get('text'), time: String(n.getHours()).padStart(2,'0') + ':' + String(n.getMinutes()).padStart(2,'0'), me: true, likes: 0 });
        saveJSON('klynzo-erp-chat-v1', d); E.rerender(); return true;
      }
      if (e.target.id === 'kzAnnForm') {
        const a = readJSON(ANN_KEY, []); a.unshift({ title: fd.get('title'), body: fd.get('body'), date: new Date().toISOString().slice(0,10) }); saveJSON(ANN_KEY, a); E.rerender(); return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 13. HELPDESK & SUPPORT TICKETS (support)
  // ═══════════════════════════════════════════════════════════
  let tktTab = 'All', tktSel = 0;
  E.register('support', {
    title: 'Support Helpdesk',
    items: [
      ['tickets',   'Ticket Desk',    IC.help],
      ['analytics', 'SLA Analytics',  IC.chart],
      ['kb',        'Canned Replies', IC.doc],
    ],
    render(sub, main) {
      let tkts = readJSON('klynzo-erp-tickets-v1', null);
      if (!Array.isArray(tkts) || !tkts.length) {
        tkts = [
          { id: 'TKT-301', customer: 'Farhana Akter', subject: 'Requesting M -> L size exchange', priority: 'High', status: 'Open', replies: [{ from: 'Customer', text: 'Can I exchange my kurta to Large?' }] },
          { id: 'TKT-302', customer: 'Kamrul Hasan', subject: 'Invoice copy for corporate order', priority: 'Normal', status: 'In Progress', replies: [{ from: 'Customer', text: 'Please email VAT invoice for #KZ-102.' }] },
        ];
        saveJSON('klynzo-erp-tickets-v1', tkts);
      }
      if (sub === 'tickets') {
        const list = tkts.map((t, idx) => ({ ...t, idx })).filter(t => tktTab === 'All' || t.status === tktTab);
        if (tktSel >= list.length) tktSel = 0;
        const cur = list[tktSel];
        main.innerHTML =
          '<div class="kz-epo-split">' +
            '<div class="kz-epo-left">' +
              '<div class="kz-e-hd"><b style="font-size:15px">Tickets (' + tkts.length + ')</b><button type="button" class="kz-e-btn pri" id="kzEtktNewBtn" style="height:30px;font-size:12px">+ New</button></div>' +
              '<form class="kz-e-form hide" id="kzEtktForm"><label>Customer<input name="customer" required></label><label>Subject<input name="subject" required></label><label>Priority<select name="priority"><option>High</option><option selected>Normal</option><option>Low</option></select></label><button type="submit" class="kz-e-btn pri">Create</button></form>' +
              '<div class="kz-e-seg" style="width:100%;justify-content:space-between">' + ['All','Open','In Progress','Resolved'].map(t => '<button type="button" class="' + (tktTab===t?'active':'') + '" data-tkttab="' + t + '" style="padding:0 7px;font-size:11.5px">' + t + '</button>').join('') + '</div>' +
              '<div style="display:grid;gap:4px">' + list.map((t, i) => '<button type="button" class="kz-epo-row' + (i===tktSel?' active':'') + '" data-tktsel="' + i + '" style="grid-template-columns:1fr auto"><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><b>' + esc(t.id) + '</b> · ' + esc(t.customer) + '</span><span class="kz-pri-' + esc(t.priority) + '">' + esc(t.priority) + '</span></button>').join('') + '</div>' +
            '</div>' +
            '<div class="kz-epo-right">' +
              (cur ? (
                '<div class="kz-e-hd"><div><b style="font-size:17px">' + esc(cur.id) + ' — ' + esc(cur.subject) + '</b><div style="font-size:12px;color:#64748b">' + esc(cur.customer) + ' · ' + esc(cur.status) + '</div></div>' +
                  '<div style="display:flex;gap:6px">' + (cur.status!=='Resolved'?'<button type="button" class="kz-e-btn ok" data-tktres="' + cur.idx + '">✓ Resolve</button>':'') + '</div></div>' +
                '<div style="display:grid;gap:8px;max-height:260px;overflow-y:auto">' +
                  (cur.replies || [{ from: cur.customer, text: cur.subject }]).map(r => '<div class="kz-chat-msg' + (r.from==='Agent'?' me':'') + '"><b style="font-size:11.5px">' + esc(r.from) + '</b><div style="font-size:13px">' + esc(r.text) + '</div></div>').join('') +
                '</div>' +
                '<form class="kz-chat-send" id="kzTktRepForm" data-tidx="' + cur.idx + '" style="border:1px solid #cbd5e1;border-radius:12px"><input name="reply" required placeholder="Type agent reply…"><button type="submit">Reply</button></form>'
              ) : '<div style="text-align:center;padding:40px;color:#94a3b8">No tickets in this filter.</div>') +
            '</div>' +
          '</div>';
      } else if (sub === 'analytics') {
        const res = tkts.filter(t => t.status === 'Resolved').length;
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Support SLA Analytics</h2><span>Customer care metrics</span></div></div>' +
          '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Open</small><b style="color:#dc2626">' + tkts.filter(t=>t.status==='Open').length + '</b></div><div class="kz-epo-kpi"><small>In Progress</small><b style="color:#d97706">' + tkts.filter(t=>t.status==='In Progress').length + '</b></div><div class="kz-epo-kpi"><small>Resolved</small><b style="color:#15803d">' + res + '</b></div><div class="kz-epo-kpi"><small>Resolution Rate</small><b>' + (tkts.length ? Math.round(res/tkts.length*100) : 100) + '%</b></div></div>';
      } else {
        const kbs = [
          ['Size Exchange Policy', 'Hello! You can exchange sizes within 7 days of delivery with the original tag intact. Reply with your order ID and desired size.'],
          ['Delivery Tracking Update', 'Your Klynzo parcel has been dispatched via courier and will arrive within 24–48 hours inside Dhaka (2–4 days nationwide).'],
          ['Corporate / Bulk Pricing', 'We offer special wholesale rates on orders of 10+ units. Please share the product list and quantity for an instant quote.'],
        ];
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Canned Replies Knowledge Base</h2><span>1-click copy templates for support agents</span></div></div>' +
          '<div class="kz-e-2col">' + kbs.map(([t, b]) => '<div class="kz-e-card"><b>' + t + '</b><p style="margin:0;font-size:13px;color:#64748b">' + b + '</p><div><button type="button" class="kz-e-btn pri" data-copykb="' + esc(b) + '">Copy Reply</button></div></div>').join('') + '</div>';
      }
    },
    onClick(e) {
      if (e.target.closest('#kzEtktNewBtn')) { $('kzEtktForm')?.classList.toggle('hide'); return true; }
      const tb = e.target.closest('[data-tkttab]'); if (tb) { tktTab = tb.dataset.tkttab; tktSel = 0; E.rerender(); return true; }
      const sl = e.target.closest('[data-tktsel]'); if (sl) { tktSel = Number(sl.dataset.tktsel); E.rerender(); return true; }
      const rs = e.target.closest('[data-tktres]'); if (rs) { const t = readJSON('klynzo-erp-tickets-v1', []); if (t[Number(rs.dataset.tktres)]) { t[Number(rs.dataset.tktres)].status = 'Resolved'; saveJSON('klynzo-erp-tickets-v1', t); E.rerender(); } return true; }
      const cp = e.target.closest('[data-copykb]'); if (cp) { navigator.clipboard?.writeText(cp.dataset.copykb).catch(()=>{}); cp.textContent = 'Copied ✓'; setTimeout(() => { cp.textContent = 'Copy Reply'; }, 1000); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEtktForm') {
        const t = readJSON('klynzo-erp-tickets-v1', []); t.unshift({ id: 'TKT-' + (301 + t.length), customer: fd.get('customer'), subject: fd.get('subject'), priority: fd.get('priority'), status: 'Open', replies: [{ from: fd.get('customer'), text: fd.get('subject') }] }); saveJSON('klynzo-erp-tickets-v1', t); E.rerender(); return true;
      }
      if (e.target.id === 'kzTktRepForm') {
        const t = readJSON('klynzo-erp-tickets-v1', []); const idx = Number(e.target.dataset.tidx);
        if (t[idx]) { if (!t[idx].replies) t[idx].replies = []; t[idx].replies.push({ from: 'Agent', text: fd.get('reply') }); if (t[idx].status === 'Open') t[idx].status = 'In Progress'; saveJSON('klynzo-erp-tickets-v1', t); E.rerender(); }
        return true;
      }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 14. NOTES & DAILY CHECKLISTS (notes)
  // ═══════════════════════════════════════════════════════════
  const CHK_KEY = 'klynzo-erp-checklists-v1';
  E.register('notes', {
    title: 'Notes & Checklists',
    items: [
      ['board',      'Sticky Notes',      IC.note],
      ['checklists', 'Daily Checklists',  IC.ok],
    ],
    render(sub, main) {
      if (sub === 'board') {
        const notes = readJSON('klynzo-erp-notes-v1', [{ title: 'Supplier Follow-up', body: 'Confirm 58mm thermal paper roll delivery by 4 PM.', color: '' }]);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Quick Sticky Notes</h2><span>' + notes.length + ' notes</span></div></div>' +
          '<form class="kz-e-form" id="kzEnoteForm"><label>Title<input name="title" required placeholder="Reminder title"></label><label style="grid-column:span 2">Note<input name="body" required placeholder="Write details…"></label><label>Color<select name="color"><option value="">Butter</option><option value="c1">Sky</option><option value="c2">Mint</option><option value="c3">Rose</option></select></label><button type="submit" class="kz-e-btn pri">+ Save</button></form>' +
          '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px">' +
            notes.map((n, i) => '<div class="kz-note-card ' + esc(n.color||'') + '"><div style="display:flex;justify-content:space-between;align-items:center"><h4 style="color:#0f172a!important">' + esc(n.title) + '</h4><button type="button" class="kz-e-btn del" style="height:24px;padding:0 7px" data-endel="' + i + '">×</button></div><p style="color:#1e293b!important">' + esc(n.body) + '</p></div>').join('') +
          '</div>';
      } else {
        let chks = readJSON(CHK_KEY, null);
        if (!Array.isArray(chks)) {
          chks = [
            { text: 'Check POS thermal printer paper & test print', done: true },
            { text: 'Verify opening cash drawer float (৳5,000)', done: true },
            { text: 'Dispatch all pending Steadfast & Pathao parcels', done: false },
            { text: 'Review low-stock items & send supplier POs', done: false },
          ];
          saveJSON(CHK_KEY, chks);
        }
        const done = chks.filter(c => c.done).length;
        const pct = chks.length ? Math.round(done / chks.length * 100) : 0;
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Daily Operations Checklist</h2><span>' + pct + '% completed (' + done + '/' + chks.length + ')</span></div></div>' +
          '<div class="kz-prog-track"><div class="kz-prog-fill" style="width:' + pct + '%"></div></div>' +
          '<form class="kz-e-form" id="kzChkForm"><label style="grid-column:span 3">New Checklist Step<input name="text" required placeholder="e.g. Evening bKash & cash reconciliation"></label><button type="submit" class="kz-e-btn pri">+ Add Step</button></form>' +
          '<div class="kz-e-card">' +
            chks.map((c, i) => '<label style="display:flex;align-items:center;justify-content:space-between;padding:8px 0;border-bottom:1px solid rgba(148,163,184,.2);cursor:pointer"><span style="display:flex;align-items:center;gap:10px;font-size:13.5px;' + (c.done?'text-decoration:line-through;opacity:.6':'') + '"><input type="checkbox" data-chktog="' + i + '"' + (c.done?' checked':'') + ' style="width:17px;height:17px">' + esc(c.text) + '</span><button type="button" class="kz-e-btn del" style="height:24px;padding:0 7px" data-chkdel="' + i + '">×</button></label>').join('') +
          '</div>';
      }
    },
    onClick(e) {
      const d = e.target.closest('[data-endel]'); if (d) { const n = readJSON('klynzo-erp-notes-v1', []); n.splice(Number(d.dataset.endel), 1); saveJSON('klynzo-erp-notes-v1', n); E.rerender(); return true; }
      const cd = e.target.closest('[data-chkdel]'); if (cd) { const c = readJSON(CHK_KEY, []); c.splice(Number(cd.dataset.chkdel), 1); saveJSON(CHK_KEY, c); E.rerender(); return true; }
    },
    onChange(e) {
      const t = e.target.closest('[data-chktog]'); if (t) { const c = readJSON(CHK_KEY, []); if (c[Number(t.dataset.chktog)]) { c[Number(t.dataset.chktog)].done = t.checked; saveJSON(CHK_KEY, c); E.rerender(); } return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEnoteForm') { const n = readJSON('klynzo-erp-notes-v1', []); n.unshift({ title: fd.get('title'), body: fd.get('body'), color: fd.get('color')||'' }); saveJSON('klynzo-erp-notes-v1', n); E.rerender(); return true; }
      if (e.target.id === 'kzChkForm') { const c = readJSON(CHK_KEY, []); c.push({ text: fd.get('text'), done: false }); saveJSON(CHK_KEY, c); E.rerender(); return true; }
    }
  });

  // ═══════════════════════════════════════════════════════════
  // 15. APP MARKET (market)
  // ═══════════════════════════════════════════════════════════
  let mkCat = 'All', mkQ = '';
  const MK_APPS = [
    ['overview','Dashboard','Core',true],['pos','POS Terminal','Operations',false],['sales','Sales','Operations',false],
    ['purchase','Purchase','Operations',false],['products','Products','Operations',true],['inventory','Inventory','Operations',false],
    ['shipment','Shipment','Operations',false],['marketing','Marketing','Operations',false],['store','Store','Platform',false],
    ['hrm','HRM','Productivity',false],['accounting','Accounting','Finance',false],['orders','Orders','Operations',true],
    ['customers','Customers','Operations',false],['tasks','Work Mgmt','Productivity',false],['excel','Excel','Productivity',false],
    ['calculator','Calculator','Productivity',false],['chat','Team Chat','Platform',false],['support','Support','Platform',false],
    ['notes','Notes','Productivity',false],['market','Market','Platform',true],['settings','Settings','Core',true],
  ];
  E.register('market', {
    title: 'App Market',
    items: [
      ['browse',    'Browse Apps',    IC.grid],
      ['installed', 'Installed Apps', IC.ok],
    ],
    render(sub, main) {
      const inst = new Set(readJSON('klynzo-erp-installed-apps-v2', MK_APPS.map(a => a[0])));
      const list = MK_APPS.filter(([id, nm, cat]) => (sub === 'installed' ? inst.has(id) : (mkCat === 'All' || cat === mkCat)) && (!mkQ || nm.toLowerCase().includes(mkQ.toLowerCase())));
      main.innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>' + (sub==='installed'?'Installed Modules':'App Market') + '</h2><span>' + inst.size + ' of ' + MK_APPS.length + ' active</span></div>' +
          '<div style="display:flex;gap:8px;flex-wrap:wrap"><input id="kzEmkQ" type="search" value="' + esc(mkQ) + '" placeholder="Search modules…" style="height:34px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px">' +
          (sub==='browse'?'<div class="kz-e-seg">' + ['All','Core','Operations','Finance','Productivity','Platform'].map(c=>'<button type="button" class="'+(mkCat===c?'active':'')+'" data-emkcat="'+c+'">'+c+'</button>').join('') + '</div>':'') + '</div></div>' +
        '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px">' +
          list.map(([id, nm, cat, core]) => {
            const on = inst.has(id);
            return '<div class="kz-e-card"><div class="kz-e-hd"><b style="font-size:14.5px">' + esc(nm) + '</b><span class="kz-e-pill ' + (on?'ok':'') + '">' + cat + '</span></div>' +
              '<div class="kz-e-hd"><span style="font-size:12px;color:#15803d;font-weight:750">' + (core?'CORE':'FREE') + '</span><div style="display:flex;gap:6px">' +
                (on ? '<button type="button" class="kz-e-btn pri" style="height:28px;font-size:11.5px" data-emkopen="' + id + '">Open</button>' : '') +
                (!core ? '<button type="button" class="kz-e-btn ' + (on?'del':'ok') + '" style="height:28px;font-size:11.5px" data-emktog="' + id + '">' + (on?'Uninstall':'↓ Get') + '</button>' : '') +
              '</div></div></div>';
          }).join('') +
        '</div>';
    },
    onClick(e) {
      const c = e.target.closest('[data-emkcat]'); if (c) { mkCat = c.dataset.emkcat; E.rerender(); return true; }
      const o = e.target.closest('[data-emkopen]'); if (o) { E.open(o.dataset.emkopen); return true; }
      const t = e.target.closest('[data-emktog]');
      if (t) {
        const s = new Set(readJSON('klynzo-erp-installed-apps-v2', MK_APPS.map(a => a[0])));
        if (s.has(t.dataset.emktog)) s.delete(t.dataset.emktog); else s.add(t.dataset.emktog);
        saveJSON('klynzo-erp-installed-apps-v2', [...s]);
        window.dispatchEvent(new Event('klynzo-apps-updated'));
        E.rerender(); return true;
      }
    },
    onInput(e) { if (e.target.id === 'kzEmkQ') { mkQ = e.target.value; E.rerender(); setTimeout(() => { const el = $('kzEmkQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); return true; } }
  });

  // ═══════════════════════════════════════════════════════════
  // 16. SETTINGS — WORKSPACE, APPEARANCE, POS PRINTERS & BIOMETRICS (settings)
  // ═══════════════════════════════════════════════════════════
  let setMsg = '';
  E.register('settings', {
    title: 'Settings & Hardware',
    items: [
      ['general',    'Workspace Profile', IC.gear],
      ['appearance', 'Themes & Glass',    IC.pal],
      ['printers',   'POS Printers',      IC.prt],
      ['biometrics', 'Fingerprint Lock',  IC.fp],
    ],
    render(sub, main) {
      const banner = setMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:rgba(16,185,129,.4);color:#047857;font-size:12.5px;font-weight:700">✓ ' + esc(setMsg) + '</div>' : '';
      if (sub === 'general') {
        const s = { biz: 'Klynzo', phone: '01700-000000', address: 'Dhaka, Bangladesh', footer: 'Thank you for shopping with Klynzo!', ...readJSON('klynzo-erp-settings-v1', {}) };
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Workspace &amp; Receipt Profile</h2><span>Shown on POS thermal receipts &amp; invoices</span></div></div>' + banner +
          '<form class="kz-e-form" id="kzEsetForm"><label>Business Name<input name="biz" value="' + esc(s.biz) + '"></label><label>Phone<input name="phone" value="' + esc(s.phone) + '"></label><label>Address<input name="address" value="' + esc(s.address) + '"></label><label>Receipt Footer<input name="footer" value="' + esc(s.footer) + '"></label><button type="submit" class="kz-e-btn pri">Save Profile</button></form>';
      } else if (sub === 'appearance') {
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Themes, Density &amp; Background</h2><span>Customize your Klynzo Glass OS workspace</span></div><div style="display:flex;gap:8px"><button type="button" class="kz-e-btn pri" id="kzEopenPref">🎨 Open Preferences Drawer</button><button type="button" class="kz-e-btn" id="kzEopenBg">🖼 Upload Wallpaper</button></div></div>' +
          '<div class="kz-e-2col">' +
            '<div class="kz-e-card"><b style="font-size:14px">Quick Theme Presets</b><div style="display:flex;gap:8px;flex-wrap:wrap">' +
              [['horizon-light','Horizon Light'],['horizon-dark','Horizon Dark'],['emerald-glass','Emerald Glass'],['quartz-light','Quartz Light'],['royal-violet','Royal Violet'],['contrast-black','Contrast Black']].map(([id, nm]) => '<button type="button" class="kz-e-btn" data-pftheme="' + id + '">' + nm + '</button>').join('') +
            '</div></div>' +
            '<div class="kz-e-card"><b style="font-size:14px">Interface Density</b><div style="display:flex;gap:8px"><button type="button" class="kz-e-btn" data-pfdens="cozy">Cozy</button><button type="button" class="kz-e-btn" data-pfdens="compact">Compact</button></div></div>' +
          '</div>';
      } else if (sub === 'printers') {
        const list = readJSON('klynzo-erp-printers-v1', [{ id: 'prt-1', name: 'Front Counter Thermal 80mm', type: 'System Driver', paper: '80mm', autoCut: true, isDefault: true }]);
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>POS Thermal Printers</h2><span>WebUSB · Bluetooth BLE · LAN 9100 · 58mm/80mm ESC/POS</span></div></div>' + banner +
          '<form class="kz-e-form" id="kzEprtForm"><label>Printer Name<input name="name" required placeholder="Counter Xprinter 80mm"></label><label>Connection<select name="type"><option>USB Thermal (WebUSB)</option><option>Bluetooth Thermal (BLE)</option><option>LAN / IP (Port 9100)</option><option>System Driver</option></select></label><label>Paper<select name="paper"><option>80mm</option><option>58mm</option><option>A4</option></select></label><label>IP:Port<input name="ip" placeholder="192.168.1.200:9100"></label><button type="submit" class="kz-e-btn pri">+ Add Printer</button></form>' +
          '<div class="kz-e-2col">' +
            list.map(pr => '<div class="kz-e-card"><div class="kz-e-hd"><b>🖨 ' + esc(pr.name) + '</b><span class="kz-e-pill ' + (pr.isDefault?'ok':'') + '">' + (pr.isDefault?'Default':'Saved') + '</span></div>' +
              '<div style="font-size:12.5px;color:#64748b">' + esc(pr.type) + ' · ' + esc(pr.paper) + (pr.ip?' · '+esc(pr.ip):'') + '</div>' +
              '<div style="display:flex;gap:6px;flex-wrap:wrap"><button type="button" class="kz-e-btn pri" style="height:29px;font-size:11.5px" data-epair="' + esc(pr.id) + '">⚡ Pair</button><button type="button" class="kz-e-btn" style="height:29px;font-size:11.5px" data-etest="' + esc(pr.id) + '">🖨 Test Print</button>' + (!pr.isDefault?'<button type="button" class="kz-e-btn" style="height:29px;font-size:11.5px" data-epdef="' + esc(pr.id) + '">Set Default</button><button type="button" class="kz-e-btn del" style="height:29px;font-size:11.5px" data-epdel="' + esc(pr.id) + '">×</button>':'') + '</div></div>').join('') +
          '</div>';
      } else {
        const bio = { pin: '1234', creds: [], ...readJSON('klynzo-erp-biometrics-v1', {}) };
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>Fingerprint &amp; Biometric Security</h2><span>Touch ID · Face ID · Android Fingerprint · Windows Hello</span></div><button type="button" class="kz-e-btn pri" id="kzElockNow">🔒 Lock ERP Now</button></div>' + banner +
          '<form class="kz-e-form" id="kzEbioForm"><label>Fingerprint Label<input name="label" required placeholder="Owner Touch ID"></label><label>Usage<select name="role"><option>ERP Unlock</option><option>POS Refund Approval</option><option>Staff Attendance</option></select></label><label>Fallback PIN<input name="pin" value="' + esc(bio.pin) + '" maxlength="6"></label><button type="submit" class="kz-e-btn pri">👆 Enroll Fingerprint</button></form>' +
          '<div class="kz-e-2col">' +
            (bio.creds.length ? bio.creds.map(c => '<div class="kz-e-card"><div class="kz-e-hd"><b>👆 ' + esc(c.label) + '</b><span class="kz-e-pill ok">' + esc(c.mode) + '</span></div><div style="font-size:12px;color:#64748b">' + esc(c.role) + ' · ' + esc(c.createdAt) + '</div><div><button type="button" class="kz-e-btn del" style="height:28px;font-size:11.5px" data-ebdel="' + esc(c.id) + '">Remove</button></div></div>').join('') : '<div class="kz-e-card" style="grid-column:1/-1;text-align:center;color:#94a3b8">No fingerprints enrolled yet. Enroll above to enable biometric lock.</div>') +
          '</div>';
      }
    },
    onClick(e) {
      if (e.target.closest('#kzEopenPref')) { $('kzOsThemeBtn')?.click(); return true; }
      if (e.target.closest('#kzEopenBg')) { $('kzPfSelectBg')?.click(); return true; }
      if (e.target.closest('#kzElockNow')) { if (window.KlynzoHW?.openLock) window.KlynzoHW.openLock(); else $('kzOsLockBtn')?.click(); return true; }
      const pr = e.target.closest('[data-epair]');
      if (pr) {
        const item = readJSON('klynzo-erp-printers-v1', []).find(x => x.id === pr.dataset.epair);
        if (item && window.KlynzoHW?.pairPrinter) { window.KlynzoHW.pairPrinter(item); setMsg = item.name + ' (' + item.type + ') pairing initiated.'; E.rerender(); }
        return true;
      }
      const ts = e.target.closest('[data-etest]');
      if (ts) {
        const item = readJSON('klynzo-erp-printers-v1', []).find(x => x.id === ts.dataset.etest);
        if (item && window.KlynzoHW?.testPrint) { window.KlynzoHW.testPrint(item); setMsg = 'Thermal test receipt opened for ' + item.name + '.'; E.rerender(); }
        return true;
      }
      const df = e.target.closest('[data-epdef]'); if (df) { const l = readJSON('klynzo-erp-printers-v1', []); l.forEach(x => { x.isDefault = x.id === df.dataset.epdef; }); saveJSON('klynzo-erp-printers-v1', l); window.KlynzoHW?.renderPrinters(); setMsg = 'Default POS printer updated.'; E.rerender(); return true; }
      const pd = e.target.closest('[data-epdel]'); if (pd) { const l = readJSON('klynzo-erp-printers-v1', []).filter(x => x.id !== pd.dataset.epdel); saveJSON('klynzo-erp-printers-v1', l); window.KlynzoHW?.renderPrinters(); setMsg = 'Printer removed.'; E.rerender(); return true; }
      const bd = e.target.closest('[data-ebdel]'); if (bd) { const b = readJSON('klynzo-erp-biometrics-v1', { creds: [] }); b.creds = b.creds.filter(x => x.id !== bd.dataset.ebdel); saveJSON('klynzo-erp-biometrics-v1', b); window.KlynzoHW?.renderBio(); setMsg = 'Biometric credential removed.'; E.rerender(); return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzEsetForm') {
        const cur = readJSON('klynzo-erp-settings-v1', {});
        saveJSON('klynzo-erp-settings-v1', { ...cur, biz: fd.get('biz'), phone: fd.get('phone'), address: fd.get('address'), footer: fd.get('footer') });
        setMsg = 'Workspace & receipt profile saved.'; E.rerender(); return true;
      }
      if (e.target.id === 'kzEprtForm') {
        const l = readJSON('klynzo-erp-printers-v1', []); l.unshift({ id: 'prt-' + Date.now(), name: fd.get('name'), type: fd.get('type'), paper: fd.get('paper'), ip: fd.get('ip')||'', autoCut: true, drawer: false, isDefault: false }); saveJSON('klynzo-erp-printers-v1', l); window.KlynzoHW?.renderPrinters(); setMsg = 'POS Printer added! Click ⚡ Pair or 🖨 Test Print.'; E.rerender(); return true;
      }
      if (e.target.id === 'kzEbioForm') {
        const b = { pin: '1234', creds: [], ...readJSON('klynzo-erp-biometrics-v1', {}) };
        if (fd.get('pin')) { b.pin = String(fd.get('pin')).trim(); saveJSON('klynzo-erp-biometrics-v1', b); }
        if (window.KlynzoHW?.enrollFingerprint) {
          setMsg = 'Fingerprint enrolled and synced with Lock Screen.';
          window.KlynzoHW.enrollFingerprint(String(fd.get('label')).trim(), String(fd.get('role')), '');
        } else {
          b.creds.unshift({ id: 'fp-' + Date.now(), label: fd.get('label'), role: fd.get('role'), mode: 'Device Sensor', createdAt: new Date().toISOString().slice(0,10) });
          saveJSON('klynzo-erp-biometrics-v1', b); setMsg = 'Fingerprint enrolled.'; E.rerender();
        }
        return true;
      }
    }
  });
})();
</script>
"""
if 'id="klynzo-erp-suite-modules"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Suite Modules")
    html = html.replace("</body>", suite_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
