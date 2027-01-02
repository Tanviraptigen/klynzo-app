"""Storefront B2B Control Bridge & Wholesale Suite (index.html + app.js):
- Reads live B2B Market Control config published by Klynzo ERP (klynzo-b2b-market-cfg-v1)
- Renders live B2B Announcement Topbar, Hero Banner updates, Maintenance Mode overlay (when toggled in ERP)
- Provides 'B2B Bulk Quote (RFQ)' modal synced to BOTH Supabase public.b2b_rfqs and localStorage
- Upgrades app.js (Web b2b.klynzo.pages.dev, Android APK, Desktop):
  * Keeps all 7 separate B2B Auth / OAuth / PKCE / Boot race fixes intact
  * Ranks newly synced high-selling API products at the top (sold_count DESC, id DESC) and legacy items below
  * Displays Sales Count, Rating, Review Count, MOQ & Verified badges on cards & detail pages
  * Upgrades #/sourcing with All Sourcing / Top Sold / AliExpress / eBay / Beauty & Retail / 1688 filters & Bulk RFQ
  * Adds 4-Tier B2B Wholesale Pricing calculator, Sample Order, Trade Assurance card & Live Customer Reviews on #/p/:id
Strictly Storefront-only. Never injects Business AI into index.html.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

bridge_block = r"""<style id="klynzo-sf-b2b-bridge-style">
#kzB2bAnnBar{
  display:none;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;
  padding:8px 16px;background:linear-gradient(110deg,#064e3b,#0f766e 55%,#1d4ed8);
  color:#ecfdf5;font:700 12.5px/1.3 "Plus Jakarta Sans",Inter,system-ui,sans-serif;
  position:relative;z-index:1200;text-align:center;
}
#kzB2bAnnBar.show{display:flex}
#kzB2bRfqOpen{
  height:28px;padding:0 12px;border-radius:999px;border:1px solid rgba(255,255,255,.32);
  background:rgba(255,255,255,.16);color:#fff;font:800 11.5px/1 inherit;cursor:pointer;
  display:inline-flex;align-items:center;gap:6px;
}
#kzB2bRfqOpen:hover{background:#fff;color:#064e3b}
#kzB2bRfqOpen svg{width:13px;height:13px;flex:none}
#kzB2bMaint{
  position:fixed;inset:0;z-index:2147483000;display:none;place-items:center;padding:24px;
  background:rgba(6,20,16,.94);backdrop-filter:blur(16px);color:#ecfdf5;text-align:center;
  font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;
}
#kzB2bMaint.show{display:grid}
#kzB2bRfqModal{
  position:fixed;inset:0;z-index:2147482500;display:none;place-items:center;padding:16px;
  background:rgba(2,12,9,.64);backdrop-filter:blur(8px);
}
#kzB2bRfqModal.open{display:grid}
.kz-rfqm-card{
  width:min(470px,94vw);padding:20px;border-radius:20px;background:#fff;color:#0f172a;
  box-shadow:0 24px 60px -18px rgba(0,0,0,.45);display:grid;gap:11px;
  font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;max-height:92dvh;overflow-y:auto;
}
.kz-rfqm-card h3{margin:0;font-size:17.5px;font-weight:850;display:flex;align-items:center;gap:8px}
.kz-rfqm-card h3 svg{width:18px;height:18px;color:#0f766e}
.kz-rfqm-card label{display:grid;gap:4px;font-size:12px;font-weight:700;color:#475569}
.kz-rfqm-card input,.kz-rfqm-card textarea{
  padding:9px 11px;border-radius:10px;border:1px solid #cbd5e1;font:600 13px/1.3 inherit;color:#0f172a;background:#fff;box-sizing:border-box;width:100%;
}
.kz-rfqm-acts{display:flex;justify-content:flex-end;gap:8px;margin-top:4px;flex-wrap:wrap}
.kz-rfqm-btn{height:36px;padding:0 14px;border-radius:10px;border:1px solid #cbd5e1;background:#fff;color:#334155;font:700 13px/1 inherit;cursor:pointer}
.kz-rfqm-btn.pri{background:linear-gradient(120deg,#065f46,#0f766e);color:#fff;border-color:transparent}
.kz-rfqm-grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.kz-rfqm-grid2{grid-template-columns:1fr}}

/* B2B Card & Storefront Enhancements */
.kz-card-sales{display:flex;align-items:center;gap:5px;flex-wrap:wrap;margin-top:3px;font-size:11.5px;color:#475569;font-weight:600;line-height:1.2}
.kz-card-sales .kz-st{display:inline-flex;align-items:center;gap:2px;color:#d97706;font-weight:800}
.kz-card-sales .kz-st svg{width:11.5px;height:11.5px;fill:#f59e0b;stroke:#f59e0b}
.kz-card-sold{color:#0f766e;font-weight:750}
.kz-card-b2b{display:flex;align-items:center;gap:5px;flex-wrap:wrap;margin-top:4px}
@media(max-width:600px){.kz-card-b2b{padding-right:34px}}
.kz-moq-pill,.kz-ver-pill{display:inline-flex;align-items:center;gap:3px;padding:2px 6px;border-radius:6px;font-size:10.5px;font-weight:750;line-height:1.2;white-space:nowrap}
.kz-moq-pill{background:rgba(15,118,110,.09);color:#0f766e;border:1px solid rgba(15,118,110,.18)}
.kz-ver-pill{background:rgba(37,99,235,.08);color:#1d4ed8;border:1px solid rgba(37,99,235,.16)}
.kz-ver-pill svg{width:10px;height:10px}
.pic .kz-b2b-badge{position:absolute!important;inset:auto auto 8px 8px!important;top:auto!important;right:auto!important;bottom:8px!important;left:8px!important;width:auto!important;height:auto!important;max-width:calc(100% - 16px);padding:3px 8px!important;border-radius:999px!important;font-size:10px!important;font-weight:800!important;line-height:1.25!important;letter-spacing:.01em;display:inline-flex!important;align-items:center;color:#fff!important;z-index:3;pointer-events:none;box-shadow:0 4px 10px -4px rgba(0,0,0,.35)}
.pic .kz-b2b-badge.top{background:linear-gradient(120deg,#065f46,#0f766e)!important}
.pic .kz-b2b-badge.glb{background:linear-gradient(120deg,#1d4ed8,#0284c7)!important}
.pic .kz-b2b-badge.c1688{background:linear-gradient(120deg,#b45309,#d97706)!important}

/* Sourcing Hub Control Bar */
.kz-src-bar{margin:10px 12px 2px;padding:12px 14px;border-radius:16px;background:linear-gradient(135deg,#072e23,#0f766e 62%,#1e40af);color:#ecfdf5;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.kz-src-bar h3{margin:0;font-size:15.5px;font-weight:800;letter-spacing:-.02em}
.kz-src-bar p{margin:3px 0 0;font-size:12px;opacity:.86}
.kz-src-stats{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.kz-src-stat{padding:5px 10px;border-radius:999px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.22);font-size:11.5px;font-weight:750;white-space:nowrap;display:inline-flex;align-items:center;gap:5px}
.kz-src-stat svg{width:12px;height:12px}
.kz-src-rfqbtn{height:34px;padding:0 13px;border-radius:10px;border:0;background:#fff;color:#064e3b;font:800 12px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.kz-src-rfqbtn:hover{background:#dcfce7}
.kz-src-rfqbtn svg{width:13px;height:13px}

/* Product Detail B2B Wholesale Tiers */
.kz-pd-stats{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:8px;font-size:12.5px}
.kz-pd-stat{display:inline-flex;align-items:center;gap:4px;padding:4px 9px;border-radius:999px;font-weight:750;font-size:11.5px;background:#f1f5f9;color:#0f172a}
.kz-pd-stat svg{width:12.5px;height:12.5px}
.kz-pd-stat.sold{background:rgba(16,185,129,.12);color:#047857}
.kz-pd-stat.star{background:rgba(245,158,11,.13);color:#b45309}
.kz-pd-stat.ver{background:rgba(37,99,235,.1);color:#1d4ed8}

.kz-tiers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:8px}
@media(max-width:560px){.kz-tiers{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kz-tier{border:1.5px solid #e2e8f0;border-radius:12px;padding:10px 8px;background:#f8fafc;cursor:pointer;text-align:left;display:grid;gap:3px;transition:border-color .15s,background .15s,transform .12s;font-family:inherit;color:#0f172a;min-width:0}
.kz-tier:hover{border-color:#0f766e}
.kz-tier.on{border-color:#0f766e;background:rgba(15,118,110,.08);box-shadow:0 0 0 3px rgba(15,118,110,.12)}
.kz-tier small{font-size:11px;color:#64748b;font-weight:700}
.kz-tier b{font-size:15.5px;font-weight:850;color:#064e3b}
.kz-tier em{font-style:normal;font-size:10.5px;font-weight:800;color:#047857}
.kz-bulk-bar{margin-top:10px;padding:11px 12px;border-radius:12px;background:#f1f5f9;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.kz-bulk-sum{font-size:12.5px;color:#334155;font-weight:650}
.kz-bulk-sum b{color:#064e3b;font-size:14px}
.kz-bulk-acts{display:flex;gap:8px;flex-wrap:wrap;width:100%;margin-top:10px}
.kz-b2b-act{flex:1 1 130px;height:38px;padding:0 12px;border-radius:11px;border:1px solid #cbd5e1;background:#fff;color:#0f172a;font:750 12.5px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;white-space:nowrap}
.kz-b2b-act.pri{background:linear-gradient(120deg,#065f46,#0f766e);color:#fff;border-color:transparent}
.kz-b2b-act.rfq{background:#0f172a;color:#fff;border-color:transparent}
.kz-b2b-act svg{width:14px;height:14px;flex:none}

/* Trade Assurance Grid */
.kz-ta-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:8px}
@media(max-width:480px){.kz-ta-grid{grid-template-columns:minmax(0,1fr)}}
.kz-ta-item{display:flex;align-items:flex-start;gap:8px;padding:9px 10px;border-radius:11px;background:#f8fafc;border:1px solid #e2e8f0;font-size:12px;line-height:1.35}
.kz-ta-item svg{width:16px;height:16px;color:#0f766e;flex:none;margin-top:1px}
.kz-ta-item b{display:block;font-size:12px;color:#0f172a}
.kz-ta-item span{color:#64748b;font-size:11.5px}

/* Customer Reviews */
.kz-rev-head{display:grid;grid-template-columns:130px minmax(0,1fr);gap:16px;align-items:center;padding:12px;border-radius:14px;background:#f8fafc;border:1px solid #e2e8f0}
@media(max-width:480px){.kz-rev-head{grid-template-columns:minmax(0,1fr);text-align:center}}
.kz-rev-big b{font-size:34px;font-weight:850;line-height:1;color:#0f172a;display:block}
.kz-rev-big .kz-rev-stars{display:inline-flex;gap:2px;margin:6px 0 3px;color:#f59e0b}
.kz-rev-big .kz-rev-stars svg{width:14px;height:14px;fill:#f59e0b;stroke:#f59e0b}
.kz-rev-big small{display:block;font-size:11.5px;color:#64748b;font-weight:650}
.kz-rev-bars{display:grid;gap:5px}
.kz-rev-bar{display:grid;grid-template-columns:28px minmax(0,1fr) 34px;gap:8px;align-items:center;font-size:11.5px;color:#475569;font-weight:700}
.kz-rev-track{height:7px;border-radius:999px;background:#e2e8f0;overflow:hidden}
.kz-rev-fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#f59e0b,#eab308)}
.kz-rev-list{display:grid;gap:10px;margin-top:12px}
.kz-rev-item{padding:12px;border-radius:13px;background:#fff;border:1px solid #e2e8f0;display:grid;gap:5px}
.kz-rev-top{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.kz-rev-author{font-weight:800;font-size:13px;color:#0f172a;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.kz-rev-co{font-size:11px;font-weight:700;padding:2px 7px;border-radius:6px;background:rgba(15,118,110,.09);color:#0f766e}
.kz-rev-vb{font-size:10.5px;font-weight:750;color:#1d4ed8;display:inline-flex;align-items:center;gap:3px}
.kz-rev-vb svg{width:11px;height:11px}
.kz-rev-date{font-size:11px;color:#94a3b8;font-weight:600}
.kz-rev-st{display:flex;gap:1px}
.kz-rev-st svg{width:12.5px;height:12.5px;fill:#f59e0b;stroke:#f59e0b}
.kz-rev-st svg.off{fill:#cbd5e1;stroke:#cbd5e1}
.kz-rev-body{margin:0;font-size:13px;line-height:1.5;color:#334155}
.kz-rev-form{margin-top:14px;padding:14px;border-radius:14px;background:#f8fafc;border:1px solid #e2e8f0;display:grid;gap:10px}
.kz-rev-form b{font-size:13.5px;color:#0f172a}
.kz-rev-row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media(max-width:500px){.kz-rev-row{grid-template-columns:1fr}}
.kz-rev-form input,.kz-rev-form textarea{padding:9px 11px;border-radius:10px;border:1px solid #cbd5e1;font:600 13px/1.3 inherit;color:#0f172a;background:#fff;box-sizing:border-box;width:100%}
.kz-star-pick{display:flex;align-items:center;gap:4px}
.kz-star-pick button{border:0;background:none;padding:2px;cursor:pointer;display:grid;place-items:center}
.kz-star-pick svg{width:22px;height:22px;fill:#f59e0b;stroke:#f59e0b}
.kz-star-pick svg.off{fill:#e2e8f0;stroke:#94a3b8}
.kz-rev-msg{font-size:12px;font-weight:750;padding:8px 10px;border-radius:9px}
.kz-rev-msg.ok{background:#dcfce7;color:#047857}
.kz-rev-msg.err{background:#fee2e2;color:#b91c1c}

/* Dark Theme Support */
html[data-theme="dark"] .kz-card-sales{color:#cbd5e1}
html[data-theme="dark"] .kz-card-sold{color:#5eead4}
html[data-theme="dark"] .kz-moq-pill{background:rgba(45,212,191,.14);color:#5eead4;border-color:rgba(45,212,191,.28)}
html[data-theme="dark"] .kz-ver-pill{background:rgba(96,165,250,.14);color:#93c5fd;border-color:rgba(96,165,250,.28)}
html[data-theme="dark"] .kz-pd-stat{background:#1e293b;color:#e2e8f0}
html[data-theme="dark"] .kz-pd-stat.sold{background:rgba(16,185,129,.18);color:#6ee7b7}
html[data-theme="dark"] .kz-pd-stat.star{background:rgba(245,158,11,.18);color:#fcd34d}
html[data-theme="dark"] .kz-pd-stat.ver{background:rgba(59,130,246,.2);color:#93c5fd}
html[data-theme="dark"] .kz-tier,html[data-theme="dark"] .kz-ta-item,html[data-theme="dark"] .kz-rev-head,html[data-theme="dark"] .kz-rev-item,html[data-theme="dark"] .kz-rev-form{background:#111c2d;border-color:#24344d;color:#e2e8f0}
html[data-theme="dark"] .kz-tier.on{background:rgba(20,184,166,.16);border-color:#2dd4bf}
html[data-theme="dark"] .kz-tier b,html[data-theme="dark"] .kz-bulk-sum b,html[data-theme="dark"] .kz-ta-item b,html[data-theme="dark"] .kz-rev-big b,html[data-theme="dark"] .kz-rev-author,html[data-theme="dark"] .kz-rev-form b{color:#f1f5f9}
html[data-theme="dark"] .kz-bulk-bar{background:#1e293b}
html[data-theme="dark"] .kz-bulk-sum,html[data-theme="dark"] .kz-rev-body,html[data-theme="dark"] .kz-rev-bar{color:#cbd5e1}
html[data-theme="dark"] .kz-rev-track{background:#24344d}
html[data-theme="dark"] .kz-b2b-act{background:#1e293b;border-color:#334155;color:#f1f5f9}
html[data-theme="dark"] .kz-b2b-act.pri{background:linear-gradient(120deg,#0f766e,#0d9488);border-color:transparent;color:#fff}
html[data-theme="dark"] .kz-b2b-act.rfq{background:#2563eb;border-color:transparent;color:#fff}
html[data-theme="dark"] .kz-rev-form input,html[data-theme="dark"] .kz-rev-form textarea,html[data-theme="dark"] .kz-rfqm-card input,html[data-theme="dark"] .kz-rfqm-card textarea{background:#0f172a;border-color:#334155;color:#f1f5f9}
html[data-theme="dark"] .kz-rfqm-card{background:#0f172a;color:#f1f5f9}
html[data-theme="dark"] .kz-rfqm-card label{color:#cbd5e1}
html[data-theme="dark"] .kz-rfqm-btn{background:#1e293b;border-color:#334155;color:#f1f5f9}
html[data-theme="dark"] .kz-rfqm-btn.pri{background:linear-gradient(120deg,#0f766e,#0d9488);border-color:transparent}
#q::-webkit-search-cancel-button,#q::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
.kz-sw-live>.searchbox{padding-right:98px!important}
.kz-srch-clr{position:absolute;right:64px;top:50%;transform:translateY(-50%);width:26px;height:26px;padding:0;border:0;border-radius:999px;background:rgba(15,23,42,.09);color:var(--ink,#0f172a);font:700 12px/1 inherit;display:grid;place-items:center;cursor:pointer;z-index:2;transition:background .14s}
.kz-srch-clr:hover{background:rgba(15,23,42,.16)}
.kz-srch-clr.hide{display:none!important}
html[data-theme="dark"] .kz-srch-clr{background:rgba(255,255,255,.16);color:#f1f5f9}
html[data-theme="dark"] .kz-srch-clr:hover{background:rgba(255,255,255,.26)}
@media(max-width:419px){
  .kz-sw-live>.searchbox{padding-right:76px!important}
  .kz-srch-clr{right:42px}
}
@media(max-width:460px){
  .top:not(.plain) .toprow{gap:6px!important}
  .top:not(.plain) .lg{width:30px!important;height:30px!important}
  .top:not(.plain) .iconbtn{width:34px!important;height:34px!important}
  .top:not(.plain) .iconbtn.lang{width:auto!important;padding:0 9px!important;font-size:11.5px!important}
  .top:not(.plain) .searchwrap>.searchbox{padding-left:11px!important;gap:6px!important}
}
.kz-srch-meta{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:10px 12px 2px;font-size:12.5px;color:var(--muted,#64748b)}
.kz-srch-meta b{color:var(--ink,#0f172a);font-weight:800}
html[data-theme="dark"] .kz-srch-meta b{color:#f8fafc}
.trust .kz-svg-ico{display:inline-flex!important;align-items:center!important;justify-content:center!important;width:15px!important;height:15px!important;padding:0!important;margin:0!important;border:0!important;background:transparent!important;box-shadow:none!important;border-radius:0!important;vertical-align:0!important;color:var(--accent,#0f5c46)!important}
/* Categories (#/cats) sticky desktop sidebar + independent mobile scroll + crisp card spacing */
.side button .kz-cat-cnt{display:none}
@media(min-width:900px){
  .split{overflow:visible!important;align-items:flex-start!important}
  .side{width:268px!important;position:sticky!important;top:82px;max-height:calc(100dvh - 104px);overflow-y:auto!important;overscroll-behavior:contain;border-radius:16px 0 0 16px}
  .side button .kz-cat-cnt{display:inline-flex;align-items:center;justify-content:center;margin-left:auto;padding:2px 7px;border-radius:999px;background:rgba(15,23,42,.06);color:var(--muted,#64748b);font-size:11px;font-weight:700;font-variant-numeric:tabular-nums;flex:none}
  .side button.on .kz-cat-cnt{background:rgba(15,92,70,.12);color:var(--accent,#0f5c46)}
  html[data-theme="dark"] .side button .kz-cat-cnt{background:rgba(255,255,255,.10);color:#94a3b8}
  html[data-theme="dark"] .side button.on .kz-cat-cnt{background:rgba(52,211,153,.18);color:#6ee7b7}
  .split .main{min-width:0;flex:1;padding:18px 20px 36px!important}
  .split .main .sortbar{margin:0 0 12px!important;padding:2px 0 8px!important}
}
@media(max-width:899px){
  .page.kz-cats-page{padding:0!important;overflow:hidden!important}
  .kz-cats-page .split{height:calc(100dvh - 58px)!important;min-height:0!important;overflow:hidden!important;margin:0!important;border-radius:0!important}
  .kz-cats-page .side{width:92px!important;height:100%!important;overflow-y:auto!important;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;padding:8px 5px 128px!important}
  .kz-cats-page .side button{padding:9px 3px!important;font-size:10.5px!important;gap:4px!important}
  .kz-cats-page .split .main{min-width:0;flex:1;height:100%!important;overflow-y:auto!important;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;padding:10px 8px 138px!important}
  .kz-cats-page .split .main .grid{gap:8px!important;grid-template-columns:repeat(2,minmax(0,1fr))!important}
  .kz-cats-page .split .main .sortbar{margin:0 0 8px!important;padding:2px 0 6px!important;gap:5px!important}
  .kz-cats-page .split .main .sortbar button{padding:5px 10px!important;font-size:11px!important}
  .kz-cats-page .split .main .card .cb{padding:7px 7px 10px!important}
  .kz-cats-page .split .main .card .n{font-size:12px!important;line-height:1.3!important;height:auto!important;min-height:0!important;max-height:2.6em!important;overflow:hidden!important;display:-webkit-box!important;-webkit-line-clamp:2!important;-webkit-box-orient:vertical!important}
  .kz-cats-page .split .main .card .price{font-size:13.5px!important}
  .kz-cats-page .split .main .card .kz-card-sales{font-size:10.5px!important;flex-wrap:wrap}
  .kz-cats-page .split .main .card .kz-card-b2b{padding-right:34px!important;gap:3px!important;margin-top:4px!important}
  .kz-cats-page .split .main .card .kz-moq-pill,.kz-cats-page .split .main .card .kz-ver-pill{font-size:9.5px!important;padding:2px 5px!important}
  .kz-cats-page .split .main .card .qa{width:28px!important;height:28px!important;right:6px!important;bottom:6px!important;font-size:15px!important}
}
</style>
<script id="klynzo-sf-b2b-bridge">
(() => {
  if (location.protocol.startsWith('http') && location.pathname === '/b2b.html') {
    try { history.replaceState(null, '', '/b2b' + location.search + location.hash); } catch (e) {}
  }
  if (document.getElementById('kzB2bAnnBar')) return;
  const CFG_KEY = 'klynzo-b2b-market-cfg-v1';
  const RFQ_KEY = 'klynzo-b2b-rfqs-v1';
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const icoBrief = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 13h20"/></svg>';

  // Cross-subdomain live config handoff from erp.klynzo.pages.dev (#kzcfg=<base64>)
  try {
    const m = location.hash.match(/kzcfg=([A-Za-z0-9+/=_-]+)/);
    if (m && m[1]) {
      const parsed = JSON.parse(decodeURIComponent(escape(atob(m[1]))));
      if (parsed && typeof parsed === 'object') {
        saveJSON(CFG_KEY, parsed);
        history.replaceState(null, '', location.pathname + location.search);
      }
    }
  } catch (e) {}

  const erpHref = (location.hostname === '127.0.0.1') ? '/erp' : 'https://erp.klynzo.pages.dev';

  const bar = document.createElement('div');
  bar.id = 'kzB2bAnnBar';
  bar.innerHTML = '<span id="kzB2bAnnTxt"></span><button type="button" id="kzB2bRfqOpen">' + icoBrief + ' Request B2B Bulk Quote</button>';
  document.body.insertBefore(bar, document.body.firstChild);

  const maint = document.createElement('div');
  maint.id = 'kzB2bMaint';
  maint.innerHTML = '<div style="max-width:440px;display:grid;gap:12px;justify-items:center"><div style="width:58px;height:58px;border-radius:18px;background:rgba(16,185,129,.16);color:#34d399;display:grid;place-items:center">' + icoBrief + '</div><h2 style="margin:0;font-size:24px">Klynzo Market Maintenance</h2><p style="margin:0;opacity:.8;font-size:14px">Storefront is temporarily paused from Klynzo ERP Control Center. We will be back shortly.</p><div><a href="' + erpHref + '" style="display:inline-flex;align-items:center;height:38px;padding:0 16px;border-radius:10px;background:#10b981;color:#022c22;font-weight:800;text-decoration:none">Open Klynzo ERP</a></div></div>';
  document.body.appendChild(maint);

  const modal = document.createElement('div');
  modal.id = 'kzB2bRfqModal';
  modal.innerHTML =
    '<form class="kz-rfqm-card" id="kzSfRfqForm">' +
      '<div style="display:flex;justify-content:space-between;align-items:center"><h3>' + icoBrief + ' Request B2B Bulk Quote</h3><button type="button" id="kzSfRfqClose" style="border:0;background:none;font-size:22px;cursor:pointer;color:#64748b">×</button></div>' +
      '<div id="kzSfRfqMsg" style="display:none;padding:9px 11px;border-radius:10px;background:#dcfce7;color:#15803d;font-size:12.5px;font-weight:750"></div>' +
      '<input type="hidden" name="productId" value="">' +
      '<div class="kz-rfqm-grid2">' +
        '<label>Your Name<input name="buyerName" required placeholder="e.g. Tanvir Ahmed"></label>' +
        '<label>Company / Shop Name<input name="buyer" required placeholder="e.g. Dhaka Retail Mart"></label>' +
      '</div>' +
      '<label>Phone / WhatsApp<input name="phone" required placeholder="017xxxxxxxx"></label>' +
      '<label>Product Name<input name="item" required placeholder="e.g. HTC NE79 Earbuds / Smart Watch"></label>' +
      '<div class="kz-rfqm-grid2">' +
        '<label>Bulk Qty (pcs)<input name="qty" type="number" min="1" value="25" required></label>' +
        '<label>Target Unit Price (৳)<input name="targetPrice" type="number" min="1" value="1500" required></label>' +
      '</div>' +
      '<label>Delivery / Notes<textarea name="note" rows="2" placeholder="Location, sizes, preferred delivery date…"></textarea></label>' +
      '<div class="kz-rfqm-acts"><button type="button" class="kz-rfqm-btn" id="kzSfRfqCancel">Cancel</button><button type="submit" class="kz-rfqm-btn pri" id="kzSfRfqSubmit">Send to Klynzo B2B Desk</button></div>' +
    '</form>';
  document.body.appendChild(modal);

  window.__kzOpenRfq = (opts = {}) => {
    const f = document.getElementById('kzSfRfqForm');
    const msg = document.getElementById('kzSfRfqMsg');
    if (msg) { msg.style.display = 'none'; msg.textContent = ''; }
    if (f) {
      const setF = (n, v) => { const el = f.querySelector('[name="' + n + '"]'); if (el && v != null) el.value = String(v); };
      setF('productId', opts.productId);
      setF('item', opts.item);
      setF('qty', opts.qty);
      if (opts.targetPrice != null && opts.targetPrice !== '') setF('targetPrice', Math.round(Number(opts.targetPrice) || 1));
      setF('note', opts.note);
    }
    modal.classList.add('open');
  };

  const applyB2bConfig = () => {
    const cfg = readJSON(CFG_KEY, null);
    if (!cfg) return;
    const txt = document.getElementById('kzB2bAnnTxt');
    const rbtn = document.getElementById('kzB2bRfqOpen');
    if (txt) txt.textContent = (cfg.announceText || 'B2B Wholesale Active · Bulk Tier Discounts up to 25%').replace(/🏢/g, '').trim();
    if (rbtn) rbtn.style.display = cfg.rfqBtnOn === false ? 'none' : '';
    bar.classList.toggle('show', !!cfg.announceOn);
    maint.classList.toggle('show', cfg.mode === 'maintenance');

    if (cfg.heroTitle) {
      const h = document.querySelector('.hero h1, .hero h2, .flash-hero h1, .banner h1, .banner h2');
      if (h) h.textContent = cfg.heroTitle;
    }
    if (cfg.heroSub) {
      const sp = document.querySelector('.hero p, .flash-hero p, .banner p');
      if (sp) sp.textContent = cfg.heroSub;
    }
  };

  document.getElementById('kzB2bRfqOpen')?.addEventListener('click', () => window.__kzOpenRfq({}));
  ['kzSfRfqClose', 'kzSfRfqCancel'].forEach(id => document.getElementById(id)?.addEventListener('click', () => modal.classList.remove('open')));
  modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });
  document.getElementById('kzSfRfqForm')?.addEventListener('submit', async e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const submitBtn = document.getElementById('kzSfRfqSubmit');
    const msg = document.getElementById('kzSfRfqMsg');
    const list = readJSON(RFQ_KEY, []);
    const code = 'RFQ-' + String(Date.now()).slice(-6);
    const buyerName = String(fd.get('buyerName') || '').trim();
    const company = String(fd.get('buyer') || '').trim();
    const phone = String(fd.get('phone') || '').trim();
    const item = String(fd.get('item') || '').trim();
    const qty = Math.max(1, Number(fd.get('qty') || 10));
    const targetPrice = Math.max(1, Number(fd.get('targetPrice') || 0));
    const note = String(fd.get('note') || '').trim();
    const pidRaw = String(fd.get('productId') || '').trim();
    const productId = /^\d+$/.test(pidRaw) ? Number(pidRaw) : null;

    if (submitBtn) { submitBtn.disabled = true; submitBtn.textContent = 'Sending…'; }
    list.unshift({
      id: code,
      buyer: company || buyerName,
      phone,
      item,
      qty,
      targetPrice,
      offerPrice: targetPrice,
      status: 'Open',
      date: new Date().toISOString().slice(0, 10),
      note: (buyerName ? buyerName + ' · ' : '') + note,
    });
    saveJSON(RFQ_KEY, list);

    let cloudOk = false;
    const sb = window.__kzB2bClient;
    if (sb) {
      try {
        const { error } = await sb.from('b2b_rfqs').insert({
          rfq_code: code,
          product_id: productId,
          product_name: item,
          buyer_name: buyerName || company,
          company_name: company || null,
          phone,
          quantity: qty,
          target_price: targetPrice,
          note: note || null,
          status: 'Open',
        });
        if (!error) cloudOk = true;
      } catch (err) {}
    }

    if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = 'Send to Klynzo B2B Desk'; }
    if (msg) {
      msg.style.display = 'block';
      msg.textContent = 'Quote Request ' + code + (cloudOk ? ' synced live to Klynzo ERP B2B Desk!' : ' saved to Klynzo B2B Desk!');
    }
    e.target.reset();
    setTimeout(() => modal.classList.remove('open'), 1500);
  });

  window.addEventListener('storage', ev => { if (ev.key === CFG_KEY) applyB2bConfig(); });
  applyB2bConfig();
  setTimeout(applyB2bConfig, 600);

  const syncFromSupabase = async () => {
    const sb = window.__kzB2bClient;
    if (!sb) return;
    try {
      const { data } = await sb.from('klynzo_erp_config').select('value').eq('key', 'b2b_market_cfg').maybeSingle();
      if (data && data.value && typeof data.value === 'object') {
        saveJSON(CFG_KEY, data.value);
        applyB2bConfig();
      }
    } catch (e) {}
  };

  const logB2bLogin = async (session) => {
    const sb = window.__kzB2bClient;
    if (!sb || !session || !session.user) return;
    const gk = 'kz-b2b-logged-' + session.user.id + '-' + (session.access_token || '').slice(-12);
    if (sessionStorage.getItem(gk)) return;
    sessionStorage.setItem(gk, '1');
    const provider = session.user.app_metadata?.provider
      || (Array.isArray(session.user.identities) && session.user.identities[0]?.provider)
      || 'email';
    try {
      await sb.rpc('record_portal_login', {
        p_portal_type: 'b2b',
        p_provider: String(provider),
        p_origin_host: location.host || 'b2b.klynzo.pages.dev',
        p_user_agent: navigator.userAgent || '',
      });
    } catch (e) {}
  };

  const enhanceB2bLoginCard = () => {
    const gbtn = document.querySelector('[data-act="google"]');
    if (!gbtn) return;
    const box = gbtn.closest('.sec') || gbtn.closest('form, section');
    if (!box || box.dataset.kzB2bCardDone === '1' || document.getElementById('kzB2bSepLoginNote')) return;
    box.dataset.kzB2bCardDone = '1';
    const badge = document.createElement('div');
    badge.id = 'kzB2bSepLoginNote';
    badge.style.cssText = 'display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.28);color:#047857;font:800 11px/1 "Plus Jakarta Sans",system-ui,sans-serif;letter-spacing:.05em;margin-bottom:10px';
    badge.textContent = 'B2B MARKET LOGIN · SEPARATE FROM ERP';
    box.insertBefore(badge, box.firstChild);

    const foot = document.createElement('div');
    foot.style.cssText = 'margin-top:12px;padding-top:10px;border-top:1px solid rgba(148,163,184,.25);display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;font-size:12px;color:#64748b';
    foot.innerHTML = '<span>ERP / Seller ওয়ার্কস্পেস লগইন আলাদা:</span><a href="' + erpHref + '" target="_blank" rel="noopener" style="color:#2563eb;font-weight:800;text-decoration:none">ERP Login (Google) ↗</a>';
    box.appendChild(foot);
  };

  const hookB2bSb = () => {
    const sb = window.__kzB2bClient;
    if (!sb) { setTimeout(hookB2bSb, 350); return; }
    syncFromSupabase();
    sb.auth.onAuthStateChange((ev, session) => {
      if (session && (ev === 'SIGNED_IN' || ev === 'INITIAL_SESSION')) logB2bLogin(session);
    });
    sb.auth.getSession().then(({ data }) => { if (data?.session) logB2bLogin(data.session); });
  };
  const rewriteCrossLinks = () => {
    if (location.hostname === '127.0.0.1') return;
    document.querySelectorAll('a[href]').forEach(a => {
      const h = (a.getAttribute('href') || '').trim();
      if (/^(?:\.?\/)?(?:seller\.html|erp\.html|erp)$/.test(h)) {
        a.setAttribute('href', 'https://erp.klynzo.pages.dev');
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
      } else if (/^(?:\.?\/)?(?:downloads\.html|downloads)$/.test(h)) {
        a.setAttribute('href', 'https://klynzo.pages.dev/downloads');
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
      }
    });
  };

  let mutRaf = 0;
  const scheduleDomEnhance = () => {
    if (mutRaf) return;
    mutRaf = requestAnimationFrame(() => {
      mutRaf = 0;
      enhanceB2bLoginCard();
      rewriteCrossLinks();
    });
  };

  hookB2bSb();
  enhanceB2bLoginCard();
  rewriteCrossLinks();
  new MutationObserver(scheduleDomEnhance).observe(document.documentElement, { childList: true, subtree: true });
})();
</script>
"""

if 'id="klynzo-sf-b2b-bridge"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for Storefront B2B Bridge")
    html = html.replace("</body>", bridge_block + "</body>", 1)
p.write_text(html, encoding="utf-8")

# Patch sibling app.js: keep ALL auth/OAuth/PKCE/boot fixes + add B2B ranking, sold_count, tiers, sourcing hub & live reviews
app_js = p.parent / "app.js"
if app_js.exists():
    js = app_js.read_text(encoding="utf-8")

    def must_replace(old, new, label, guard=None):
        global js
        if guard and guard in js:
            return
        if old not in js:
            raise SystemExit(f"Could not find B2B app.js anchor: {label}")
        js = js.replace(old, new, 1)

    # 1. Isolate Supabase auth client storageKey + expose window.__kzB2bClient
    must_replace(
        'const sb=window.supabase.createClient(SUPABASE_URL,SUPABASE_KEY,{auth:{flowType:"pkce",detectSessionInUrl:false,persistSession:true,autoRefreshToken:true}});',
        'const sb=window.supabase.createClient(SUPABASE_URL,SUPABASE_KEY,{auth:{storageKey:"klynzo-b2b-auth-v1",flowType:"pkce",detectSessionInUrl:false,persistSession:true,autoRefreshToken:true}});window.__kzB2bClient=sb;',
        'createClient init',
        'window.__kzB2bClient=sb;',
    )

    # 1b. Set official Klynzo About/Contact email (t.Klynzo@gmail.com) as a clickable mailto link
    must_replace(
        'phone:"",email:"",address:""}',
        'phone:"",email:"t.Klynzo@gmail.com",address:""}',
        'BRAND.email',
        'email:"t.Klynzo@gmail.com"',
    )
    must_replace(
        'if(BRAND.email)c.push(`<div class="kv"><span>ইমেইল</span><b>${esc(BRAND.email)}</b></div>`);',
        'if(BRAND.email)c.push(`<div class="kv"><span>ইমেইল</span><b><a href="mailto:${esc(BRAND.email)}" style="color:var(--acc,#00a859);text-decoration:none">${esc(BRAND.email)}</a></b></div>`);',
        'pAbout email link',
        'href="mailto:${esc(BRAND.email)}"',
    )

    # 2. Never show login form to an already-logged-in user
    must_replace(
        'case"login":html=pLogin();break;',
        'case"login":if(S.user){const dest=S.pendingCheckout?"#/checkout":"#/me";S.pendingCheckout=false;history.replaceState(null,"",location.pathname+dest);html=dest==="#/checkout"?pCheckout():pMe();}else html=pLogin();break;',
        'case"login"',
        'if(S.user){const dest=S.pendingCheckout?"#/checkout":"#/me";',
    )

    # 3. Reset error color & clean loading state inside submitAuth()
    must_replace(
        'async function submitAuth(){\n'
        ' const d=Object.fromEntries(new FormData($("#af"))),err=$("#aerr"),btn=$("#asub"),su=S.authMode==="signup";\n'
        ' const email=(d.email||"").trim().toLowerCase();if(!email||!d.password){err.textContent="ইমেইল ও পাসওয়ার্ড দিন।";return}\n'
        ' if(su&&!(d.name||"").trim()){err.textContent="আপনার নাম লিখুন।";return}\n'
        ' btn.disabled=true;err.textContent="";\n'
        ' try{\n'
        '  const r=su?await sb.auth.signUp({email,password:d.password,options:{data:{full_name:d.name.trim()}}}):await sb.auth.signInWithPassword({email,password:d.password});\n'
        '  if(r.error){err.textContent=authMsg(r.error);return}\n'
        '  if(su&&!r.data.session){err.style.color="var(--ok)";err.textContent="ইমেইলে পাঠানো link চাপলে অ্যাকাউন্ট চালু হবে।";return}\n'
        ' }catch(e){err.textContent=authMsg(e)}finally{btn.disabled=false}\n'
        '}',
        'async function submitAuth(){\n'
        ' const form=$("#af");if(!form)return;\n'
        ' const d=Object.fromEntries(new FormData(form)),err=$("#aerr"),btn=$("#asub"),su=S.authMode==="signup";\n'
        ' if(!err||!btn||btn.disabled)return;\n'
        ' err.style.color="";\n'
        ' const email=(d.email||"").trim().toLowerCase();if(!email||!d.password){err.textContent="ইমেইল ও পাসওয়ার্ড দিন।";return}\n'
        ' if(su&&!(d.name||"").trim()){err.textContent="আপনার নাম লিখুন।";return}\n'
        ' const prevTxt=btn.textContent;btn.disabled=true;btn.textContent="অপেক্ষা করুন…";err.textContent="";\n'
        ' try{\n'
        '  const r=su?await sb.auth.signUp({email,password:d.password,options:{data:{full_name:d.name.trim()}}}):await sb.auth.signInWithPassword({email,password:d.password});\n'
        '  if(r.error){err.textContent=authMsg(r.error);return}\n'
        '  if(su&&!r.data.session){err.style.color="var(--ok)";err.textContent="ইমেইলে পাঠানো link চাপলে অ্যাকাউন্ট চালু হবে।";return}\n'
        ' }catch(e){err.textContent=authMsg(e)}finally{if(document.body.contains(btn)){btn.disabled=false;btn.textContent=prevTxt}}\n'
        '}',
        'submitAuth()',
        'err.style.color="";',
    )

    # 4. Guard googleLogin() against PKCE double-clicks + Native Android Gmail ID Picker + select_account + in-app Custom Tab return
    must_replace(
        'async function googleLogin(){\n'
        ' try{\n'
        '  const redirectTo=native?APP_SCHEME+"://auth":location.origin;\n'
        '  const {data,error}=await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo,skipBrowserRedirect:native}});\n'
        '  if(error)throw error;if(native&&data?.url)await openExternal(data.url);\n'
        ' }catch(e){const el=$("#aerr");if(el)el.textContent=authMsg(e)}\n'
        '}',
        'const KZ_GOOGLE_CID="806556608816-4rjjkn76rl0rmltqkf0udicc1ba8upk7.apps.googleusercontent.com";\n'
        'let _kzGoogleBusy=false;\n'
        'const _kzUsedCodes=new Set();\n'
        'function _kzResetGoogleBtn(){_kzGoogleBusy=false;const gb=$("[data-act=\\"google\\"]");if(gb){gb.disabled=false;gb.dataset.kzBusy="";if(gb.dataset.kzLabel)gb.lastChild&&(gb.lastChild.textContent=gb.dataset.kzLabel)}}\n'
        'window.addEventListener("pageshow",_kzResetGoogleBtn);\n'
        'const kzTryNativeGoogle=()=>new Promise(res=>{\n'
        ' const br=window.KlynzoAndroidNative;\n'
        ' if(!br||typeof br.signInWithGoogleNative!=="function")return res({ok:false,fallback:true});\n'
        ' let done=false;const fin=v=>{if(done)return;done=true;clearTimeout(tm);try{delete window.__kzNativeGoogleResult}catch{}res(v||{ok:false,fallback:true});};\n'
        ' const tm=setTimeout(()=>fin({ok:false,fallback:true}),45000);\n'
        ' window.__kzNativeGoogleResult=p=>{try{fin(typeof p==="string"?JSON.parse(p):p)}catch{fin({ok:false,fallback:true})}};\n'
        ' try{br.signInWithGoogleNative(KZ_GOOGLE_CID)}catch{fin({ok:false,fallback:true})}\n'
        '});\n'
        'async function googleLogin(){\n'
        ' if(_kzGoogleBusy)return;\n'
        ' _kzGoogleBusy=true;\n'
        ' const gb=$("[data-act=\\"google\\"]");\n'
        ' if(gb){gb.disabled=true;gb.dataset.kzBusy="1";if(!gb.dataset.kzLabel)gb.dataset.kzLabel=gb.lastChild?.textContent||"Google দিয়ে চালিয়ে যান";if(gb.lastChild)gb.lastChild.textContent="Gmail বাছাই খুলছে…"}\n'
        ' const isApp=!!(native||window.KlynzoAndroidNative||location.protocol==="capacitor:");\n'
        ' try{\n'
        '  if(isApp){\n'
        '   const nr=await kzTryNativeGoogle();\n'
        '   if(nr?.cancelled){_kzResetGoogleBtn();return;}\n'
        '   if(nr?.ok&&nr.idToken){\n'
        '    if(gb&&gb.lastChild)gb.lastChild.textContent="লগইন হচ্ছে…";\n'
        '    const {error}=await sb.auth.signInWithIdToken({provider:"google",token:nr.idToken});\n'
        '    if(!error){_kzResetGoogleBtn();toast("লগইন সফল হয়েছে ✓");return;}\n'
        '   }\n'
        '   if(gb&&gb.lastChild)gb.lastChild.textContent="Google-এ সংযুক্ত হচ্ছে…";\n'
        '  }\n'
        '  const redirectTo=isApp?(APP_SCHEME+"://auth"):(location.origin+"/");\n'
        '  const {data,error}=await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo,skipBrowserRedirect:isApp,queryParams:{prompt:"select_account"}}});\n'
        '  if(error)throw error;\n'
        '  if(isApp&&data?.url){\n'
        '   const b=plug("Browser");\n'
        '   if(b&&typeof b.open==="function"){await b.open({url:data.url,presentationStyle:"popover"});}\n'
        '   else{await openExternal(data.url);}\n'
        '  }\n'
        ' }catch(e){_kzResetGoogleBtn();const el=$("#aerr");if(el){el.style.color="";el.textContent=authMsg(e)}}\n'
        '}',
        'googleLogin()',
        'kzTryNativeGoogle',
    )

    # 5. Deduplicate Android handleDeepLink code exchange + expose backup hook for MainActivity.onNewIntent
    must_replace(
        'async function handleDeepLink(url){\n'
        ' if(!url||!url.startsWith(APP_SCHEME+"://"))return;\n'
        ' try{plug("Browser")?.close()}catch{}\n'
        ' try{const u=new URL(url.replace(APP_SCHEME+"://","https://x/")),code=u.searchParams.get("code");if(code){const {error}=await sb.auth.exchangeCodeForSession(code);if(error)throw error;toast("লগইন সফল হয়েছে ✓")}}catch(e){toast("লগইন সম্পন্ন করা যায়নি")}\n'
        '}',
        'async function handleDeepLink(url){\n'
        ' const s=String(url||"");\n'
        ' if(!s||(!s.startsWith(APP_SCHEME+"://")&&!s.startsWith("klynzo://")))return;\n'
        ' try{plug("Browser")?.close()}catch{}\n'
        ' try{\n'
        '  const u=new URL(s.replace(APP_SCHEME+"://","https://x/").replace("klynzo://","https://x/"));\n'
        '  const errD=u.searchParams.get("error_description")||u.searchParams.get("error");\n'
        '  if(errD){_kzResetGoogleBtn();toast("Google লগইন ব্যর্থ: "+errD);return;}\n'
        '  const code=u.searchParams.get("code");\n'
        '  if(code&&!_kzUsedCodes.has(code)){\n'
        '   _kzUsedCodes.add(code);\n'
        '   const {error}=await sb.auth.exchangeCodeForSession(code);\n'
        '   if(error)throw error;\n'
        '   _kzResetGoogleBtn();\n'
        '   toast("লগইন সফল হয়েছে ✓");\n'
        '  }\n'
        ' }catch(e){_kzResetGoogleBtn();toast("লগইন সম্পন্ন করা যায়নি")}\n'
        '}\n'
        'window.__kzHandleB2bDeepLink=handleDeepLink;',
        'handleDeepLink()',
        'window.__kzHandleB2bDeepLink=handleDeepLink;',
    )

    # 6. Fix handleWebOAuthReturn()
    must_replace(
        'async function handleWebOAuthReturn(){\n'
        ' if(native)return;\n'
        ' try{\n'
        '  const q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.replace(/^#\\/?/,"").replace(/^[^?]*\\?/,""));\n'
        '  const code=q.get("code"),errD=q.get("error_description")||h.get("error_description")||q.get("error");\n'
        '  if(!code&&!errD)return;\n'
        '  const clean=()=>history.replaceState(null,"",location.pathname+(location.hash&&!/access_token|error/.test(location.hash)?location.hash:"#/login"));\n'
        '  if(code){\n'
        '   const {error}=await sb.auth.exchangeCodeForSession(code);\n'
        '   clean();\n'
        '   if(error)throw error;\n'
        '   toast("লগইন সফল হয়েছে ✓");\n'
        '  }else{clean();toast("Google লগইন ব্যর্থ: "+errD)}\n'
        ' }catch(e){console.error("OAuth exchange failed",e);toast("লগইন সম্পন্ন করা যায়নি: "+(e.message||e))}\n'
        '}',
        'async function handleWebOAuthReturn(){\n'
        ' if(native)return;\n'
        ' try{\n'
        '  const q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.replace(/^#\\/?/,"").replace(/^[^?]*\\?/,""));\n'
        '  const code=q.get("code"),errD=q.get("error_description")||h.get("error_description")||q.get("error")||h.get("error");\n'
        '  if(!code&&!errD)return;\n'
        '  const root=$("#app");\n'
        '  if(code){\n'
        '   if(_kzUsedCodes.has(code))return;\n'
        '   _kzUsedCodes.add(code);\n'
        '   if(root)root.innerHTML=\'<div style="min-height:70dvh;display:grid;place-items:center;padding:24px;text-align:center"><div><strong style="font-size:16px">Google দিয়ে লগইন যাচাই হচ্ছে…</strong><p style="color:var(--muted,#64748b);font-size:13px;margin:6px 0 0">অনুগ্রহ করে এক মুহূর্ত অপেক্ষা করুন</p></div></div>\';\n'
        '   const {error}=await sb.auth.exchangeCodeForSession(code);\n'
        '   if(error){history.replaceState(null,"",location.pathname+"#/login");throw error;}\n'
        '   const dest=S.pendingCheckout?"#/checkout":"#/me";S.pendingCheckout=false;\n'
        '   history.replaceState(null,"",location.pathname+dest);\n'
        '   toast("লগইন সফল হয়েছে ✓");\n'
        '  }else{\n'
        '   history.replaceState(null,"",location.pathname+"#/login");\n'
        '   _kzResetGoogleBtn();\n'
        '   toast("Google লগইন ব্যর্থ: "+errD);\n'
        '  }\n'
        ' }catch(e){console.error("OAuth exchange failed",e);_kzResetGoogleBtn();history.replaceState(null,"",location.pathname+"#/login");toast("লগইন সম্পন্ন করা যায়নি: "+(e.message||e))}\n'
        '}',
        'handleWebOAuthReturn()',
        'Google দিয়ে লগইন যাচাই হচ্ছে…',
    )

    # 7. Gate onAuthStateChange routing until booted=true
    must_replace(
        'async function boot(){\n'
        ' const th=ls.get("kz.theme",null);if(th)document.documentElement.dataset.theme=th;\n'
        ' sb.auth.onAuthStateChange((_ev,session)=>{\n'
        '  const was=S.user?.id;S.user=session?.user||null;\n'
        '  if(S.user&&!was){S.ordersCache=null;if(location.hash==="#/login"||location.hash==="#/checkout"){history.replaceState(null,"",S.pendingCheckout||location.hash==="#/checkout"?"#/checkout":"#/me");S.pendingCheckout=false;route()}else if(S.pendingCheckout){S.pendingCheckout=false;go("#/checkout")}else route(true)}\n'
        '  else if(!S.user&&was)route(true);\n'
        ' });\n'
        ' await handleWebOAuthReturn();\n'
        ' await refreshUser();\n'
        ' route();',
        'async function boot(){\n'
        ' const th=ls.get("kz.theme",null);if(th)document.documentElement.dataset.theme=th;\n'
        ' let booted=false;\n'
        ' sb.auth.onAuthStateChange((_ev,session)=>{\n'
        '  const was=S.user?.id;S.user=session?.user||null;\n'
        '  if(!booted)return;\n'
        '  if(S.user?.id===was)return;\n'
        '  if(S.user&&!was){S.ordersCache=null;if(location.hash==="#/login"||location.hash==="#/checkout"){history.replaceState(null,"",S.pendingCheckout||location.hash==="#/checkout"?"#/checkout":"#/me");S.pendingCheckout=false;route()}else if(S.pendingCheckout){S.pendingCheckout=false;go("#/checkout")}else route(true)}\n'
        '  else if(!S.user&&was)route(true);\n'
        ' });\n'
        ' await handleWebOAuthReturn();\n'
        ' await refreshUser();\n'
        ' booted=true;\n'
        ' route();',
        'boot()',
        'let booted=false;',
    )

    # 8. Bump initial page size to show more top-selling products right away
    must_replace('const PAGE=20;', 'const PAGE=24;', 'PAGE=24', 'const PAGE=24;')

    # 9. Extend mapProduct() with B2B fields & sales count + helper functions
    must_replace(
        'function mapProduct(p){return{id:p.id,n:p.name,c:p.category||"অন্যান্য",p:Number(p.price),o:Number(p.original_price||p.price),r:Number(p.rating||0),e:p.emoji||"📦",i:p.image_url||"",stock:p.stock,desc:p.description||"",images:Array.isArray(p.images)&&p.images.length?p.images:(p.image_url?[p.image_url]:[]),seller:p.seller_name||p.vendor_name||"Klynzo"}}',
        'const kzRound10=v=>Math.max(10,Math.round(Number(v||0)/10)*10);\n'
        'const fmtSold=n=>{n=Number(n||0);if(n>=1000)return (n/1000).toFixed(n>=10000?0:1).replace(/\\.0$/,"")+"k+ sold";if(n>0)return n.toLocaleString("en-US")+" sold";return "New";};\n'
        'const KZ_STAR_SVG=\'<svg viewBox="0 0 24 24"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>\';\n'
        'const KZ_CHK_SVG=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>\';\n'
        'const KZ_SHLD_SVG=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l8 4v6c0 5-3.5 9-8 10-4.5-1-8-5-8-10V6l8-4z"/><path d="M9 12l2 2 4-4"/></svg>\';\n'
        'const KZ_TRK_SVG=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="3" width="15" height="13"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>\';\n'
        'const KZ_DOC_SVG=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/></svg>\';\n'
        'const KZ_CRD_SVG=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>\';\n'
        'const kzTiersFor=p=>{const b=Number(p.p||0);return[{label:"1 – 9 pcs",qty:Math.max(1,Number(p.moq||1)),disc:0,unit:b},{label:"10 – 49 pcs",qty:10,disc:10,unit:kzRound10(b*0.9)},{label:"50 – 99 pcs",qty:50,disc:18,unit:kzRound10(b*0.82)},{label:"100+ pcs",qty:100,disc:25,unit:kzRound10(b*0.75)}]};\n'
        'const kzRevCache=new Map();\n'
        'let kzSelTier=0,kzPickStar=5;\n'
        'function kzSrcTag(p){const su=String(p.srcUrl||"").toLowerCase();if(p.is1688)return"1688";if(su.includes("aliexpress"))return"aliexpress";if(su.includes("ebay.com"))return"ebay";if(su.includes("glowjakt")||su.includes("fakestoreapi")||su.includes("dummyjson"))return"beauty";return"local"}\n'
        'function mapProduct(p){const su=String(p.source_url||"");return{id:p.id,n:p.name,c:p.category||"অন্যান্য",p:Number(p.price),o:Number(p.original_price||p.price),r:Number(p.rating||0),e:p.emoji||"",i:p.image_url||"",stock:p.stock,desc:p.description||"",images:Array.isArray(p.images)&&p.images.length?p.images:(p.image_url?[p.image_url]:[]),seller:p.supplier_name||p.seller_name||p.vendor_name||"Klynzo Verified",sold:Number(p.sold_count||0),moq:Math.max(1,Number(p.moq||5)),revCnt:Number(p.review_count||0),lead:p.lead_time||"24–48h Dispatch",verified:p.verified_supplier!==false,srcUrl:su,isApi:/^https?:\\/\\//i.test(su)}}',
        'mapProduct()',
        'const fmtSold=',
    )

    # 10. Paginated loadProducts() bypassing PostgREST 1,000-row cap + safe localStorage slice(0, 200)
    must_replace(
        'async function loadProducts(){\n'
        ' S.error="";\n'
        ' try{\n'
        '  const {data,error}=await Promise.race([sb.from("products").select("*").eq("active",true).order("id"),new Promise((_,rej)=>setTimeout(()=>rej(new Error("timeout")),3500))]);\n'
        '  if(error)throw error;\n'
        '  S.products=(data||[]).map(mapProduct);\n'
        '  if(!S.products.length)S.products=DEMO_PRODUCTS.map(x=>({...x}));\n'
        '  ls.set("kz.products",S.products);\n'
        ' }catch(e){\n'
        '  if(!S.products.length)S.products=DEMO_PRODUCTS.map(x=>({...x}));\n'
        '  S.error=""\n'
        ' }\n'
        ' S.loading=false;\n'
        ' sanitizeCart();\n'
        ' route(true,"bg");\n'
        '}',
        'async function loadProducts(){\n'
        ' S.error="";\n'
        ' try{\n'
        '  const fetchPg=from=>Promise.race([sb.from("products").select("*").eq("active",true).order("sold_count",{ascending:false}).order("id",{ascending:false}).range(from,from+999),new Promise((_,rej)=>setTimeout(()=>rej(new Error("timeout")),8000))]);\n'
        '  const p0=await fetchPg(0);\n'
        '  if(p0.error)throw p0.error;\n'
        '  let all=Array.isArray(p0.data)?p0.data:[];\n'
        '  S.products=all.length?all.map(mapProduct):DEMO_PRODUCTS.map(x=>({...x}));\n'
        '  try{ls.set("kz.products",S.products.slice(0,200))}catch{}\n'
        '  S.loading=false;\n'
        '  sanitizeCart();\n'
        '  route("bg");\n'
        '  if(all.length===1000){\n'
        '   const seen=new Set(all.map(r=>String(r.id)));\n'
        '   for(let off=1000;off<10000;off+=1000){\n'
        '    const pn=await fetchPg(off);\n'
        '    if(pn.error||!Array.isArray(pn.data)||!pn.data.length)break;\n'
        '    for(const r of pn.data){const k=String(r.id);if(!seen.has(k)){seen.add(k);all.push(r);}}\n'
        '    if(pn.data.length<1000)break;\n'
        '   }\n'
        '   S.products=all.map(mapProduct);\n'
        '   try{ls.set("kz.products",S.products.slice(0,200))}catch{}\n'
        '   sanitizeCart();\n'
        '   route("bg");\n'
        '  }\n'
        ' }catch(e){\n'
        '  if(!S.products.length)S.products=DEMO_PRODUCTS.map(x=>({...x}));\n'
        '  S.error="";S.loading=false;sanitizeCart();route("bg");\n'
        ' }\n'
        '}',
        'loadProducts paginated',
        'fetchPg=from=>Promise.race',
    )

    # 10b. Update statusBn labels + show ERP tracking_note inside pOrders()
    must_replace(
        'const statusBn={pending:"অপেক্ষমাণ",confirmed:"নিশ্চিত",processing:"প্রস্তুত হচ্ছে",shipped:"পথে আছে",completed:"সম্পন্ন",cancelled:"বাতিল"};',
        'const statusBn={pending:"Pending · অপেক্ষমাণ",confirmed:"Confirmed · নিশ্চিত",processing:"Processing · প্রস্তুত",shipped:"Shipping · পথে আছে",completed:"Delivered · সম্পন্ন",cancelled:"Cancelled · বাতিল"};',
        'statusBn labels',
        'Shipping · পথে আছে',
    )
    must_replace(
        '${o.payment_method?`<div class="meta" style="margin:0 0 8px">💳 ${esc(o.payment_method)}</div>`:""}',
        '${o.payment_method?`<div class="meta" style="margin:0 0 6px">Payment: ${esc(o.payment_method)}${o.payment_status==="paid"?" · PAID":""}</div>`:""}${o.tracking_note?`<div class="meta" style="margin:0 0 8px;color:#0f766e;font-weight:700">Tracking: ${esc(o.tracking_note)}</div>`:""}',
        'pOrders tracking_note',
        'Tracking: ${esc(o.tracking_note)}',
    )

    # 11. Upgrade card(p) with Top Seller / New Global badge, rating + sold count, MOQ + Verified badges
    must_replace(
        'function card(p){\n'
        ' const w=S.wish.has(String(p.id));\n'
        ' const price=p.is1688?(p.cny?`¥${bn(p.cny)} <small>≈ ${tk(p.p)}</small>`:"দাম দেখুন"):`${tk(p.p)}${disc(p)?`<span class="was">${tk(p.o)}</span>`:""}`;\n'
        ' const out=!p.is1688&&stockOf(p)===0;\n'
        ' return `<div class="card" data-act="open" data-id="${esc(p.id)}">${pic(p,p.is1688?`<span class="tag">China</span>`:out?`<span class="tag" style="background:#e5484d">স্টক শেষ</span>`:"")}\n'
        ' ${p.is1688||out?"":`<button class="qa" data-act="add" data-id="${esc(p.id)}" aria-label="কার্টে যোগ">+</button>`}${p.is1688?"":`<button class="wish ${w?"on":""}" data-act="wish" data-id="${esc(p.id)}" aria-label="Wishlist">${I.heart}</button>`}\n'
        ' <div class="cb"><div class="n">${esc(p.n)}</div><div class="price">${price}</div>${p.r?`<div class="stars">${"★".repeat(Math.round(p.r))}${"☆".repeat(5-Math.round(p.r))} <span class="meta">${p.r.toFixed(1)}</span></div>`:`<div class="meta">${p.is1688?"MOQ "+bn(p.moq):esc(p.seller)}</div>`}</div></div>`;\n'
        '}',
        'function card(p){\n'
        ' const w=S.wish.has(String(p.id));\n'
        ' const price=p.is1688?(p.cny?`¥${bn(p.cny)} <small>≈ ${tk(p.p)}</small>`:"দাম দেখুন"):`${tk(p.p)}${disc(p)?`<span class="was">${tk(p.o)}</span>`:""}`;\n'
        ' const out=!p.is1688&&stockOf(p)===0;\n'
        ' const badge=p.is1688?`<span class="kz-b2b-badge c1688">1688</span>`:out?`<span class="tag" style="background:#e5484d">স্টক শেষ</span>`:p.sold>=1000?`<span class="kz-b2b-badge top">Top Seller</span>`:(p.isApi&&p.sold>=500)?`<span class="kz-b2b-badge glb">Global</span>`:"";\n'
        ' const soldTxt=p.is1688?"MOQ "+Number(p.moq||1)+" pcs":fmtSold(p.sold);\n'
        ' const revBit=p.revCnt?` (${p.revCnt})`:"";\n'
        ' return `<div class="card" data-act="open" data-id="${esc(p.id)}">${pic(p,badge)}\n'
        ' ${p.is1688||out?"":`<button class="qa" data-act="add" data-id="${esc(p.id)}" aria-label="কার্টে যোগ">+</button>`}${p.is1688?"":`<button class="wish ${w?"on":""}" data-act="wish" data-id="${esc(p.id)}" aria-label="Wishlist">${I.heart}</button>`}\n'
        ' <div class="cb"><div class="n">${esc(p.n)}</div><div class="price">${price}</div>\n'
        ' <div class="kz-card-sales">${p.r?`<span class="kz-st">${KZ_STAR_SVG}${p.r.toFixed(1)}${revBit}</span><span>·</span>`:""}<span class="kz-card-sold">${esc(soldTxt)}</span></div>\n'
        ' ${p.is1688?"":`<div class="kz-card-b2b"><span class="kz-moq-pill">MOQ ${Number(p.moq||5)}</span>${p.verified!==false?`<span class="kz-ver-pill">${KZ_CHK_SVG}Verified</span>`:""}</div>`}</div></div>`;\n'
        '}',
        'card()',
        'kz-card-sales',
    )

    # 12. Upgrade sortList & sortBar (default = "sold" Most Sold DESC, newest API items prioritized!)
    must_replace(
        'const sortList=l=>{const a=[...l];if(S.sort==="low")a.sort((x,y)=>x.p-y.p);else if(S.sort==="high")a.sort((x,y)=>y.p-x.p);else if(S.sort==="disc")a.sort((x,y)=>disc(y)-disc(x));return a};',
        'const sortList=l=>{const a=[...l],k=S.sort||"sold";if(k==="low")a.sort((x,y)=>x.p-y.p);else if(k==="high")a.sort((x,y)=>y.p-x.p);else if(k==="disc")a.sort((x,y)=>disc(y)-disc(x));else if(k==="new")a.sort((x,y)=>Number(y.id||0)-Number(x.id||0));else if(k==="rating")a.sort((x,y)=>(y.r||0)-(x.r||0)||(y.sold||0)-(x.sold||0));else if(k==="moq")a.sort((x,y)=>(x.moq||99)-(y.moq||99)||(y.sold||0)-(x.sold||0));else a.sort((x,y)=>(y.sold||0)-(x.sold||0)||((y.isApi?1:0)-(x.isApi?1:0))||(Number(y.id||0)-Number(x.id||0)));return a};',
        'sortList',
        'k==="sold"',
    )
    must_replace(
        'const sortBar=()=>`<div class="chips sortbar">${[["pop","জনপ্রিয়"],["low","দাম কম"],["high","দাম বেশি"],["disc","বেশি ছাড়"]].map(([k,t])=>`<button class="${(S.sort||"pop")===k?"on":""}" data-act="sort" data-k="${k}">${t}</button>`).join("")}</div>`;',
        'const sortBar=()=>`<div class="chips sortbar">${[["sold","Most Sold"],["new","Newest"],["rating","Top Rated"],["moq","Lowest MOQ"],["low","Price Low"],["high","Price High"],["disc","Best Discount"]].map(([k,t])=>`<button class="${(S.sort||"sold")===k?"on":""}" data-act="sort" data-k="${k}">${t}</button>`).join("")}</div>`;',
        'sortBar',
        'Most Sold',
    )

    # 12b. Paginate pList() with Load More (48 per batch) so 700+ Electronics items never lag mobile
    must_replace(
        'function pList(title,list,back=true,emptyMsg="কোনো পণ্য নেই"){list=sortList(list);\n'
        ' return `${header({title,back})}<div class="page nonav">${offlineBar()}${list.length>1?sortBar():""}${list.length?grid(list):empty("🛍️",emptyMsg,`<button class="btn pri" data-act="go" data-to="#/home">কেনাকাটা করুন</button>`)}</div>`;\n'
        '}',
        'function pList(title,list,back=true,emptyMsg="কোনো পণ্য নেই"){list=sortList(list);const lim=S.listShown||48;const shown=list.slice(0,lim);const rem=Math.max(0,list.length-lim);\n'
        ' return `${header({title,back})}<div class="page nonav">${offlineBar()}${list.length>1?sortBar():""}${shown.length?grid(shown):empty("🛍️",emptyMsg,`<button class="btn pri" data-act="go" data-to="#/home">কেনাকাটা করুন</button>`)}${rem?`<div style="text-align:center;padding:16px 12px 22px"><button type="button" class="btn out" data-act="listmore" style="display:inline-flex;flex:none">Load More (${rem.toLocaleString("en-US")} more)</button></div>`:""}</div>`;\n'
        '}',
        'pList paginated',
        'data-act="listmore"',
    )

    # 13. Upgrade pHome(): top-selling Global & China sourcing shelf + sort bar above "আপনার জন্য"
    must_replace(
        ' const list=S.products.slice(0,S.shown);\n const src=(S.sourcing||[]).slice(0,10);',
        ' const rankedAll=sortList(S.products);\n const list=rankedAll.slice(0,S.shown);\n const apiSrc=S.products.filter(p=>p.isApi).sort((a,b)=>(b.sold||0)-(a.sold||0)||(Number(b.id||0)-Number(a.id||0)));\n const src=[...apiSrc,...(S.sourcing||[])].slice(0,12);',
        'pHome() vars',
        'const apiSrc=S.products.filter(p=>p.isApi)',
    )
    must_replace(
        '${src.length?`<div class="sec"><div class="sech"><h2>🌏 China সোর্সিং</h2><button class="more" data-act="go" data-to="#/sourcing">সব দেখুন ›</button></div><div class="hrow">${src.map(p=>`<div class="card" data-act="open" data-id="${esc(p.id)}">${pic(p)}<div class="cb"><div class="price">${p.cny?"¥"+bn(p.cny):"দেখুন"}</div><div class="meta">≈ ${tk(p.p)}</div></div></div>`).join("")}</div></div>`:""}\n <div class="sech" style="padding:8px 12px 0"><h2>আপনার জন্য</h2></div>',
        '${src.length?`<div class="sec"><div class="sech"><h2>Global &amp; China সোর্সিং</h2><button class="more" data-act="go" data-to="#/sourcing">সব দেখুন ›</button></div><div class="hrow">${src.map(p=>`<div class="card" data-act="open" data-id="${esc(p.id)}">${pic(p,p.is1688?`<span class="kz-b2b-badge c1688">1688</span>`:p.sold>=1000?`<span class="kz-b2b-badge top">Top</span>`:`<span class="kz-b2b-badge glb">Global</span>`)}<div class="cb"><div class="n">${esc(p.n)}</div><div class="price">${p.is1688?(p.cny?"¥"+bn(p.cny):"দেখুন"):tk(p.p)}</div><div class="kz-card-sales"><span class="kz-card-sold">${p.is1688?"MOQ "+Number(p.moq||1):esc(fmtSold(p.sold))}</span></div></div></div>`).join("")}</div></div>`:""}\n <div class="sech" style="padding:8px 12px 0"><h2>আপনার জন্য · Top Sellers</h2></div>${sortBar()}',
        'pHome() sourcing shelf',
        'Global &amp; China সোর্সিং',
    )

    # 14. Upgrade pSourcing() (#/sourcing): newly added API products AT TOP sorted by sold_count DESC + Load More (48/batch)
    must_replace(
        'function pSourcing(){\n'
        ' const f=S.srcFeed||"all",l=(S.sourcing||[]).filter(p=>f==="all"||p.feed===f);\n'
        ' return `${header({title:"China সোর্সিং",back:true})}<div class="chips">${[["all","সব"],["recent","নতুন"],["bestseller","Best Seller"],["viral","Viral"]].map(([k,t])=>`<button class="${f===k?"on":""}" data-act="feed" data-f="${k}">${t}</button>`).join("")}</div>\n'
        ' <div class="page nonav"><p class="meta" style="padding:8px 12px">দাম ¥ থেকে ৳ — ১ ¥ ≈ ${bn(CNY_TO_BDT)} ৳ (আনুমানিক)</p>${l.length?grid(l):empty("🌏","এখনো কোনো সোর্সিং পণ্য নেই")}</div>`;\n'
        '}',
        'function pSourcing(){\n'
        ' const f=S.srcFeed||"all";\n'
        ' const apiProds=sortList(S.products.filter(p=>p.isApi));\n'
        ' const legacy1688=S.sourcing||[];\n'
        ' let l=[];\n'
        ' if(f==="all")l=[...apiProds,...legacy1688];\n'
        ' else if(f==="top")l=apiProds.filter(p=>(p.sold||0)>=500);\n'
        ' else if(f==="aliexpress")l=apiProds.filter(p=>kzSrcTag(p)==="aliexpress");\n'
        ' else if(f==="ebay")l=apiProds.filter(p=>kzSrcTag(p)==="ebay");\n'
        ' else if(f==="beauty")l=apiProds.filter(p=>kzSrcTag(p)==="beauty");\n'
        ' else if(f==="1688")l=legacy1688;\n'
        ' else l=[...apiProds,...legacy1688];\n'
        ' const lim=S.srcShown||48;const shown=l.slice(0,lim);const rem=Math.max(0,l.length-lim);\n'
        ' const tabs=[["all","All Sourcing ("+(apiProds.length+legacy1688.length).toLocaleString("en-US")+")"],["top","Best Sellers (500+)"],["aliexpress","AliExpress Global"],["ebay","eBay Global"],["beauty","Beauty & Retail"],["1688","1688 Direct"]];\n'
        ' return `${header({title:"Global & China Sourcing",back:true})}`+\n'
        ' `<div class="page nonav">`+\n'
        ' `<div class="kz-src-bar"><div><h3>B2B Wholesale Sourcing Hub</h3><p>Top-selling new global API products ranked first · Legacy &amp; 1688 direct listings below</p></div>`+\n'
        ' `<div class="kz-src-stats"><span class="kz-src-stat">${KZ_SHLD_SVG}Trade Assurance</span><span class="kz-src-stat">${KZ_CHK_SVG}${apiProds.length.toLocaleString("en-US")} Global SKUs</span><button type="button" class="kz-src-rfqbtn" data-act="openrfq" data-item="General Bulk Sourcing Order">${KZ_DOC_SVG}Request Bulk Quote</button></div></div>`+\n'
        ' `<div class="chips">${tabs.map(([k,t])=>`<button class="${f===k?"on":""}" data-act="feed" data-f="${k}">${t}</button>`).join("")}</div>`+\n'
        ' `${sortBar()}`+\n'
        ' `${shown.length?grid(shown):empty("","No sourcing items in this filter yet")}`+\n'
        ' `${rem?`<div style="text-align:center;padding:16px 12px 26px"><button type="button" class="btn out" data-act="srcmore" style="display:inline-flex;flex:none">Load More (${rem.toLocaleString("en-US")} more)</button></div>`:""}`+\n'
        ' `</div>`;\n'
        '}',
        'pSourcing()',
        'data-act="srcmore"',
    )

    # 15. Upgrade pProduct(id): Hero meta (sold, MOQ, Verified, Dispatch), 4-Tier B2B Wholesale Pricing, Trade Assurance, Live Customer Reviews
    must_replace(
        '<div style="margin-top:6px"><span class="pill">${esc(p.c)}</span>${p.is1688?`<span class="pill">MOQ ${bn(p.moq)}</span>`:st===null?"":out?`<span class="pill bad">স্টক শেষ</span>`:`<span class="pill ok">স্টকে আছে${st<=5?` (${bn(st)}টি)`:""}</span>`}</div></div>\n'
        ' <div class="sec"><div class="kv"><span>বিক্রেতা</span><span>${esc(p.seller)}</span></div><div class="kv"><span>ডেলিভারি</span><span>ঢাকায় ৳৬০ · বাইরে ৳১২০</span></div><div class="kv"><span>পেমেন্ট</span><span>ক্যাশ অন ডেলিভারি / bKash / Nagad</span></div></div>\n'
        ' <div class="sec"><div class="sech"><h2>বিবরণ</h2></div><div class="desc">${esc(p.desc||"এই পণ্যের বিস্তারিত তথ্য বিক্রেতা এখনো যোগ করেননি।")}</div></div>',
        '<div class="kz-pd-stats">'
        '<span class="pill">${esc(p.c)}</span>'
        '${p.r?`<span class="kz-pd-stat star">${KZ_STAR_SVG}${p.r.toFixed(1)} · ${p.revCnt||0} reviews</span>`:""}'
        '${!p.is1688?`<span class="kz-pd-stat sold">${Number(p.sold||0).toLocaleString("en-US")}+ sold</span>`:""}'
        '<span class="kz-pd-stat">MOQ ${Number(p.moq||5)} pcs</span>'
        '${p.verified!==false?`<span class="kz-pd-stat ver">${KZ_CHK_SVG}Verified Supplier</span>`:""}'
        '${p.is1688?"":st===null?"":out?`<span class="pill bad">স্টক শেষ</span>`:`<span class="pill ok">In Stock${st<=5?` (${st})`:""}</span>`}'
        '</div></div>\n'
        ' ${p.is1688?`<div class="sec"><div class="sech"><h2>1688 Direct Wholesale</h2></div><div class="kz-bulk-acts"><button type="button" class="kz-b2b-act rfq" data-act="openrfq" data-pid="${esc(p.id)}" data-item="${esc(p.n)}" data-qty="${Number(p.moq||10)}" data-price="${Math.round(p.p||0)}">${KZ_DOC_SVG}Request Bulk Quote (RFQ)</button></div></div>`:(()=>{const ts=kzTiersFor(p),t0=ts[0];return`<div class="sec" id="kzB2bTiers" data-pid="${esc(p.id)}" data-pname="${esc(p.n)}" data-base="${p.p}"><div class="sech"><h2>B2B Wholesale Pricing</h2><small style="color:#0f766e;font-weight:800">Up to 25% Bulk Off</small></div><div class="kz-tiers">${ts.map((t,i)=>`<button type="button" class="kz-tier${i===0?" on":""}" data-kz-tier="${i}" data-qty="${t.qty}" data-unit="${t.unit}"><small>${t.label}</small><b>${tk(t.unit)}</b><em>${t.disc?`Save ${t.disc}%`:"Standard"}</em></button>`).join("")}</div><div class="kz-bulk-bar"><div class="kz-bulk-sum" id="kzBulkSum">Selected: <b>${t0.qty} pcs</b> × ${tk(t0.unit)} = <b>${tk(t0.qty*t0.unit)}</b></div></div><div class="kz-bulk-acts"><button type="button" class="kz-b2b-act pri" id="kzBulkAddBtn" data-qty="${t0.qty}" ${out?"disabled":""}>Add Bulk to Cart</button><button type="button" class="kz-b2b-act rfq" id="kzBulkRfqBtn" data-act="openrfq" data-pid="${esc(p.id)}" data-item="${esc(p.n)}" data-qty="${t0.qty}" data-price="${t0.unit}">${KZ_DOC_SVG}Request Bulk Quote</button><button type="button" class="kz-b2b-act" data-act="add" data-id="${esc(p.id)}" ${out?"disabled":""}>Order Sample (1 pc)</button></div></div>`})()}\n'
        ' <div class="sec"><div class="sech"><h2>Trade Assurance &amp; Supplier</h2></div><div class="kz-ta-grid"><div class="kz-ta-item">${KZ_SHLD_SVG}<div><b>Trade Assurance</b><span>100% order &amp; quality protection</span></div></div><div class="kz-ta-item">${KZ_CHK_SVG}<div><b>${esc(p.seller)}</b><span>Verified B2B supplier</span></div></div><div class="kz-ta-item">${KZ_TRK_SVG}<div><b>${esc(p.lead||"24–48h Dispatch")}</b><span>Dhaka ৳60 · Nationwide ৳120</span></div></div><div class="kz-ta-item">${KZ_DOC_SVG}<div><b>VAT &amp; Tax Invoice</b><span>Corporate invoice ready</span></div></div><div class="kz-ta-item">${KZ_CRD_SVG}<div><b>Flexible B2B Payment</b><span>bKash · Nagad · Bank · LC · COD</span></div></div></div></div>\n'
        ' <div class="sec"><div class="sech"><h2>বিবরণ</h2></div><div class="desc">${esc(p.desc||"এই পণ্যের বিস্তারিত তথ্য বিক্রেতা এখনো যোগ করেননি।")}</div></div>\n'
        ' ${p.is1688?"":`<div class="sec" id="kzRevSection" data-pid="${esc(p.id)}"><div class="sech"><h2>Customer Reviews</h2><small id="kzRevHdrCnt" style="color:#64748b;font-weight:700">${p.revCnt||0} reviews</small></div><div id="kzRevBody"><div style="padding:14px;font-size:12.5px;color:#64748b">Loading verified customer reviews…</div></div><form class="kz-rev-form" id="kzRevForm" data-pid="${esc(p.id)}"><b>Write a Customer Review</b><div class="kz-star-pick" id="kzStarPick">${[1,2,3,4,5].map(n=>`<button type="button" data-kz-star="${n}" aria-label="${n} stars"><svg viewBox="0 0 24 24"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg></button>`).join("")}</div><div class="kz-rev-row"><input name="reviewer_name" required minlength="2" placeholder="Your Name (e.g. Rahim Uddin)"><input name="company_name" placeholder="Company / Shop (optional)"></div><textarea name="comment" required minlength="3" rows="3" placeholder="Share product quality, packaging, or delivery feedback…"></textarea><div id="kzRevMsg" class="kz-rev-msg" style="display:none"></div><button type="submit" class="kz-b2b-act pri" id="kzRevSub" style="width:100%;flex:none">Submit Review</button></form></div>`}',
        'pProduct() wholesale & reviews',
        'id="kzB2bTiers"',
    )

    # 16. Wire click handlers for openrfq, srcmore, listmore & reset pagination on feed/sort changes
    must_replace(
        'case"sort":S.sort=el.dataset.k;route(true);break;',
        'case"sort":S.sort=el.dataset.k;S.srcShown=48;S.listShown=48;S.catShown=36;S.searchShown=48;if((location.hash||"").startsWith("#/search")){kzRefreshSearchDom($("#q")?.value||"");}else{route(true);}break;\n  case"srcmore":S.srcShown=(S.srcShown||48)+48;route(true);break;\n  case"listmore":S.listShown=(S.listShown||48)+48;route(true);break;\n  case"catmore":{const sTop=document.querySelector(".side")?.scrollTop||0;const mTop=document.querySelector(".split .main")?.scrollTop||0;S.catShown=(S.catShown||36)+36;route(true);const sd=document.querySelector(".side");if(sd)sd.scrollTop=sTop;const mn=document.querySelector(".split .main");if(mn)mn.scrollTop=mTop;}break;\n  case"searchmore":S.searchShown=(S.searchShown||48)+48;kzRefreshSearchDom($("#q")?.value||"");break;',
        'case"sort" & load more',
        'case"catmore":',
    )
    must_replace(
        'case"feed":S.srcFeed=el.dataset.f;route(true);break;',
        'case"feed":S.srcFeed=el.dataset.f;S.srcShown=48;route(true);break;\n  case"openrfq":window.__kzOpenRfq&&window.__kzOpenRfq({productId:el.dataset.pid||"",item:el.dataset.item||"",qty:el.dataset.qty||25,targetPrice:el.dataset.price||""});break;',
        'case"openrfq"',
        'case"openrfq":',
    )

    # 17. Hook wireKzB2bDetail() into after(k) + define tier & live review JS
    must_replace(
        ' tick();\n}\nfunction tick(){',
        ' if(k==="p")wireKzB2bDetail();\n tick();\n}\n'
        'function kzRenderReviews(rows,pObj){\n'
        ' const body=$("#kzRevBody"),hdr=$("#kzRevHdrCnt");if(!body)return;\n'
        ' const cnt=rows.length;\n'
        ' if(hdr)hdr.textContent=cnt+" review"+(cnt===1?"":"s");\n'
        ' const avg=cnt?(rows.reduce((a,r)=>a+Number(r.rating||5),0)/cnt):Number(pObj?.r||0);\n'
        ' const dist=[5,4,3,2,1].map(s=>({s,n:rows.filter(r=>Math.round(Number(r.rating||5))===s).length}));\n'
        ' const starsHtml=v=>[1,2,3,4,5].map(i=>`<svg viewBox="0 0 24 24" class="${i<=Math.round(v)?"":"off"}"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>`).join("");\n'
        ' const summary=`<div class="kz-rev-head"><div class="kz-rev-big"><b>${avg?avg.toFixed(1):"5.0"}</b><div class="kz-rev-stars">${starsHtml(avg||5)}</div><small>${cnt} verified review${cnt===1?"":"s"}</small></div><div class="kz-rev-bars">${dist.map(d=>{const pct=cnt?Math.round(d.n/cnt*100):0;return`<div class="kz-rev-bar"><span>${d.s}★</span><div class="kz-rev-track"><div class="kz-rev-fill" style="width:${pct}%"></div></div><span style="text-align:right">${d.n}</span></div>`}).join("")}</div></div>`;\n'
        ' const items=cnt?`<div class="kz-rev-list">${rows.map(r=>`<div class="kz-rev-item"><div class="kz-rev-top"><div class="kz-rev-author"><span>${esc(r.reviewer_name)}</span>${r.company_name?`<span class="kz-rev-co">${esc(r.company_name)}</span>`:""}<span class="kz-rev-vb">${KZ_CHK_SVG}Verified Buyer</span></div><span class="kz-rev-date">${esc(String(r.created_at||"").slice(0,10))}</span></div><div class="kz-rev-st">${starsHtml(r.rating)}</div><p class="kz-rev-body">${esc(r.comment)}</p></div>`).join("")}</div>`:`<div style="padding:14px;text-align:center;color:#64748b;font-size:12.5px;margin-top:8px">No reviews yet. Be the first buyer to review this product!</div>`;\n'
        ' body.innerHTML=summary+items;\n'
        '}\n'
        'async function wireKzB2bDetail(){\n'
        ' const tw=$("#kzB2bTiers");\n'
        ' if(tw){\n'
        '  const pid=tw.dataset.pid,base=Number(tw.dataset.base||0),pname=tw.dataset.pname||"";\n'
        '  const sumEl=$("#kzBulkSum"),addBtn=$("#kzBulkAddBtn"),rfqBtn=$("#kzBulkRfqBtn");\n'
        '  tw.querySelectorAll("[data-kz-tier]").forEach(btn=>{\n'
        '   btn.onclick=()=>{\n'
        '    tw.querySelectorAll("[data-kz-tier]").forEach(b=>b.classList.remove("on"));\n'
        '    btn.classList.add("on");\n'
        '    const qty=Number(btn.dataset.qty||1),unit=Number(btn.dataset.unit||base);\n'
        '    const saved=Math.max(0,Math.round((base-unit)*qty));\n'
        '    if(sumEl)sumEl.innerHTML=`Selected: <b>${qty} pcs</b> × ${tk(unit)} = <b>${tk(qty*unit)}</b>`+(saved?` <span style="color:#047857;font-weight:800">(Save ${tk(saved)})</span>`:"");\n'
        '    if(addBtn)addBtn.dataset.qty=String(qty);\n'
        '    if(rfqBtn){rfqBtn.dataset.qty=String(qty);rfqBtn.dataset.price=String(unit);rfqBtn.dataset.item=pname;rfqBtn.dataset.pid=pid;}\n'
        '   };\n'
        '  });\n'
        '  if(addBtn)addBtn.onclick=()=>{const q=Math.max(1,Number(addBtn.dataset.qty||1));if(addToCart(pid,q)){toast(q+" pcs added to bulk cart");route(true)}};\n'
        ' }\n'
        ' const rs=$("#kzRevSection");if(!rs)return;\n'
        ' const pid=Number(rs.dataset.pid);if(!Number.isFinite(pid))return;\n'
        ' const pObj=byId(pid);\n'
        ' kzPickStar=5;\n'
        ' const paintPick=()=>document.querySelectorAll("#kzStarPick [data-kz-star] svg").forEach((svg,i)=>svg.classList.toggle("off",i+1>kzPickStar));\n'
        ' paintPick();\n'
        ' document.querySelectorAll("#kzStarPick [data-kz-star]").forEach(b=>b.onclick=()=>{kzPickStar=Number(b.dataset.kzStar||5);paintPick()});\n'
        ' const loadRevs=async()=>{try{const {data,error}=await sb.from("product_reviews").select("*").eq("product_id",pid).order("created_at",{ascending:false}).limit(50);if(error)throw error;const rows=Array.isArray(data)?data:[];kzRevCache.set(pid,rows);kzRenderReviews(rows,pObj);}catch(e){kzRenderReviews(kzRevCache.get(pid)||[],pObj)}};\n'
        ' loadRevs();\n'
        ' const form=$("#kzRevForm");\n'
        ' if(form)form.onsubmit=async e=>{\n'
        '  e.preventDefault();const fd=new FormData(form),msg=$("#kzRevMsg"),sub=$("#kzRevSub");\n'
        '  const reviewer_name=String(fd.get("reviewer_name")||"").trim();\n'
        '  const company_name=String(fd.get("company_name")||"").trim()||null;\n'
        '  const comment=String(fd.get("comment")||"").trim();\n'
        '  if(reviewer_name.length<2||comment.length<3){if(msg){msg.className="kz-rev-msg err";msg.style.display="block";msg.textContent="Please enter your name and review comment."}return}\n'
        '  if(sub){sub.disabled=true;sub.textContent="Submitting…";}\n'
        '  try{\n'
        '   const {error}=await sb.from("product_reviews").insert({product_id:pid,reviewer_name,company_name,rating:kzPickStar,comment,verified_purchase:false});\n'
        '   if(error)throw error;\n'
        '   if(msg){msg.className="kz-rev-msg ok";msg.style.display="block";msg.textContent="Thank you! Your review is now live.";}\n'
        '   form.reset();kzPickStar=5;paintPick();\n'
        '   if(pObj){pObj.revCnt=Number(pObj.revCnt||0)+1;}\n'
        '   await loadRevs();\n'
        '  }catch(err){if(msg){msg.className="kz-rev-msg err";msg.style.display="block";msg.textContent="Could not post review: "+(err?.message||err);}}\n'
        '  finally{if(sub){sub.disabled=false;sub.textContent="Submit Review";}}\n'
        ' };\n'
        '}\nfunction tick(){',
        'after() wireKzB2bDetail',
        'function wireKzB2bDetail()',
    )

    # 18. B2B Search Bar fixes: Search icon in non-home headers
    must_replace(
        ' return `<header class="top plain"><div class="toprow">${back?`<button class="iconbtn" data-act="back" aria-label="Back">${I.back}</button>`:""}${search||`<div class="title">${esc(title)}</div>`}${cartBtn?`<button class="iconbtn" data-act="go" data-to="#/cart" aria-label="Cart">${I.cart}${cartCount()?`<span class="badge">${bn(cartCount())}</span>`:""}</button>`:""}${dlinks()}</div></header>`;',
        ' return `<header class="top plain"><div class="toprow">${back?`<button class="iconbtn" data-act="back" aria-label="Back">${I.back}</button>`:""}${search||`<div class="title">${esc(title)}</div>`}${!search?`<button class="iconbtn" data-act="go" data-to="#/search" aria-label="Search">${I.search}</button>`:""}${cartBtn?`<button class="iconbtn" data-act="go" data-to="#/cart" aria-label="Cart">${I.cart}${cartCount()?`<span class="badge">${bn(cartCount())}</span>`:""}</button>`:""}${dlinks()}</div></header>`;',
        'header() search icon',
        'aria-label="Search"',
    )

    # 19. Smart multi-word + spacing-insensitive + paginated search engine (48/batch) + Clear button
    must_replace(
        'function pSearch(q){\n'
        ' const term=(q||"").trim().toLowerCase();\n'
        ' const res=term?[...S.products,...(S.sourcing||[])].filter(p=>(p.n+" "+p.c+" "+(p.seller||"")).toLowerCase().includes(term)):[];\n'
        ' return `${header({back:true,search:`<div class="searchwrap"><label class="searchbox live">${I.search}<input id="q" type="search" enterkeyhint="search" placeholder="পণ্য খুঁজুন…" value="${esc(q||"")}" autocomplete="off"></label><button class="kzai-inline" type="button" aria-label="Open Klynzo AI">✦</button></div>`,cartBtn:false})}\n'
        ' <div class="page nonav" id="sres">${term?(res.length?`<p class="meta" style="padding:10px 12px 0">${bn(res.length)}টি পণ্য পাওয়া গেছে</p>${grid(res)}`:empty("🔍","এই নামে কোনো পণ্য পাওয়া যায়নি। বানান মিলিয়ে আবার খুঁজুন।")):`\n'
        ' <div class="sec">${S.searches.length?`<div class="sech"><h2>সাম্প্রতিক খোঁজ</h2><button class="more" data-act="clearsearch">মুছুন</button></div><div class="hist">${S.searches.map(s=>`<button data-act="dosearch" data-q="${esc(s)}">${esc(s)}</button>`).join("")}</div>`:""}\n'
        ' <div class="sech" style="margin-top:14px"><h2>জনপ্রিয় ক্যাটাগরি</h2></div><div class="hist">${categories().map(c=>`<button data-act="dosearch" data-q="${esc(c)}">${esc(c)}</button>`).join("")}</div></div>`}</div>`;\n'
        '}',
        'function kzSearchMatch(q){\n'
        ' const term=(q||"").trim().toLowerCase();if(!term)return[];\n'
        ' const tokens=term.split(/\\s+/).filter(Boolean);\n'
        ' const compact=term.replace(/[^a-z0-9\\u0980-\\u09ff]+/g,"");\n'
        ' const seen=new Set(),all=[];\n'
        ' for(const p of [...S.products,...(S.sourcing||[])]){const id=String(p.id);if(!seen.has(id)){seen.add(id);all.push(p)}}\n'
        ' const scored=[];\n'
        ' for(const p of all){\n'
        '  const ttl=(p.n||"").toLowerCase();\n'
        '  const hay=(ttl+" "+(p.c||"")+" "+(p.seller||"")+" "+(p.desc||"")).toLowerCase();\n'
        '  const allTok=tokens.every(tk=>hay.includes(tk));\n'
        '  const cmpHay=compact.length>=3?(ttl+" "+(p.c||"").toLowerCase()).replace(/[^a-z0-9\\u0980-\\u09ff]+/g,""):"";\n'
        '  const cmpHit=compact.length>=3&&cmpHay.includes(compact);\n'
        '  if(!allTok&&!cmpHit)continue;\n'
        '  const score=ttl.includes(term)?3:(tokens.every(tk=>ttl.includes(tk))||cmpHit)?2:1;\n'
        '  scored.push({p,score});\n'
        ' }\n'
        ' const sk=S.sort||"sold";\n'
        ' if(sk!=="sold")return sortList(scored.map(x=>x.p));\n'
        ' scored.sort((a,b)=>(b.score-a.score)||((b.p.sold||0)-(a.p.sold||0))||(Number(b.p.id||0)-Number(a.p.id||0)));\n'
        ' return scored.map(x=>x.p);\n'
        '}\n'
        'function kzSearchResultsHtml(q){\n'
        ' const term=(q||"").trim();\n'
        ' if(!term)return `<div class="sec">${S.searches.length?`<div class="sech"><h2>সাম্প্রতিক খোঁজ</h2><button class="more" data-act="clearsearch">মুছুন</button></div><div class="hist">${S.searches.map(s=>`<button data-act="dosearch" data-q="${esc(s)}">${esc(s)}</button>`).join("")}</div>`:""}<div class="sech" style="margin-top:14px"><h2>জনপ্রিয় ক্যাটাগরি</h2></div><div class="hist">${categories().map(c=>`<button data-act="dosearch" data-q="${esc(c)}">${esc(c)}</button>`).join("")}</div></div>`;\n'
        ' const res=kzSearchMatch(term),lim=S.searchShown||48,shown=res.slice(0,lim),rem=Math.max(0,res.length-lim);\n'
        ' return `<div class="kz-srch-meta"><span><b>${res.length.toLocaleString("en-US")}</b> products found</span>${res.length>lim?`<span>Showing ${shown.length} of ${res.length.toLocaleString("en-US")}</span>`:""}</div>${res.length>1?sortBar():""}${shown.length?grid(shown):empty("","No products found for this search. Try another keyword or spelling.")}${rem?`<div style="text-align:center;padding:16px 12px 26px"><button type="button" class="btn out" data-act="searchmore" style="display:inline-flex;flex:none">Load More (${rem.toLocaleString("en-US")} more)</button></div>`:""}`;\n'
        '}\n'
        'function kzRefreshSearchDom(v){\n'
        ' const sr=$("#sres");if(sr)sr.innerHTML=kzSearchResultsHtml(v);\n'
        ' const clr=$("#kzSearchClr");if(clr)clr.classList.toggle("hide",!(v||"").trim());\n'
        '}\n'
        'function pSearch(q){\n'
        ' return `${header({back:true,search:`<div class="searchwrap kz-sw-live"><label class="searchbox live">${I.search}<input id="q" type="search" enterkeyhint="search" placeholder="Search products…" value="${esc(q||"")}" autocomplete="off"></label><button id="kzSearchClr" class="kz-srch-clr${(q||"").trim()?"":" hide"}" type="button" aria-label="Clear search">✕</button><button class="kzai-inline" type="button" aria-label="Open Klynzo AI">✦</button></div>`,cartBtn:false})}\n'
        ' <div class="page nonav" id="sres">${kzSearchResultsHtml(q)}</div>`;\n'
        '}',
        'pSearch() smart engine',
        'function kzSearchMatch(',
    )

    # 20. Protect #/search from route("bg") wiping typed text & focus, and keep #/cats smooth
    must_replace(
        ' if(soft==="bg"&&["me","orders","login","checkout","done"].includes(k))return;',
        ' if(soft==="bg"&&k==="search"){const qEl=$("#q");if(qEl)kzRefreshSearchDom(qEl.value);return;}\n if(soft==="bg"&&["me","orders","login","checkout","done"].includes(k))return;\n const _kzCatsS=k==="cats"?(document.querySelector(".side")?.scrollTop||0):0;\n const _kzCatsM=k==="cats"?(document.querySelector(".split .main")?.scrollTop||0):0;',
        'route("bg") guard search',
        'if(soft==="bg"&&k==="search")',
    )

    # 21. Fix after(k) search input debounce, immediate Enter, and Clear button
    must_replace(
        'const q=$("#q");if(q){if(!q.value)q.focus();let t;q.oninput=()=>{clearTimeout(t);t=setTimeout(()=>{const v=q.value.trim();history.replaceState(null,"","#/search"+(v?"?q="+encodeURIComponent(v):""));const tmp=document.createElement("div");tmp.innerHTML=pSearch(v);$("#sres").innerHTML=tmp.querySelector("#sres").innerHTML},120)};q.onkeydown=e=>{if(e.key==="Enter"){const v=q.value.trim();if(v){S.searches=[v,...S.searches.filter(x=>x!==v)].slice(0,8);ls.set("kz.searches",S.searches)}q.blur()}}}',
        'const q=$("#q");if(q){if(!q.value)q.focus();let t;const applySearch=(v)=>{const clean=(v||"").trim();history.replaceState(null,"","#/search"+(clean?"?q="+encodeURIComponent(clean):""));kzRefreshSearchDom(clean)};q.oninput=()=>{S.searchShown=48;const clr=$("#kzSearchClr");if(clr)clr.classList.toggle("hide",!q.value.trim());clearTimeout(t);t=setTimeout(()=>applySearch(q.value),100)};q.onkeydown=e=>{if(e.key==="Enter"){clearTimeout(t);const v=q.value.trim();applySearch(v);if(v){S.searches=[v,...S.searches.filter(x=>x!==v)].slice(0,8);ls.set("kz.searches",S.searches)}q.blur()}};const clr=$("#kzSearchClr");if(clr)clr.onclick=()=>{clearTimeout(t);q.value="";S.searchShown=48;applySearch("");q.focus()}}',
        'after() search wiring',
        'const applySearch=',
    )

    # 22. Synchronous focus on #/search tap for iOS / iPad Safari + mark forward navigation & reset pagination
    must_replace(
        'const go=h=>{location.hash=h};',
        'const go=h=>{window._kzNavFwd=true;S.listShown=48;S.catShown=36;S.searchShown=48;if(h==="#/home"&&(location.hash==="#/home"||!location.hash)){$("#app")?.scrollTo({top:0,behavior:"smooth"});return}if(h==="#/search"&&location.hash!=="#/search"){history.pushState(null,"",location.pathname+location.search+h);route();const q=$("#q");if(q){q.focus();try{q.setSelectionRange(q.value.length,q.value.length)}catch{}}return}location.hash=h};',
        'go() sync search focus',
        'window._kzNavFwd=true;',
    )

    # 23. Never jump to stale scroll offset on fresh open, reload, or forward navigation + restore #/cats pane scroll on bg sync
    must_replace(
        'if(soft)root.scrollTo(0,y);else root.scrollTo(0,ls.get("kz.sc."+h,0)||0);',
        'if(soft)root.scrollTo(0,y);else{const fwd=window._kzNavFwd;window._kzNavFwd=false;root.scrollTo(0,fwd?0:((window._kzScMem&&window._kzScMem[h])||0));}\n if(soft==="bg"&&k==="cats"){const sd=document.querySelector(".side");if(sd)sd.scrollTop=_kzCatsS;const mn=document.querySelector(".split .main");if(mn)mn.scrollTop=_kzCatsM;}',
        'route() session scroll memory',
        'window._kzScMem',
    )

    # 24. Store scroll offsets in-memory only & purge legacy kz.sc.* localStorage entries
    must_replace(
        '$("#app").addEventListener("scroll",()=>{if(!window._scT)window._scT=setTimeout(()=>{window._scT=0;try{ls.set("kz.sc."+(location.hash||"#/home"),$("#app").scrollTop)}catch{}},300)},{passive:true});',
        'window._kzScMem={};try{Object.keys(localStorage).forEach(k=>{if(k.startsWith("kz.sc."))localStorage.removeItem(k)})}catch{}\n$("#app").addEventListener("scroll",()=>{if(!window._scT)window._scT=setTimeout(()=>{window._scT=0;window._kzScMem[location.hash||"#/home"]=$("#app").scrollTop},200)},{passive:true});',
        'scroll listener in-memory only',
        'window._kzScMem={}',
    )

    # 25. Sort categories() by descending product count (biggest categories first on Home & #/cats)
    must_replace(
        'function categories(){const m=new Map();S.products.forEach(p=>m.set(p.c,(m.get(p.c)||0)+1));return[...m.keys()]}',
        'function categories(){const m=new Map();S.products.forEach(p=>{const c=(p.c||"Other").trim();m.set(c,(m.get(c)||0)+1)});return[...m.entries()].sort((a,b)=>b[1]-a[1]).map(x=>x[0])}',
        'categories() sorted desc',
        '.sort((a,b)=>b[1]-a[1])',
    )

    # 26. Paginate pCats() to 36 initial cards + Load More + sortBar + item counts (fixes #/cats freeze!)
    must_replace(
        'function pCats(){\n'
        ' const cats=categories();if(!S.catSel||!cats.includes(S.catSel))S.catSel=cats[0]||"";\n'
        ' const list=S.products.filter(p=>p.c===S.catSel);\n'
        ' return `${header({title:"ক্যাটাগরি"})}<div class="page">${offlineBar()}${cats.length?`<div class="split"><div class="side">${cats.map(c=>`<button class="${c===S.catSel?"on":""}" data-act="selcat" data-c="${esc(c)}">${esc(c)}</button>`).join("")}</div><div class="main"><div class="sech"><h2>${esc(S.catSel)}</h2><small>${bn(list.length)}টি পণ্য</small></div>${grid(list)}</div></div>`:empty("🏷️","কোনো ক্যাটাগরি নেই")}</div>${nav("cats")}`;\n'
        '}',
        'function pCats(){\n'
        ' const cats=categories();if(!S.catSel||!cats.includes(S.catSel))S.catSel=cats[0]||"";\n'
        ' const counts=new Map();S.products.forEach(p=>{const c=(p.c||"Other").trim();counts.set(c,(counts.get(c)||0)+1)});\n'
        ' const full=sortList(S.products.filter(p=>(p.c||"Other").trim()===S.catSel));\n'
        ' const lim=S.catShown||36,shown=full.slice(0,lim),rem=Math.max(0,full.length-lim);\n'
        ' return `${header({title:"ক্যাটাগরি"})}<div class="page kz-cats-page">${offlineBar()}${cats.length?`<div class="split"><div class="side">${cats.map(c=>`<button class="${c===S.catSel?"on":""}" data-act="selcat" data-c="${esc(c)}" data-cnt="${counts.get(c)||0}">${esc(c)}</button>`).join("")}</div><div class="main"><div class="sech"><h2>${esc(S.catSel)}</h2><small>${full.length.toLocaleString("en-US")} items</small></div>${full.length>1?sortBar():""}${shown.length?grid(shown):empty("","No products in this category")}${rem?`<div style="text-align:center;padding:16px 10px 26px"><button type="button" class="btn out" data-act="catmore" style="display:inline-flex;flex:none">Load More (${rem.toLocaleString("en-US")} more)</button></div>`:""}</div></div>`:empty("","কোনো ক্যাটাগরি নেই")}</div>${nav("cats")}`;\n'
        '}',
        'pCats() paginated & sorted',
        'kz-cats-page',
    )

    # 27. Trim category name in #/cat/<name> route matching & handle selcat cleanly with scroll preservation
    must_replace(
        'case"cat":html=pList(arg,S.products.filter(p=>p.c===arg));break;',
        'case"cat":html=pList(arg,S.products.filter(p=>(p.c||"Other").trim()===arg.trim()));break;',
        'case"cat" trim',
        '.trim()===arg.trim()',
    )
    must_replace(
        'case"selcat":S.catSel=el.dataset.c;route(true);break;',
        'case"selcat":S.catSel=el.dataset.c;S.catShown=36;{const sTop=document.querySelector(".side")?.scrollTop||0;route(true);const restore=()=>{const sd=document.querySelector(".side");if(sd)sd.scrollTop=sTop;const mn=document.querySelector(".split .main");if(mn)mn.scrollTop=0;};restore();requestAnimationFrame(restore);}break;',
        'case"selcat" reset & preserve scroll',
        'S.catShown=36;{const sTop=',
    )

    app_js.write_text(js, encoding="utf-8")
