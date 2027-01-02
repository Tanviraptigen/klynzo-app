import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
ent_block = r"""
<style id="klynzo-erp-enterprise-style">
/* ─── STRICT MODULE ISOLATION: Never show other modules inside an open module ─── */
body.kz-os-inapp #portalView .erp-sidebar{display:none!important}
body.kz-os-inapp #portalView .erp-shell{grid-template-columns:minmax(0,1fr)!important;gap:0!important}
body.kz-os-inapp #kzOsDock{display:none!important}
body.kz-os-inapp #portalView{padding:60px 14px 20px!important;max-width:1440px!important}
body.kz-os-inapp.kz-ent-mode #portalView .erp-shell{display:none!important}

/* Refined Glass Surface for all standard modules */
body.kz-os-inapp #portalView .erp-content>.panel{
  background:rgba(255,255,255,.78)!important;backdrop-filter:blur(24px) saturate(150%)!important;
  -webkit-backdrop-filter:blur(24px) saturate(150%)!important;
  border:1px solid rgba(255,255,255,.85)!important;border-radius:20px!important;
  box-shadow:0 16px 40px -28px rgba(15,23,42,.28)!important;
}
body.kz-os-dark.kz-os-inapp #portalView .erp-content>.panel{
  background:rgba(15,23,42,.82)!important;border-color:rgba(148,163,184,.2)!important;
}

/* Topbar Hamburger Menu Button */
#kzEntMenuBtn{
  display:none;width:32px;height:32px;border:0;border-radius:9px;
  background:transparent;color:#0f172a;font-size:18px;cursor:pointer;
  align-items:center;justify-content:center;flex-shrink:0;
}
#kzEntMenuBtn:hover{background:rgba(15,23,42,.07)}
body.kz-os-dark #kzEntMenuBtn{color:#f8fafc}
body.kz-os-inapp.kz-ent-mode #kzEntMenuBtn{display:inline-flex}

/* ─── ENTERPRISE GLASS MODULE SHELL (#kzEntApp) ─── */
#kzEntApp{
  display:none;grid-template-columns:62px minmax(0,1fr);gap:12px;align-items:start;
  min-height:calc(100vh - 82px);font-family:"DM Sans",Inter,system-ui,sans-serif;
}
body.kz-os-inapp.kz-ent-mode #kzEntApp{display:grid}
#kzEntApp.rail-wide{grid-template-columns:216px minmax(0,1fr)}

/* Module-Scoped Sub-Navigation Rail */
#kzSubRail{
  position:sticky;top:62px;display:flex;flex-direction:column;gap:5px;padding:10px 7px;
  border-radius:18px;background:rgba(255,255,255,.74);
  backdrop-filter:blur(22px) saturate(160%);-webkit-backdrop-filter:blur(22px) saturate(160%);
  border:1px solid rgba(255,255,255,.88);box-shadow:0 10px 28px -20px rgba(15,23,42,.25);
}
body.kz-os-dark #kzSubRail{background:rgba(15,23,42,.82);border-color:rgba(148,163,184,.2)}
.kz-sr-btn{
  display:flex;align-items:center;gap:10px;height:44px;padding:0 11px;border-radius:12px;
  border:0;background:transparent;color:#334155;cursor:pointer;font-family:inherit;
  font-size:13px;font-weight:650;white-space:nowrap;overflow:hidden;transition:background .14s,color .14s;
}
#kzEntApp:not(.rail-wide) .kz-sr-btn{justify-content:center;padding:0}
#kzEntApp:not(.rail-wide) .kz-sr-lbl{display:none}
.kz-sr-btn svg{width:20px;height:20px;flex-shrink:0}
.kz-sr-btn:hover{background:rgba(15,23,42,.06);color:#0f172a}
.kz-sr-btn.active{background:#dbeafe;color:#1d4ed8;box-shadow:inset 3px 0 0 #2563eb}
body.kz-os-dark .kz-sr-btn{color:#94a3b8}
body.kz-os-dark .kz-sr-btn:hover{background:rgba(255,255,255,.08);color:#f8fafc}
body.kz-os-dark .kz-sr-btn.active{background:rgba(37,99,235,.22);color:#60a5fa;box-shadow:inset 3px 0 0 #3b82f6}

/* Enterprise Main Frosted Canvas */
#kzEntMain{
  min-width:0;border-radius:20px;padding:18px 20px;
  background:rgba(255,255,255,.76);backdrop-filter:blur(24px) saturate(150%);
  -webkit-backdrop-filter:blur(24px) saturate(150%);
  border:1px solid rgba(255,255,255,.88);box-shadow:0 16px 40px -28px rgba(15,23,42,.26);
  color:#0f172a;display:grid;gap:16px;align-content:start;
}
#kzEntMain>*{min-width:0;max-width:100%}
body.kz-os-dark #kzEntMain{background:rgba(15,23,42,.82);border-color:rgba(148,163,184,.2);color:#e2e8f0}

/* Shared Enterprise Surface Components */
.kz-e-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.kz-e-title{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.kz-e-title h2{margin:0;font-size:17px;font-weight:800;letter-spacing:-.02em;color:#0f172a}
.kz-e-title span{font-size:12.5px;color:#64748b;font-weight:500}
body.kz-os-dark .kz-e-title h2{color:#f8fafc}
body.kz-os-dark .kz-e-title span{color:#94a3b8}

.kz-e-seg{display:inline-flex;align-items:center;padding:3px;border-radius:11px;background:rgba(255,255,255,.7);border:1px solid #dbe2ea;gap:2px;max-width:100%;overflow-x:auto;scrollbar-width:none}
.kz-e-seg::-webkit-scrollbar{display:none}
body.kz-os-dark .kz-e-seg{background:#0f172a;border-color:#334155}
.kz-e-seg button{height:29px;padding:0 11px;border:0;border-radius:8px;background:transparent;color:#334155;font-family:inherit;font-size:12px;font-weight:700;cursor:pointer;flex:0 0 auto;white-space:nowrap}
.kz-e-seg button.active{background:#dbeafe;color:#1d4ed8}
body.kz-os-dark .kz-e-seg button{color:#94a3b8}
body.kz-os-dark .kz-e-seg button.active{background:#1e3a8a;color:#93c5fd}

.kz-e-card{
  background:rgba(255,255,255,.72);border:1px solid rgba(203,213,225,.75);
  border-radius:16px;padding:15px 16px;display:grid;gap:12px;min-width:0;
}
body.kz-os-dark .kz-e-card{background:rgba(15,23,42,.68);border-color:#334155}

/* 2x5 Seamless Sales KPI Matrix (IMG_4014) */
.kz-kpi-matrix{
  display:grid;grid-template-columns:repeat(5,minmax(0,1fr));
  background:rgba(255,255,255,.72);border:1px solid rgba(203,213,225,.8);
  border-radius:16px;overflow:hidden;
}
body.kz-os-dark .kz-kpi-matrix{background:rgba(15,23,42,.68);border-color:#334155}
.kz-km-cell{
  display:flex;align-items:center;gap:11px;padding:13px 14px;
  border-right:1px solid rgba(203,213,225,.55);border-bottom:1px solid rgba(203,213,225,.55);
}
body.kz-os-dark .kz-km-cell{border-color:#1e293b}
.kz-km-cell:nth-child(5n){border-right:0}
.kz-km-cell:nth-last-child(-n+5){border-bottom:0}
.kz-km-ico{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;color:#2563eb;background:rgba(37,99,235,.09);flex-shrink:0}
body.kz-os-dark .kz-km-ico{color:#60a5fa;background:rgba(59,130,246,.16)}
.kz-km-ico svg{width:17px;height:17px}
.kz-km-cell small{display:block;font-size:11.5px;color:#64748b;font-weight:600}
.kz-km-cell b{display:block;font-size:16.5px;font-weight:800;color:#0f172a;margin-top:1px;letter-spacing:-.02em}
body.kz-os-dark .kz-km-cell small{color:#94a3b8}
body.kz-os-dark .kz-km-cell b{color:#f8fafc}

/* Revenue 3-Col Strip */
.kz-rev-strip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid rgba(203,213,225,.55);border-bottom:1px solid rgba(203,213,225,.55)}
body.kz-os-dark .kz-rev-strip{border-color:#1e293b}
.kz-rev-strip>div{padding:11px 14px;border-right:1px solid rgba(203,213,225,.55)}
body.kz-os-dark .kz-rev-strip>div{border-color:#1e293b}
.kz-rev-strip>div:last-child{border-right:0}
.kz-rev-strip small{display:block;font-size:11.5px;color:#64748b;font-weight:600}
.kz-rev-strip b{display:block;font-size:17px;font-weight:800;margin-top:2px}

/* Charts & Horizontal Bars */
.kz-e-2col{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.kz-hbar-list{display:grid;gap:10px}
.kz-hbar-row{display:grid;grid-template-columns:138px minmax(0,1fr) 68px;gap:10px;align-items:center;font-size:12.5px}
.kz-hbar-name{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#334155;font-weight:600}
body.kz-os-dark .kz-hbar-name{color:#cbd5e1}
.kz-hbar-track{height:10px;border-radius:999px;background:rgba(148,163,184,.2);overflow:hidden}
.kz-hbar-fill{height:100%;border-radius:999px}
.kz-donut-wrap{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.kz-donut-leg{display:grid;gap:8px;flex:1;min-width:150px}
.kz-donut-item{display:flex;align-items:center;justify-content:space-between;font-size:12.5px;padding:6px 10px;border-radius:10px;background:rgba(255,255,255,.55);border:1px solid rgba(203,213,225,.5)}
body.kz-os-dark .kz-donut-item{background:rgba(30,41,59,.65);border-color:#334155}

/* ─── MULTI-TAB POS TERMINAL (IMG_4015) ─── */
.kz-epos-layout{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:14px;align-items:start}
.kz-epos-tabs{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;padding-bottom:10px;border-bottom:1px solid rgba(203,213,225,.6)}
body.kz-os-dark .kz-epos-tabs{border-color:#334155}
.kz-epos-tlist{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.kz-epos-tab{height:34px;padding:0 12px;border-radius:10px;border:1px solid transparent;background:transparent;color:#475569;font-family:inherit;font-size:12.5px;font-weight:750;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.kz-epos-tab.active{background:rgba(37,99,235,.1);color:#1d4ed8;border-bottom:2px solid #2563eb}
body.kz-os-dark .kz-epos-tab{color:#94a3b8}
body.kz-os-dark .kz-epos-tab.active{background:rgba(59,130,246,.2);color:#93c5fd}
.kz-epos-badge{min-width:19px;height:19px;padding:0 5px;border-radius:999px;background:#2563eb;color:#fff;font-size:10.5px;font-weight:800;display:inline-grid;place-items:center}
.kz-epos-searchrow{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.kz-epos-searchrow input{flex:1;min-width:200px;height:40px;padding:0 14px;border-radius:12px;border:1.5px solid #93c5fd;background:rgba(255,255,255,.88);font-family:inherit;font-size:13.5px;outline:none}
body.kz-os-dark .kz-epos-searchrow input{background:#0f172a;border-color:#3b82f6;color:#f8fafc}
.kz-epos-cat{height:34px;padding:0 13px;border-radius:999px;border:1px solid #cbd5e1;background:rgba(255,255,255,.72);color:#334155;font-family:inherit;font-size:12px;font-weight:750;cursor:pointer}
.kz-epos-cat.active{background:linear-gradient(135deg,#2563eb,#1d4ed8);border-color:#1d4ed8;color:#fff}
body.kz-os-dark .kz-epos-cat:not(.active){background:#1e293b;border-color:#334155;color:#cbd5e1}

/* Visual POS Product Cards (IMG_4015) */
.kz-epos-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:12px}
.kz-epos-card{
  background:rgba(255,255,255,.88);border:1px solid rgba(203,213,225,.8);border-radius:16px;
  padding:9px;display:grid;gap:7px;transition:transform .14s,box-shadow .14s;cursor:pointer;
}
.kz-epos-card:hover{transform:translateY(-2px);box-shadow:0 12px 24px -16px rgba(15,23,42,.3)}
body.kz-os-dark .kz-epos-card{background:#0f172a;border-color:#334155}
.kz-epos-pic{
  position:relative;height:122px;border-radius:12px;overflow:hidden;
  background:linear-gradient(145deg,#e2e8f0,#f8fafc);display:grid;place-items:center;
}
body.kz-os-dark .kz-epos-pic{background:linear-gradient(145deg,#1e293b,#0f172a)}
.kz-epos-pic img{width:100%;height:100%;object-fit:cover;display:block}
.kz-epos-mono{font-size:28px;font-weight:850;color:#64748b;letter-spacing:-.04em}
.kz-epos-stk{position:absolute;top:7px;left:7px;padding:2px 8px;border-radius:999px;background:#fff;color:#15803d;font-size:11px;font-weight:800;box-shadow:0 2px 6px rgba(0,0,0,.15)}
.kz-epos-inbag{position:absolute;top:7px;right:7px;width:22px;height:22px;border-radius:999px;background:#2563eb;color:#fff;font-size:11px;font-weight:800;display:grid;place-items:center}
.kz-epos-price{position:absolute;bottom:7px;left:7px;padding:3px 9px;border-radius:999px;background:rgba(15,23,42,.74);color:#fff;font-size:11.5px;font-weight:800;backdrop-filter:blur(6px)}
.kz-epos-plus{position:absolute;bottom:7px;right:7px;width:28px;height:28px;border-radius:999px;border:0;background:#2563eb;color:#fff;font-size:17px;font-weight:700;display:grid;place-items:center;cursor:pointer;box-shadow:0 4px 10px rgba(37,99,235,.4)}
.kz-epos-name{font-size:13px;font-weight:750;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#0f172a}
body.kz-os-dark .kz-epos-name{color:#f8fafc}
.kz-epos-bar{height:7px;border-radius:999px;background:#e2e8f0;overflow:hidden}
body.kz-os-dark .kz-epos-bar{background:#1e293b}
.kz-epos-bar i{display:block;height:100%;border-radius:999px;background:#22c55e}
.kz-epos-meta{display:flex;justify-content:space-between;font-size:11px;color:#64748b}

/* Right Cart Pane (IMG_4015) */
.kz-epos-cart{
  background:rgba(255,255,255,.78);border:1px solid rgba(203,213,225,.8);border-radius:16px;
  padding:14px;display:flex;flex-direction:column;gap:12px;min-height:540px;
}
body.kz-os-dark .kz-epos-cart{background:#0f172a;border-color:#334155}
.kz-epos-citems{flex:1;display:grid;gap:8px;align-content:start;max-height:310px;overflow-y:auto}
.kz-epos-ci{
  background:rgba(255,255,255,.92);border:1px solid #e2e8f0;border-radius:12px;
  padding:10px 11px;display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:8px;align-items:center;
}
body.kz-os-dark .kz-epos-ci{background:#1e293b;border-color:#334155}
.kz-epos-qty{display:inline-flex;align-items:center;gap:6px}
.kz-epos-qty button{width:24px;height:24px;border-radius:7px;border:1px solid #cbd5e1;background:transparent;color:inherit;font-weight:800;cursor:pointer}
.kz-epos-totbar{
  display:flex;justify-content:space-between;align-items:center;padding:12px 15px;
  border-radius:13px;background:linear-gradient(135deg,#2563eb,#1d4ed8);color:#fff;font-weight:800;font-size:17px;
}
.kz-epos-paybtn{
  width:100%;height:42px;border-radius:12px;border:0;background:#0f172a;color:#fff;
  font-family:inherit;font-size:13.5px;font-weight:800;cursor:pointer;
}
body.kz-os-dark .kz-epos-paybtn{background:#10b981}

/* Purchase Master-Detail (IMG_4013) */
.kz-epo-split{display:grid;grid-template-columns:360px minmax(0,1fr);gap:14px;align-items:start}
.kz-epo-left,.kz-epo-right{background:rgba(255,255,255,.72);border:1px solid rgba(203,213,225,.8);border-radius:16px;padding:14px;display:grid;gap:12px;min-width:0;overflow-x:auto}
body.kz-os-dark .kz-epo-left,body.kz-os-dark .kz-epo-right{background:rgba(15,23,42,.7);border-color:#334155}
.kz-epo-row{
  display:grid;grid-template-columns:1fr 1fr auto 74px;gap:8px;align-items:center;
  padding:10px;border-radius:10px;border:0;background:transparent;color:inherit;
  font-family:inherit;font-size:12.5px;text-align:left;cursor:pointer;width:100%;
}
.kz-epo-row:hover{background:rgba(37,99,235,.06)}
.kz-epo-row.active{background:#dbeafe;color:#0f172a;font-weight:700}
body.kz-os-dark .kz-epo-row.active{background:rgba(37,99,235,.25);color:#f8fafc}
.kz-epo-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.kz-epo-kpi{background:rgba(255,255,255,.82);border:1px solid rgba(203,213,225,.75);border-radius:13px;padding:12px;display:grid;gap:4px}
body.kz-os-dark .kz-epo-kpi{background:#0f172a;border-color:#334155}
.kz-epo-kpi small{font-size:11.5px;color:#64748b;font-weight:600}
.kz-epo-kpi b{font-size:19px;font-weight:850;letter-spacing:-.02em}

/* Enterprise Clean Table & Form Controls */
.kz-e-tbl{width:100%;border-collapse:collapse;font-size:13px}
.kz-e-tbl th{text-align:left;font-size:11.5px;font-weight:750;color:#64748b;padding:9px 10px;border-bottom:1px solid #cbd5e1}
.kz-e-tbl td{padding:10px;border-bottom:1px solid rgba(203,213,225,.5)}
body.kz-os-dark .kz-e-tbl th{border-color:#334155;color:#94a3b8}
body.kz-os-dark .kz-e-tbl td{border-color:#1e293b}
.kz-e-btn{height:34px;padding:0 13px;border-radius:10px;border:1px solid #cbd5e1;background:rgba(255,255,255,.85);color:#0f172a;font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.kz-e-btn.pri{background:#2563eb;border-color:#2563eb;color:#fff}
.kz-e-btn.ok{background:#059669;border-color:#059669;color:#fff}
.kz-e-btn.del{background:#fef2f2;border-color:#fecaca;color:#dc2626}
body.kz-os-dark .kz-e-btn:not(.pri):not(.ok):not(.del){background:#1e293b;border-color:#334155;color:#e2e8f0}
.kz-e-pill{display:inline-flex;align-items:center;padding:3px 9px;border-radius:999px;font-size:11px;font-weight:750;background:#e0f2fe;color:#0369a1}
.kz-e-pill.ok{background:#dcfce7;color:#15803d}
.kz-e-pill.warn{background:#fef3c7;color:#b45309}
.kz-e-pill.bad{background:#fee2e2;color:#b91c1c}
.kz-e-form{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;align-items:end;padding:14px;border-radius:14px;background:rgba(248,250,252,.8);border:1px solid #cbd5e1}
body.kz-os-dark .kz-e-form{background:#0f172a;border-color:#334155}
.kz-e-form label{display:grid;gap:4px;font-size:11.5px;font-weight:700;color:#475569}
body.kz-os-dark .kz-e-form label{color:#94a3b8}
.kz-e-form input,.kz-e-form select{height:36px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;background:#fff;color:#0f172a;font-family:inherit;font-size:13px}
body.kz-os-dark .kz-e-form input,body.kz-os-dark .kz-e-form select{background:#1e293b;border-color:#334155;color:#f8fafc}

.kz-e-pill.info{background:#dbeafe;color:#1d4ed8}
.kz-e-pill.proc{background:#e0e7ff;color:#4338ca}
.kz-e-pill.ship{background:#cffafe;color:#0e7490}
body.kz-os-dark .kz-e-pill.ok{background:rgba(16,185,129,.22);color:#6ee7b7}
body.kz-os-dark .kz-e-pill.warn{background:rgba(245,158,11,.22);color:#fcd34d}
body.kz-os-dark .kz-e-pill.bad{background:rgba(239,68,68,.22);color:#fca5a5}
body.kz-os-dark .kz-e-pill.info{background:rgba(59,130,246,.22);color:#93c5fd}
body.kz-os-dark .kz-e-pill.proc{background:rgba(99,102,241,.22);color:#c7d2fe}
body.kz-os-dark .kz-e-pill.ship{background:rgba(6,182,212,.22);color:#67e8f9}
.kz-ord-actbar{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.kz-ord-btn{height:32px;padding:0 11px;border-radius:9px;border:1px solid #cbd5e1;background:#fff;color:#0f172a;font:750 11.5px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.kz-ord-btn:disabled{opacity:.5;cursor:not-allowed}
.kz-ord-btn.conf{background:#2563eb;border-color:#2563eb;color:#fff}
.kz-ord-btn.proc{background:#4f46e5;border-color:#4f46e5;color:#fff}
.kz-ord-btn.ship{background:#0891b2;border-color:#0891b2;color:#fff}
.kz-ord-btn.deliv{background:#059669;border-color:#059669;color:#fff}
.kz-ord-btn.canc{background:#fef2f2;border-color:#fca5a5;color:#b91c1c}
.kz-ord-btn.pay{background:#0f172a;border-color:#0f172a;color:#fff}
.kz-ord-btn.sm{height:24px;padding:0 8px;font-size:11px;border-radius:7px}
body.kz-os-dark .kz-ord-btn{background:#1e293b;border-color:#334155;color:#f1f5f9}
body.kz-os-dark .kz-ord-btn.conf{background:#2563eb;border-color:#2563eb}
body.kz-os-dark .kz-ord-btn.proc{background:#4f46e5;border-color:#4f46e5}
body.kz-os-dark .kz-ord-btn.ship{background:#0891b2;border-color:#0891b2}
body.kz-os-dark .kz-ord-btn.deliv{background:#059669;border-color:#059669}
body.kz-os-dark .kz-ord-btn.canc{background:rgba(239,68,68,.15);border-color:rgba(239,68,68,.45);color:#fca5a5}
body.kz-os-dark .kz-ord-btn.pay{background:#334155;border-color:#475569;color:#f8fafc}
.kz-ord-inline-cf{height:24px;padding:0 8px;border-radius:7px;border:0;background:#2563eb;color:#fff;font:800 11px/1 inherit;cursor:pointer;white-space:nowrap}
.kz-ord-inline-cf:hover{background:#1d4ed8}
.kz-ord-inline-cf:disabled{opacity:.5;cursor:not-allowed}

@media(max-width:1080px){
  .kz-kpi-matrix{grid-template-columns:repeat(2,minmax(0,1fr))}
  .kz-e-2col,.kz-epos-layout,.kz-epo-split{grid-template-columns:minmax(0,1fr)}
  .kz-ord-split .kz-epo-right{order:-1}
  .kz-epo-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:720px){
  #kzEntApp,#kzEntApp.rail-wide{grid-template-columns:minmax(0,1fr)}
  #kzSubRail{position:static;flex-direction:row;overflow-x:auto;padding:6px}
  #kzEntApp:not(.rail-wide) .kz-sr-btn{width:42px;flex-shrink:0}
  .kz-rev-strip{grid-template-columns:minmax(0,1fr)}
  body.kz-ent-mode #kzOsTopbar .kz-os-brand span{display:none}
  body.kz-ent-mode #kzOsTopTitle{max-width:140px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  body.kz-ent-mode #kzOsCmdBtn,body.kz-ent-mode #kzOsAiBtn,body.kz-ent-mode #kzOsHomeBtn,body.kz-ent-mode #kzOsLogout{display:none!important}
}
</style>
<script id="klynzo-erp-enterprise">
(() => {
  if (document.getElementById('kzEntApp')) return;
  const portal = document.getElementById('portalView');
  if (!portal) return;

  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const taka = n => '৳' + Math.round(Number(n) || 0).toLocaleString('en-BD');
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const getProducts = () => {
    const isAdmin = (window.__kzErpRole === 'admin' || document.documentElement.dataset.kzRole === 'admin');
    if (!isAdmin) {
      return Array.isArray(window.__kzWsProducts) ? window.__kzWsProducts : [];
    }
    if (typeof products !== 'undefined' && Array.isArray(products) && products.length) return products;
    return [
      { id: 101, name: '58mm Thermal Printer', price: 2800, stock: 68, category: 'Hardware' },
      { id: 102, name: 'Klynzo Fingerprint Scanner', price: 2900, stock: 28, category: 'Hardware' },
      { id: 103, name: 'USB Barcode Scanner', price: 700, stock: 41, category: 'Hardware' },
      { id: 104, name: '10 pcs Thermal Paper Rolls', price: 350, stock: 98, category: 'Supplies' },
      { id: 105, name: 'Silk Noir Kurta', price: 2150, stock: 18, category: 'Fashion' },
      { id: 106, name: 'Atelier Leather Tote', price: 3890, stock: 12, category: 'Bags' },
    ];
  };
  const getOnlineOrders = () => {
    const isAdmin = (window.__kzErpRole === 'admin' || document.documentElement.dataset.kzRole === 'admin');
    const rawList = Array.isArray(window.__kzLiveOrders)
      ? window.__kzLiveOrders
      : ((typeof orders !== 'undefined' && Array.isArray(orders)) ? orders : []);
    if (isAdmin) return rawList;
    const uid = window.__kzErpUser?.id || '';
    const myProdIds = new Set((Array.isArray(window.__kzWsProducts) ? window.__kzWsProducts : []).map(p => String(p.id)));
    if (!uid && myProdIds.size === 0) return [];
    return rawList.filter(o =>
      (o.seller_id && String(o.seller_id) === String(uid)) ||
      (Array.isArray(o.items) && o.items.some(it => myProdIds.has(String(it.product_id || it.id || ''))))
    );
  };

  const POS_KEY = 'klynzo-erp-pos-sales-v1';
  const HELD_KEY = 'klynzo-erp-held-sales-v1';
  const RET_KEY = 'klynzo-erp-sales-returns-v1';
  const CUST_KEY = 'klynzo-erp-customers-v1';
  const PO_KEY = 'klynzo-erp-purchase-orders-v1';
  const SPR_KEY = 'klynzo-erp-purchase-spr-v1';
  const SUP_KEY = 'klynzo-erp-suppliers-v1';
  const PRET_KEY = 'klynzo-erp-purchase-returns-v1';
  const HRM_KEY = 'klynzo-erp-hrm-v1';
  const PAY_KEY = 'klynzo-erp-payroll-paid-v1';
  const EXP_KEY = 'klynzo-erp-expenses-v1';

  // Crisp SVG icons for module-scoped sub-rails & KPIs
  const IC = {
    chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M3 3v18h18"/><path d="m7 14 4-4 3 3 5-6"/></svg>',
    cart:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="20" r="1"/><circle cx="18" cy="20" r="1"/><path d="M2 3h3l2.6 12a2 2 0 0 0 2 1.5h8.7a2 2 0 0 0 2-1.6L22 7H6"/></svg>',
    inv:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h6M7 17h4"/></svg>',
    ret:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></svg>',
    pause: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/></svg>',
    users: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-5 6-5s6 1.7 6 5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 15c2.2 0 4 1.2 4 4"/></svg>',
    doc:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
    bldg:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M9 21v-3h6v3"/></svg>',
    fp:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M12 10a2 2 0 0 0-2 2c0 1.2-.1 2.6-.3 4M14 13c0 2.4 0 6.2-1 8.5M2 12a10 10 0 0 1 18-6M5 19c.6-1.5 1-4 1-7a6 6 0 0 1 12 0v2"/></svg>',
    cash:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/></svg>',
    pct:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/></svg>',
    ok:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.3 2.3 4.7-5"/></svg>',
    clk:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    x:     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="m15 9-6 6M9 9l6 6"/></svg>',
    box:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/></svg>',
    bell:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>',
    tag:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M20.59 13.41 13.42 20.58a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82Z"/><circle cx="7" cy="7" r="1.2"/></svg>',
    code:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 5v14M8 5v14M11 5v14M15 5v14M18 5v14M20 5v14"/></svg>',
    truck: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
    mega:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m3 11 18-5v12L3 13v-2Z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>',
    board: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="2.5"/><path d="M9 3v18M15 3v18"/></svg>',
    list:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
    grid:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/></svg>',
    calc:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h2M14 11h2M8 15h2M14 15h2M8 19h8"/></svg>',
    chat:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    help:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="m5.6 5.6 3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/></svg>',
    note:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
    store: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>',
    prt:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>',
    gear:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 0 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 0 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 0 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 0 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 0 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3h.1a1.6 1.6 0 0 0 1-1.5V3a2 2 0 0 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 0 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8v.1a1.6 1.6 0 0 0 1.5 1H21a2 2 0 0 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1Z"/></svg>',
    pal:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="13.5" cy="6.5" r=".8"/><circle cx="17.5" cy="10.5" r=".8"/><circle cx="8.5" cy="7.5" r=".8"/><circle cx="6.5" cy="12.5" r=".8"/><path d="M12 2a10 10 0 0 0 0 20c1.4 0 2-.9 2-2 0-.5-.2-1-.5-1.3-.3-.4-.5-.8-.5-1.4 0-1.1.9-2 2-2h2.4A4.6 4.6 0 0 0 22 10.7C22 5.9 17.5 2 12 2z"/></svg>',
  };

  // 1. Add ☰ Menu toggle to Topbar left (toggles sub-rail labels)
  const tl = document.querySelector('#kzOsTopbar .kz-os-tl');
  if (tl && !$('kzEntMenuBtn')) {
    const mb = document.createElement('button');
    mb.id = 'kzEntMenuBtn'; mb.type = 'button'; mb.title = 'Toggle module menu'; mb.textContent = '☰';
    tl.insertBefore(mb, tl.firstChild);
  }

  // 2. Mount Enterprise App Shell inside #portalView
  const entApp = document.createElement('div');
  entApp.id = 'kzEntApp';
  entApp.innerHTML = '<nav id="kzSubRail" aria-label="Module navigation"></nav><div id="kzEntMain"></div>';
  portal.appendChild(entApp);

  $('kzEntMenuBtn')?.addEventListener('click', () => entApp.classList.toggle('rail-wide'));

  // Module Sub-Nav Registry (STRICTLY scoped per module!)
  const SUBNAVS = {
    sales: {
      title: 'Sales Management',
      items: [
        ['analytics', 'Sales Analytics', IC.chart],
        ['pos',       'POS Terminal',    IC.cart],
        ['invoices',  'Sales Invoices',  IC.inv],
        ['returns',   'Returns & Refunds', IC.ret],
        ['held',      'Held Sales',      IC.pause],
        ['customers', 'Customers',       IC.users],
      ]
    },
    purchase: {
      title: 'Purchase Management',
      items: [
        ['orders',    'Purchase Orders', IC.inv],
        ['analytics', 'Purchase Analytics', IC.chart],
        ['spr',       'Requisitions (SPR)', IC.doc],
        ['suppliers', 'Suppliers',       IC.bldg],
        ['returns',   'Purchase Returns', IC.ret],
      ]
    },
    hrm: {
      title: 'HRM — People & Payroll',
      items: [
        ['overview',   'HRM Analytics',    IC.chart],
        ['staff',      'Staff Directory',  IC.users],
        ['attendance', 'Biometric Punch',  IC.fp],
        ['payroll',    'Payroll Sheet',    IC.cash],
      ]
    },
    accounting: {
      title: 'Accounting & Finance',
      items: [
        ['overview', 'Financial Summary',  IC.chart],
        ['expenses', 'Expenses Ledger',    IC.cash],
        ['payables', 'Payables & Due',     IC.inv],
        ['pnl',      'P&L Statement',      IC.doc],
      ]
    },
  };

  let curMod = '', curSub = '';
  let salesRange = 30, salesChFilter = 'all';
  let posTabs = [{ name: 'Sale 1', customer: 'Walk-in customer', payment: 'Cash', discount: 0, items: [] }];
  let posTabIdx = 0, posSearch = '', posCat = 'All';
  let poTab = 'All', poQ = '', poItemQ = '', poSelIdx = 0;

  const ensureSeedSales = () => {
    let pos = readJSON(POS_KEY, null);
    if (!Array.isArray(pos) || !pos.length) {
      const d = (ago) => new Date(Date.now() - ago * 86400000).toISOString();
      pos = [
        { id: 'KZ-2612-01', date: d(0), customer: 'Dedar Ahmed', payment: 'bKash', status: 'Completed', discount: 50, tax: 0, total: 2750, paid: 2750, items: [{ id: 101, name: '58mm Thermal Printer', qty: 1, price: 2800 }] },
        { id: 'KZ-2612-02', date: d(1), customer: 'Shaharia Afroz', payment: 'Cash', status: 'Completed', discount: 39, tax: 0, total: 3561, paid: 3561, items: [{ id: 102, name: 'Klynzo Fingerprint Scanner', qty: 1, price: 2900 }, { id: 103, name: 'USB Barcode Scanner', qty: 1, price: 700 }] },
        { id: 'KZ-2612-03', date: d(3), customer: 'Rahim Uddin', payment: 'Nagad', status: 'Pending', discount: 0, tax: 0, total: 2150, paid: 1000, items: [{ id: 105, name: 'Silk Noir Kurta', qty: 1, price: 2150 }] },
        { id: 'KZ-2612-04', date: d(5), customer: 'Nusrat Jahan', payment: 'Card', status: 'Completed', discount: 100, tax: 0, total: 3790, paid: 3790, items: [{ id: 106, name: 'Atelier Leather Tote', qty: 1, price: 3890 }] },
      ];
      saveJSON(POS_KEY, pos);
    }
    return pos;
  };

  const liveOrders = {
    STATUS_MAP: {
      pending: 'Pending',
      confirmed: 'Confirmed',
      processing: 'Processing',
      shipped: 'Shipping',
      completed: 'Completed',
      delivered: 'Completed',
      cancelled: 'Cancelled',
    },
    LABEL_TO_DB: {
      Pending: 'pending',
      Confirmed: 'confirmed',
      Processing: 'processing',
      Shipping: 'shipped',
      Completed: 'completed',
      Delivered: 'completed',
      Cancelled: 'cancelled',
    },
    pillClass(statusLabel) {
      const s = String(statusLabel || '').toLowerCase();
      if (s === 'completed' || s === 'delivered') return 'ok';
      if (s === 'confirmed') return 'info';
      if (s === 'processing') return 'proc';
      if (s === 'shipping' || s === 'shipped') return 'ship';
      if (s === 'cancelled') return 'bad';
      return 'warn';
    },
    displayLabel(statusLabel) {
      const s = String(statusLabel || '').toLowerCase();
      if (s === 'completed' || s === 'delivered') return 'Delivered';
      if (s === 'shipped' || s === 'shipping') return 'Shipping';
      if (s === 'confirmed') return 'Confirmed';
      if (s === 'processing') return 'Processing';
      if (s === 'cancelled') return 'Cancelled';
      return 'Pending';
    },
    list() {
      return getOnlineOrders();
    },
    syncGlobal(rows) {
      const arr = Array.isArray(rows) ? rows : [];
      window.__kzLiveOrders = arr;
      try {
        if (typeof orders !== 'undefined' && Array.isArray(orders)) {
          orders.splice(0, orders.length, ...arr);
        }
      } catch (e) {}
      return arr;
    },
    async fetch() {
      const sb = window.__kzErpClient;
      if (!sb) return { data: null, error: new Error('Supabase connection unavailable — sign in online first.') };
      const { data, error } = await sb.from('orders').select('*').order('created_at', { ascending: false }).limit(200);
      if (error) return { data: null, error };
      return { data: liveOrders.syncGlobal(data || []), error: null };
    },
    async update(rawId, patch) {
      const sb = window.__kzErpClient;
      if (!sb) return { data: null, error: new Error('Supabase connection unavailable — sign in online first.') };
      const { data, error } = await sb.from('orders').update(patch).eq('id', rawId).select().single();
      if (error) return { data: null, error };
      const cur = [...liveOrders.list()];
      const idx = cur.findIndex(o => String(o.id) === String(rawId));
      if (idx >= 0 && data) cur[idx] = { ...cur[idx], ...data };
      else if (data) cur.unshift(data);
      liveOrders.syncGlobal(cur);
      return { data: idx >= 0 ? cur[idx] : data, error: null };
    },
    updatePosStatus(id, statusLabel) {
      const pos = ensureSeedSales();
      const idx = pos.findIndex(s => String(s.id) === String(id));
      if (idx < 0) return null;
      pos[idx].status = statusLabel;
      if (statusLabel === 'Completed') pos[idx].paid = Number(pos[idx].total) || 0;
      saveJSON(POS_KEY, pos);
      return pos[idx];
    },
  };

  const getAllSales = () => {
    const pos = ensureSeedSales().map(s => ({
      id: s.id || 'POS-' + Math.random().toString(36).slice(2,6),
      rawId: s.id,
      isOnline: false,
      date: s.date || s.created_at || new Date().toISOString(),
      channel: 'POS',
      customer: s.customer || 'Walk-in customer',
      phone: s.phone || '',
      address: s.address || '',
      payment: s.payment || 'Cash',
      paymentStatus: (s.paid != null && Number(s.paid) >= Number(s.total || 0)) ? 'paid' : 'unpaid',
      status: liveOrders.STATUS_MAP[String(s.status || 'completed').toLowerCase()] || (s.status || 'Completed'),
      rawStatus: String(s.status || 'completed').toLowerCase(),
      discount: Number(s.discount) || 0,
      tax: Number(s.tax) || 0,
      total: Number(s.total) || 0,
      paid: s.paid != null ? Number(s.paid) : (Number(s.total) || 0),
      deliveryZone: 0,
      subtotal: Number(s.total) || 0,
      trackingNote: '',
      items: (Array.isArray(s.items) ? s.items : []).map(it => ({
        ...it,
        name: it.name || 'Item',
        qty: Number(it.quantity ?? it.qty ?? 1),
        price: Number(it.unit_price ?? it.price ?? 0),
      })),
    }));
    const onl = getOnlineOrders().map(o => {
      const rawSt = String(o.status || 'pending').toLowerCase();
      const rawItems = Array.isArray(o.items) ? o.items : (typeof o.items === 'string' ? (() => { try { return JSON.parse(o.items); } catch { return []; } })() : []);
      return {
        id: o.order_number || ('ORD-' + String(o.id || '').slice(0, 8).toUpperCase()),
        rawId: o.id,
        isOnline: true,
        date: o.created_at || new Date().toISOString(),
        channel: 'Online',
        customer: o.customer_name || o.email || 'Online Buyer',
        phone: o.phone || '',
        address: o.address || '',
        payment: o.payment_method || 'COD',
        paymentStatus: o.payment_status || 'unpaid',
        status: liveOrders.STATUS_MAP[rawSt] || 'Pending',
        rawStatus: rawSt,
        discount: Number(o.discount) || 0,
        tax: 0,
        deliveryZone: Number(o.delivery_zone || 60),
        subtotal: Number(o.subtotal || 0),
        total: Number(o.total) || 0,
        paid: (o.payment_status === 'paid' || rawSt === 'completed' || rawSt === 'delivered') ? (Number(o.total) || 0) : 0,
        trackingNote: o.tracking_note || '',
        items: rawItems.map(it => ({
          ...it,
          name: it.name || 'Item',
          qty: Number(it.quantity ?? it.qty ?? 1),
          price: Number(it.unit_price ?? it.price ?? 0),
        })),
      };
    });
    return [...pos, ...onl].sort((a, b) => new Date(b.date) - new Date(a.date));
  };

  // ─── SALES MANAGEMENT VIEWS (IMG_4014 & IMG_4015) ───
  const renderSalesAnalytics = () => {
    const now = Date.now();
    const cutoff = now - salesRange * 86400000;
    const all = getAllSales().filter(s => (new Date(s.date).getTime() || now) >= cutoff && (salesChFilter === 'all' || s.channel.toLowerCase() === salesChFilter));
    const rets = readJSON(RET_KEY, []);
    const rev = all.reduce((a, s) => a + s.total, 0);
    const avg = all.length ? rev / all.length : 0;
    const outst = all.reduce((a, s) => a + Math.max(0, s.total - s.paid), 0);
    const refAmt = rets.reduce((a, r) => a + (Number(r.amount) || 0), 0);
    const disc = all.reduce((a, s) => a + s.discount, 0);
    const tax = all.reduce((a, s) => a + s.tax, 0);
    const comp = all.filter(s => s.status === 'Completed').length;
    const pend = all.filter(s => s.status === 'Pending').length;
    const canc = all.filter(s => s.status === 'Cancelled').length + rets.length;
    const custSet = new Set(all.map(s => s.customer));

    const fmtD = d => d.toLocaleDateString('en-GB').replace(/\//g, '-');
    const rangeLbl = fmtD(new Date(cutoff)) + ' – ' + fmtD(new Date(now));

    // Build daily buckets for SVG chart (up to 14 visible bars for crisp readability)
    const daysCount = Math.min(salesRange, 14);
    const buckets = [];
    for (let i = daysCount - 1; i >= 0; i--) {
      const dt = new Date(now - i * 86400000);
      const key = dt.toISOString().slice(0, 10);
      const lbl = dt.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
      const val = all.filter(s => String(s.date).slice(0, 10) === key).reduce((a, s) => a + s.total, 0);
      buckets.push({ lbl, val });
    }
    const maxV = Math.max(...buckets.map(b => b.val), 1000);
    const svgW = 860, svgH = 150, padL = 46, padB = 30, plotW = svgW - padL - 16, plotH = svgH - padB - 14;
    const bw = Math.max(12, Math.floor(plotW / buckets.length) - 10);
    const barsSvg = buckets.map((b, i) => {
      const x = padL + i * (plotW / buckets.length) + 6;
      const h = Math.max(3, Math.round((b.val / maxV) * plotH));
      const y = 14 + plotH - h;
      return '<rect x="' + x + '" y="' + y + '" width="' + bw + '" height="' + h + '" rx="5" fill="url(#kzGradBar)"><title>' + esc(b.lbl) + ': ' + taka(b.val) + '</title></rect>' +
        '<text x="' + (x + bw / 2) + '" y="' + (svgH - 8) + '" text-anchor="middle" font-size="10" fill="#64748b">' + esc(b.lbl) + '</text>';
    }).join('');

    // Top products & Top customers
    const prodMap = {}, custMap = {}, payMap = {};
    all.forEach(s => {
      custMap[s.customer] = (custMap[s.customer] || 0) + s.total;
      payMap[s.payment] = (payMap[s.payment] || 0) + s.total;
      s.items.forEach(it => { prodMap[it.name] = (prodMap[it.name] || 0) + (Number(it.qty) || 1); });
    });
    const topProds = Object.entries(prodMap).sort((a, b) => b[1] - a[1]).slice(0, 5);
    const maxP = Math.max(...topProds.map(x => x[1]), 1);
    const topCusts = Object.entries(custMap).sort((a, b) => b[1] - a[1]).slice(0, 5);
    const maxC = Math.max(...topCusts.map(x => x[1]), 1);
    const payEntries = Object.entries(payMap).sort((a, b) => b[1] - a[1]);
    const maxPay = Math.max(...payEntries.map(x => x[1]), 1);

    // Order Status Donut
    const stTot = Math.max(1, comp + pend + canc);
    const cPct = (comp / stTot) * 100, pPct = (pend / stTot) * 100, xPct = (canc / stTot) * 100;

    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd">' +
        '<div class="kz-e-title"><h2>Sales analytics</h2><span>' + rangeLbl + '</span></div>' +
        '<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">' +
          '<div class="kz-e-seg" id="kzSaRange">' +
            [7, 30, 90, 365].map(d => '<button type="button" class="' + (salesRange === d ? 'active' : '') + '" data-srng="' + d + '">' + (d === 365 ? '12 months' : d + ' days') + '</button>').join('') +
          '</div>' +
          '<select id="kzSaCh" style="height:35px;border-radius:10px;border:1px solid #cbd5e1;padding:0 10px;font-size:12.5px;font-weight:700"><option value="all"' + (salesChFilter==='all'?' selected':'') + '>All Channels</option><option value="pos"' + (salesChFilter==='pos'?' selected':'') + '>POS Only</option><option value="online"' + (salesChFilter==='online'?' selected':'') + '>Online Only</option></select>' +
        '</div>' +
      '</div>' +
      '<div class="kz-kpi-matrix">' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.cash + '</div><div><small>Revenue</small><b>' + taka(rev) + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.inv + '</div><div><small>Avg. order value</small><b>' + taka(avg) + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.clk + '</div><div><small>Outstanding</small><b>' + taka(outst) + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.ret + '</div><div><small>Refunded</small><b>' + taka(refAmt) + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.pct + '</div><div><small>Discount</small><b>' + taka(disc) + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.cart + '</div><div><small>Orders</small><b>' + all.length + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.ok + '</div><div><small>Completed</small><b>' + comp + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.clk + '</div><div><small>Pending</small><b>' + pend + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.x + '</div><div><small>Refunded / cancelled</small><b>' + canc + '</b></div></div>' +
        '<div class="kz-km-cell"><div class="kz-km-ico">' + IC.users + '</div><div><small>Customers</small><b>' + custSet.size + '</b></div></div>' +
      '</div>' +
      '<div class="kz-e-card">' +
        '<div class="kz-e-hd"><b style="font-size:14px">Revenue &amp; Daily sales</b><span style="font-size:12px;color:#64748b">' + all.length + ' orders in period</span></div>' +
        '<div class="kz-rev-strip"><div><small>Revenue</small><b>' + taka(rev) + '</b></div><div><small>Discount</small><b>' + taka(disc) + '</b></div><div><small>Tax</small><b>' + taka(tax) + '</b></div></div>' +
        '<div style="width:100%;overflow-x:auto"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" style="width:100%;min-width:520px;height:155px;display:block">' +
          '<defs><linearGradient id="kzGradBar" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3b82f6"/><stop offset="100%" stop-color="#60a5fa" stop-opacity=".65"/></linearGradient></defs>' +
          '<line x1="' + padL + '" y1="14" x2="' + (svgW - 16) + '" y2="14" stroke="#cbd5e1" stroke-dasharray="3 3" stroke-opacity=".5"/>' +
          '<line x1="' + padL + '" y1="' + (14 + plotH / 2) + '" x2="' + (svgW - 16) + '" y2="' + (14 + plotH / 2) + '" stroke="#cbd5e1" stroke-dasharray="3 3" stroke-opacity=".5"/>' +
          '<line x1="' + padL + '" y1="' + (14 + plotH) + '" x2="' + (svgW - 16) + '" y2="' + (14 + plotH) + '" stroke="#94a3b8" stroke-opacity=".5"/>' +
          '<text x="' + (padL - 6) + '" y="18" text-anchor="end" font-size="10" fill="#64748b">' + taka(maxV) + '</text>' +
          '<text x="' + (padL - 6) + '" y="' + (14 + plotH) + '" text-anchor="end" font-size="10" fill="#64748b">৳0</text>' +
          barsSvg +
        '</svg></div>' +
      '</div>' +
      '<div class="kz-e-2col">' +
        '<div class="kz-e-card"><b style="font-size:14px">Top products</b><div class="kz-hbar-list">' +
          (topProds.length ? topProds.map(([n, q]) =>
            '<div class="kz-hbar-row"><span class="kz-hbar-name" title="' + esc(n) + '">' + esc(n) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round((q / maxP) * 100) + '%;background:#f59e0b"></div></div><b style="text-align:right">' + q + ' pcs</b></div>'
          ).join('') : '<span style="font-size:12.5px;color:#64748b">No product sales yet.</span>') +
        '</div></div>' +
        '<div class="kz-e-card"><b style="font-size:14px">Top customers</b><div class="kz-hbar-list">' +
          (topCusts.length ? topCusts.map(([n, amt]) =>
            '<div class="kz-hbar-row"><span class="kz-hbar-name" title="' + esc(n) + '">' + esc(n) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round((amt / maxC) * 100) + '%;background:#6366f1"></div></div><b style="text-align:right">' + taka(amt) + '</b></div>'
          ).join('') : '<span style="font-size:12.5px;color:#64748b">No customer sales yet.</span>') +
        '</div></div>' +
      '</div>' +
      '<div class="kz-e-2col">' +
        '<div class="kz-e-card"><b style="font-size:14px">Order status</b><div class="kz-donut-wrap">' +
          '<svg width="116" height="116" viewBox="0 0 42 42">' +
            '<circle cx="21" cy="21" r="15.9" fill="transparent" stroke="#e2e8f0" stroke-width="5"/>' +
            '<circle cx="21" cy="21" r="15.9" fill="transparent" stroke="#22c55e" stroke-width="5" stroke-dasharray="' + cPct + ' ' + (100 - cPct) + '" stroke-dashoffset="25"/>' +
            '<circle cx="21" cy="21" r="15.9" fill="transparent" stroke="#f59e0b" stroke-width="5" stroke-dasharray="' + pPct + ' ' + (100 - pPct) + '" stroke-dashoffset="' + (25 - cPct) + '"/>' +
            '<circle cx="21" cy="21" r="15.9" fill="transparent" stroke="#ef4444" stroke-width="5" stroke-dasharray="' + xPct + ' ' + (100 - xPct) + '" stroke-dashoffset="' + (25 - cPct - pPct) + '"/>' +
            '<text x="21" y="23" text-anchor="middle" font-size="8" font-weight="800" fill="currentColor">' + all.length + '</text>' +
          '</svg>' +
          '<div class="kz-donut-leg">' +
            '<div class="kz-donut-item"><span>🟢 Completed</span><b>' + comp + '</b></div>' +
            '<div class="kz-donut-item"><span>🟠 Pending</span><b>' + pend + '</b></div>' +
            '<div class="kz-donut-item"><span>🔴 Refunded / Cancelled</span><b>' + canc + '</b></div>' +
          '</div>' +
        '</div></div>' +
        '<div class="kz-e-card"><b style="font-size:14px">Revenue by payment method</b><div class="kz-hbar-list">' +
          (payEntries.length ? payEntries.map(([m, amt]) =>
            '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(m) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round((amt / maxPay) * 100) + '%;background:#0ea5e9"></div></div><b style="text-align:right">' + taka(amt) + '</b></div>'
          ).join('') : '<span style="font-size:12.5px;color:#64748b">No payment data yet.</span>') +
        '</div></div>' +
      '</div>';
  };

  const renderSalesPOS = () => {
    const tab = posTabs[posTabIdx] || posTabs[0];
    const held = readJSON(HELD_KEY, []);
    const prods = getProducts();
    const cats = ['All', ...new Set(prods.map(p => p.category || 'General'))];
    const filtered = prods.filter(p => {
      const nm = String(p.name || p.title || '').toLowerCase();
      const okQ = !posSearch || nm.includes(posSearch.toLowerCase()) || String(p.sku || '').toLowerCase().includes(posSearch.toLowerCase());
      const okC = posCat === 'All' || (p.category || 'General') === posCat;
      return okQ && okC;
    });
    const custs = ['Walk-in customer', ...readJSON(CUST_KEY, [{ name: 'Dedar Ahmed' }, { name: 'Shaharia Afroz' }, { name: 'Rahim Uddin' }]).map(c => c.name)];
    const sub = tab.items.reduce((a, it) => a + it.price * it.qty, 0);
    const tot = Math.max(0, sub - (Number(tab.discount) || 0));

    $('kzEntMain').innerHTML =
      '<div class="kz-epos-layout">' +
        '<div style="display:grid;gap:12px">' +
          '<div class="kz-epos-tabs">' +
            '<div class="kz-epos-tlist">' +
              posTabs.map((t, i) => '<button type="button" class="kz-epos-tab' + (i === posTabIdx ? ' active' : '') + '" data-ptab="' + i + '">🛒 ' + esc(t.name) + ' <span class="kz-epos-badge">' + t.items.reduce((s,x)=>s+x.qty,0) + '</span></button>').join('') +
              '<button type="button" class="kz-e-btn" id="kzEposNewTab" style="height:30px;padding:0 10px">+</button>' +
            '</div>' +
            '<div style="display:flex;gap:8px;align-items:center">' +
              '<button type="button" class="kz-e-btn" data-subnav="held">⏸ Held Sales (' + held.length + ')</button>' +
              '<button type="button" class="kz-e-btn" id="kzEposPrtSet">🖨 Printer</button>' +
            '</div>' +
          '</div>' +
          '<div class="kz-epos-searchrow">' +
            '<input id="kzEposQ" type="search" value="' + esc(posSearch) + '" placeholder="Scan a barcode or search products…">' +
            cats.map(c => '<button type="button" class="kz-epos-cat' + (posCat === c ? ' active' : '') + '" data-pcat="' + esc(c) + '">' + esc(c) + '</button>').join('') +
          '</div>' +
          '<div class="kz-epos-grid">' +
            filtered.map(pr => {
              const nm = pr.name || pr.title || 'Item';
              const price = Number(pr.sale_price ?? pr.price ?? 0);
              const stk = Number(pr.stock ?? 10);
              const inCart = tab.items.find(x => String(x.id) === String(pr.id))?.qty || 0;
              const img = pr.image || (Array.isArray(pr.images) && pr.images[0]) || '';
              const openStk = Math.max(stk + inCart, 1);
              const pct = Math.min(100, Math.round((Math.max(0, stk - inCart) / openStk) * 100));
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
                '<div class="kz-epos-meta"><span>Opening ' + openStk + '</span><span>Now ' + Math.max(0, stk - inCart) + '</span></div>' +
              '</div>';
            }).join('') +
          '</div>' +
        '</div>' +
        '<div class="kz-epos-cart">' +
          '<div style="display:grid;gap:6px"><small style="font-size:11px;font-weight:800;letter-spacing:.05em;color:#64748b">👤 CUSTOMER</small>' +
            '<select id="kzEposCust" style="height:36px;border-radius:10px;border:1px solid #cbd5e1;padding:0 10px;font-size:13px;font-weight:650">' +
              custs.map(c => '<option' + (tab.customer === c ? ' selected' : '') + '>' + esc(c) + '</option>').join('') +
            '</select>' +
          '</div>' +
          '<div class="kz-epos-citems">' +
            (tab.items.length ? tab.items.map((it, idx) =>
              '<div class="kz-epos-ci">' +
                '<div style="min-width:0"><b style="font-size:13px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(it.name) + '</b><small style="font-size:11.5px;color:#64748b">' + taka(it.price) + ' each</small></div>' +
                '<div class="kz-epos-qty"><button type="button" data-eqty="' + idx + ':-1">−</button><b>' + it.qty + '</b><button type="button" data-eqty="' + idx + ':1">+</button></div>' +
                '<div style="display:flex;align-items:center;gap:6px"><b style="font-size:13px">' + taka(it.price * it.qty) + '</b><button type="button" data-edel="' + idx + '" style="border:0;background:transparent;color:#ef4444;cursor:pointer;font-size:14px">🗑</button></div>' +
              '</div>'
            ).join('') : '<div style="text-align:center;padding:34px 10px;color:#94a3b8;font-size:13px">Click any product card to add to ' + esc(tab.name) + '</div>') +
          '</div>' +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">' +
            '<select id="kzEposPayM" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 8px;font-size:12.5px;font-weight:700">' +
              ['Cash','bKash','Nagad','Card'].map(m => '<option' + (tab.payment === m ? ' selected' : '') + '>' + m + '</option>').join('') +
            '</select>' +
            '<input id="kzEposDisc" type="number" min="0" value="' + (tab.discount || 0) + '" placeholder="Discount ৳" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 10px;font-size:12.5px">' +
          '</div>' +
          '<div style="display:flex;justify-content:space-between;font-size:13px;color:#64748b"><span>Subtotal</span><b>' + taka(sub) + '</b></div>' +
          '<div class="kz-epos-totbar"><span>Total</span><span>' + taka(tot) + '</span></div>' +
          '<div style="display:grid;grid-template-columns:auto 1fr;gap:8px">' +
            '<button type="button" class="kz-e-btn" id="kzEposHoldBtn" style="height:42px">⏸ Hold</button>' +
            '<button type="button" class="kz-epos-paybtn" id="kzEposCheckout">✓ Complete Sale &amp; Print</button>' +
          '</div>' +
        '</div>' +
      '</div>';
  };

  const renderSalesInvoices = () => {
    const all = getAllSales();
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Sales Invoices</h2><span>' + all.length + ' total orders</span></div><button type="button" class="kz-e-btn pri" data-subnav="pos">+ New POS Sale</button></div>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Invoice</th><th>Date</th><th>Channel</th><th>Customer</th><th>Payment</th><th>Status</th><th>Total</th><th>Action</th></tr></thead><tbody>' +
        all.map(s => '<tr><td><b>' + esc(s.id) + '</b></td><td>' + esc(String(s.date).slice(0,10)) + '</td><td><span class="kz-e-pill">' + esc(s.channel) + '</span></td><td>' + esc(s.customer) + '</td><td>' + esc(s.payment) + '</td><td><span class="kz-e-pill ' + (s.status==='Completed'?'ok':'warn') + '">' + esc(s.status) + '</span></td><td><b>' + taka(s.total) + '</b></td><td><button type="button" class="kz-e-btn" style="height:28px;font-size:11.5px" data-einv="' + esc(s.id) + '">🖨 Receipt</button></td></tr>').join('') +
      '</tbody></table></div>';
  };

  const renderSalesReturns = () => {
    const rets = readJSON(RET_KEY, []);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Sales Returns &amp; Refunds</h2><span>' + rets.length + ' refunds processed</span></div></div>' +
      '<form class="kz-e-form" id="kzSretForm"><label>Invoice ID<input name="inv" required placeholder="KZ-2612-01"></label><label>Customer<input name="customer" required placeholder="Customer name"></label><label>Reason<input name="reason" required placeholder="Defective / Size issue"></label><label>Refund Amount (৳)<input name="amount" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">+ Record Refund</button></form>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Invoice</th><th>Customer</th><th>Reason</th><th>Date</th><th>Refund</th></tr></thead><tbody>' +
        (rets.length ? rets.map(r => '<tr><td><b>' + esc(r.inv) + '</b></td><td>' + esc(r.customer) + '</td><td>' + esc(r.reason) + '</td><td>' + esc(r.date) + '</td><td><b style="color:#dc2626">' + taka(r.amount) + '</b></td></tr>').join('') : '<tr><td colspan="5" style="text-align:center;color:#94a3b8">No returns recorded yet.</td></tr>') +
      '</tbody></table></div>';
  };

  const renderHeldSales = () => {
    const held = readJSON(HELD_KEY, []);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Held Sales</h2><span>' + held.length + ' parked carts</span></div><button type="button" class="kz-e-btn pri" data-subnav="pos">← Back to POS</button></div>' +
      '<div class="kz-e-2col">' +
        (held.length ? held.map((h, i) =>
          '<div class="kz-e-card"><div class="kz-e-hd"><b>' + esc(h.name) + ' · ' + esc(h.customer) + '</b><span class="kz-e-pill warn">' + h.items.length + ' items</span></div>' +
          '<div style="font-size:12.5px;color:#64748b">' + h.items.map(it => it.qty + '× ' + esc(it.name)).join(', ') + '</div>' +
          '<div class="kz-e-hd"><b>' + taka(h.items.reduce((a,it)=>a+it.price*it.qty,0)) + '</b><div style="display:flex;gap:6px"><button type="button" class="kz-e-btn pri" data-hres="' + i + '">Resume</button><button type="button" class="kz-e-btn del" data-hdel="' + i + '">Discard</button></div></div></div>'
        ).join('') : '<div class="kz-e-card" style="grid-column:1/-1;text-align:center;color:#94a3b8;padding:30px">No held sales right now. Use <b>⏸ Hold</b> in POS to park a cart.</div>') +
      '</div>';
  };

  const renderSalesCustomers = () => {
    const saved = readJSON(CUST_KEY, [{ name: 'Dedar Ahmed', phone: '01711-000111', group: 'VIP' }, { name: 'Shaharia Afroz', phone: '01812-222333', group: 'Retail' }]);
    const all = getAllSales();
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Customers Directory</h2><span>' + saved.length + ' registered buyers</span></div></div>' +
      '<form class="kz-e-form" id="kzCustForm"><label>Customer Name<input name="name" required placeholder="Full name"></label><label>Phone<input name="phone" placeholder="017xxxxxxxx"></label><label>Group<select name="group"><option>Retail</option><option>VIP</option><option>Wholesale</option></select></label><button type="submit" class="kz-e-btn pri">+ Add Customer</button></form>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Name</th><th>Phone</th><th>Group</th><th>Orders</th><th>Total Spend</th></tr></thead><tbody>' +
        saved.map(c => {
          const cs = all.filter(s => s.customer === c.name);
          return '<tr><td><b>' + esc(c.name) + '</b></td><td>' + esc(c.phone || '—') + '</td><td><span class="kz-e-pill">' + esc(c.group || 'Retail') + '</span></td><td>' + cs.length + '</td><td><b>' + taka(cs.reduce((a,s)=>a+s.total,0)) + '</b></td></tr>';
        }).join('') +
      '</tbody></table></div>';
  };

  // ─── PURCHASE MANAGEMENT VIEWS (IMG_4013) ───────────
  const loadPOs = () => {
    let pos = readJSON(PO_KEY, null);
    if (!Array.isArray(pos) || !pos.length) {
      pos = [{ id: 'PO-2026-0001', spr: 'SPR-2026-0001', supplier: 'Dhaka Wholesale Hub', date: new Date().toISOString().slice(0,10), expected: '—', status: 'Pending', note: 'Awarded from RFQ-2026-0006', paid: 0, items: [{ name: '58mm Thermal Printer', qty: 5, received: 0, price: 2100 }, { name: 'USB Barcode Scanner', qty: 10, received: 0, price: 450 }] }];
      saveJSON(PO_KEY, pos);
    }
    return pos;
  };

  const renderPurchaseOrders = () => {
    const all = loadPOs();
    const list = all.map((o, idx) => ({ ...o, _idx: idx })).filter(o => {
      const okTab = poTab === 'All' || o.status === poTab;
      const okQ = !poQ || (o.id + ' ' + o.supplier + ' ' + (o.spr || '')).toLowerCase().includes(poQ.toLowerCase());
      return okTab && okQ;
    });
    if (poSelIdx >= list.length) poSelIdx = 0;
    const cur = list[poSelIdx];
    const totAmt = cur ? cur.items.reduce((a, it) => a + it.qty * it.price, 0) : 0;
    const paid = cur ? (Number(cur.paid) || 0) : 0;
    const due = Math.max(0, totAmt - paid);
    const totOrd = cur ? cur.items.reduce((a, it) => a + (Number(it.qty) || 0), 0) : 0;
    const totRec = cur ? cur.items.reduce((a, it) => a + (Number(it.received ?? (cur.status==='Received'?it.qty:0)) || 0), 0) : 0;
    const recPct = totOrd ? Math.round((totRec / totOrd) * 100) : 0;

    $('kzEntMain').innerHTML =
      '<div class="kz-epo-split">' +
        '<div class="kz-epo-left">' +
          '<div class="kz-e-hd"><b style="font-size:15px">Purchase orders (' + all.length + ')</b><button type="button" class="kz-e-btn pri" id="kzEpoNewBtn" style="height:30px;font-size:12px">+ New PO</button></div>' +
          '<form class="kz-e-form hide" id="kzEpoNewForm"><label>Supplier<input name="supplier" required placeholder="Supplier name"></label><label>Item<input name="item" required placeholder="Item name"></label><label>Qty<input name="qty" type="number" min="1" value="5" required></label><label>Unit Price<input name="price" type="number" min="1" required placeholder="500"></label><button type="submit" class="kz-e-btn pri">Create</button></form>' +
          '<div class="kz-e-seg" style="width:100%;justify-content:space-between">' +
            ['All','Approved','Pending','Received','Cancelled'].map(t => '<button type="button" class="' + (poTab===t?'active':'') + '" data-epotab="' + t + '" style="padding:0 7px;font-size:11.5px">' + t + '</button>').join('') +
          '</div>' +
          '<input id="kzEpoSearch" type="search" value="' + esc(poQ) + '" placeholder="Search PO, supplier or SPR…" style="height:36px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;font-size:13px">' +
          '<div style="display:grid;gap:4px">' +
            '<div style="display:grid;grid-template-columns:1fr 1fr auto 74px;gap:8px;padding:4px 10px;font-size:11px;font-weight:750;color:#64748b"><span>PO no</span><span>Supplier</span><span>Amount</span><span>Received</span></div>' +
            (list.length ? list.map((o, i) => {
              const a = o.items.reduce((s,it)=>s+it.qty*it.price,0);
              const oq = o.items.reduce((s,it)=>s+it.qty,0);
              const rq = o.items.reduce((s,it)=>s+(it.received ?? (o.status==='Received'?it.qty:0)),0);
              return '<button type="button" class="kz-epo-row' + (i===poSelIdx?' active':'') + '" data-eposel="' + i + '"><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(o.id) + '</span><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(o.supplier) + '</span><b>' + taka(a) + '</b><span style="font-size:11px;color:#64748b">' + rq + '/' + oq + '</span></button>';
            }).join('') : '<div style="text-align:center;color:#94a3b8;padding:20px;font-size:12.5px">No matching POs</div>') +
          '</div>' +
        '</div>' +
        '<div class="kz-epo-right">' +
          (cur ? (
            '<div class="kz-e-hd"><div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-size:18px">' + esc(cur.id) + '</b><span class="kz-e-pill ' + (cur.status==='Received'?'ok':'') + '">' + esc(cur.status) + '</span><span style="font-size:12.5px;color:#2563eb;font-weight:650">' + (recPct===100?'✓ Fully received':'ℹ Awaiting receipt') + '</span></div>' +
              '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
                (due > 0 ? '<button type="button" class="kz-e-btn pri" data-epopay="' + cur._idx + '">💳 Record payment</button>' : '') +
                (recPct < 100 ? '<button type="button" class="kz-e-btn ok" data-eporec="' + cur._idx + '">📦 Receive stock</button>' : '') +
                '<button type="button" class="kz-e-btn del" data-epodel="' + cur._idx + '">🗑</button>' +
              '</div></div>' +
            '<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;font-size:12.5px"><div><small style="color:#64748b;display:block">Supplier</small><b>' + esc(cur.supplier) + '</b></div><div><small style="color:#64748b;display:block">SPR</small><b>' + esc(cur.spr || '—') + '</b></div><div><small style="color:#64748b;display:block">Order date</small><b>' + esc(cur.date) + '</b></div><div><small style="color:#64748b;display:block">Expected</small><b>' + esc(cur.expected || '—') + '</b></div></div>' +
            '<div class="kz-epo-kpis">' +
              '<div class="kz-epo-kpi"><small>Total amount</small><b>' + taka(totAmt) + '</b></div>' +
              '<div class="kz-epo-kpi"><small>Paid · Due ' + taka(due) + '</small><b>' + taka(paid) + '</b></div>' +
              '<div class="kz-epo-kpi"><small>Items</small><b>' + cur.items.length + '</b></div>' +
              '<div class="kz-epo-kpi"><small>Received (' + totRec + '/' + totOrd + ')</small><b>' + recPct + '%</b></div>' +
            '</div>' +
            (cur.note ? '<div style="font-size:12.5px;color:#475569"><b>Note:</b> ' + esc(cur.note) + '</div>' : '') +
            '<div class="kz-e-hd"><b style="font-size:14px">Items (' + cur.items.length + ')</b><input id="kzEpoItemQ" type="search" value="' + esc(poItemQ) + '" placeholder="Search items…" style="height:32px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px"></div>' +
            '<div style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Item</th><th>Ordered</th><th>Received</th><th>Remaining</th><th>Unit price</th><th>Line total</th></tr></thead><tbody>' +
              cur.items.filter(it => !poItemQ || it.name.toLowerCase().includes(poItemQ.toLowerCase())).map(it => {
                const r = Number(it.received ?? (cur.status==='Received'?it.qty:0));
                const rem = Math.max(0, it.qty - r);
                return '<tr><td><b>' + esc(it.name) + '</b></td><td>' + it.qty + '</td><td>' + r + '</td><td style="color:' + (rem?'#ea580c':'#15803d') + ';font-weight:750">' + rem + '</td><td>' + taka(it.price) + '</td><td><b>' + taka(it.qty * it.price) + '</b></td></tr>';
              }).join('') +
            '</tbody></table></div>'
          ) : '<div style="text-align:center;padding:40px;color:#94a3b8">Select a Purchase Order on the left or click + New PO.</div>') +
        '</div>' +
      '</div>';
  };

  const renderPurchaseAnalytics = () => {
    const all = loadPOs();
    const spend = all.reduce((a, o) => a + o.items.reduce((s,it)=>s+it.qty*it.price,0), 0);
    const paid = all.reduce((a, o) => a + (Number(o.paid) || 0), 0);
    const supMap = {};
    all.forEach(o => { supMap[o.supplier] = (supMap[o.supplier] || 0) + o.items.reduce((s,it)=>s+it.qty*it.price,0); });
    const sups = Object.entries(supMap).sort((a,b)=>b[1]-a[1]);
    const maxS = Math.max(...sups.map(x=>x[1]), 1);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Purchase Analytics</h2><span>Procurement overview</span></div></div>' +
      '<div class="kz-epo-kpis">' +
        '<div class="kz-epo-kpi"><small>Total PO Spend</small><b>' + taka(spend) + '</b></div>' +
        '<div class="kz-epo-kpi"><small>Total Paid</small><b style="color:#15803d">' + taka(paid) + '</b></div>' +
        '<div class="kz-epo-kpi"><small>Total Due</small><b style="color:#ea580c">' + taka(Math.max(0, spend - paid)) + '</b></div>' +
        '<div class="kz-epo-kpi"><small>Purchase Orders</small><b>' + all.length + '</b></div>' +
      '</div>' +
      '<div class="kz-e-card"><b style="font-size:14px">Spend by Supplier</b><div class="kz-hbar-list">' +
        sups.map(([n, amt]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(n) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round((amt/maxS)*100) + '%;background:#10b981"></div></div><b style="text-align:right">' + taka(amt) + '</b></div>').join('') +
      '</div></div>';
  };

  const renderPurchaseSPR = () => {
    const sprs = readJSON(SPR_KEY, [{ id: 'SPR-2026-0002', item: 'Thermal Paper 58mm (100 rolls)', supplier: 'Dhaka Wholesale Hub', qty: 100, price: 30, status: 'Open' }]);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Purchase Requisitions (SPR / RFQ)</h2><span>Convert approved requests to PO</span></div></div>' +
      '<form class="kz-e-form" id="kzSprForm"><label>Supplier<input name="supplier" required placeholder="Supplier name"></label><label>Item<input name="item" required placeholder="Item description"></label><label>Qty<input name="qty" type="number" min="1" value="10" required></label><label>Est. Unit Price (৳)<input name="price" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">+ Create SPR</button></form>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>SPR ID</th><th>Supplier</th><th>Item</th><th>Qty</th><th>Est. Total</th><th>Action</th></tr></thead><tbody>' +
        sprs.map((s, i) => '<tr><td><b>' + esc(s.id) + '</b></td><td>' + esc(s.supplier) + '</td><td>' + esc(s.item) + '</td><td>' + s.qty + '</td><td><b>' + taka(s.qty * s.price) + '</b></td><td><button type="button" class="kz-e-btn ok" style="height:28px;font-size:11.5px" data-spr2po="' + i + '">Convert to PO →</button></td></tr>').join('') +
      '</tbody></table></div>';
  };

  const renderSuppliers = () => {
    const sups = readJSON(SUP_KEY, [{ name: 'Dhaka Wholesale Hub', phone: '01711-555666', city: 'Dhaka' }, { name: 'Chattogram Tech Import', phone: '01819-333444', city: 'Chattogram' }]);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Suppliers Directory</h2><span>' + sups.length + ' vendors</span></div></div>' +
      '<form class="kz-e-form" id="kzSupForm"><label>Supplier Name<input name="name" required placeholder="Vendor name"></label><label>Phone<input name="phone" placeholder="017xxxxxxxx"></label><label>City<input name="city" placeholder="Dhaka"></label><button type="submit" class="kz-e-btn pri">+ Add Supplier</button></form>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Supplier</th><th>Phone</th><th>City</th></tr></thead><tbody>' +
        sups.map(s => '<tr><td><b>' + esc(s.name) + '</b></td><td>' + esc(s.phone || '—') + '</td><td>' + esc(s.city || '—') + '</td></tr>').join('') +
      '</tbody></table></div>';
  };

  const renderPurchaseReturns = () => {
    const rets = readJSON(PRET_KEY, []);
    $('kzEntMain').innerHTML =
      '<div class="kz-e-hd"><div class="kz-e-title"><h2>Purchase Returns</h2><span>Return damaged items to supplier</span></div></div>' +
      '<form class="kz-e-form" id="kzPretForm"><label>PO No<input name="po" required placeholder="PO-2026-0001"></label><label>Supplier<input name="supplier" required placeholder="Supplier"></label><label>Item &amp; Reason<input name="reason" required placeholder="2 pcs damaged"></label><label>Credit (৳)<input name="amount" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">+ Log Return</button></form>' +
      '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>PO</th><th>Supplier</th><th>Reason</th><th>Credit</th></tr></thead><tbody>' +
        (rets.length ? rets.map(r => '<tr><td><b>' + esc(r.po) + '</b></td><td>' + esc(r.supplier) + '</td><td>' + esc(r.reason) + '</td><td><b>' + taka(r.amount) + '</b></td></tr>').join('') : '<tr><td colspan="4" style="text-align:center;color:#94a3b8">No purchase returns recorded.</td></tr>') +
      '</tbody></table></div>';
  };

  // ─── HRM & ACCOUNTING ENTERPRISE VIEWS ──────────────
  const renderHRM = () => {
    const staff = readJSON(HRM_KEY, []);
    const today = new Date().toISOString().slice(0,10);
    const pres = staff.filter(s => s.att?.[today] === 'Present').length;
    const payroll = staff.reduce((a, s) => a + (Number(s.salary) || 0), 0);
    if (curSub === 'overview') {
      const depts = {}; staff.forEach(s => { depts[s.dept || 'General'] = (depts[s.dept || 'General'] || 0) + 1; });
      const entries = Object.entries(depts); const mx = Math.max(...entries.map(x=>x[1]), 1);
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>HRM Analytics</h2><span>Team &amp; Attendance Overview</span></div><button type="button" class="kz-e-btn pri" data-subnav="attendance">👆 Biometric Punch</button></div>' +
        '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Total Staff</small><b>' + staff.length + '</b></div><div class="kz-epo-kpi"><small>Present Today</small><b style="color:#15803d">' + pres + '</b></div><div class="kz-epo-kpi"><small>Attendance Rate</small><b>' + (staff.length ? Math.round(pres/staff.length*100) : 0) + '%</b></div><div class="kz-epo-kpi"><small>Monthly Payroll</small><b>' + taka(payroll) + '</b></div></div>' +
        '<div class="kz-e-card"><b style="font-size:14px">Headcount by Department</b><div class="kz-hbar-list">' +
          (entries.length ? entries.map(([d, c]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(d) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(c/mx*100) + '%;background:#f97316"></div></div><b style="text-align:right">' + c + ' staff</b></div>').join('') : '<span style="font-size:12.5px;color:#94a3b8">Add staff in Staff Directory to see department breakdown.</span>') +
        '</div></div>';
    } else if (curSub === 'staff') {
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Staff Directory</h2><span>' + staff.length + ' employees</span></div></div>' +
        '<form class="kz-e-form" id="kzEhrmForm"><label>Full Name<input name="name" required placeholder="Rahim Uddin"></label><label>Role<input name="role" required placeholder="Cashier / Manager"></label><label>Dept<select name="dept"><option>Sales</option><option>Warehouse</option><option>Operations</option><option>Support</option></select></label><label>Phone<input name="phone" placeholder="017xxxxxxxx"></label><label>Salary (৳)<input name="salary" type="number" min="0" required placeholder="15000"></label><button type="submit" class="kz-e-btn pri">+ Add Staff</button></form>' +
        '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Name</th><th>Role</th><th>Dept</th><th>Phone</th><th>Salary</th><th>Action</th></tr></thead><tbody>' +
          (staff.length ? staff.map((s, i) => '<tr><td><b>' + esc(s.name) + '</b></td><td>' + esc(s.role) + '</td><td><span class="kz-e-pill">' + esc(s.dept) + '</span></td><td>' + esc(s.phone || '—') + '</td><td><b>' + taka(s.salary) + '</b></td><td><button type="button" class="kz-e-btn del" style="height:28px" data-ehrmdel="' + i + '">×</button></td></tr>').join('') : '<tr><td colspan="6" style="text-align:center;color:#94a3b8">No staff added yet.</td></tr>') +
        '</tbody></table></div>';
    } else if (curSub === 'attendance') {
      const logs = readJSON('klynzo-erp-bio-punches-v1', []).slice(0, 8);
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Biometric Attendance</h2><span>Fingerprint Punch-In &amp; Daily Matrix</span></div><button type="button" class="kz-e-btn pri" id="kzEhrmBioGo">👆 Open Fingerprint Scanner</button></div>' +
        '<div class="kz-e-card"><b style="font-size:13.5px">Recent Biometric Punches</b><div style="display:flex;flex-wrap:wrap;gap:6px">' +
          (logs.length ? logs.map(l => '<span class="kz-e-pill ok">👆 ' + esc(l.staff) + ' · ' + esc(l.time) + '</span>').join('') : '<span style="font-size:12.5px;color:#94a3b8">No biometric punches recorded today.</span>') +
        '</div></div>' +
        '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Employee</th><th>Dept</th><th>Today Status</th><th>Mark</th></tr></thead><tbody>' +
          (staff.length ? staff.map((s, i) => {
            const st = s.att?.[today] || 'Absent';
            return '<tr><td><b>' + esc(s.name) + '</b></td><td>' + esc(s.dept) + '</td><td><span class="kz-e-pill ' + (st==='Present'?'ok':(st==='Late'?'warn':'bad')) + '">' + st + '</span></td><td style="display:flex;gap:5px"><button type="button" class="kz-e-btn ok" style="height:28px;font-size:11px" data-eatt="' + i + ':Present">Present</button><button type="button" class="kz-e-btn" style="height:28px;font-size:11px" data-eatt="' + i + ':Late">Late</button></td></tr>';
          }).join('') : '<tr><td colspan="4" style="text-align:center;color:#94a3b8">Add staff first in Staff Directory.</td></tr>') +
        '</tbody></table></div>';
    } else {
      const paidMap = readJSON(PAY_KEY, {});
      const mo = today.slice(0, 7);
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Payroll Sheet — ' + mo + '</h2><span>Total ' + taka(payroll) + '</span></div></div>' +
        '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Employee</th><th>Role</th><th>Salary</th><th>Status</th><th>Action</th></tr></thead><tbody>' +
          (staff.length ? staff.map((s, i) => {
            const isPaid = !!paidMap[mo + ':' + s.name];
            return '<tr><td><b>' + esc(s.name) + '</b></td><td>' + esc(s.role) + '</td><td><b>' + taka(s.salary) + '</b></td><td><span class="kz-e-pill ' + (isPaid?'ok':'warn') + '">' + (isPaid?'Paid':'Unpaid') + '</span></td><td><button type="button" class="kz-e-btn ' + (isPaid?'':'pri') + '" style="height:28px;font-size:11.5px" data-epay="' + esc(mo + ':' + s.name) + '">' + (isPaid?'Undo':'Mark Paid') + '</button></td></tr>';
          }).join('') : '<tr><td colspan="5" style="text-align:center;color:#94a3b8">No staff on payroll yet.</td></tr>') +
        '</tbody></table></div>';
    }
  };

  const renderAccounting = () => {
    const rev = getAllSales().reduce((a, s) => a + s.total, 0);
    const pos = loadPOs();
    const poCost = pos.reduce((a, o) => a + o.items.reduce((s,it)=>s+it.qty*it.price,0), 0);
    const poDue = pos.reduce((a, o) => a + Math.max(0, o.items.reduce((s,it)=>s+it.qty*it.price,0) - (Number(o.paid)||0)), 0);
    const exps = readJSON(EXP_KEY, []);
    const expTot = exps.reduce((a, e) => a + (Number(e.amount)||0), 0);
    const net = rev - poCost - expTot;
    if (curSub === 'overview') {
      const cats = {}; exps.forEach(e => { cats[e.cat] = (cats[e.cat]||0) + (Number(e.amount)||0); });
      const entries = Object.entries(cats).sort((a,b)=>b[1]-a[1]);
      const mx = Math.max(...entries.map(x=>x[1]), 1);
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Financial Summary</h2><span>Live P&amp;L synced from Sales &amp; Purchase</span></div><button type="button" class="kz-e-btn pri" data-subnav="expenses">+ Record Expense</button></div>' +
        '<div class="kz-epo-kpis"><div class="kz-epo-kpi"><small>Total Revenue</small><b style="color:#15803d">' + taka(rev) + '</b></div><div class="kz-epo-kpi"><small>Procurement (PO)</small><b>' + taka(poCost) + '</b></div><div class="kz-epo-kpi"><small>Operating Expenses</small><b style="color:#d97706">' + taka(expTot) + '</b></div><div class="kz-epo-kpi"><small>Net Profit</small><b style="color:' + (net>=0?'#15803d':'#dc2626') + '">' + taka(net) + '</b></div></div>' +
        '<div class="kz-e-card"><b style="font-size:14px">Operating Expenses by Category</b><div class="kz-hbar-list">' +
          (entries.length ? entries.map(([c, a]) => '<div class="kz-hbar-row"><span class="kz-hbar-name">' + esc(c) + '</span><div class="kz-hbar-track"><div class="kz-hbar-fill" style="width:' + Math.round(a/mx*100) + '%;background:#059669"></div></div><b style="text-align:right">' + taka(a) + '</b></div>').join('') : '<span style="font-size:12.5px;color:#94a3b8">Add expenses in Expenses Ledger to view breakdown.</span>') +
        '</div></div>';
    } else if (curSub === 'expenses') {
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Expenses Ledger</h2><span>' + exps.length + ' entries</span></div></div>' +
        '<form class="kz-e-form" id="kzEexpForm"><label>Title<input name="title" required placeholder="Store Rent / Ads"></label><label>Category<select name="cat"><option>Rent</option><option>Marketing</option><option>Utilities</option><option>Shipping</option><option>Other</option></select></label><label>Amount (৳)<input name="amount" type="number" min="1" required></label><button type="submit" class="kz-e-btn pri">+ Add Expense</button></form>' +
        '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>Title</th><th>Category</th><th>Date</th><th>Amount</th><th>Action</th></tr></thead><tbody>' +
          (exps.length ? exps.map((e, i) => '<tr><td><b>' + esc(e.title) + '</b></td><td><span class="kz-e-pill">' + esc(e.cat) + '</span></td><td>' + esc(e.date) + '</td><td><b>' + taka(e.amount) + '</b></td><td><button type="button" class="kz-e-btn del" style="height:28px" data-eexpdel="' + i + '">×</button></td></tr>').join('') : '<tr><td colspan="5" style="text-align:center;color:#94a3b8">No expenses recorded yet.</td></tr>') +
        '</tbody></table></div>';
    } else {
      const unpaid = pos.map((o, i) => ({ ...o, i, amt: o.items.reduce((s,it)=>s+it.qty*it.price,0) })).filter(o => o.amt > (Number(o.paid)||0));
      $('kzEntMain').innerHTML =
        '<div class="kz-e-hd"><div class="kz-e-title"><h2>Accounts Payable &amp; Due</h2><span>Total Supplier Due: ' + taka(poDue) + '</span></div></div>' +
        '<div class="kz-e-card" style="overflow-x:auto"><table class="kz-e-tbl"><thead><tr><th>PO No</th><th>Supplier</th><th>Total</th><th>Paid</th><th>Due</th></tr></thead><tbody>' +
          (unpaid.length ? unpaid.map(o => '<tr><td><b>' + esc(o.id) + '</b></td><td>' + esc(o.supplier) + '</td><td>' + taka(o.amt) + '</td><td>' + taka(o.paid||0) + '</td><td><b style="color:#dc2626">' + taka(o.amt - (o.paid||0)) + '</b></td></tr>').join('') : '<tr><td colspan="5" style="text-align:center;color:#15803d">All supplier bills are settled ✓</td></tr>') +
        '</tbody></table></div>';
    }
  };

  const CUSTOM_MODS = {};
  const dlCSV = (name, rows) => {
    const csv = rows.map(r => r.map(v => '"' + String(v ?? '').replace(/"/g, '""') + '"').join(',')).join('\n');
    const a = document.createElement('a'); a.href = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv); a.download = name; a.click();
  };
  const makeBarcodeSvg = (code, wPx) => {
    let bars = '', x = 0;
    const s = String(code || 'KZ-0001');
    for (let i = 0; i < s.length; i++) {
      const c = s.charCodeAt(i);
      for (let k = 0; k < 5; k++) {
        const w = ((c >> k) & 1) ? 3 : 1.5;
        if (k % 2 === 0) bars += '<rect x="' + x + '" y="0" width="' + w + '" height="40" fill="#0f172a"/>';
        x += w + 1.5;
      }
    }
    return '<svg viewBox="0 0 ' + Math.max(84, x) + ' 40" preserveAspectRatio="none" style="width:' + (wPx || 180) + 'px;height:42px;display:block;margin:0 auto">' + bars + '</svg>';
  };

  const renderEnt = () => {
    const cfg = SUBNAVS[curMod] || CUSTOM_MODS[curMod];
    if (!cfg) return;
    $('kzOsTopTitle').textContent = cfg.title;
    $('kzSubRail').innerHTML = cfg.items.map(([id, lbl, svg]) =>
      '<button type="button" class="kz-sr-btn' + (curSub === id ? ' active' : '') + '" data-subnav="' + id + '" title="' + esc(lbl) + '">' + svg + '<span class="kz-sr-lbl">' + esc(lbl) + '</span></button>'
    ).join('');
    if (CUSTOM_MODS[curMod]) {
      CUSTOM_MODS[curMod].render(curSub, $('kzEntMain'));
    } else if (curMod === 'sales') {
      if (curSub === 'analytics') renderSalesAnalytics();
      else if (curSub === 'pos') renderSalesPOS();
      else if (curSub === 'invoices') renderSalesInvoices();
      else if (curSub === 'returns') renderSalesReturns();
      else if (curSub === 'held') renderHeldSales();
      else renderSalesCustomers();
    } else if (curMod === 'purchase') {
      if (curSub === 'orders') renderPurchaseOrders();
      else if (curSub === 'analytics') renderPurchaseAnalytics();
      else if (curSub === 'spr') renderPurchaseSPR();
      else if (curSub === 'suppliers') renderSuppliers();
      else renderPurchaseReturns();
    } else if (curMod === 'hrm') {
      renderHRM();
    } else if (curMod === 'accounting') {
      renderAccounting();
    }
  };

  const openEnterprise = (mod, sub) => {
    const cfg = SUBNAVS[mod] || CUSTOM_MODS[mod];
    if (!cfg) return;
    curMod = mod;
    curSub = sub || cfg.items[0][0];
    document.body.classList.add('kz-os-active', 'kz-os-inapp', 'kz-ent-mode');
    document.body.classList.remove('kz-os-launchpad');
    $('kzTouchpad')?.classList.remove('open');
    renderEnt();
  };
  const exitEnterprise = () => {
    document.body.classList.remove('kz-ent-mode');
    curMod = ''; curSub = '';
  };

  // Intercept app launches (from Touchpad, Dock, Command Palette) for ALL registered enterprise modules
  document.addEventListener('click', e => {
    const appBtn = e.target.closest('[data-openapp], #kzOsDock [data-dk]');
    if (appBtn) {
      const id = appBtn.dataset.openapp || appBtn.dataset.dk;
      if (id === 'sales') { e.stopImmediatePropagation(); return openEnterprise('sales', 'analytics'); }
      if (id === 'pos') { e.stopImmediatePropagation(); return openEnterprise('sales', 'pos'); }
      if (id === 'purchase') { e.stopImmediatePropagation(); return openEnterprise('purchase', 'orders'); }
      if (id === 'hrm') { e.stopImmediatePropagation(); return openEnterprise('hrm', 'overview'); }
      if (id === 'accounting') { e.stopImmediatePropagation(); return openEnterprise('accounting', 'overview'); }
      if (CUSTOM_MODS[id]) { e.stopImmediatePropagation(); return openEnterprise(id); }
      if (id && id !== 'launchpad') exitEnterprise();
    }
    if (e.target.closest('#kzOsBack, #kzOsHomeBtn, #kzOsDockHome')) {
      exitEnterprise();
    }
    if (e.target.closest('#kzOsOpenMkt')) {
      e.stopImmediatePropagation();
      const pad = $('kzTouchpad');
      if (pad) pad.classList.toggle('open');
    }
  }, true);

  // Sub-Rail & In-Module Click Delegation
  entApp.addEventListener('click', e => {
    const sn = e.target.closest('[data-subnav]');
    if (sn) { curSub = sn.dataset.subnav; renderEnt(); return; }
    if (CUSTOM_MODS[curMod]?.onClick && CUSTOM_MODS[curMod].onClick(e, curSub) === true) return;
    const sr = e.target.closest('[data-srng]');
    if (sr) { salesRange = Number(sr.dataset.srng); renderSalesAnalytics(); return; }

    // Multi-Tab POS interactions
    const pt = e.target.closest('[data-ptab]');
    if (pt) { posTabIdx = Number(pt.dataset.ptab); renderSalesPOS(); return; }
    if (e.target.closest('#kzEposNewTab')) { posTabs.push({ name: 'Sale ' + (posTabs.length + 1), customer: 'Walk-in customer', payment: 'Cash', discount: 0, items: [] }); posTabIdx = posTabs.length - 1; renderSalesPOS(); return; }
    if (e.target.closest('#kzEposPrtSet')) { if (CUSTOM_MODS.settings) return openEnterprise('settings', 'printers'); exitEnterprise(); document.querySelector('#moduleNav [data-module="settings"]')?.click(); return; }
    const pc = e.target.closest('[data-pcat]');
    if (pc) { posCat = pc.dataset.pcat; renderSalesPOS(); return; }
    const add = e.target.closest('[data-eadd]');
    if (add) {
      const pr = getProducts().find(x => String(x.id) === String(add.dataset.eadd));
      if (!pr) return;
      const tab = posTabs[posTabIdx];
      const hit = tab.items.find(x => String(x.id) === String(pr.id));
      if (hit) hit.qty++; else tab.items.push({ id: pr.id, name: pr.name || pr.title, price: Number(pr.sale_price ?? pr.price ?? 0), qty: 1 });
      renderSalesPOS(); return;
    }
    const qbtn = e.target.closest('[data-eqty]');
    if (qbtn) {
      const [idx, d] = qbtn.dataset.eqty.split(':').map(Number);
      const tab = posTabs[posTabIdx];
      if (tab.items[idx]) { tab.items[idx].qty += d; if (tab.items[idx].qty <= 0) tab.items.splice(idx, 1); renderSalesPOS(); }
      return;
    }
    const dbtn = e.target.closest('[data-edel]');
    if (dbtn) { posTabs[posTabIdx].items.splice(Number(dbtn.dataset.edel), 1); renderSalesPOS(); return; }
    if (e.target.closest('#kzEposHoldBtn')) {
      const tab = posTabs[posTabIdx];
      if (!tab.items.length) return;
      const held = readJSON(HELD_KEY, []); held.unshift({ ...tab }); saveJSON(HELD_KEY, held);
      tab.items = []; tab.discount = 0; renderSalesPOS(); return;
    }
    if (e.target.closest('#kzEposCheckout')) {
      const tab = posTabs[posTabIdx];
      if (!tab.items.length) return;
      const sub = tab.items.reduce((a,it)=>a+it.price*it.qty,0);
      const tot = Math.max(0, sub - (Number(tab.discount)||0));
      const sale = { id: 'KZ-' + String(Date.now()).slice(-6), date: new Date().toISOString(), customer: tab.customer, payment: tab.payment, status: 'Completed', discount: Number(tab.discount)||0, tax: 0, total: tot, paid: tot, items: [...tab.items] };
      const all = ensureSeedSales(); all.unshift(sale); saveJSON(POS_KEY, all);
      tab.items = []; tab.discount = 0;
      renderSalesPOS();
      const m = $('kzPosModal'), b = $('kzRcptBody');
      if (m && b) {
        b.innerHTML = '<div class="kz-rcpt-hd"><h3>Klynzo</h3><p>POS Sale Complete</p></div>' +
          '<div class="kz-rcpt-meta"><span>Receipt: ' + esc(sale.id) + '</span><span>' + esc(sale.payment) + ' · ' + esc(sale.customer) + '</span></div>' +
          '<div class="kz-rcpt-items">' + sale.items.map(it => '<div><span>' + it.qty + ' × ' + esc(it.name) + '</span><b>' + taka(it.price * it.qty) + '</b></div>').join('') + '</div>' +
          '<div class="kz-rcpt-tot"><span>Total Paid</span><b>' + taka(sale.total) + '</b></div>' +
          '<div class="kz-rcpt-ft">Thank you for shopping with Klynzo!</div>';
        m.classList.add('open');
      }
      return;
    }
    const hres = e.target.closest('[data-hres]');
    if (hres) { const held = readJSON(HELD_KEY, []); const it = held.splice(Number(hres.dataset.hres), 1)[0]; saveJSON(HELD_KEY, held); if (it) { posTabs.push(it); posTabIdx = posTabs.length - 1; } curSub = 'pos'; renderEnt(); return; }
    const hdel = e.target.closest('[data-hdel]');
    if (hdel) { const held = readJSON(HELD_KEY, []); held.splice(Number(hdel.dataset.hdel), 1); saveJSON(HELD_KEY, held); renderHeldSales(); return; }
    const einv = e.target.closest('[data-einv]');
    if (einv) {
      const s = getAllSales().find(x => x.id === einv.dataset.einv);
      const m = $('kzPosModal'), b = $('kzRcptBody');
      if (s && m && b) {
        b.innerHTML = '<div class="kz-rcpt-hd"><h3>Klynzo</h3><p>Sales Invoice</p></div><div class="kz-rcpt-meta"><span>' + esc(s.id) + '</span><span>' + esc(s.customer) + '</span></div><div class="kz-rcpt-items">' + (s.items.length ? s.items.map(it => '<div><span>' + it.qty + ' × ' + esc(it.name) + '</span><b>' + taka(it.price*it.qty) + '</b></div>').join('') : '<div><span>Order Total</span><b>' + taka(s.total) + '</b></div>') + '</div><div class="kz-rcpt-tot"><span>Total</span><b>' + taka(s.total) + '</b></div><div class="kz-rcpt-ft">Thank you!</div>';
        m.classList.add('open');
      }
      return;
    }

    // Purchase interactions
    if (e.target.closest('#kzEpoNewBtn')) { $('kzEpoNewForm')?.classList.toggle('hide'); return; }
    const epot = e.target.closest('[data-epotab]');
    if (epot) { poTab = epot.dataset.epotab; poSelIdx = 0; renderPurchaseOrders(); return; }
    const epos = e.target.closest('[data-eposel]');
    if (epos) { poSelIdx = Number(epos.dataset.eposel); renderPurchaseOrders(); return; }
    const epay = e.target.closest('[data-epopay]');
    if (epay) { const all = loadPOs(); const o = all[Number(epay.dataset.epopay)]; if (o) { o.paid = o.items.reduce((a,it)=>a+it.qty*it.price,0); saveJSON(PO_KEY, all); renderPurchaseOrders(); } return; }
    const erec = e.target.closest('[data-eporec]');
    if (erec) { const all = loadPOs(); const o = all[Number(erec.dataset.eporec)]; if (o) { o.status = 'Received'; o.items.forEach(it => { it.received = it.qty; }); saveJSON(PO_KEY, all); renderPurchaseOrders(); } return; }
    const edel = e.target.closest('[data-epodel]');
    if (edel) { const all = loadPOs(); all.splice(Number(edel.dataset.epodel), 1); saveJSON(PO_KEY, all); poSelIdx = 0; renderPurchaseOrders(); return; }
    const spr2po = e.target.closest('[data-spr2po]');
    if (spr2po) {
      const sprs = readJSON(SPR_KEY, []); const s = sprs.splice(Number(spr2po.dataset.spr2po), 1)[0]; saveJSON(SPR_KEY, sprs);
      if (s) { const all = loadPOs(); all.unshift({ id: 'PO-2026-' + String(all.length+1).padStart(4,'0'), spr: s.id, supplier: s.supplier, date: new Date().toISOString().slice(0,10), expected: '—', status: 'Pending', paid: 0, items: [{ name: s.item, qty: s.qty, received: 0, price: s.price }] }); saveJSON(PO_KEY, all); curSub = 'orders'; renderEnt(); }
      return;
    }

    // HRM & Accounting interactions
    if (e.target.closest('#kzEhrmBioGo')) { $('kzHrmPunchBtn')?.click(); return; }
    const ehdel = e.target.closest('[data-ehrmdel]');
    if (ehdel) { const st = readJSON(HRM_KEY, []); st.splice(Number(ehdel.dataset.ehrmdel), 1); saveJSON(HRM_KEY, st); renderHRM(); return; }
    const eatt = e.target.closest('[data-eatt]');
    if (eatt) { const [idx, val] = eatt.dataset.eatt.split(':'); const st = readJSON(HRM_KEY, []); const today = new Date().toISOString().slice(0,10); if (st[Number(idx)]) { if (!st[Number(idx)].att) st[Number(idx)].att = {}; st[Number(idx)].att[today] = val; saveJSON(HRM_KEY, st); renderHRM(); } return; }
    const ep = e.target.closest('[data-epay]');
    if (ep) { const mp = readJSON(PAY_KEY, {}); mp[ep.dataset.epay] = !mp[ep.dataset.epay]; saveJSON(PAY_KEY, mp); renderHRM(); return; }
    const exdel = e.target.closest('[data-eexpdel]');
    if (exdel) { const ex = readJSON(EXP_KEY, []); ex.splice(Number(exdel.dataset.eexpdel), 1); saveJSON(EXP_KEY, ex); renderAccounting(); return; }
    if (e.target.closest('#kzPnlCsv')) {
      const rev = getAllSales().reduce((a, s) => a + s.total, 0);
      const poCost = loadPOs().reduce((a, o) => a + o.items.reduce((s,it)=>s+it.qty*it.price,0), 0);
      const expTot = readJSON(EXP_KEY, []).reduce((a, x) => a + (Number(x.amount)||0), 0);
      dlCSV('klynzo-pnl-statement.csv', [['Line Item','Amount (BDT)'],['Gross Revenue',rev],['Purchase Cost',-poCost],['Gross Profit',rev-poCost],['Operating Expenses',-expTot],['Net Profit',rev-poCost-expTot]]);
      return;
    }
  });

  entApp.addEventListener('input', e => {
    if (CUSTOM_MODS[curMod]?.onInput && CUSTOM_MODS[curMod].onInput(e, curSub) === true) return;
    if (e.target.id === 'kzEposQ') { posSearch = e.target.value; renderSalesPOS(); setTimeout(() => { const el = $('kzEposQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); }
    if (e.target.id === 'kzEposDisc') { posTabs[posTabIdx].discount = Number(e.target.value) || 0; renderSalesPOS(); }
    if (e.target.id === 'kzEpoSearch') { poQ = e.target.value; renderPurchaseOrders(); setTimeout(() => { const el = $('kzEpoSearch'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); }
    if (e.target.id === 'kzEpoItemQ') { poItemQ = e.target.value; renderPurchaseOrders(); setTimeout(() => { const el = $('kzEpoItemQ'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0); }
  });
  entApp.addEventListener('change', e => {
    if (CUSTOM_MODS[curMod]?.onChange && CUSTOM_MODS[curMod].onChange(e, curSub) === true) return;
    if (e.target.id === 'kzSaCh') { salesChFilter = e.target.value; renderSalesAnalytics(); }
    if (e.target.id === 'kzEposCust') { posTabs[posTabIdx].customer = e.target.value; }
    if (e.target.id === 'kzEposPayM') { posTabs[posTabIdx].payment = e.target.value; }
  });
  entApp.addEventListener('submit', e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    if (CUSTOM_MODS[curMod]?.onSubmit && CUSTOM_MODS[curMod].onSubmit(e, fd, curSub) === true) return;
    if (e.target.id === 'kzSretForm') {
      const rets = readJSON(RET_KEY, []); rets.unshift({ inv: fd.get('inv'), customer: fd.get('customer'), reason: fd.get('reason'), amount: Number(fd.get('amount'))||0, date: new Date().toISOString().slice(0,10) }); saveJSON(RET_KEY, rets); renderSalesReturns();
    } else if (e.target.id === 'kzCustForm') {
      const cs = readJSON(CUST_KEY, []); cs.unshift({ name: fd.get('name'), phone: fd.get('phone'), group: fd.get('group') }); saveJSON(CUST_KEY, cs); renderSalesCustomers();
    } else if (e.target.id === 'kzEpoNewForm') {
      const all = loadPOs(); all.unshift({ id: 'PO-2026-' + String(all.length+1).padStart(4,'0'), spr: '—', supplier: fd.get('supplier'), date: new Date().toISOString().slice(0,10), expected: '—', status: 'Pending', paid: 0, items: [{ name: fd.get('item'), qty: Number(fd.get('qty'))||1, received: 0, price: Number(fd.get('price'))||0 }] }); saveJSON(PO_KEY, all); poTab = 'All'; poSelIdx = 0; renderPurchaseOrders();
    } else if (e.target.id === 'kzSprForm') {
      const sprs = readJSON(SPR_KEY, []); sprs.unshift({ id: 'SPR-2026-' + String(sprs.length+1).padStart(4,'0'), supplier: fd.get('supplier'), item: fd.get('item'), qty: Number(fd.get('qty'))||1, price: Number(fd.get('price'))||0 }); saveJSON(SPR_KEY, sprs); renderPurchaseSPR();
    } else if (e.target.id === 'kzSupForm') {
      const sups = readJSON(SUP_KEY, []); sups.unshift({ name: fd.get('name'), phone: fd.get('phone'), city: fd.get('city') }); saveJSON(SUP_KEY, sups); renderSuppliers();
    } else if (e.target.id === 'kzPretForm') {
      const rets = readJSON(PRET_KEY, []); rets.unshift({ po: fd.get('po'), supplier: fd.get('supplier'), reason: fd.get('reason'), amount: Number(fd.get('amount'))||0 }); saveJSON(PRET_KEY, rets); renderPurchaseReturns();
    } else if (e.target.id === 'kzEhrmForm') {
      const st = readJSON(HRM_KEY, []); st.unshift({ name: fd.get('name'), role: fd.get('role'), dept: fd.get('dept'), phone: fd.get('phone'), salary: Number(fd.get('salary'))||0, att: {} }); saveJSON(HRM_KEY, st); renderHRM();
    } else if (e.target.id === 'kzEexpForm') {
      const ex = readJSON(EXP_KEY, []); ex.unshift({ title: fd.get('title'), cat: fd.get('cat'), amount: Number(fd.get('amount'))||0, date: new Date().toISOString().slice(0,10) }); saveJSON(EXP_KEY, ex); renderAccounting();
    }
  });

  window.KlynzoEnt = {
    register: (id, def) => { CUSTOM_MODS[id] = def; },
    open: (id, sub) => openEnterprise(id, sub),
    exit: exitEnterprise,
    rerender: renderEnt,
    setSub: s => { curSub = s; renderEnt(); },
    liveOrders,
    h: { $, esc, taka, readJSON, saveJSON, getProducts, getOnlineOrders, getAllSales, liveOrders, loadPOs, dlCSV, makeBarcodeSvg, IC }
  };
})();
</script>
"""
if 'id="klynzo-erp-enterprise"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Enterprise")
    html = html.replace("</body>", ent_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
