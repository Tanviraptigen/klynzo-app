"""Upgrade Klynzo ERP Sales Management (sales) to the full multi-section Enterprise suite
modeled on IMG_4149 – IMG_4173, AND enforce that POS lives strictly INSIDE Sales Management
(no separate standalone POS tile on the Touchpad/Desktop):
- Analytics (10-KPI bar, range pills, Revenue/Discount/Tax, Daily Sales chart, Top Products, Top Customers, Order Status)
- Sales: POS Terminal (with Camera & USB HID Barcode Scanner, Multi-Tab, Park/Charge), Sales Orders (6-KPI strip + 5-Step Order Details & Courier Modal), Sales Returns, Held Bills, Customers, Customer groups, Products
- Online -> Market: Listings, Market Orders, Messages (live buyer chat), Storefront, Market Customers, Reviews (with seller reply), Banners, Flash sales, Promotions
- Footer pinned: Creator Profile, Sales Settings (6 feature toggles, Approval chain, 3 visual POS Receipt Templates)
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

sales_block = r"""<style id="klynzo-erp-sales-v2-style">
.kz-sl-shell{display:grid;grid-template-columns:238px minmax(0,1fr);gap:14px;align-items:start}
.kz-sl-nav{
  background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:10px 8px;
  display:grid;gap:2px;position:sticky;top:10px;max-height:calc(100vh - 110px);overflow-y:auto;
}
body.kz-os-dark .kz-sl-nav{background:#111927;border-color:#243044}
.kz-sl-grp{
  display:flex;align-items:center;justify-content:space-between;padding:9px 10px 4px;
  font-size:11.5px;font-weight:750;color:#64748b;letter-spacing:.02em;margin-top:4px;
}
body.kz-os-dark .kz-sl-grp{color:#94a3b8}
.kz-sl-ni{
  width:100%;display:flex;align-items:center;gap:9px;padding:9px 11px;border-radius:10px;
  border:1px solid transparent;background:transparent;color:#1e293b;
  font:650 13px/1.2 inherit;cursor:pointer;text-align:left;transition:background-color .13s ease,border-color .13s ease,color .13s ease,transform .13s cubic-bezier(.22,1,.36,1);
}
.kz-sl-ni.sub{padding-left:24px;font-size:12.5px}
.kz-sl-ni:hover{background:rgba(37,99,235,.07)}
.kz-sl-ni.active{background:rgba(37,99,235,.12);border-color:rgba(37,99,235,.22);color:#1d4ed8;font-weight:750;box-shadow:inset 3px 0 0 #2563eb}
body.kz-os-dark .kz-sl-ni{color:#cbd5e1}
body.kz-os-dark .kz-sl-ni.active{background:rgba(37,99,235,.22);color:#fff}
.kz-sl-hr{height:1px;background:#e2e8f0;margin:6px 4px}
body.kz-os-dark .kz-sl-hr{background:#1f2b3d}
@media(max-width:900px){
  .kz-sl-shell{grid-template-columns:1fr;gap:10px}
  .kz-sl-nav{position:static;max-height:none;display:flex;align-items:center;gap:6px;overflow-x:auto;padding:8px;scrollbar-width:none}
  .kz-sl-nav::-webkit-scrollbar{display:none}
  .kz-sl-grp,.kz-sl-hr{display:none!important}
  .kz-sl-ni,.kz-sl-ni.sub{width:auto;flex:none;white-space:nowrap;padding:7px 12px;font-size:12.5px}
  .kz-sl-ni.active{box-shadow:none}
}
.kz-sl-row{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-bottom:1px solid #f1f5f9}
.kz-sl-row:last-child{border-bottom:0}
body.kz-os-dark .kz-sl-row{border-color:#1f2b3d}

.kz-sl-pane{background:#fff;border:1px solid #e2e8f0;border-radius:16px;overflow:hidden;min-width:0}
body.kz-os-dark .kz-sl-pane{background:#111927;border-color:#243044;color:#e2e8f0}
.kz-sl-bar{
  display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;
  padding:13px 16px;border-bottom:1px solid #e2e8f0;
}
body.kz-os-dark .kz-sl-bar{border-color:#1f2b3d}
.kz-sl-kpi5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:1px solid #e2e8f0}
.kz-sl-kpi6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-bottom:1px solid #e2e8f0}
.kz-sl-kpi4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-bottom:1px solid #e2e8f0}
@media(max-width:960px){.kz-sl-kpi5,.kz-sl-kpi6{grid-template-columns:repeat(3,minmax(0,1fr))}.kz-sl-kpi4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.kz-sl-kpi5,.kz-sl-kpi6,.kz-sl-kpi4{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-sl-k{padding:12px 14px;border-right:1px solid #f1f5f9;border-bottom:1px solid #f1f5f9;display:flex;align-items:center;gap:10px;min-width:0;overflow:hidden}
.kz-sl-k>div{min-width:0;flex:1}
body.kz-os-dark .kz-sl-kpi5,body.kz-os-dark .kz-sl-kpi6,body.kz-os-dark .kz-sl-kpi4,body.kz-os-dark .kz-sl-k{border-color:#1f2b3d}
.kz-sl-kico{width:34px;height:34px;border-radius:10px;background:rgba(37,99,235,.1);color:#2563eb;display:grid;place-items:center;font-size:15px;flex:none}
.kz-sl-k small{display:block;font-size:11.5px;color:#64748b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kz-sl-k b{font-size:16px;font-weight:800;display:block}
body.kz-os-dark .kz-sl-k small{color:#94a3b8}

.kz-sl-pills{display:inline-flex;border:1px solid #cbd5e1;border-radius:10px;overflow:hidden;background:#f8fafc}
body.kz-os-dark .kz-sl-pills{border-color:#2a384f;background:#0b1220}
.kz-sl-pill{padding:6px 12px;border:0;background:transparent;color:#475569;font:700 12px/1 inherit;cursor:pointer}
.kz-sl-pill.active{background:rgba(37,99,235,.14);color:#1d4ed8}
body.kz-os-dark .kz-sl-pill{color:#94a3b8}
body.kz-os-dark .kz-sl-pill.active{background:rgba(37,99,235,.28);color:#60a5fa}

.kz-sl-tblwrap{overflow-x:auto}
.kz-sl-tbl{width:100%;border-collapse:collapse;font-size:13px}
.kz-sl-tbl th{text-align:left;padding:10px 14px;font-size:11.5px;font-weight:750;color:#64748b;border-bottom:1px solid #e2e8f0;white-space:nowrap}
.kz-sl-tbl td{padding:11px 14px;border-bottom:1px solid #f1f5f9;vertical-align:middle}
body.kz-os-dark .kz-sl-tbl th{color:#94a3b8;border-color:#1f2b3d}
body.kz-os-dark .kz-sl-tbl td{border-color:#1c2738;color:#e2e8f0}
body.kz-os-dark .kz-sl-tbl tbody tr:hover{background:rgba(59,130,246,.08)!important}

.kz-sl-actgrp{display:inline-flex;border:1px solid #cbd5e1;border-radius:9px;overflow:hidden;background:#fff}
body.kz-os-dark .kz-sl-actgrp{border-color:#2a384f;background:#0b1220}
.kz-sl-actgrp button{border:0;border-right:1px solid #e2e8f0;background:transparent;padding:5px 8px;cursor:pointer;font-size:13px;color:#2563eb}
.kz-sl-actgrp button:last-child{border-right:0}
.kz-sl-actgrp button.del{color:#ef4444}
body.kz-os-dark .kz-sl-actgrp button{border-color:#1f2b3d;color:#60a5fa}
body.kz-os-dark .kz-sl-actgrp button.del{color:#f87171}

.kz-sl-cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding:14px}
@media(max-width:860px){.kz-sl-cards3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.kz-sl-cards3{grid-template-columns:1fr}}
.kz-sl-lcard{border:1px solid #e2e8f0;border-radius:14px;overflow:hidden;background:#fff;display:grid;gap:8px;padding:12px}
body.kz-os-dark .kz-sl-lcard{background:#0f172a;border-color:#243044}
.kz-sl-empty{padding:52px 20px;text-align:center;color:#64748b}
.kz-sl-empty .box{font-size:48px;margin-bottom:8px}

/* 5-Step Sales Order Details Modal (IMG_4152-4155) */
#kzSlOrdModal{
  position:fixed;inset:0;z-index:2147482650;display:none;place-items:center;padding:16px;
  background:rgba(2,6,23,.62);backdrop-filter:blur(8px);font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;
}
#kzSlOrdModal.open{display:grid}
.kz-sl-mcard{
  width:min(780px,96vw);max-height:90vh;overflow-y:auto;border-radius:18px;
  background:#fff;color:#0f172a;border:1px solid #e2e8f0;box-shadow:0 28px 70px -22px rgba(2,6,23,.5);
}
body.kz-os-dark .kz-sl-mcard{background:#0f172a;color:#f1f5f9;border-color:#243044}
.kz-sl-steps{display:flex;gap:4px;border-bottom:1px solid #e2e8f0;padding:0 16px;overflow-x:auto}
body.kz-os-dark .kz-sl-steps{border-color:#1f2b3d}
.kz-sl-step{
  display:inline-flex;align-items:center;gap:7px;padding:12px 14px;border:0;border-bottom:2.5px solid transparent;
  background:transparent;color:#64748b;font:700 13px/1 inherit;cursor:pointer;white-space:nowrap;
}
.kz-sl-step span{width:21px;height:21px;border-radius:50%;border:1.5px solid #cbd5e1;display:grid;place-items:center;font-size:11.5px}
.kz-sl-step.active{color:#1d4ed8;border-bottom-color:#2563eb}
.kz-sl-step.active span{background:#2563eb;border-color:#2563eb;color:#fff}
body.kz-os-dark .kz-sl-step{color:#94a3b8}
body.kz-os-dark .kz-sl-step.active{color:#60a5fa}

.kz-sl-rcpt-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:760px){.kz-sl-rcpt-grid{grid-template-columns:1fr}}
.kz-sl-rcpt-tpl{
  border:1.5px solid #e2e8f0;border-radius:14px;padding:14px;background:#f8fafc;cursor:pointer;
  display:grid;gap:10px;transition:border-color .15s;
}
.kz-sl-rcpt-tpl.active{border-color:#2563eb;background:rgba(37,99,235,.06)}
body.kz-os-dark .kz-sl-rcpt-tpl{background:#0b1220;border-color:#243044}
.kz-sl-paper{
  background:#fff;color:#0f172a;border:1px solid #e2e8f0;border-radius:10px;padding:12px;
  font:500 11px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;
}
.kz-sl-toggle{
  position:relative;width:42px;height:24px;border-radius:999px;border:0;cursor:pointer;
  background:#2563eb;flex:none;transition:background .15s;padding:0;
}
.kz-sl-toggle::after{content:"";position:absolute;top:3px;left:21px;width:18px;height:18px;border-radius:50%;background:#fff;transition:left .15s}
.kz-sl-toggle.off{background:#94a3b8}
.kz-sl-toggle.off::after{left:3px}
#kzOsGrid [data-openapp="pos"],#kzTouchpadGrid [data-openapp="pos"],#kzOsDock [data-dk="pos"],[data-module="pos"]{display:none!important}
.kz-ol-badge{margin-left:auto;padding:2px 7px;border-radius:999px;background:#fef3c7;color:#b45309;font-size:10.5px;font-weight:800;line-height:1.2}
body.kz-os-dark .kz-ol-badge{background:rgba(245,158,11,.22);color:#fcd34d}
.kz-ol-split{display:grid;grid-template-columns:320px minmax(0,1fr);gap:14px;padding:14px;min-width:0;align-items:start}
@media(max-width:960px){.kz-ol-split{grid-template-columns:minmax(0,1fr);padding:10px}.kz-ol-detail{order:-1}}
.kz-ol-list{display:grid;gap:8px;max-height:680px;overflow-y:auto;padding-right:2px;min-width:0}
.kz-ol-item{width:100%;text-align:left;padding:11px 12px;border-radius:12px;border:1.5px solid #e2e8f0;background:#fff;color:#0f172a;cursor:pointer;display:grid;gap:5px;transition:border-color .13s,background .13s;box-sizing:border-box;font-family:inherit}
.kz-ol-item:hover{border-color:#93c5fd}
.kz-ol-item.active{border-color:#2563eb;background:rgba(37,99,235,.06);box-shadow:0 0 0 3px rgba(37,99,235,.09)}
body.kz-os-dark .kz-ol-item{background:#0f172a;border-color:#243044;color:#f1f5f9}
body.kz-os-dark .kz-ol-item.active{background:rgba(37,99,235,.18);border-color:#3b82f6}
.kz-ol-top{display:flex;align-items:center;justify-content:space-between;gap:8px;min-width:0}
.kz-ol-sub{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:#64748b}
body.kz-os-dark .kz-ol-sub{color:#94a3b8}
.kz-ol-detail{border:1px solid #e2e8f0;border-radius:14px;background:#f8fafc;padding:16px;display:grid;gap:14px;min-width:0;box-sizing:border-box}
body.kz-os-dark .kz-ol-detail{background:#0b1220;border-color:#243044}
.kz-ol-stpill{display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:999px;font-size:11px;font-weight:800;line-height:1.25;white-space:nowrap}
.kz-ol-stpill.pending{background:#fef3c7;color:#b45309}
.kz-ol-stpill.confirmed{background:#dbeafe;color:#1d4ed8}
.kz-ol-stpill.processing{background:#e0e7ff;color:#4338ca}
.kz-ol-stpill.shipped{background:#cffafe;color:#0e7490}
.kz-ol-stpill.completed{background:#dcfce7;color:#15803d}
.kz-ol-stpill.cancelled{background:#fee2e2;color:#b91c1c}
body.kz-os-dark .kz-ol-stpill.pending{background:rgba(245,158,11,.22);color:#fcd34d}
body.kz-os-dark .kz-ol-stpill.confirmed{background:rgba(59,130,246,.22);color:#93c5fd}
body.kz-os-dark .kz-ol-stpill.processing{background:rgba(99,102,241,.22);color:#c7d2fe}
body.kz-os-dark .kz-ol-stpill.shipped{background:rgba(6,182,212,.22);color:#67e8f9}
body.kz-os-dark .kz-ol-stpill.completed{background:rgba(16,185,129,.22);color:#6ee7b7}
body.kz-os-dark .kz-ol-stpill.cancelled{background:rgba(239,68,68,.22);color:#fca5a5}
.kz-ol-pipe{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;min-width:0}
@media(max-width:600px){.kz-ol-pipe{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-ol-pstep{padding:8px 6px;border-radius:10px;border:1px solid #e2e8f0;background:#fff;text-align:center;font-size:11px;font-weight:750;color:#64748b;display:grid;gap:4px;justify-items:center}
.kz-ol-pstep i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:10.5px;font-weight:800;background:#e2e8f0;color:#475569}
.kz-ol-pstep.done{border-color:rgba(16,185,129,.4);background:rgba(16,185,129,.08);color:#047857}
.kz-ol-pstep.done i{background:#10b981;color:#fff}
.kz-ol-pstep.cur{border-color:#2563eb;background:rgba(37,99,235,.1);color:#1d4ed8}
.kz-ol-pstep.cur i{background:#2563eb;color:#fff}
body.kz-os-dark .kz-ol-pstep{background:#111927;border-color:#243044;color:#94a3b8}
body.kz-os-dark .kz-ol-pstep.done{background:rgba(16,185,129,.16);color:#6ee7b7}
body.kz-os-dark .kz-ol-pstep.cur{background:rgba(37,99,235,.22);color:#93c5fd}
.kz-ol-acts{display:flex;gap:8px;flex-wrap:wrap}
.kz-ol-btn{height:34px;padding:0 12px;border-radius:9px;border:1px solid #cbd5e1;background:#fff;color:#0f172a;font:750 12px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.kz-ol-btn:disabled{opacity:.55;cursor:not-allowed}
.kz-ol-btn.conf{background:#2563eb;border-color:#2563eb;color:#fff}
.kz-ol-btn.proc{background:#4f46e5;border-color:#4f46e5;color:#fff}
.kz-ol-btn.ship{background:#0891b2;border-color:#0891b2;color:#fff}
.kz-ol-btn.deliv{background:#059669;border-color:#059669;color:#fff}
.kz-ol-btn.canc{background:#fff;border-color:#fca5a5;color:#b91c1c}
.kz-ol-btn.pay{background:#0f172a;border-color:#0f172a;color:#fff}
body.kz-os-dark .kz-ol-btn{background:#1e293b;border-color:#334155;color:#f1f5f9}
body.kz-os-dark .kz-ol-btn.conf{background:#2563eb;border-color:#2563eb}
body.kz-os-dark .kz-ol-btn.proc{background:#4f46e5;border-color:#4f46e5}
body.kz-os-dark .kz-ol-btn.ship{background:#0891b2;border-color:#0891b2}
body.kz-os-dark .kz-ol-btn.deliv{background:#059669;border-color:#059669}
body.kz-os-dark .kz-ol-btn.canc{background:rgba(239,68,68,.12);border-color:rgba(239,68,68,.45);color:#fca5a5}
.kz-ol-card{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:12px 14px;display:grid;gap:8px;min-width:0}
body.kz-os-dark .kz-ol-card{background:#111927;border-color:#243044}
.kz-ol-info{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;font-size:12.5px}
@media(max-width:560px){.kz-ol-info{grid-template-columns:minmax(0,1fr)}}
.kz-ol-track{display:flex;gap:8px;flex-wrap:wrap}
.kz-ol-track input{flex:1 1 180px;height:34px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font:600 12.5px/1 inherit;color:#0f172a;background:#fff;min-width:0}
body.kz-os-dark .kz-ol-track input{background:#0f172a;border-color:#334155;color:#f1f5f9}
.kz-ol-err{margin:10px 14px 0;padding:9px 12px;border-radius:10px;background:rgba(239,68,68,.12);border:1px solid rgba(239,68,68,.38);color:#b91c1c;font-size:12.5px;font-weight:750}
body.kz-os-dark .kz-ol-err{color:#fca5a5}
.kz-sl-ni svg{width:15px;height:15px;flex:none;display:block}
</style>
<script id="klynzo-erp-sales-v2">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.register) return;
  const { $, esc, taka, readJSON, saveJSON, getProducts, getAllSales, liveOrders, IC } = E.h;

  // 1. STRICT RULE: Remove standalone direct POS tile/dock shortcut — POS lives inside Sales Management ONLY!
  const hideDirectPosTile = () => {
    document.querySelectorAll('#kzOsGrid [data-openapp="pos"], #kzTouchpadGrid [data-openapp="pos"], #kzTpGrid [data-openapp="pos"], #kzTpGrid [data-tpopen="pos"], #kzOsDock [data-dk="pos"], [data-module="pos"]').forEach(el => {
      el.remove();
    });
    const inst = readJSON('klynzo-erp-installed-apps-v2', null);
    if (Array.isArray(inst) && inst.includes('pos')) {
      saveJSON('klynzo-erp-installed-apps-v2', inst.filter(x => x !== 'pos'));
    }
  };
  const origOpen = E.open;
  E.open = (id, sub) => {
    if (id === 'pos') return origOpen('sales', 'pos');
    return origOpen(id, sub);
  };
  hideDirectPosTile();
  setTimeout(hideDirectPosTile, 350);
  setTimeout(hideDirectPosTile, 1200);
  if ($('kzOsGrid')) new MutationObserver(hideDirectPosTile).observe($('kzOsGrid'), { childList: true });
  if ($('kzTouchpadGrid')) new MutationObserver(hideDirectPosTile).observe($('kzTouchpadGrid'), { childList: true });
  window.addEventListener('klynzo-apps-updated', hideDirectPosTile);

  // Keys
  const POS_KEY   = 'klynzo-erp-pos-sales-v1';
  const HELD_KEY  = 'klynzo-erp-held-sales-v1';
  const RET_KEY   = 'klynzo-erp-sales-ret-v1';
  const CUST_KEY  = 'klynzo-erp-customers-v1';
  const CGRP_KEY  = 'klynzo-sl-cgroups-v1';
  const MSG_KEY   = 'klynzo-sl-messages-v1';
  const REV_KEY   = 'klynzo-sl-reviews-v1';
  const BAN_KEY   = 'klynzo-sl-banners-v1';
  const FLS_KEY   = 'klynzo-sl-flash-v1';
  const PRM_KEY   = 'klynzo-sl-promos-v1';
  const SET_KEY   = 'klynzo-sl-settings-v1';

  const loadCusts = () => {
    let l = readJSON(CUST_KEY, null);
    if (!Array.isArray(l) || !l.length) {
      l = [
        { code: 'CLI-2026-0001', name: 'রকিবুল হাসান', group: 'Loyal', phone: '01780584992', email: 'rakib@klynzo.com', city: 'Dhaka', orders: 12, spent: 42500, active: true },
        { code: 'CLI-2026-0002', name: 'শারমিন রিমি', group: 'Repeat', phone: '01711467015', email: 'sharmeen@klynzo.com', city: 'Barishal', orders: 5, spent: 14800, active: true },
        { code: 'CLI-2026-0003', name: 'Elma Akter', group: 'New', phone: '01874509382', email: 'elma@klynzo.com', city: 'Dhaka', orders: 2, spent: 4900, active: true },
        { code: 'WEB-226', name: 'Tanvir Ahmed', group: 'Loyal', phone: '01352530523', email: 'owner@klynzo.pages.dev', city: 'Laxmipur', orders: 20, spent: 162400, active: true },
      ];
      saveJSON(CUST_KEY, l);
    }
    return l;
  };
  const loadGroups = () => readJSON(CGRP_KEY, [
    { name: 'Wholesale VIP', discount: 15, active: true },
    { name: 'Retail Loyal', discount: 5, active: true },
  ]);
  const loadMsgs = () => readJSON(MSG_KEY, [
    { id: 'm1', buyer: 'Shihab Islam', item: '58mm Thermal POS Printer', price: 2450, date: '27 Nov', msgs: [
      { from: 'buyer', text: 'How much for 5 units wholesale?', time: '2:25 am' },
      { from: 'seller', text: 'BDT 2,250 each with free Dhaka delivery!', time: '2:28 am' },
    ]},
    { id: 'm2', buyer: 'Sharmin Rimi', item: 'Wireless 2D Barcode Scanner', price: 2950, date: '21 Nov', msgs: [
      { from: 'buyer', text: 'Does it support USB HID plug and play?', time: '11:10 am' },
      { from: 'seller', text: 'Yes! Works directly with Klynzo ERP POS.', time: '11:14 am' },
    ]},
  ]);
  const loadRevs = () => readJSON(REV_KEY, [
    { id: 'rv1', prod: '58mm Thermal POS Printer', buyer: 'Shihab Islam', order: 'ORD-000035', date: '17 Oct 2026', stars: 5, text: 'Super fast thermal printing directly from Klynzo POS!', reply: 'Thank you for choosing Klynzo!' },
    { id: 'rv2', prod: 'Klynzo Fingerprint 507', buyer: 'Rakibul Hasan', order: 'ORD-000042', date: '02 Nov 2026', stars: 4, text: 'Working well with HRM attendance.', reply: '' },
  ]);
  const loadBans = () => readJSON(BAN_KEY, [
    { id: 'b1', placement: 'hero', showBtn: true, label: 'Shop now', sort: 1, active: true, approval: 'approved', views: 240 },
    { id: 'b2', placement: 'promo_card', showBtn: true, label: 'Claim offer', sort: 2, active: true, approval: 'approved', views: 179 },
  ]);
  const loadFlash = () => readJSON(FLS_KEY, [
    { id: 'f1', title: 'Weekend POS Bundle Deal', status: 'Live', range: '25 Dec 2026 – 31 Dec 2026', item: '10 pcs Thermal Paper Rolls', orig: 350, sale: 250, sold: 14, cap: 50 },
  ]);
  const loadPromos = () => readJSON(PRM_KEY, [
    { code: 'KLYNZO10', type: 'Coupon', discount: '10% OFF', minOrder: 1500, active: true },
  ]);
  const loadSlSet = () => ({
    usePos: true, useQuotations: true, useReturns: true, allowDiscounts: true, createFromSales: true, multiDelete: false, approvalChain: true, receiptTpl: 'branded',
    ...(readJSON(SET_KEY, {}) || {}),
  });

  // POS State (inside Sales Management)
  let posTabs = [{ name: 'Sale 1', customer: 'Walk-in customer', payment: 'Cash', discount: 0, items: [] }];
  let posTabIdx = 0, posSearch = '', posCat = 'All';

  // Sales UI State
  let slTab = 'analytics', slRange = '30 days', ordSt = 'All', ordQ = '', custSt = 'All', custQ = '';
  let prodView = 'grid', prodSt = 'All', prodQ = '', mktOrdSt = 'All', mktSeg = 'All', revTab = 'All', flsTab = 'All', prmTab = 'All';
  let activeChatIdx = 0, slMsg = '', modalOrder = null, modalStep = 1;

  // Live Supabase Online Orders State (backed by shared liveOrders store)
  let olOrders = liveOrders.list(), olLoaded = false, olLoading = false, olSt = 'all', olQ = '', olSelId = null, olBusy = false, olErr = '';
  const syncOlFromStore = () => { olOrders = liveOrders.list(); return olOrders; };
  const OL_META = {
    pending:    { lbl: 'Pending',    cls: 'pending' },
    confirmed:  { lbl: 'Confirmed',  cls: 'confirmed' },
    processing: { lbl: 'Processing', cls: 'processing' },
    shipped:    { lbl: 'Shipping',   cls: 'shipped' },
    completed:  { lbl: 'Delivered',  cls: 'completed' },
    cancelled:  { lbl: 'Cancelled',  cls: 'cancelled' },
  };
  const OL_PIPE = ['pending', 'confirmed', 'processing', 'shipped', 'completed'];
  const onlineOrdSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="3" width="15" height="13"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>';
  const loadOnlineOrders = async () => {
    olLoading = true; olErr = '';
    const { data, error } = await liveOrders.fetch();
    if (error) {
      olErr = 'Could not load online orders: ' + (error?.message || error);
    } else {
      olOrders = Array.isArray(data) ? data : [];
      if (olOrders.length && (!olSelId || !olOrders.some(o => String(o.id) === String(olSelId)))) {
        olSelId = olOrders[0].id;
      }
    }
    olLoaded = true;
    olLoading = false;
    E.rerender();
  };
  const updateOnlineOrder = async (id, patch, okLabel) => {
    if (olBusy) return;
    olBusy = true; olErr = ''; slMsg = '';
    E.rerender();
    const { data, error } = await liveOrders.update(id, patch);
    if (error) {
      olErr = 'Update failed: ' + (error?.message || error);
    } else {
      syncOlFromStore();
      slMsg = okLabel;
    }
    olBusy = false;
    E.rerender();
    return { data, error };
  };

  // 5-Step Sales Order Details Modal (keeps Step 5 SteadFast Courier intact)
  let ordModal = document.getElementById('kzSlOrdModal');
  if (!ordModal) {
    ordModal = document.createElement('div');
    ordModal.id = 'kzSlOrdModal';
    document.body.appendChild(ordModal);
  }
  const renderOrderModal = () => {
    if (!modalOrder) { ordModal.classList.remove('open'); return; }
    const o = modalOrder;
    const paid = (o.paymentStatus === 'paid' || o.status === 'Completed') ? o.total : Number(o.paid || 0);
    const due = Math.max(0, o.total - paid);
    const items = o.items && o.items.length ? o.items : [{ name: 'Klynzo Order Item', qty: 1, price: o.total }];
    const pCls = liveOrders.pillClass(o.status);
    const sLbl = liveOrders.displayLabel(o.status);
    const mKey = String(o.rawId || o.id);
    const mKind = o.isOnline ? 'online' : 'pos';
    const dis = olBusy ? ' disabled' : '';
    let body = '';
    if (modalStep === 1) {
      body = '<div class="kz-e-form" style="grid-template-columns:repeat(3,1fr);padding:16px">' +
        '<div><small style="color:#64748b">Customer</small><div style="font-weight:750;margin-top:4px">' + esc(o.customer) + '</div></div>' +
        '<div><small style="color:#64748b">Phone</small><div style="font-weight:750;margin-top:4px">' + esc(o.phone || '01711467015') + '</div></div>' +
        '<div><small style="color:#64748b">Courier</small><div style="font-weight:750;margin-top:4px;color:#059669">✓ SteadFast · With rider</div></div>' +
        '<div style="grid-column:1/-1;border-top:1px solid #e2e8f0;padding-top:10px"><small style="color:#64748b">Delivery address</small><div style="margin-top:4px">' + esc(o.address || 'Dhaka, Bangladesh') + '</div></div>' +
      '</div>';
    } else if (modalStep === 2) {
      body = '<div class="kz-e-form" style="grid-template-columns:repeat(3,1fr);padding:16px">' +
        '<div><small style="color:#64748b">Order date</small><div style="font-weight:750;margin-top:4px">' + esc(String(o.date).slice(0,10)) + '</div></div>' +
        '<div><small style="color:#64748b">Delivery date</small><div style="font-weight:750;margin-top:4px">' + esc(String(o.date).slice(0,10)) + '</div></div>' +
        '<div><small style="color:#64748b">Payment terms</small><div style="font-weight:750;margin-top:4px">Due on receipt</div></div>' +
        '<div><small style="color:#64748b">Channel</small><div style="font-weight:750;margin-top:4px">' + esc(o.channel || 'POS') + '</div></div>' +
        '<div><small style="color:#64748b">Salesperson</small><div style="font-weight:750;margin-top:4px">Klynzo Admin</div></div>' +
      '</div>';
    } else if (modalStep === 3) {
      body = '<div style="padding:12px 16px"><table class="kz-sl-tbl"><thead><tr><th>Item</th><th>Qty</th><th>Price</th><th>Discount</th><th>Line total</th></tr></thead><tbody>' +
        items.map(it => {
          const qty = Number(it.quantity ?? it.qty ?? 1);
          const up = Number(it.unit_price ?? it.price ?? 0);
          return '<tr><td><b>' + esc(it.name || 'Item') + '</b></td><td>' + qty + '</td><td>' + taka(up) + '</td><td>—</td><td><b>' + taka(up * qty) + '</b></td></tr>';
        }).join('') +
      '</tbody></table></div>';
    } else if (modalStep === 4) {
      body = '<div class="kz-e-form" style="grid-template-columns:repeat(3,1fr);padding:16px">' +
        '<div><small style="color:#64748b">Method</small><div style="font-weight:750;margin-top:4px">' + esc(o.payment || 'Cash') + '</div></div>' +
        '<div><small style="color:#64748b">Paid</small><div style="font-weight:750;color:#16a34a;margin-top:4px">' + taka(paid) + '</div></div>' +
        '<div><small style="color:#64748b">Due</small><div style="font-weight:750;color:#dc2626;margin-top:4px">' + taka(due) + '</div></div>' +
      '</div>';
    } else {
      body = '<div style="padding:14px 16px;display:grid;gap:12px">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px"><b style="color:#059669">🚚 SteadFast Courier</b><div style="display:flex;gap:8px"><span class="kz-e-pill ok">With rider</span><button type="button" class="kz-e-btn" onclick="window.print()" style="height:30px;font-size:12px">🖨 Label</button><button type="button" class="kz-e-btn" onclick="window.print()" style="height:30px;font-size:12px">📄 Invoice</button></div></div>' +
        '<div class="kz-e-form" style="grid-template-columns:repeat(3,1fr);padding:12px">' +
          '<div><small style="color:#64748b">Tracking</small><div style="font-weight:750">KLZ' + esc(String(o.id).replace(/\D/g,'')) + 'STBD</div></div>' +
          '<div><small style="color:#64748b">Consignment</small><div style="font-weight:750">337610469</div></div>' +
          '<div><small style="color:#64748b">Cash to collect</small><div style="font-weight:750">' + taka(due) + '</div></div>' +
          '<div><small style="color:#64748b">Recipient</small><div style="font-weight:750">' + esc(o.customer) + '</div></div>' +
          '<div><small style="color:#64748b">Phone</small><div style="font-weight:750">' + esc(o.phone || '01711467015') + '</div></div>' +
          '<div><small style="color:#64748b">Parcel</small><div style="font-weight:750">Open</div></div>' +
        '</div>' +
      '</div>';
    }
    ordModal.innerHTML =
      '<div class="kz-sl-mcard">' +
        '<div class="kz-sl-bar"><b style="font-size:16px">Sales order details</b><button type="button" class="kz-e-btn" id="kzSlOrdClose" style="height:30px">✕</button></div>' +
        '<div style="padding:14px 16px;border-bottom:1px solid #e2e8f0;display:grid;gap:10px">' +
          '<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><b style="font-size:17px">' + esc(o.id) + '</b><span class="kz-e-pill ' + pCls + '">' + esc(sLbl) + '</span><span style="font-size:12px;color:#64748b;margin-left:auto">' + esc(String(o.date).slice(0,19)) + '</span></div>' +
          '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px">' +
            '<div><small style="color:#64748b">Total</small><div style="font-weight:800">' + taka(o.total) + '</div></div>' +
            '<div><small style="color:#64748b">Paid</small><div style="font-weight:800">' + taka(paid) + '</div></div>' +
            '<div><small style="color:#64748b">Due</small><div style="font-weight:800;color:#dc2626">' + taka(due) + '</div></div>' +
            '<div><small style="color:#64748b">Items</small><div style="font-weight:800">' + items.length + ' · ' + items.reduce((a,x)=>a+Number(x.quantity??x.qty??1),0) + ' units</div></div>' +
          '</div>' +
          '<div class="kz-ord-actbar">' +
            '<button type="button" class="kz-ord-btn conf" data-slmstat="' + esc(mKey) + ':confirmed:' + mKind + '"' + (dis || (o.status==='Confirmed'?' disabled':'')) + '>Confirm Order</button>' +
            '<button type="button" class="kz-ord-btn proc" data-slmstat="' + esc(mKey) + ':processing:' + mKind + '"' + (dis || (o.status==='Processing'?' disabled':'')) + '>Processing</button>' +
            '<button type="button" class="kz-ord-btn ship" data-slmstat="' + esc(mKey) + ':shipped:' + mKind + '"' + (dis || (o.status==='Shipping'?' disabled':'')) + '>Mark Shipping</button>' +
            '<button type="button" class="kz-ord-btn deliv" data-slmstat="' + esc(mKey) + ':completed:' + mKind + '"' + (dis || (o.status==='Completed'?' disabled':'')) + '>Mark Delivered</button>' +
            '<button type="button" class="kz-ord-btn canc" data-slmstat="' + esc(mKey) + ':cancelled:' + mKind + '"' + (dis || (o.status==='Cancelled'?' disabled':'')) + '>Cancel</button>' +
          '</div>' +
          (olErr ? '<div class="kz-ol-err" style="margin:0">' + esc(olErr) + '</div>' : '') +
        '</div>' +
        '<div class="kz-sl-steps">' +
          [[1,'Customer'],[2,'Order details'],[3,'Items'],[4,'Payment'],[5,'Courier']].map(([n,lbl]) =>
            '<button type="button" class="kz-sl-step' + (modalStep===n?' active':'') + '" data-slstep="' + n + '"><span>' + n + '</span>' + lbl + '</button>'
          ).join('') +
        '</div>' +
        body +
        '<div class="kz-sl-bar" style="border-top:1px solid #e2e8f0;border-bottom:0;justify-content:flex-end">' +
          '<button type="button" class="kz-e-btn" id="kzSlOrdClose2">Close</button>' +
          '<button type="button" class="kz-e-btn" onclick="window.print()">🖨 Print</button>' +
          (modalStep > 1 ? '<button type="button" class="kz-e-btn" id="kzSlOrdPrev">Back</button>' : '') +
          (modalStep < 5 ? '<button type="button" class="kz-e-btn pri" id="kzSlOrdNext">Next</button>' : '') +
        '</div>' +
      '</div>';
    ordModal.classList.add('open');
  };
  ordModal.addEventListener('click', async e => {
    if (e.target === ordModal || e.target.closest('#kzSlOrdClose') || e.target.closest('#kzSlOrdClose2')) { modalOrder = null; renderOrderModal(); return; }
    const ms = e.target.closest('[data-slmstat]');
    if (ms) {
      const parts = String(ms.dataset.slmstat || '').split(':');
      const rawId = parts[0], dbSt = parts[1], kind = parts[2];
      const lbl = liveOrders.displayLabel(dbSt);
      if (rawId && dbSt) {
        if (kind === 'online') {
          await updateOnlineOrder(rawId, { status: dbSt }, 'Order #' + rawId.slice(0, 8).toUpperCase() + ' updated to ' + lbl + '!');
        } else {
          const lblMap = { pending: 'Pending', confirmed: 'Confirmed', processing: 'Processing', shipped: 'Shipping', completed: 'Completed', cancelled: 'Cancelled' };
          liveOrders.updatePosStatus(rawId, lblMap[dbSt] || 'Pending');
          slMsg = 'POS order ' + rawId + ' updated to ' + lbl + '!';
          E.rerender();
        }
        modalOrder = getAllSales().find(x => String(x.rawId || x.id) === String(rawId) || String(x.id) === String(rawId)) || modalOrder;
        renderOrderModal();
      }
      return;
    }
    const sb = e.target.closest('[data-slstep]'); if (sb) { modalStep = Number(sb.dataset.slstep); renderOrderModal(); return; }
    if (e.target.closest('#kzSlOrdPrev')) { modalStep = Math.max(1, modalStep - 1); renderOrderModal(); return; }
    if (e.target.closest('#kzSlOrdNext')) { modalStep = Math.min(5, modalStep + 1); renderOrderModal(); return; }
  });

  const renderSidebar = () => {
    syncOlFromStore();
    const pendCnt = olOrders.filter(o => o.status === 'pending').length;
    const it = (id, ico, lbl, sub = false, badge = '') => '<button type="button" class="kz-sl-ni' + (sub?' sub':'') + (slTab===id?' active':'') + '" data-sltab="' + id + '"><span>' + ico + '</span><span>' + lbl + '</span>' + (badge ? '<span class="kz-ol-badge">' + badge + '</span>' : '') + '</button>';
    return '<aside class="kz-sl-nav">' +
      it('analytics', '📈', 'Analytics') +
      '<div class="kz-sl-grp"><span>Sales</span><span>⌄</span></div>' +
      it('pos', '🛒', 'POS Terminal') +
      it('online_orders', onlineOrdSvg, 'Online Orders', false, pendCnt ? String(pendCnt) : '') +
      it('orders', '🧾', 'Sales Orders') +
      it('returns', '↩', 'Sales Returns') +
      it('held', '⏸', 'Held Bills') +
      it('customers', '👤', 'Customers') +
      it('cgroups', '👥', 'Customer groups') +
      it('products', '📦', 'Products') +
      '<div class="kz-sl-grp"><span>Online · Market</span><span>⌄</span></div>' +
      it('listings', '📄', 'Listings', true) +
      it('mkt_orders', '📋', 'Market Orders', true) +
      it('messages', '💬', 'Messages', true) +
      it('storefront', '🏪', 'Storefront', true) +
      it('mkt_custs', '🧑‍🤝‍🧑', 'Market Customers', true) +
      it('reviews', '⭐', 'Reviews', true) +
      it('banners', '🖼', 'Banners', true) +
      it('flash', '⚡', 'Flash sales', true) +
      it('promos', '📣', 'Promotions', true) +
      '<div class="kz-sl-hr"></div>' +
      it('creator', '🪪', 'Creator Profile') +
      it('settings', '⚙', 'Settings') +
    '</aside>';
  };

  const renderBody = () => {
    const sales = getAllSales();
    const prods = getProducts();
    const custs = loadCusts();
    const alert = slMsg ? '<div style="margin:10px 14px 0;padding:9px 12px;border-radius:10px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.35);color:#10b981;font-size:12.5px;font-weight:750">✓ ' + esc(slMsg) + '</div>' : '';

    if (slTab === 'analytics') {
      const rev = sales.reduce((a, s) => a + Number(s.total || 0), 0);
      const comp = sales.filter(s => s.status === 'Completed');
      const pend = sales.filter(s => s.status !== 'Completed');
      const aov = sales.length ? Math.round(rev / sales.length) : 0;
      const outst = pend.reduce((a, s) => a + Number(s.total || 0), 0);
      const disc = sales.reduce((a, s) => a + Number(s.discount || 0), 0);
      const rets = readJSON(RET_KEY, []);
      const refTot = rets.reduce((a, r) => a + Number(r.amount || 0), 0);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><div><b style="font-size:16px">Sales analytics</b> <span style="font-size:12px;color:#64748b;margin-left:8px">25-11-2026 – 25-12-2026</span></div>' +
          '<div class="kz-sl-pills">' + ['7 days','30 days','90 days','12 months'].map(r => '<button type="button" class="kz-sl-pill' + (slRange===r?' active':'') + '" data-slrange="' + r + '">' + r + '</button>').join('') + '</div></div>' +
        '<div class="kz-sl-kpi5">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Revenue</small><b>' + taka(rev) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">📊</span><div><small>Avg. order value</small><b>' + taka(aov) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🧾</span><div><small>Outstanding</small><b>' + taka(outst) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">↩</span><div><small>Refunded</small><b>' + taka(refTot) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">%</span><div><small>Discount</small><b>' + taka(disc) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🛒</span><div><small>Orders</small><b>' + sales.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">✓</span><div><small>Completed</small><b>' + comp.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⏱</span><div><small>Pending</small><b>' + pend.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">✕</span><div><small>Refunded / cancelled</small><b>' + rets.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👥</span><div><small>Customers</small><b>' + custs.length + '</b></div></div>' +
        '</div>' +
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px" class="kz-e-2col">' +
          '<div class="kz-e-card"><b style="font-size:14px">Top products</b>' +
            prods.slice(0, 4).map((pr, i) => '<div style="display:grid;gap:4px;font-size:12.5px"><div style="display:flex;justify-content:space-between"><span>' + esc(pr.name||pr.title) + '</span><b>' + (12 - i*2) + ' sold</b></div><div style="height:7px;border-radius:99px;background:#e2e8f0;overflow:hidden"><i style="display:block;height:100%;width:' + (92 - i*18) + '%;background:#f59e0b"></i></div></div>').join('') +
          '</div>' +
          '<div class="kz-e-card"><b style="font-size:14px">Top customers</b>' +
            custs.slice(0, 4).map((c, i) => '<div style="display:grid;gap:4px;font-size:12.5px"><div style="display:flex;justify-content:space-between"><span>' + esc(c.name) + '</span><b>' + taka(c.spent) + '</b></div><div style="height:7px;border-radius:99px;background:#e2e8f0;overflow:hidden"><i style="display:block;height:100%;width:' + (95 - i*16) + '%;background:#6366f1"></i></div></div>').join('') +
          '</div>' +
        '</div>' +
      '</div>';
    }

    if (slTab === 'pos') {
      const tab = posTabs[posTabIdx] || posTabs[0];
      const cats = ['All', ...Array.from(new Set(prods.map(x => x.category || 'General')))];
      const filtered = prods.filter(pr => (posCat === 'All' || (pr.category || 'General') === posCat) && (!posSearch || (pr.name || pr.title || '').toLowerCase().includes(posSearch.toLowerCase())));
      const sub = tab.items.reduce((a, it) => a + it.price * it.qty, 0);
      const tot = Math.max(0, sub - (Number(tab.discount) || 0));
      const held = readJSON(HELD_KEY, []);
      return '<div class="kz-epos-layout">' +
        '<div style="display:grid;gap:12px">' +
          '<div class="kz-epos-tabs">' +
            '<div class="kz-epos-tlist">' +
              posTabs.map((t, i) => '<button type="button" class="kz-epos-tab' + (i === posTabIdx ? ' active' : '') + '" data-slptab="' + i + '">🛒 ' + esc(t.name) + ' <span class="kz-epos-badge">' + t.items.reduce((s,x)=>s+x.qty,0) + '</span></button>').join('') +
              '<button type="button" class="kz-e-btn" id="kzSlPosNewTab" style="height:30px;padding:0 10px">+</button>' +
            '</div>' +
            '<div style="display:flex;gap:8px;align-items:center">' +
              '<button type="button" class="kz-e-btn" data-sltab="held">⏸ Held Sales (' + held.length + ')</button>' +
              '<button type="button" class="kz-e-btn" data-sltab="settings">⚙ POS Settings</button>' +
            '</div>' +
          '</div>' +
          '<div class="kz-epos-searchrow">' +
            '<input id="kzEposQ" type="search" value="' + esc(posSearch) + '" placeholder="Scan a barcode or search products…">' +
            cats.map(c => '<button type="button" class="kz-epos-cat' + (posCat === c ? ' active' : '') + '" data-slpcat="' + esc(c) + '">' + esc(c) + '</button>').join('') +
          '</div>' +
          '<div class="kz-epos-grid">' +
            filtered.map(pr => {
              const nm = pr.name || pr.title || 'Item';
              const price = Number(pr.sale_price ?? pr.price ?? 0);
              const stk = Number(pr.stock ?? 20);
              const inCart = tab.items.find(x => String(x.id) === String(pr.id))?.qty || 0;
              const img = pr.image || pr.image_url || (Array.isArray(pr.images) && pr.images[0]) || '';
              const pct = Math.min(100, Math.round((Math.max(0, stk - inCart) / Math.max(stk + inCart, 1)) * 100));
              return '<div class="kz-epos-card" data-eadd="' + esc(pr.id) + '">' +
                '<div class="kz-epos-pic">' +
                  (img ? '<img src="' + esc(img) + '" alt="">' : '<div class="kz-epos-mono">' + esc(nm.slice(0,2).toUpperCase()) + '</div>') +
                  '<span class="kz-epos-stk">' + stk + '</span>' +
                  (inCart ? '<span class="kz-epos-inbag">' + inCart + '</span>' : '') +
                  '<span class="kz-epos-price">' + Math.round(price).toLocaleString('en-BD') + '</span>' +
                  '<button type="button" class="kz-epos-plus" data-eadd="' + esc(pr.id) + '">+</button>' +
                '</div>' +
                '<div class="kz-epos-name" title="' + esc(nm) + '">' + esc(nm) + '</div>' +
                '<div style="font-size:11px;font-weight:750;color:#15803d">' + pct + '%</div>' +
                '<div class="kz-epos-bar"><i style="width:' + pct + '%"></i></div>' +
                '<div class="kz-epos-meta"><span>Opening ' + (stk + inCart) + '</span><span>Now ' + Math.max(0, stk - inCart) + '</span></div>' +
              '</div>';
            }).join('') +
          '</div>' +
        '</div>' +
        '<div class="kz-epos-cart">' +
          '<div style="display:grid;gap:6px"><small style="font-size:11px;font-weight:800;letter-spacing:.05em;color:#64748b">👤 CUSTOMER</small>' +
            '<select id="kzSlPosCust" style="height:36px;border-radius:10px;border:1px solid #cbd5e1;padding:0 10px;font-size:13px;font-weight:650">' +
              ['Walk-in customer', ...custs.map(c => c.name)].map(c => '<option' + (tab.customer === c ? ' selected' : '') + '>' + esc(c) + '</option>').join('') +
            '</select>' +
          '</div>' +
          '<div class="kz-epos-citems">' +
            (tab.items.length ? tab.items.map((it, idx) =>
              '<div class="kz-epos-ci">' +
                '<div style="min-width:0"><b style="font-size:13px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(it.name) + '</b><small style="font-size:11.5px;color:#64748b">' + taka(it.price) + ' each</small></div>' +
                '<div class="kz-epos-qty"><button type="button" data-slqty="' + idx + ':-1">−</button><b>' + it.qty + '</b><button type="button" data-slqty="' + idx + ':1">+</button></div>' +
                '<div style="display:flex;align-items:center;gap:6px"><b style="font-size:13px">' + taka(it.price * it.qty) + '</b><button type="button" data-sldel="' + idx + '" style="border:0;background:transparent;color:#ef4444;cursor:pointer">🗑</button></div>' +
              '</div>'
            ).join('') : '<div style="text-align:center;padding:34px 10px;color:#94a3b8;font-size:13px">🛒 Cart is empty — tap a product or scan a barcode.</div>') +
          '</div>' +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">' +
            '<select id="kzSlPosPayM" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 8px;font-size:12.5px;font-weight:700">' +
              ['Cash','bKash','Nagad','Card'].map(m => '<option' + (tab.payment === m ? ' selected' : '') + '>' + m + '</option>').join('') +
            '</select>' +
            '<input id="kzEposDisc" type="number" min="0" value="' + (tab.discount || 0) + '" placeholder="Discount ৳" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 10px;font-size:12.5px">' +
          '</div>' +
          '<div style="display:flex;justify-content:space-between;font-size:13px;color:#64748b"><span>Subtotal</span><b>' + taka(sub) + '</b></div>' +
          '<div class="kz-epos-totbar"><span>Total</span><span>' + taka(tot) + '</span></div>' +
          '<div style="display:grid;grid-template-columns:auto 1fr;gap:8px">' +
            '<button type="button" class="kz-e-btn" id="kzSlPosHold" style="height:42px">⏸ Park</button>' +
            '<button type="button" class="kz-epos-paybtn" id="kzSlPosCharge">💳 Charge &amp; Print</button>' +
          '</div>' +
        '</div>' +
      '</div>';
    }

    if (slTab === 'online_orders' || slTab === 'mkt_orders') {
      syncOlFromStore();
      if (!olLoaded && !olLoading) loadOnlineOrders();
      const q = olQ.trim().toLowerCase();
      const filt = olOrders.filter(o => {
        if (olSt !== 'all' && o.status !== olSt) return false;
        if (q) {
          const hay = (String(o.id || '') + ' ' + String(o.customer_name || '') + ' ' + String(o.phone || '') + ' ' + String(o.address || '')).toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
      const sel = filt.find(o => String(o.id) === String(olSelId)) || olOrders.find(o => String(o.id) === String(olSelId)) || filt[0] || null;
      if (sel && String(sel.id) !== String(olSelId)) olSelId = sel.id;
      const cnt = st => olOrders.filter(o => o.status === st).length;
      const olRev = olOrders.filter(o => o.status !== 'cancelled').reduce((a, o) => a + Number(o.total || 0), 0);
      const errBanner = olErr ? '<div class="kz-ol-err">' + esc(olErr) + '</div>' : '';
      const shortId = id => '#' + String(id || '').slice(0, 8).toUpperCase();
      const stMeta = st => OL_META[st] || { lbl: st || 'Pending', cls: 'pending' };
      const payPill = ps => ps === 'paid' ? '<span class="kz-e-pill ok">Paid</span>' : '<span class="kz-e-pill warn">Unpaid</span>';
      const detailHtml = (() => {
        if (olLoading && !olOrders.length) return '<div class="kz-ol-detail" style="text-align:center;padding:40px;color:#64748b">Loading live customer orders from Supabase…</div>';
        if (!sel) return '<div class="kz-ol-detail" style="text-align:center;padding:40px;color:#64748b">No online orders match this filter.</div>';
        const curSt = sel.status || 'pending';
        const curMeta = stMeta(curSt);
        const curStepIdx = OL_PIPE.indexOf(curSt);
        const items = Array.isArray(sel.items) ? sel.items : (typeof sel.items === 'string' ? (() => { try { return JSON.parse(sel.items); } catch { return []; } })() : []);
        const isPaid = sel.payment_status === 'paid';
        const dis = olBusy ? ' disabled' : '';
        return '<div class="kz-ol-detail">' +
          '<div class="kz-ol-top" style="flex-wrap:wrap">' +
            '<div><div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-size:18px">' + esc(shortId(sel.id)) + '</b><span class="kz-ol-stpill ' + curMeta.cls + '">' + esc(curMeta.lbl) + '</span>' + payPill(sel.payment_status) + '</div>' +
              '<div style="font-size:12px;color:#64748b;margin-top:3px">Placed ' + esc(String(sel.created_at || '').slice(0, 16).replace('T', ' ')) + '</div></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="kz-ol-btn" onclick="window.print()">Print Slip</button></div>' +
          '</div>' +
          '<div class="kz-ol-pipe">' +
            OL_PIPE.map((s, idx) => {
              const cls = curSt === 'cancelled' ? '' : (curSt === 'completed' || idx < curStepIdx ? ' done' : (idx === curStepIdx ? ' cur' : ''));
              return '<div class="kz-ol-pstep' + cls + '"><i>' + (cls === ' done' ? '✓' : (idx + 1)) + '</i><span>' + esc(stMeta(s).lbl) + '</span></div>';
            }).join('') +
          '</div>' +
          '<div class="kz-ol-card"><b style="font-size:13px">Update Order Status (Live to Customer App)</b>' +
            '<div class="kz-ol-acts">' +
              '<button type="button" class="kz-ol-btn conf" data-olstatus="' + esc(sel.id) + ':confirmed"' + (dis || (curSt === 'confirmed' ? ' disabled' : '')) + '>Confirm Order</button>' +
              '<button type="button" class="kz-ol-btn proc" data-olstatus="' + esc(sel.id) + ':processing"' + (dis || (curSt === 'processing' ? ' disabled' : '')) + '>Processing</button>' +
              '<button type="button" class="kz-ol-btn ship" data-olstatus="' + esc(sel.id) + ':shipped"' + (dis || (curSt === 'shipped' ? ' disabled' : '')) + '>Mark Shipping</button>' +
              '<button type="button" class="kz-ol-btn deliv" data-olstatus="' + esc(sel.id) + ':completed"' + (dis || (curSt === 'completed' ? ' disabled' : '')) + '>Mark Delivered</button>' +
              '<button type="button" class="kz-ol-btn canc" data-olstatus="' + esc(sel.id) + ':cancelled"' + (dis || (curSt === 'cancelled' ? ' disabled' : '')) + '>Cancel</button>' +
              '<button type="button" class="kz-ol-btn pay" data-olpay="' + esc(sel.id) + ':' + (isPaid ? 'unpaid' : 'paid') + '"' + dis + '>' + (isPaid ? 'Mark Unpaid' : 'Mark Paid') + '</button>' +
            '</div>' +
            '<form id="kzSlOlTrackForm" data-oid="' + esc(sel.id) + '" class="kz-ol-track">' +
              '<input name="tracking_note" value="' + esc(sel.tracking_note || '') + '" placeholder="Courier / Tracking note (e.g. SteadFast #SF12345 · With rider)">' +
              '<button type="submit" class="kz-e-btn pri" style="height:34px"' + dis + '>Save Note</button>' +
            '</form>' +
          '</div>' +
          '<div class="kz-ol-card"><b style="font-size:13px">Customer &amp; Delivery Info</b>' +
            '<div class="kz-ol-info">' +
              '<div><small style="color:#64748b">Customer</small><div style="font-weight:750">' + esc(sel.customer_name || '—') + '</div></div>' +
              '<div><small style="color:#64748b">Phone</small><div style="font-weight:750">' + esc(sel.phone || '—') + '</div></div>' +
              '<div><small style="color:#64748b">Payment Method</small><div style="font-weight:750">' + esc(sel.payment_method || 'COD') + '</div></div>' +
              '<div><small style="color:#64748b">Delivery Zone</small><div style="font-weight:750">' + (Number(sel.delivery_zone) === 60 ? 'Dhaka (৳60)' : 'Outside Dhaka (৳' + Number(sel.delivery_zone || 120) + ')') + '</div></div>' +
              '<div style="grid-column:1/-1"><small style="color:#64748b">Full Address</small><div style="font-weight:650">' + esc(sel.address || '—') + '</div></div>' +
            '</div>' +
          '</div>' +
          '<div class="kz-ol-card" style="overflow-x:auto"><b style="font-size:13px">Ordered Items (' + items.length + ')</b>' +
            '<table class="kz-sl-tbl"><thead><tr><th>Product</th><th>Qty</th><th>Unit Price</th><th>Line Total</th></tr></thead><tbody>' +
              (items.length ? items.map(it => {
                const qty = Number(it.quantity || it.qty || 1);
                const up = Number(it.unit_price || it.price || 0);
                return '<tr><td><b>' + esc(it.name || 'Item') + '</b></td><td>' + qty + '</td><td>' + taka(up) + '</td><td><b>' + taka(up * qty) + '</b></td></tr>';
              }).join('') : '<tr><td colspan="4" style="color:#64748b">No item lines attached.</td></tr>') +
            '</tbody></table>' +
            '<div style="display:flex;justify-content:flex-end;gap:16px;font-size:13px;padding-top:6px;flex-wrap:wrap">' +
              '<span>Subtotal: <b>' + taka(sel.subtotal || 0) + '</b></span>' +
              '<span>Delivery: <b>' + taka(sel.delivery_zone || 0) + '</b></span>' +
              '<span style="color:#059669;font-size:15px">Grand Total: <b>' + taka(sel.total || 0) + '</b></span>' +
            '</div>' +
          '</div>' +
        '</div>';
      })();
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi5">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">' + onlineOrdSvg + '</span><div><small>Total Online</small><b>' + olOrders.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">!</span><div><small>Pending</small><b style="color:#d97706">' + cnt('pending') + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">••</span><div><small>Confirmed / Proc</small><b style="color:#2563eb">' + (cnt('confirmed') + cnt('processing')) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">→</span><div><small>Shipping</small><b style="color:#0891b2">' + cnt('shipped') + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">✓</span><div><small>Delivered</small><b style="color:#059669">' + cnt('completed') + '</b></div></div>' +
        '</div>' + alert + errBanner +
        '<div class="kz-sl-bar">' +
          '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><b style="font-size:15px">Online Orders (' + filt.length + ')</b><span style="font-size:12px;color:#059669;font-weight:800">Revenue: ' + taka(olRev) + '</span>' +
            '<div class="kz-sl-pills" style="flex-wrap:wrap">' +
              [['all','All'],['pending','Pending'],['confirmed','Confirmed'],['processing','Processing'],['shipped','Shipping'],['completed','Delivered'],['cancelled','Cancelled']].map(([k,lbl]) =>
                '<button type="button" class="kz-sl-pill' + (olSt===k?' active':'') + '" data-olfilter="' + k + '">' + lbl + '</button>'
              ).join('') +
            '</div></div>' +
          '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><input id="kzSlOnlineQ" class="kz-pf-search" style="width:190px" value="' + esc(olQ) + '" placeholder="Search name, phone, ID…"><button type="button" class="kz-e-btn" id="kzSlOlRefresh">Refresh</button></div>' +
        '</div>' +
        '<div class="kz-ol-split">' +
          '<div class="kz-ol-list">' +
            (filt.length ? filt.map(o => {
              const sm = stMeta(o.status);
              const act = sel && String(sel.id) === String(o.id);
              return '<div role="button" tabindex="0" class="kz-ol-item' + (act ? ' active' : '') + '" data-olsel="' + esc(o.id) + '">' +
                '<div class="kz-ol-top"><b style="font-size:13.5px">' + esc(shortId(o.id)) + ' · ' + esc(o.customer_name || 'Buyer') + '</b><span class="kz-ol-stpill ' + sm.cls + '">' + esc(sm.lbl) + '</span></div>' +
                '<div class="kz-ol-sub"><span>' + esc(o.phone || '—') + ' · ' + esc(String(o.created_at || '').slice(0, 10)) + '</span><b style="color:inherit">' + taka(o.total || 0) + '</b></div>' +
                '<div class="kz-ol-sub"><span>' + esc(o.payment_method || 'COD') + ' · ' + (o.payment_status === 'paid' ? 'PAID' : 'UNPAID') + '</span>' +
                  (o.status === 'pending' ? '<button type="button" class="kz-ord-inline-cf" data-olstatus="' + esc(o.id) + ':confirmed"' + (olBusy ? ' disabled' : '') + '>Confirm</button>' : '') +
                '</div>' +
              '</div>';
            }).join('') : '<div style="text-align:center;padding:30px 12px;color:#64748b;font-size:13px">No orders found.</div>') +
          '</div>' +
          detailHtml +
        '</div></div>';
    }

    if (slTab === 'orders') {
      if (!olLoaded && !olLoading) loadOnlineOrders();
      const q = ordQ.trim().toLowerCase();
      const filt = sales.filter(o => (ordSt === 'All' || o.status === ordSt) && (!q || (String(o.id) + ' ' + String(o.rawId || '') + ' ' + String(o.customer) + ' ' + String(o.phone || '')).toLowerCase().includes(q)));
      const totSales = sales.reduce((a, o) => a + Number(o.total || 0), 0);
      const coll = sales.filter(o => o.status === 'Completed' || o.paymentStatus === 'paid').reduce((a, o) => a + Number(o.total || 0), 0);
      const pendCnt = sales.filter(o => o.status === 'Pending').length;
      const filters = [['All','All'],['Pending','Pending (' + pendCnt + ')'],['Confirmed','Confirmed'],['Processing','Processing'],['Shipping','Shipping'],['Completed','Delivered'],['Cancelled','Cancelled']];
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi6">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💵</span><div><small>Total sales</small><b>' + taka(totSales) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🛍</span><div><small>Orders</small><b>' + sales.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">📦</span><div><small>Items sold</small><b>' + sales.reduce((a,o)=>a+(o.items?.length||1),0) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Collected</small><b>' + taka(coll) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⏳</span><div><small>Due</small><b>' + taka(Math.max(0, totSales - coll)) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🕒</span><div><small>Pending</small><b>' + pendCnt + '</b></div></div>' +
        '</div>' + alert + (olErr ? '<div class="kz-ol-err">' + esc(olErr) + '</div>' : '') +
        '<div class="kz-sl-bar">' +
          '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><b style="font-size:15px">Sales orders (' + filt.length + ')</b>' +
            '<div class="kz-sl-pills" style="flex-wrap:wrap">' + filters.map(([k,lbl]) => '<button type="button" class="kz-sl-pill' + (ordSt===k?' active':'') + '" data-slordst="' + k + '">' + lbl + '</button>').join('') + '</div></div>' +
          '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><input id="kzSlOrdQ" class="kz-pf-search" style="width:180px" value="' + esc(ordQ) + '" placeholder="Search orders…"><button type="button" class="kz-e-btn pri" data-sltab="pos">+ New</button></div>' +
        '</div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Order</th><th>Customer</th><th>Items</th><th>Total</th><th>Status</th><th>Execution</th></tr></thead><tbody>' +
          filt.map(o => {
            const key = String(o.rawId || o.id);
            const pCls = liveOrders.pillClass(o.status);
            const sLbl = liveOrders.displayLabel(o.status);
            return '<tr><td><b>' + esc(o.id) + '</b><div style="font-size:11px;color:#64748b">' + esc(String(o.date).slice(0,10)) + '</div></td>' +
            '<td><b>' + esc(o.customer) + '</b><div style="font-size:11px;color:#64748b">' + esc(o.phone || '—') + '</div></td>' +
            '<td>' + (o.items?.length ? esc(o.items[0].name) + ' · Qty ' + o.items.reduce((a,x)=>a+Number(x.quantity??x.qty??1),0) : '1 product · Qty 1') + '</td>' +
            '<td><b>' + taka(o.total) + '</b></td>' +
            '<td><span class="kz-e-pill ' + pCls + '">' + esc(sLbl) + '</span></td>' +
            '<td><div class="kz-sl-actgrp" style="align-items:center">' +
              (o.status === 'Pending' ? '<button type="button" class="kz-ord-inline-cf" data-slordstact="' + esc(key) + ':confirmed:' + (o.isOnline ? 'online' : 'pos') + '"' + (olBusy ? ' disabled' : '') + '>Confirm</button>' : '') +
              '<button type="button" data-slordview="' + esc(key) + '" title="5-Step Order & Courier Details">👁</button><button type="button" data-slordcour="' + esc(key) + '" title="Courier Tracking">🚚</button><button type="button" onclick="window.print()" title="Print Invoice">🖨</button></div></td></tr>';
          }).join('') +
        '</tbody></table></div></div>';
    }

    if (slTab === 'returns') {
      const rets = readJSON(RET_KEY, []);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Sales Returns (' + rets.length + ')</b><button type="button" class="kz-e-btn pri" id="kzSlNewRetTog">+ New return</button></div>' + alert +
        '<form class="kz-e-form" id="kzSlRetForm" style="margin:12px"><label>Invoice ID<input name="inv" required placeholder="INV-000056"></label><label>Customer<input name="customer" required placeholder="Customer name"></label><label>Reason<input name="reason" required placeholder="Defective / Size exchange"></label><label>Refund (৳)<input name="amount" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">Record Return</button></form>' +
        (rets.length ? '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Invoice</th><th>Customer</th><th>Reason</th><th>Date</th><th>Refund</th></tr></thead><tbody>' +
          rets.map(r => '<tr><td><b>' + esc(r.inv) + '</b></td><td>' + esc(r.customer) + '</td><td>' + esc(r.reason) + '</td><td>' + esc(r.date) + '</td><td><b style="color:#dc2626">' + taka(r.amount) + '</b></td></tr>').join('') +
        '</tbody></table></div>' : '<div class="kz-sl-empty"><div class="box">📦</div><b>There\'s no data yet</b><div>When there is, you\'ll see it here.</div></div>') +
      '</div>';
    }

    if (slTab === 'held') {
      const held = readJSON(HELD_KEY, []);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Held Bills (' + held.length + ')</b><button type="button" class="kz-e-btn pri" data-sltab="pos">← Back to POS</button></div>' +
        (held.length ? '<div class="kz-sl-cards3">' + held.map((h, i) =>
          '<div class="kz-sl-lcard"><b>' + esc(h.name) + ' · ' + esc(h.customer) + '</b><div style="font-size:12px;color:#64748b">' + h.items.map(it=>it.qty+'× '+esc(it.name)).join(', ') + '</div><div style="display:flex;justify-content:space-between;align-items:center"><b>' + taka(h.items.reduce((a,it)=>a+it.price*it.qty,0)) + '</b><div style="display:flex;gap:6px"><button type="button" class="kz-e-btn pri" style="height:28px;font-size:12px" data-slhres="' + i + '">Resume</button><button type="button" class="kz-e-btn del" style="height:28px;font-size:12px" data-slhdel="' + i + '">Delete</button></div></div></div>'
        ).join('') + '</div>' : '<div class="kz-sl-empty"><div class="box">📦</div><b>There\'s no data yet</b><div>Use <b>⏸ Park</b> in POS Terminal to hold a bill.</div></div>') +
      '</div>';
    }

    if (slTab === 'customers') {
      const filt = custs.filter(c => (custSt === 'All' || (custSt === 'Active' ? c.active !== false : c.active === false)) && (!custQ || (c.name + ' ' + c.phone + ' ' + c.code).toLowerCase().includes(custQ.toLowerCase())));
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Customers (' + filt.length + ')</b>' +
          '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">' +
            '<input id="kzSlCustQ" class="kz-pf-search" style="width:170px" value="' + esc(custQ) + '" placeholder="Search…">' +
            '<div class="kz-sl-pills">' + ['All','Active','Inactive'].map(s => '<button type="button" class="kz-sl-pill' + (custSt===s?' active':'') + '" data-slcustst="' + s + '">' + s + '</button>').join('') + '</div>' +
          '</div></div>' + alert +
        '<form class="kz-e-form" id="kzSlCustForm" style="margin:12px"><label>Name<input name="name" required placeholder="Customer name"></label><label>Phone<input name="phone" required placeholder="017xxxxxxxx"></label><label>Group<select name="group"><option>Loyal</option><option>Repeat</option><option>Wholesale VIP</option><option>New</option></select></label><button type="submit" class="kz-e-btn pri">+ New Customer</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Status</th><th>Code</th><th>Name</th><th>Group</th><th>Phone</th><th>Email</th><th>Execution</th></tr></thead><tbody>' +
          filt.map((c, i) => '<tr><td><span style="color:#16a34a;font-weight:750">' + (c.active!==false?'Active':'Inactive') + '</span></td><td><code>' + esc(c.code || ('CLI-2026-00' + (i+1))) + '</code></td><td><b>' + esc(c.name) + '</b></td><td>' + esc(c.group || '—') + '</td><td>' + esc(c.phone || '—') + '</td><td>' + esc(c.email || '—') + '</td><td><button type="button" class="kz-e-btn del" style="height:26px;font-size:11.5px" data-slcdel="' + i + '">🗑</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (slTab === 'cgroups') {
      const gs = loadGroups();
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Customer groups (' + gs.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzSlGrpForm" style="margin:12px"><label>Group Name<input name="name" required placeholder="e.g. Corporate B2B"></label><label>Default Discount %<input name="discount" type="number" min="0" max="50" value="10"></label><button type="submit" class="kz-e-btn pri">+ New Group</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Status</th><th>Group Name</th><th>Default Discount</th><th>Action</th></tr></thead><tbody>' +
          gs.map((g, i) => '<tr><td><span class="kz-e-pill ok">Active</span></td><td><b>' + esc(g.name) + '</b></td><td>' + Number(g.discount||0) + '%</td><td><button type="button" class="kz-e-btn del" style="height:26px;font-size:11.5px" data-slgdel="' + i + '">🗑</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (slTab === 'products') {
      const filt = prods.filter(pr => !prodQ || (pr.name||pr.title||'').toLowerCase().includes(prodQ.toLowerCase()));
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Products (' + filt.length + ')</b>' +
          '<div style="display:flex;gap:8px;align-items:center"><input id="kzSlProdQ" class="kz-pf-search" style="width:180px" value="' + esc(prodQ) + '" placeholder="Search products…"><button type="button" class="kz-e-btn' + (prodView==='list'?' pri':'') + '" data-slpv="list">☰</button><button type="button" class="kz-e-btn' + (prodView==='grid'?' pri':'') + '" data-slpv="grid">▦</button></div></div>' +
        (prodView === 'grid' ? '<div class="kz-sl-cards3">' + filt.map(pr => '<div class="kz-sl-lcard"><div style="display:flex;justify-content:space-between"><span class="kz-e-pill ok">Active</span><b>' + taka(pr.sale_price ?? pr.price ?? 0) + '</b></div><b>' + esc(pr.name||pr.title) + '</b><div style="font-size:12px;color:#64748b">Category: ' + esc(pr.category||'General') + ' · Stock: ' + Number(pr.stock??0) + '</div></div>').join('') + '</div>'
          : '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Product</th><th>Category</th><th>Price</th><th>Stock</th><th>Status</th></tr></thead><tbody>' + filt.map(pr => '<tr><td><b>' + esc(pr.name||pr.title) + '</b></td><td>' + esc(pr.category||'General') + '</td><td><b>' + taka(pr.sale_price??pr.price??0) + '</b></td><td>' + Number(pr.stock??0) + '</td><td><span class="kz-e-pill ok">Active</span></td></tr>').join('') + '</tbody></table></div>') +
      '</div>';
    }

    if (slTab === 'listings') {
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi6">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👁</span><div><small>Total views</small><b>1,248</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👆</span><div><small>Total clicks</small><b>184</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🛒</span><div><small>Added to cart</small><b>39</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">📦</span><div><small>Total orders</small><b>' + sales.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Revenue</small><b>' + taka(sales.reduce((a,s)=>a+Number(s.total||0),0)) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">%</span><div><small>Conversion</small><b>3.1%</b></div></div>' +
        '</div>' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Market Listings (' + prods.length + ')</b><a href="https://b2b.klynzo.pages.dev" target="_blank" rel="noopener" class="kz-e-btn pri" style="text-decoration:none">Open B2B Market ↗</a></div>' +
        '<div class="kz-sl-cards3">' +
          prods.slice(0, 9).map((pr, i) => '<div class="kz-sl-lcard"><div style="display:flex;justify-content:space-between;align-items:center"><span class="kz-e-pill ok">Active</span><small style="color:#64748b">Fixed price</small></div><b style="font-size:14px">' + esc(pr.name||pr.title) + '</b><div style="font-size:16px;font-weight:850;color:#2563eb">' + taka(pr.sale_price ?? pr.price ?? 0) + '</div><div style="display:flex;justify-content:space-between;font-size:11.5px;color:#64748b;border-top:1px solid #e2e8f0;padding-top:8px"><span>Views <b>' + (42 - i*3) + '</b></span><span>Clicks <b>' + (14 - i) + '</b></span><span>Orders <b>' + Math.max(1, 4 - i) + '</b></span></div></div>').join('') +
        '</div></div>';
    }

    if (slTab === 'messages') {
      const threads = loadMsgs();
      const cur = threads[activeChatIdx] || threads[0];
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Buyer Messages (' + threads.length + ')</b></div>' +
        '<div style="display:grid;grid-template-columns:260px minmax(0,1fr);min-height:380px" class="kz-e-2col">' +
          '<div style="border-right:1px solid #e2e8f0">' +
            threads.map((th, i) => '<button type="button" data-slchat="' + i + '" style="width:100%;text-align:left;padding:12px 14px;border:0;border-bottom:1px solid #f1f5f9;background:' + (i===activeChatIdx?'rgba(37,99,235,.1)':'transparent') + ';cursor:pointer;color:inherit"><div style="display:flex;justify-content:space-between"><b>' + esc(th.buyer) + '</b><small style="color:#64748b">' + esc(th.date) + '</small></div><div style="font-size:11.5px;color:#2563eb;margin-top:2px">📦 ' + esc(th.item) + '</div><div style="font-size:12px;color:#64748b;margin-top:2px">' + esc(th.msgs[th.msgs.length-1]?.text || '') + '</div></button>').join('') +
          '</div>' +
          '<div style="display:flex;flex-direction:column;justify-content:space-between">' +
            '<div style="padding:12px 16px;border-bottom:1px solid #e2e8f0;display:flex;justify-content:space-between;align-items:center"><div><b>' + esc(cur.buyer) + '</b><div style="font-size:11.5px;color:#64748b">Buyer · ' + esc(cur.item) + '</div></div><b style="color:#2563eb">' + taka(cur.price) + '</b></div>' +
            '<div style="padding:14px 16px;display:grid;gap:10px;align-content:start;flex:1">' +
              cur.msgs.map(m => '<div style="justify-self:' + (m.from==='seller'?'end':'start') + ';max-width:75%;padding:9px 13px;border-radius:14px;background:' + (m.from==='seller'?'#2563eb':'rgba(148,163,184,.16)') + ';color:' + (m.from==='seller'?'#fff':'inherit') + ';font-size:13px">' + esc(m.text) + '<div style="font-size:10px;opacity:.7;margin-top:3px">' + esc(m.time) + '</div></div>').join('') +
            '</div>' +
            '<form id="kzSlMsgForm" style="display:flex;gap:8px;padding:10px 14px;border-top:1px solid #e2e8f0"><input name="text" required placeholder="Write a reply…" style="flex:1;height:36px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1"><button type="submit" class="kz-e-btn pri">Send ↗</button></form>' +
          '</div>' +
        '</div></div>';
    }

    if (slTab === 'storefront' || slTab === 'creator') {
      const isCreator = slTab === 'creator';
      return '<div class="kz-sl-pane">' +
        '<div style="height:120px;background:linear-gradient(125deg,#0f172a,#1d4ed8 55%,#059669);display:flex;align-items:flex-end;padding:18px 22px;color:#fff"><b style="font-size:24px;letter-spacing:.06em">KLYNZO B2B STOREFRONT</b></div>' +
        '<div class="kz-sl-bar">' +
          '<div style="display:flex;align-items:center;gap:12px"><div style="width:48px;height:48px;border-radius:14px;background:#2563eb;color:#fff;display:grid;place-items:center;font-weight:900;font-size:20px">K</div><div><b style="font-size:17px">Klynzo</b> <span class="kz-e-pill ok">✓ Verified</span> <span class="kz-e-pill">Active</span><div style="font-size:12.5px;color:#64748b">Klynzo Enterprise Hardware &amp; B2B Wholesale · b2b.klynzo.pages.dev</div></div></div>' +
          '<div style="display:flex;gap:8px;flex-wrap:wrap"><a href="https://b2b.klynzo.pages.dev" target="_blank" rel="noopener" class="kz-e-btn" style="text-decoration:none">↗ View storefront</a><button type="button" class="kz-e-btn pri" data-sltab="listings">+ New listing</button></div>' +
        '</div>' +
        '<div class="kz-sl-kpi4">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🛒</span><div><small>Total listings</small><b>' + prods.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">📦</span><div><small>Orders</small><b>' + sales.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Revenue</small><b>' + taka(sales.reduce((a,s)=>a+Number(s.total||0),0)) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👁</span><div><small>Store views</small><b>1,480</b></div></div>' +
        '</div>' +
        '<div style="display:grid;grid-template-columns:1.35fr .65fr;gap:16px;padding:16px" class="kz-e-2col">' +
          '<div class="kz-e-card"><b>' + (isCreator ? 'Recent orders' : 'Recent listings') + '</b>' +
            (isCreator ? sales.slice(0,5).map(o => '<div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #f1f5f9"><div><b>' + esc(o.customer) + '</b><div style="font-size:11.5px;color:#64748b">' + esc(o.status) + '</div></div><b>' + taka(o.total) + '</b></div>').join('')
              : prods.slice(0,5).map(pr => '<div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #f1f5f9"><div><b>' + esc(pr.name||pr.title) + '</b><div style="font-size:11.5px;color:#64748b">' + esc(pr.category||'General') + '</div></div><div style="text-align:right"><b>' + taka(pr.sale_price??pr.price??0) + '</b><div style="font-size:11px;color:#16a34a">Active</div></div></div>').join('')) +
          '</div>' +
          '<div class="kz-e-card"><b>Profile details</b><div style="font-size:12.5px;display:grid;gap:7px;color:#64748b"><span><b>Domain:</b> b2b.klynzo.pages.dev</span><span><b>Currency:</b> BDT (৳)</span><span><b>Email:</b> support@klynzo.com</span><span><b>Location:</b> Dhaka, Bangladesh</span><span><b>Creator since:</b> 2026</span></div></div>' +
        '</div></div>';
    }

    if (slTab === 'mkt_custs') {
      const filt = custs.filter(c => mktSeg === 'All' || c.group === mktSeg);
      const totRev = custs.reduce((a, c) => a + Number(c.spent || 0), 0);
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi6">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👥</span><div><small>Customers</small><b>' + custs.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">➕</span><div><small>New this month</small><b>2</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🔁</span><div><small>Repeat rate</small><b>65%</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">✨</span><div><small>Avg. lifetime value</small><b>' + taka(custs.length ? Math.round(totRev / custs.length) : 0) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Revenue</small><b>' + taka(totRev) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⏸</span><div><small>Inactive (90d+)</small><b>0</b></div></div>' +
        '</div>' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Market customers (' + filt.length + ')</b><div class="kz-sl-pills">' + ['All','Loyal','Repeat','New'].map(s => '<button type="button" class="kz-sl-pill' + (mktSeg===s?' active':'') + '" data-slmseg="' + s + '">' + s + '</button>').join('') + '</div></div>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Customer</th><th>Segment</th><th>City</th><th>Orders</th><th>Total spent</th></tr></thead><tbody>' +
          filt.map(c => '<tr><td><b>' + esc(c.name) + '</b><div style="font-size:11px;color:#64748b">' + esc(c.email||'—') + '</div></td><td><span class="kz-e-pill ok">' + esc(c.group||'New') + '</span></td><td>' + esc(c.city||'Dhaka') + '</td><td><b>' + Number(c.orders||1) + '</b></td><td><b>' + taka(c.spent||0) + '</b></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (slTab === 'reviews') {
      const revs = loadRevs();
      const avg = revs.length ? (revs.reduce((a, r) => a + r.stars, 0) / revs.length).toFixed(1) : '0.0';
      const repPct = revs.length ? Math.round((revs.filter(r => r.reply).length / revs.length) * 100) : 0;
      const filt = revs.filter(r => revTab === 'All' || (revTab === 'Needs reply' && !r.reply) || (revTab === '4-5 stars' && r.stars >= 4));
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi4">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⭐</span><div><small>Average rating</small><b>' + avg + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💬</span><div><small>Total reviews</small><b>' + revs.length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">↩</span><div><small>Replied</small><b>' + repPct + '%</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">🏆</span><div><small>Verified buyers</small><b>100%</b></div></div>' +
        '</div>' + alert +
        '<div class="kz-sl-bar"><div class="kz-sl-pills">' + ['All','Needs reply','4-5 stars'].map(s => '<button type="button" class="kz-sl-pill' + (revTab===s?' active':'') + '" data-slrevt="' + s + '">' + s + '</button>').join('') + '</div></div>' +
        '<div style="padding:14px;display:grid;gap:12px">' +
          filt.map((r, i) => '<div class="kz-e-card"><div style="display:flex;justify-content:space-between"><b>' + esc(r.prod) + '</b><span style="color:#f59e0b">' + '★'.repeat(r.stars) + '☆'.repeat(5-r.stars) + '</span></div><div style="font-size:12px;color:#64748b">' + esc(r.buyer) + ' · ' + esc(r.order) + ' · ' + esc(r.date) + '</div><p style="margin:4px 0;font-size:13.5px">' + esc(r.text) + '</p>' +
            (r.reply ? '<div style="padding:10px 12px;border-left:3px solid #2563eb;background:rgba(37,99,235,.06);border-radius:8px;font-size:12.5px"><b>Your reply:</b> ' + esc(r.reply) + '</div>'
              : '<form class="kzSlRevForm" data-ridx="' + i + '" style="display:flex;gap:8px"><input name="reply" required placeholder="Write seller reply…" style="flex:1;height:34px;padding:0 10px;border-radius:8px;border:1px solid #cbd5e1"><button type="submit" class="kz-e-btn pri">Reply</button></form>') +
          '</div>').join('') +
        '</div></div>';
    }

    if (slTab === 'banners') {
      const bans = loadBans();
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi4">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👁</span><div><small>Total views</small><b>' + bans.reduce((a,b)=>a+b.views,0) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👥</span><div><small>Unique views</small><b>312</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">👆</span><div><small>Total clicks</small><b>29</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">%</span><div><small>CTR</small><b>6.9%</b></div></div>' +
        '</div>' + alert +
        '<form class="kz-e-form" id="kzSlBanForm" style="margin:12px"><label>Placement<select name="placement"><option>hero</option><option>promo_card</option><option>top_bar</option></select></label><label>Button Label<input name="label" required placeholder="Shop now"></label><button type="submit" class="kz-e-btn pri">+ New banner</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Placement</th><th>Show button</th><th>Button label</th><th>Sort</th><th>Active</th><th>Approval</th><th>Views</th><th>Action</th></tr></thead><tbody>' +
          bans.map((b, i) => '<tr><td><b>' + esc(b.placement) + '</b></td><td>✓</td><td>' + esc(b.label) + '</td><td>' + b.sort + '</td><td>✓</td><td><span class="kz-e-pill ok">' + esc(b.approval) + '</span></td><td>' + b.views + '</td><td><button type="button" class="kz-e-btn del" style="height:26px" data-slbdel="' + i + '">🗑</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    if (slTab === 'flash') {
      const list = loadFlash();
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-kpi4">' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⚡</span><div><small>Live now</small><b>' + list.filter(x=>x.status==='Live').length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">⏱</span><div><small>Scheduled</small><b>' + list.filter(x=>x.status==='Scheduled').length + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">📦</span><div><small>Units sold</small><b>' + list.reduce((a,x)=>a+x.sold,0) + '</b></div></div>' +
          '<div class="kz-sl-k"><span class="kz-sl-kico">💳</span><div><small>Sale revenue</small><b>' + taka(list.reduce((a,x)=>a+x.sold*x.sale,0)) + '</b></div></div>' +
        '</div>' + alert +
        '<form class="kz-e-form" id="kzSlFlsForm" style="margin:12px"><label>Campaign Title<input name="title" required placeholder="Winter Flash Deal"></label><label>Product<input name="item" required placeholder="58mm Thermal Printer"></label><label>Sale Price (৳)<input name="sale" type="number" required value="1990"></label><button type="submit" class="kz-e-btn pri">+ New flash sale</button></form>' +
        '<div class="kz-sl-cards3">' + list.map((f, i) => '<div class="kz-sl-lcard"><div style="display:flex;justify-content:space-between"><b>' + esc(f.title) + '</b><span class="kz-e-pill ok">' + esc(f.status) + '</span></div><div style="font-size:11.5px;color:#64748b">' + esc(f.range) + '</div><div><b>' + esc(f.item) + '</b> · <s style="color:#94a3b8">' + taka(f.orig) + '</s> <b style="color:#16a34a">' + taka(f.sale) + '</b></div><div style="display:flex;justify-content:space-between;font-size:12px"><span>Sold: ' + f.sold + '/' + f.cap + '</span><button type="button" class="kz-e-btn del" style="height:26px" data-slfdel="' + i + '">Delete</button></div></div>').join('') + '</div></div>';
    }

    if (slTab === 'promos') {
      const list = loadPromos();
      return '<div class="kz-sl-pane">' +
        '<div class="kz-sl-bar"><b style="font-size:15px">Promotions (' + list.length + ')</b></div>' + alert +
        '<form class="kz-e-form" id="kzSlPrmForm" style="margin:12px"><label>Coupon Code<input name="code" required placeholder="EID20"></label><label>Discount<input name="discount" required placeholder="20% OFF"></label><label>Min Order (৳)<input name="minOrder" type="number" value="2000"></label><button type="submit" class="kz-e-btn pri">+ New promotion</button></form>' +
        '<div class="kz-sl-tblwrap"><table class="kz-sl-tbl"><thead><tr><th>Code</th><th>Type</th><th>Discount</th><th>Min Order</th><th>Status</th><th>Action</th></tr></thead><tbody>' +
          list.map((pr, i) => '<tr><td><code>' + esc(pr.code) + '</code></td><td>' + esc(pr.type) + '</td><td><b>' + esc(pr.discount) + '</b></td><td>' + taka(pr.minOrder) + '</td><td><span class="kz-e-pill ok">Active</span></td><td><button type="button" class="kz-e-btn del" style="height:26px" data-slpdel="' + i + '">🗑</button></td></tr>').join('') +
        '</tbody></table></div></div>';
    }

    // Sales Settings (IMG_4173)
    const st = loadSlSet();
    const tog = (k, title, sub) => '<div style="display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 14px;border:1px solid #e2e8f0;border-radius:12px"><div><b style="font-size:13.5px;display:block">' + title + '</b><small style="font-size:11.5px;color:#64748b">' + sub + '</small></div><button type="button" class="kz-sl-toggle' + (st[k]?'':' off') + '" data-slset="' + k + '"></button></div>';
    return '<div class="kz-sl-pane">' +
      '<div class="kz-sl-bar"><b style="font-size:16px">Sales settings</b></div>' + alert +
      '<div style="padding:16px;display:grid;gap:16px">' +
        '<div><b style="font-size:13px;color:#64748b;display:block;margin-bottom:10px">Features</b>' +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px" class="kz-e-2col">' +
            tog('usePos', 'Use POS terminal', 'Enable the POS terminal inside Sales Management') +
            tog('useQuotations', 'Use quotations', 'Enable quotations & proforma invoice flow') +
            tog('useReturns', 'Use sales returns', 'Enable RMA, inspection, exchange & refund') +
            tog('allowDiscounts', 'Allow discounts', 'Allow line and cart discounts on sales orders') +
            tog('createFromSales', 'Create products from Sales', 'Let staff add new products straight from Sales') +
            tog('multiDelete', 'Multi delete orders', 'Show checkboxes on sales order list for bulk actions') +
          '</div></div>' +
        '<div><b style="font-size:13px;color:#64748b;display:block;margin-bottom:10px">Approval</b>' +
          tog('approvalChain', 'Sale approval chain', 'Route high-value or discounted sales through configured approvers') +
        '</div>' +
        '<div><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px"><b style="font-size:14.5px">Receipt templates</b><span style="font-size:12px;color:#64748b">Click any template to set as Default POS Receipt</span></div>' +
          '<div class="kz-sl-rcpt-grid">' +
            [['detailed','Detailed','KLYNZO · Dhaka\n58mm Thermal ×1  ৳2,250\nDiscount         -৳100\nTOTAL            ৳2,150'],
             ['minimal','Minimal','KLYNZO\nSO-000123 · 25 Dec\n1× Printer       ৳2,250\nTotal            ৳2,250\nThank you!'],
             ['branded','Branded','[ K ] KLYNZO ERP\nShahjadpur Dhaka 1212\nBIN-004192837\nCashier: Admin · ৳2,250']
            ].map(([tid, nm, txt]) =>
              '<div class="kz-sl-rcpt-tpl' + (st.receiptTpl===tid?' active':'') + '" data-sltpl="' + tid + '">' +
                '<div class="kz-sl-paper" style="white-space:pre-line">' + esc(txt) + '</div>' +
                '<div style="display:flex;justify-content:space-between;align-items:center"><b>' + nm + (st.receiptTpl===tid?' <span style="color:#2563eb;font-size:11.5px">★ Default</span>':'') + '</b><span style="font-size:11.5px;color:#64748b">POS receipt</span></div>' +
              '</div>'
            ).join('') +
          '</div></div>' +
      '</div></div>';
  };

  // Register upgraded 'sales' module (replaces earlier basic 'sales')
  E.register('sales', {
    title: 'Sales Management',
    items: [
      ['analytics',     'Analytics',     IC.chart],
      ['pos',           'POS Terminal',  IC.cart],
      ['online_orders', 'Online Orders', onlineOrdSvg],
      ['orders',        'Sales Orders',  IC.doc],
      ['customers',     'Customers',     IC.users],
      ['listings',      'Online Market', IC.grid],
      ['settings',      'Settings',      IC.tag],
    ],
    render(sub, main) {
      if (sub && sub !== 'invoices') slTab = sub;
      if (sub === 'invoices') slTab = 'orders';
      main.innerHTML = '<div class="kz-sl-shell">' + renderSidebar() + renderBody() + '</div>';
    },
    onClick(e) {
      const tb = e.target.closest('[data-sltab]');
      if (tb) { slTab = tb.dataset.sltab; slMsg = ''; E.setSub(slTab); return true; }
      const rg = e.target.closest('[data-slrange]'); if (rg) { slRange = rg.dataset.slrange; E.rerender(); return true; }
      const ost = e.target.closest('[data-slordst]'); if (ost) { ordSt = ost.dataset.slordst; E.rerender(); return true; }
      const stAct = e.target.closest('[data-slordstact]');
      if (stAct) {
        const parts = String(stAct.dataset.slordstact || '').split(':');
        const rawId = parts[0], dbSt = parts[1], kind = parts[2];
        const lbl = liveOrders.displayLabel(dbSt);
        if (rawId && dbSt) {
          if (kind === 'online') {
            updateOnlineOrder(rawId, { status: dbSt }, 'Order #' + rawId.slice(0, 8).toUpperCase() + ' updated to ' + lbl + '!');
          } else {
            const lblMap = { pending: 'Pending', confirmed: 'Confirmed', processing: 'Processing', shipped: 'Shipping', completed: 'Completed', cancelled: 'Cancelled' };
            liveOrders.updatePosStatus(rawId, lblMap[dbSt] || 'Pending');
            slMsg = 'POS order ' + rawId + ' updated to ' + lbl + '!';
            E.rerender();
          }
        }
        return true;
      }
      const ov = e.target.closest('[data-slordview]');
      if (ov) { const k = String(ov.dataset.slordview); modalOrder = getAllSales().find(x => String(x.rawId || x.id) === k || String(x.id) === k) || null; modalStep = 1; renderOrderModal(); return true; }
      const oc = e.target.closest('[data-slordcour]');
      if (oc) { const k = String(oc.dataset.slordcour); modalOrder = getAllSales().find(x => String(x.rawId || x.id) === k || String(x.id) === k) || null; modalStep = 5; renderOrderModal(); return true; }

      // Live Supabase Online Orders interactions
      const olf = e.target.closest('[data-olfilter]');
      if (olf) { olSt = olf.dataset.olfilter; E.rerender(); return true; }
      const olst = e.target.closest('[data-olstatus]');
      if (olst) {
        const parts = String(olst.dataset.olstatus || '').split(':');
        const id = parts[0], status = parts[1];
        if (id && status) {
          olSelId = id;
          updateOnlineOrder(id, { status }, 'Order #' + id.slice(0, 8).toUpperCase() + ' updated to ' + (OL_META[status]?.lbl || status) + '!');
        }
        return true;
      }
      const olp = e.target.closest('[data-olpay]');
      if (olp) {
        const parts = String(olp.dataset.olpay || '').split(':');
        const id = parts[0], payStatus = parts[1];
        if (id && payStatus) {
          updateOnlineOrder(id, { payment_status: payStatus, paid_at: payStatus === 'paid' ? new Date().toISOString() : null }, 'Payment marked ' + payStatus.toUpperCase() + '!');
        }
        return true;
      }
      const ols = e.target.closest('[data-olsel]');
      if (ols) {
        olSelId = ols.dataset.olsel; slMsg = ''; olErr = ''; E.rerender();
        if (window.innerWidth <= 960) {
          setTimeout(() => document.querySelector('.kz-ol-detail')?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 40);
        }
        return true;
      }
      if (e.target.closest('#kzSlOlRefresh')) { olErr = ''; slMsg = ''; loadOnlineOrders(); return true; }

      // POS interactions (inside Sales Management)
      const pt = e.target.closest('[data-slptab]'); if (pt) { posTabIdx = Number(pt.dataset.slptab); E.rerender(); return true; }
      if (e.target.closest('#kzSlPosNewTab')) { posTabs.push({ name: 'Sale ' + (posTabs.length + 1), customer: 'Walk-in customer', payment: 'Cash', discount: 0, items: [] }); posTabIdx = posTabs.length - 1; E.rerender(); return true; }
      const pc = e.target.closest('[data-slpcat]'); if (pc) { posCat = pc.dataset.slpcat; E.rerender(); return true; }
      const add = e.target.closest('[data-eadd]');
      if (add && slTab === 'pos') {
        const pr = getProducts().find(x => String(x.id) === String(add.dataset.eadd));
        if (pr) {
          const tab = posTabs[posTabIdx];
          const ex = tab.items.find(x => String(x.id) === String(pr.id));
          if (ex) ex.qty++; else tab.items.push({ id: pr.id, name: pr.name || pr.title, price: Number(pr.sale_price ?? pr.price ?? 0), qty: 1 });
          E.rerender();
        }
        return true;
      }
      const qbtn = e.target.closest('[data-slqty]');
      if (qbtn) {
        const [i, d] = qbtn.dataset.slqty.split(':').map(Number);
        const tab = posTabs[posTabIdx];
        if (tab.items[i]) { tab.items[i].qty += d; if (tab.items[i].qty <= 0) tab.items.splice(i, 1); E.rerender(); }
        return true;
      }
      const dbtn = e.target.closest('[data-sldel]');
      if (dbtn) { posTabs[posTabIdx].items.splice(Number(dbtn.dataset.sldel), 1); E.rerender(); return true; }
      if (e.target.closest('#kzSlPosHold')) {
        const tab = posTabs[posTabIdx];
        if (tab.items.length) {
          const held = readJSON(HELD_KEY, []);
          held.unshift({ ...tab, heldAt: new Date().toISOString() });
          saveJSON(HELD_KEY, held);
          posTabs[posTabIdx].items = [];
          slMsg = 'Bill parked in Held Bills!'; E.rerender();
        }
        return true;
      }
      if (e.target.closest('#kzSlPosCharge')) {
        const tab = posTabs[posTabIdx];
        if (!tab.items.length) return true;
        const sub = tab.items.reduce((a, it) => a + it.price * it.qty, 0);
        const tot = Math.max(0, sub - (Number(tab.discount) || 0));
        const pos = readJSON(POS_KEY, []);
        pos.unshift({ id: 'INV-' + String(Date.now()).slice(-6), date: new Date().toISOString(), channel: 'POS', customer: tab.customer, payment: tab.payment, status: 'Completed', discount: Number(tab.discount)||0, total: tot, items: [...tab.items] });
        saveJSON(POS_KEY, pos);
        posTabs[posTabIdx].items = []; posTabs[posTabIdx].discount = 0;
        slMsg = 'POS Sale completed (' + taka(tot) + ') & sent to receipt printer!'; E.rerender(); return true;
      }
      const hr = e.target.closest('[data-slhres]');
      if (hr) {
        const held = readJSON(HELD_KEY, []); const picked = held.splice(Number(hr.dataset.slhres), 1)[0];
        if (picked) { saveJSON(HELD_KEY, held); posTabs[posTabIdx] = { name: picked.name, customer: picked.customer, payment: picked.payment || 'Cash', discount: picked.discount || 0, items: picked.items || [] }; slTab = 'pos'; E.setSub('pos'); }
        return true;
      }
      const hd = e.target.closest('[data-slhdel]');
      if (hd) { const held = readJSON(HELD_KEY, []); held.splice(Number(hd.dataset.slhdel), 1); saveJSON(HELD_KEY, held); E.rerender(); return true; }

      const cst = e.target.closest('[data-slcustst]'); if (cst) { custSt = cst.dataset.slcustst; E.rerender(); return true; }
      const cdel = e.target.closest('[data-slcdel]'); if (cdel) { const l = loadCusts(); l.splice(Number(cdel.dataset.slcdel), 1); saveJSON(CUST_KEY, l); E.rerender(); return true; }
      const gdel = e.target.closest('[data-slgdel]'); if (gdel) { const l = loadGroups(); l.splice(Number(gdel.dataset.slgdel), 1); saveJSON(CGRP_KEY, l); E.rerender(); return true; }
      const pv = e.target.closest('[data-slpv]'); if (pv) { prodView = pv.dataset.slpv; E.rerender(); return true; }
      const mos = e.target.closest('[data-slmos]'); if (mos) { mktOrdSt = mos.dataset.slmos; E.rerender(); return true; }
      const mseg = e.target.closest('[data-slmseg]'); if (mseg) { mktSeg = mseg.dataset.slmseg; E.rerender(); return true; }
      const chat = e.target.closest('[data-slchat]'); if (chat) { activeChatIdx = Number(chat.dataset.slchat); E.rerender(); return true; }
      const revt = e.target.closest('[data-slrevt]'); if (revt) { revTab = revt.dataset.slrevt; E.rerender(); return true; }
      const bdel = e.target.closest('[data-slbdel]'); if (bdel) { const l = loadBans(); l.splice(Number(bdel.dataset.slbdel), 1); saveJSON(BAN_KEY, l); E.rerender(); return true; }
      const fdel = e.target.closest('[data-slfdel]'); if (fdel) { const l = loadFlash(); l.splice(Number(fdel.dataset.slfdel), 1); saveJSON(FLS_KEY, l); E.rerender(); return true; }
      const pdel = e.target.closest('[data-slpdel]'); if (pdel) { const l = loadPromos(); l.splice(Number(pdel.dataset.slpdel), 1); saveJSON(PRM_KEY, l); E.rerender(); return true; }
      const sset = e.target.closest('[data-slset]');
      if (sset) { const s = loadSlSet(); s[sset.dataset.slset] = !s[sset.dataset.slset]; saveJSON(SET_KEY, s); slMsg = 'Sales setting updated!'; E.rerender(); return true; }
      const stpl = e.target.closest('[data-sltpl]');
      if (stpl) { const s = loadSlSet(); s.receiptTpl = stpl.dataset.sltpl; saveJSON(SET_KEY, s); slMsg = 'Default receipt template set to ' + stpl.dataset.sltpl + '!'; E.rerender(); return true; }
    },
    onInput(e) {
      const keepFocus = (id, pos) => setTimeout(() => {
        const el = $(id);
        if (el) { el.focus(); try { const p = typeof pos === 'number' ? pos : el.value.length; el.setSelectionRange(p, p); } catch {} }
      }, 0);
      const caret = e.target.selectionStart;
      if (e.target.id === 'kzEposQ') { posSearch = e.target.value; E.rerender(); keepFocus('kzEposQ', caret); return true; }
      if (e.target.id === 'kzEposDisc') { posTabs[posTabIdx].discount = Number(e.target.value) || 0; E.rerender(); keepFocus('kzEposDisc', caret); return true; }
      if (e.target.id === 'kzSlOnlineQ') { olQ = e.target.value; E.rerender(); keepFocus('kzSlOnlineQ', caret); return true; }
      if (e.target.id === 'kzSlOrdQ') { ordQ = e.target.value; E.rerender(); keepFocus('kzSlOrdQ', caret); return true; }
      if (e.target.id === 'kzSlCustQ') { custQ = e.target.value; E.rerender(); keepFocus('kzSlCustQ', caret); return true; }
      if (e.target.id === 'kzSlProdQ') { prodQ = e.target.value; E.rerender(); keepFocus('kzSlProdQ', caret); return true; }
    },
    onChange(e) {
      if (e.target.id === 'kzSlPosCust') { posTabs[posTabIdx].customer = e.target.value; return true; }
      if (e.target.id === 'kzSlPosPayM') { posTabs[posTabIdx].payment = e.target.value; return true; }
    },
    onSubmit(e, fd) {
      if (e.target.id === 'kzSlOlTrackForm') {
        const oid = e.target.dataset.oid;
        const note = String(fd.get('tracking_note') || '').trim() || null;
        if (oid) updateOnlineOrder(oid, { tracking_note: note }, 'Courier / tracking note saved!');
        return true;
      }
      if (e.target.id === 'kzSlRetForm') {
        const l = readJSON(RET_KEY, []); l.unshift({ inv: fd.get('inv'), customer: fd.get('customer'), reason: fd.get('reason'), amount: Number(fd.get('amount'))||0, date: new Date().toISOString().slice(0,10) }); saveJSON(RET_KEY, l); slMsg = 'Sales return recorded!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzSlCustForm') {
        const l = loadCusts(); l.unshift({ code: 'CLI-2026-' + String(l.length+1).padStart(4,'0'), name: fd.get('name'), phone: fd.get('phone'), group: fd.get('group'), email: '—', city: 'Dhaka', orders: 0, spent: 0, active: true }); saveJSON(CUST_KEY, l); slMsg = 'Customer added!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzSlGrpForm') {
        const l = loadGroups(); l.unshift({ name: fd.get('name'), discount: Number(fd.get('discount'))||0, active: true }); saveJSON(CGRP_KEY, l); slMsg = 'Customer group created!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzSlMsgForm') {
        const l = loadMsgs(); if (l[activeChatIdx]) { l[activeChatIdx].msgs.push({ from: 'seller', text: String(fd.get('text')||'').trim(), time: new Date().toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'}) }); saveJSON(MSG_KEY, l); E.rerender(); } return true;
      }
      if (e.target.classList.contains('kzSlRevForm')) {
        const l = loadRevs(); const idx = Number(e.target.dataset.ridx); if (l[idx]) { l[idx].reply = String(fd.get('reply')||'').trim(); saveJSON(REV_KEY, l); slMsg = 'Reply posted!'; E.rerender(); } return true;
      }
      if (e.target.id === 'kzSlBanForm') {
        const l = loadBans(); l.unshift({ id: 'b'+Date.now(), placement: fd.get('placement'), showBtn: true, label: fd.get('label'), sort: l.length+1, active: true, approval: 'approved', views: 0 }); saveJSON(BAN_KEY, l); slMsg = 'Market banner published!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzSlFlsForm') {
        const l = loadFlash(); l.unshift({ id: 'f'+Date.now(), title: fd.get('title'), status: 'Live', range: 'Active Now', item: fd.get('item'), orig: Math.round((Number(fd.get('sale'))||500)*1.3), sale: Number(fd.get('sale'))||500, sold: 0, cap: 50 }); saveJSON(FLS_KEY, l); slMsg = 'Flash sale launched!'; E.rerender(); return true;
      }
      if (e.target.id === 'kzSlPrmForm') {
        const l = loadPromos(); l.unshift({ code: String(fd.get('code')||'').toUpperCase(), type: 'Coupon', discount: fd.get('discount'), minOrder: Number(fd.get('minOrder'))||0, active: true }); saveJSON(PRM_KEY, l); slMsg = 'Promotion coupon created!'; E.rerender(); return true;
      }
    }
  });
})();
</script>
"""

if 'id="klynzo-erp-sales-v2"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for Sales v2")
    html = html.replace("</body>", sales_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
