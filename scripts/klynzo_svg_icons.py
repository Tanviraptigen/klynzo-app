"""Klynzo Global Lucide-Style Vector SVG Icon Engine.
Replaces every raw Unicode emoji across Klynzo ERP, B2B Market, Portal, and Downloads
with uniform, razor-sharp 1.85px stroke inline SVG icons that inherit Light/Dark theme colors.
Safe for dynamic views, modals, AI replies, and ESC/POS/input fields.
"""
import sys
from pathlib import Path

svg_block = r"""<style id="klynzo-svg-icons-style">
.kz-svg-ico{
  display:inline-flex;align-items:center;justify-content:center;
  width:1.14em;height:1.14em;vertical-align:-0.19em;flex:none;
  pointer-events:none;line-height:1;
}
.kz-svg-ico svg{width:100%;height:100%;display:block;overflow:visible}
.kz-sl-kico .kz-svg-ico,.kz-hr-kico .kz-svg-ico,.kz-dv-pico .kz-svg-ico,
.kz-sl-empty .box .kz-svg-ico,.kz-st-mcard .kz-svg-ico{
  width:1em;height:1em;vertical-align:0;
}

/* Modern IMG_4175-style ERP Topbar Icons (Sky-blue modern SVGs + vibrant red notification pill) */
#kzOsTopbar .kz-os-ibtn{
  position:relative;width:36px!important;height:36px!important;border-radius:11px!important;
  display:inline-flex!important;align-items:center!important;justify-content:center!important;
  color:#0284c7!important;background:transparent;border:1px solid transparent;
  transition:background .15s,transform .15s,color .15s;padding:0!important;
}
#kzOsTopbar .kz-os-ibtn:hover{
  background:rgba(2,132,199,.11)!important;transform:translateY(-1px);
}
body.kz-os-dark #kzOsTopbar .kz-os-ibtn{color:#38bdf8!important}
body.kz-os-dark #kzOsTopbar .kz-os-ibtn:hover{background:rgba(56,189,248,.16)!important}
#kzOsTopbar .kz-os-ibtn svg{width:20px;height:20px;display:block;flex:none}
#kzOsAlerts .kz-os-nbdg{
  position:absolute;top:1px;right:0;min-width:19px;height:17px;padding:0 5px;
  border-radius:999px;background:#ef4444;color:#fff;
  font:800 10px/17px "Plus Jakarta Sans",Inter,system-ui,sans-serif;
  text-align:center;box-shadow:0 0 0 2px #fff;letter-spacing:-.02em;pointer-events:none;
}
body.kz-os-dark #kzOsAlerts .kz-os-nbdg{box-shadow:0 0 0 2px #0f172a}
#kzOsAlerts .kz-os-badge{display:none!important}
#kzOsBiz{
  display:inline-flex!important;align-items:center!important;gap:7px!important;
  padding:5px 13px!important;border-radius:10px!important;
  background:rgba(2,132,199,.07)!important;border:1px solid rgba(2,132,199,.15)!important;
  color:#334155!important;font-weight:700!important;font-size:13px!important;
}
#kzOsBiz svg{width:16px;height:16px;color:#0284c7;flex:none}
body.kz-os-dark #kzOsBiz{
  background:rgba(56,189,248,.11)!important;border-color:rgba(56,189,248,.22)!important;
  color:#e2e8f0!important;
}
body.kz-os-dark #kzOsBiz svg{color:#38bdf8}
#kzOsLangSel{
  height:34px;padding:0 26px 0 11px;border-radius:9px;
  border:1px solid #cbd5e1;background:#fff;color:#0f172a;
  font:650 12.5px/1 inherit;cursor:pointer;appearance:none;-webkit-appearance:none;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23475569' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='6 9 12 15 18 9'/%3E%3C/svg%3E");
  background-repeat:no-repeat;background-position:right 7px center;background-size:14px;
}
body.kz-os-dark #kzOsLangSel{
  background-color:#111c33;border-color:#26354d;color:#f1f5f9;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2394a3b8' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='6 9 12 15 18 9'/%3E%3C/svg%3E");
}

/* ── TABLET & MOBILE ERP WEB POLISH (<= 1180px, <= 900px & <= 768px) ── */
@media(max-width:1180px){
  /* Prevent topbar overflow and Workspace pill squishing on iPad landscape / small laptops */
  #kzOsTopbar{padding:0 12px!important;gap:8px!important}
  #kzOsTopbar .kz-os-tl{flex:1 1 auto;min-width:0;gap:6px!important}
  #kzOsTopbar .kz-os-tr{flex:0 0 auto;gap:5px!important;margin-left:auto}
  #kzOsTopbar #kzOsBiz,#kzOsTopbar .kz-os-pbtn.hide-sm,#kzOsTopbar #kzOsLangSel{display:none!important}
  #kzOsTopTitle{max-width:220px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  body.kz-os-inapp #kzOsHomeBtn{display:none!important}
}
@media(max-width:900px){
  /* Eliminate double nav bar inside v2 modules that already have their own horizontal pill nav,
     AND collapse #kzEntApp to 1 full-width column so #kzEntMain is never trapped in the 62px rail track */
  body.kz-ent-mode #kzEntApp:has(.kz-sl-nav,.kz-pf-nav),
  body.kz-ent-mode #kzEntApp.rail-wide:has(.kz-sl-nav,.kz-pf-nav){grid-template-columns:minmax(0,1fr)!important}
  body.kz-ent-mode #kzEntApp:has(.kz-sl-nav,.kz-pf-nav) #kzSubRail{display:none!important}
  body.kz-ent-mode #kzEntApp:has(.kz-sl-nav,.kz-pf-nav) #kzEntMain{
    grid-column:1 / -1!important;padding:0!important;
    background:transparent!important;border-color:transparent!important;box-shadow:none!important;
  }
  body.kz-ent-mode:has(#kzEntApp .kz-sl-nav,#kzEntApp .kz-pf-nav) #kzEntMenuBtn{display:none!important}
  body.kz-ent-mode #kzEntApp{padding:8px 8px 28px!important;gap:8px!important}
  body.kz-ent-mode #kzEntApp:not(:has(.kz-sl-nav,.kz-pf-nav)) #kzEntMain{padding:14px!important}
  /* Clean single-row portrait tablet & mobile topbar: zero collisions, zero clipped icons */
  #kzOsTopbar{padding:0 10px!important;gap:6px!important}
  #kzOsTopbar .kz-os-tl{flex:1;min-width:0;gap:6px!important}
  #kzOsTopbar .kz-os-tr{flex:none;gap:4px!important;margin-left:auto}
  #kzOsTopbar #kzOsBiz,#kzOsTopbar #kzOsCmdBtn,#kzOsTopbar #kzOsDockHome,#kzOsTopbar #kzOsOpenMkt,#kzOsTopbar #kzOsLockBtn,#kzOsTopbar #kzOsLogout,#kzOsTopbar #kzOsLangSel,#kzOsTopbar .kz-os-pbtn{display:none!important}
  /* Always keep Notifications (9+), AI Sparkle, Theme Palette & Profile Avatar visible and centered */
  #kzOsTopbar #kzOsAlerts,#kzOsTopbar #kzOsAiBtn,#kzOsTopbar #kzOsThemeBtn{display:inline-flex!important}
  #kzOsTopbar #kzOsAvatar{display:inline-flex!important;align-items:center!important;justify-content:center!important;width:32px!important;height:32px!important;border-radius:999px!important;padding:0!important;line-height:1!important}
  #kzOsTopbar .kz-os-ibtn{width:34px!important;height:34px!important;border-radius:10px!important}
  #kzOsTopbar .kz-os-ibtn svg{width:19px;height:19px}
  #kzOsTopTitle{max-width:210px!important;font-size:14.5px!important}
  body.kz-os-inapp #kzOsHomeBtn{display:none!important}
  /* Hide duplicate floating Business AI pill on portrait tablets/phones (AI Sparkle is in the topbar) */
  #klynzo-business-ai-launch{display:none!important}
  .kz-dv-tabs{flex-wrap:nowrap!important;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
  .kz-dv-tabs::-webkit-scrollbar{display:none}
  .kz-dv-tab{flex:none;white-space:nowrap;padding:8px 12px!important;font-size:12.5px!important}
  .kz-dv-wrap{padding:12px!important;gap:11px!important}
  .kz-pf-hd,.kz-sl-bar{padding:12px!important}
  .kz-pf-hd h2{font-size:16px!important}
}
@media(max-width:768px){
  #kzOsTopTitle{max-width:170px!important;font-size:14.5px!important}
  /* Give Home widgets breathing room above floating bottom dock */
  #kzOsHome{padding:12px 12px 104px!important}
  #kzOsDock{bottom:10px!important;padding:6px 10px!important;gap:8px!important}
  /* Compact 2-column POS product grid on phones */
  .kz-epos-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:8px!important}
  .kz-epos-card{padding:9px!important}
  .kz-epos-thumb{height:76px!important;font-size:20px!important}
  /* Crisp HRM KPI cards on phones */
  .kz-hr-kgrid{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:8px!important;padding:10px!important}
  .kz-hr-k{padding:10px!important;gap:8px!important;border-radius:12px!important}
  .kz-hr-kico{width:32px!important;height:32px!important;border-radius:9px!important;font-size:15px!important}
  .kz-hr-k small{font-size:11px!important;line-height:1.25}
  .kz-hr-k b{font-size:16px!important;white-space:nowrap}
  .kz-dv-grid{grid-template-columns:1fr!important}
  .kz-dv-pbtn{padding:10px 12px!important}
}
@media(max-width:560px){
  body.kz-ent-mode #kzEntApp:not(:has(.kz-sl-nav,.kz-pf-nav)) #kzEntMain{padding:12px!important}
}
</style>
<script id="klynzo-svg-icons">
(() => {
  if (window.KlynzoIcons) return;

  // Uniform 24x24 Lucide-style stroke SVG paths
  const P = {
    check:    '<polyline points="20 6 9 17 4 12"/>',
    checkC:   '<circle cx="12" cy="12" r="9" stroke="#16a34a"/><path d="m9 12 2 2 4-4" stroke="#16a34a"/>',
    x:        '<path d="M18 6 6 18M6 6l12 12"/>',
    xC:       '<circle cx="12" cy="12" r="9" stroke="#ef4444"/><path d="m15 9-6 6M9 9l6 6" stroke="#ef4444"/>',
    sparkle:  '<path d="m12 3 1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 16l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
    box:      '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
    printer:  '<polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
    finger:   '<path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"/><path d="M14 13.12c0 2.38 0 6.38-1 8.88"/><path d="M17.29 21.02c.12-.6.43-2.3.5-3.02"/><path d="M2 12a10 10 0 0 1 18-6"/><path d="M2 16h.01"/><path d="M21.8 16c.2-2 .131-5.354 0-6"/><path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"/><path d="M8.65 22c.21-.66.45-1.32.57-2"/><path d="M9 6.8a6 6 0 0 1 9 5.2v2"/>',
    cart:     '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
    bldg:     '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    card:     '<rect x="2" y="5" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/>',
    zap:      '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    bag:      '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/>',
    users:    '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    user:     '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    camera:   '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
    trash:    '<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>',
    refresh:  '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    lock:     '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    unlock:   '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 9.9-1"/>',
    pause:    '<rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/>',
    stop:     '<rect x="5" y="5" width="14" height="14" rx="2"/>',
    warn:     '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z" stroke="#f59e0b"/><path d="M12 9v4M12 17h.01" stroke="#f59e0b"/>',
    cog:      '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.85 1 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/>',
    mic:      '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/>',
    receipt:  '<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M8 7h8M8 11h8M8 15h5"/>',
    usb:      '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
    bt:       '<path d="m7 7 10 10-5 5V2l5 5L7 17"/>',
    eye:      '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    chat:     '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    clip:     '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M9 12h6M9 16h4"/>',
    store:    '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/><path d="M2 7h20"/>',
    truck:    '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
    phone:    '<rect x="5" y="2" width="14" height="20" rx="2"/><line x1="12" y1="18" x2="12.01" y2="18"/>',
    starF:    '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" fill="#f59e0b" stroke="#f59e0b"/>',
    starO:    '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    clock:    '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    pin:      '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    vol:      '<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/>',
    home:     '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    menu:     '<line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/>',
    brief:    '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    trendUp:  '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    trendDn:  '<polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/>',
    tag:      '<path d="M12 2H2v10l9.29 9.29c.94.94 2.48.94 3.42 0l6.58-6.58c.94-.94.94-2.48 0-3.42L12 2Z"/><path d="M7 7h.01"/>',
    timer:    '<line x1="10" y1="2" x2="14" y2="2"/><line x1="12" y1="14" x2="15" y2="11"/><circle cx="12" cy="14" r="8"/>',
    shield:   '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    bar:      '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>',
    palette:  '<circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"/>',
    bell:     '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    cal:      '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
    bot:      '<rect x="3" y="11" width="18" height="10" rx="2"/><circle cx="12" cy="5" r="2"/><path d="M12 7v4"/><line x1="8" y1="16" x2="8.01" y2="16"/><line x1="16" y1="16" x2="16.01" y2="16"/>',
    cloud:    '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    mega:     '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    scale:    '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10M12 3v18M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
    call:     '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    sun:      '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
    moon:     '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    laptop:   '<rect x="3" y="4" width="18" height="12" rx="2"/><line x1="2" y1="20" x2="22" y2="20"/>',
    desktop:  '<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>',
    rocket:   '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/>',
    power:    '<path d="M18.36 6.64a9 9 0 1 1-12.73 0"/><line x1="12" y1="2" x2="12" y2="12"/>',
    dotG:     '<circle cx="12" cy="12" r="6" fill="#16a34a" stroke="#16a34a"/>',
    dotR:     '<circle cx="12" cy="12" r="6" fill="#ef4444" stroke="#ef4444"/>',
    dotO:     '<circle cx="12" cy="12" r="6" fill="#f59e0b" stroke="#f59e0b"/>',
    banknote: '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2"/><path d="M6 12h.01M18 12h.01"/>',
    wallet:   '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    doc:      '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/>',
    trophy:   '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
    image:    '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>',
    edit:     '<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/>',
    backsp:   '<path d="M21 4H8l-7 8 7 8h13a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2z"/><line x1="18" y1="9" x2="12" y2="15"/><line x1="12" y1="9" x2="18" y2="15"/>',
    globe:    '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    mail:     '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    sliders:  '<line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="2" y1="14" x2="6" y2="14"/><line x1="10" y1="8" x2="14" y2="8"/><line x1="18" y1="16" x2="22" y2="16"/>',
    plus:     '<line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/>',
    gift:     '<polyline points="20 12 20 22 4 22 4 12"/><rect x="2" y="7" width="20" height="5"/><line x1="12" y1="22" x2="12" y2="7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z"/><path d="M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
    thumb:    '<path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2h0a3.13 3.13 0 0 1 3 3.88Z"/>',
    link:     '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
    calc:     '<rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="16" y1="14" x2="16" y2="18"/><path d="M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M8 18h.01M12 18h.01"/>',
    life:     '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/><line x1="4.93" y1="4.93" x2="9.17" y2="9.17"/><line x1="14.83" y1="14.83" x2="19.07" y2="19.07"/><line x1="14.83" y1="9.17" x2="19.07" y2="4.93"/><line x1="4.93" y1="19.07" x2="9.17" y2="14.83"/>',
    book:     '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    search:   '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
    barcode:  '<path d="M3 5v14M8 5v14M12 5v14M17 5v14M21 5v14"/>',
    radio:    '<path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/><path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"/>',
    save:     '<path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/><polyline points="7 3 7 8 15 8"/>',
    ticket:   '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2M13 17v2M13 11v2"/>',
    bank:     '<line x1="3" y1="22" x2="21" y2="22"/><line x1="6" y1="18" x2="6" y2="11"/><line x1="10" y1="18" x2="10" y2="11"/><line x1="14" y1="18" x2="14" y2="11"/><line x1="18" y1="18" x2="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
    bd:       '<rect x="2" y="5" width="20" height="14" rx="2.5" fill="#006a4e" stroke="#006a4e"/><circle cx="11" cy="12" r="4" fill="#f42a41" stroke="none"/>',
    arrowUp:  '<line x1="12" y1="19" x2="12" y2="5"/><polyline points="5 12 12 5 19 12"/>',
    compass:  '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    folder:   '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    ban:      '<circle cx="12" cy="12" r="10" stroke="#ef4444"/><line x1="4.93" y1="4.93" x2="19.07" y2="19.07" stroke="#ef4444"/>',
    flame:    '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z" stroke="#f97316"/>',
    key:      '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>',
    idcard:   '<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="12" r="2"/><path d="M14 10h4M14 14h4"/>',
    hourgl:   '<path d="M5 22h14M5 2h14"/><path d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22"/><path d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2"/>',
    puzzle:   '<path d="M19.439 7.85c-.049.322.059.648.289.878l1.568 1.568c.47.47.706 1.087.706 1.704s-.235 1.233-.706 1.704l-1.611 1.611a.98.98 0 0 1-.837.276c-.47-.07-.802-.48-.968-.925a2.501 2.501 0 1 0-3.214 3.214c.446.166.855.497.925.968a.979.979 0 0 1-.276.837l-1.61 1.61a2.404 2.404 0 0 1-1.705.707 2.402 2.402 0 0 1-1.704-.706l-1.568-1.568a1.026 1.026 0 0 0-.877-.29c-.493.074-.84.504-1.02.968a2.5 2.5 0 1 1-3.237-3.237c.464-.18.894-.527.967-1.02a1.026 1.026 0 0 0-.289-.877l-1.568-1.568A2.402 2.402 0 0 1 1.998 12c0-.617.236-1.234.706-1.704L4.315 8.685a.98.98 0 0 1 .837-.276c.47.07.802.48.968.925a2.501 2.501 0 1 0 3.214-3.214c-.446-.166-.855-.497-.925-.968a.979.979 0 0 1 .276-.837l1.61-1.61a2.404 2.404 0 0 1 1.705-.707 2.402 2.402 0 0 1 1.704.706l1.568 1.568c.23.23.556.338.877.29.493-.074.84-.504 1.02-.968a2.5 2.5 0 1 1 3.237 3.237c-.464.18-.894.527-.967 1.02Z"/>',
    papercl:  '<path d="m21.44 11.05-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48"/>',
    target:   '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    diamond:  '<rect x="6" y="6" width="12" height="12" rx="2" transform="rotate(45 12 12)"/>',
    grid:     '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    apple:    '<path d="M12 20.94c1.5 0 2.75 1.06 4 1.06 3 0 6-8 6-12.22A4.91 4.91 0 0 0 17 5c-2.22 0-3.2 1.44-5 1.44S9.22 5 7 5a4.91 4.91 0 0 0-5 4.78C2 14 5 22 8 22c1.25 0 2.5-1.06 4-1.06Z"/><path d="M10 2c1 .5 2 2 2 5"/>',
    heart:    '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    headph:   '<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/>',
    watch:    '<circle cx="12" cy="12" r="6"/><polyline points="12 10 12 12 13 13"/><path d="m16.13 7.66-.81-4.05a2 2 0 0 0-2-1.61h-2.68a2 2 0 0 0-2 1.61l-.78 4.05"/><path d="m7.88 16.36.8 4a2 2 0 0 0 2 1.61h2.72a2 2 0 0 0 2-1.61l.81-4.05"/>',
    battery:  '<rect x="2" y="7" width="16" height="10" rx="2"/><line x1="22" y1="11" x2="22" y2="13"/><line x1="6" y1="11" x2="6" y2="13"/><line x1="10" y1="11" x2="10" y2="13"/>',
    magnet:   '<path d="m6 15-4-4 6.75-6.77a7.79 7.79 0 0 1 11 11L13 22l-4-4 6.39-6.36a2.14 2.14 0 0 0-3-3L6 15"/><path d="m5 8 4 4"/><path d="m12 15 4 4"/>',
    keybd:    '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M6 8h.01M10 8h.01M14 8h.01M18 8h.01M8 12h.01M12 12h.01M16 12h.01M7 16h10"/>',
    shirt:    '<path d="M20.38 3.46 16 2a4 4 0 0 1-8 0L3.62 3.46a2 2 0 0 0-1.34 2.23l.58 3.47a1 1 0 0 0 .99.84H6v10c0 1.1.9 2 2 2h8a2 2 0 0 0 2-2V10h2.15a1 1 0 0 0 .99-.84l.58-3.47a2 2 0 0 0-1.34-2.23z"/>',
    shoe:     '<path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z"/><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z"/>',
    glasses:  '<circle cx="6" cy="15" r="4"/><circle cx="18" cy="15" r="4"/><path d="M14 15a2 2 0 0 0-2-2 2 2 0 0 0-2 2"/><path d="M2.5 13 5 7c.7-1.3 1.4-2 3-2"/><path d="M21.5 13 19 7c-.7-1.3-1.5-2-3-2"/>',
    bulb:     '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    droplet:  '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
    cup:      '<path d="M17 8h1a4 4 0 1 1 0 8h-1"/><path d="M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4Z"/><line x1="6" y1="2" x2="6" y2="4"/><line x1="10" y1="2" x2="10" y2="4"/><line x1="14" y1="2" x2="14" y2="4"/>',
    crown:    '<path d="m2 4 3 12h14l3-12-6 7-4-7-4 7-6-7zm3 16h14"/>',
  };

  // Complete 1-to-1 map from every emoji / pictorial glyph -> crisp Lucide SVG key
  const MAP = {
    '🧑‍🤝‍🧑':'users', '🇧🇩':'bd', '🧑‍💼':'user',
    '✓':'check', '✅':'checkC', '✕':'x',
    '✦':'sparkle', '✨':'sparkle', '🔮':'sparkle', '❖':'grid',
    '📦':'box', '🗄':'folder', '🗂':'folder', '🧻':'receipt',
    '🖨':'printer', '👆':'finger', '🛒':'cart', '🛍':'bag', '👜':'bag',
    '🏢':'bldg', '🏦':'bank', '🏪':'store', '🏠':'home',
    '💳':'card', '💵':'banknote', '💰':'wallet', '💸':'banknote',
    '⚡':'zap', '🔥':'flame', '🚀':'rocket', '🎉':'sparkle',
    '👥':'users', '👤':'user', '🧑':'user', '🤝':'users', '🪪':'idcard',
    '📷':'camera', '🔫':'barcode', '🗑':'trash', '🔄':'refresh', '🔁':'refresh',
    '🔒':'lock', '🔐':'lock', '🔓':'unlock', '🔑':'key', '🛡':'shield',
    '⏸':'pause', '⏹':'stop', '⚠':'warn', '⚙':'cog', '🎛':'sliders',
    '🎙':'mic', '🔊':'vol', '🧾':'receipt', '🔌':'usb', '📶':'bt', '📡':'radio',
    '👁':'eye', '💬':'chat', '📋':'clip', '📄':'doc', '📑':'doc', '📜':'doc', '📝':'edit', '📖':'book',
    '🚚':'truck', '📱':'phone', '💻':'laptop', '🖥':'desktop', '🍎':'apple',
    '★':'starF', '⭐':'starF', '☆':'starO', '🏆':'trophy', '🎯':'target',
    '🕒':'clock', '🕘':'clock', '⏱':'timer', '⏳':'hourgl',
    '📍':'pin', '📌':'pin', '🧭':'compass',
    '☰':'menu', '💼':'brief', '📈':'trendUp', '📉':'trendDn', '📊':'bar',
    '🏷':'tag', '🎫':'ticket', '🎨':'palette', '🔔':'bell',
    '📅':'cal', '🗓':'cal', '📆':'cal',
    '🤖':'bot', '☁':'cloud', '📢':'mega', '📣':'mega',
    '⚖':'scale', '📞':'call', '☀':'sun', '🌙':'moon', '☾':'moon',
    '⏻':'power', '🟢':'dotG', '🔴':'dotR', '🟠':'dotO', '🚫':'ban',
    '🖼':'image', '✎':'edit', '✏':'edit', '⌫':'backsp', '♧':'sparkle',
    '🌐':'globe', '🌏':'globe', '✉':'mail', '📩':'mail', '➕':'plus', '🎁':'gift',
    '👍':'thumb', '🔗':'link', '📎':'papercl', '🧮':'calc', '🛟':'life',
    '🔍':'search', '💾':'save', '⬆':'arrowUp', '🔷':'diamond', '🧩':'puzzle',
    '❤':'heart', '🎧':'headph', '⌚':'watch', '🔋':'battery', '🧲':'magnet',
    '⌨':'keybd', '👕':'shirt', '👟':'shoe', '🕶':'glasses', '💡':'bulb',
    '🪔':'bulb', '🧴':'droplet', '🥤':'cup', '🪥':'sparkle', '♙':'crown',
  };

  // Build single compiled regex (multi-codepoint sequences first, strip optional variation selector FE0F)
  const keys = Object.keys(MAP).sort((a, b) => b.length - a.length);
  const escRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const RE = new RegExp('(?:' + keys.map(escRe).join('|') + ')\\uFE0F?', 'gu');
  const STRIP_RE = new RegExp('(?:' + keys.map(escRe).join('|') + ')\\uFE0F?\\s*', 'gu');

  const mkSvg = (key) => {
    const d = P[key] || P.sparkle;
    return '<span class="kz-svg-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg></span>';
  };

  const SKIP = new Set(['SCRIPT', 'STYLE', 'TEXTAREA', 'INPUT', 'SELECT', 'OPTION', 'TITLE', 'NOSCRIPT', 'SVG', 'PATH', 'CODE', 'PRE']);

  const upgradeTextNode = (node) => {
    const val = node.nodeValue;
    if (!val || !RE.test(val)) return;
    RE.lastIndex = 0;
    const frag = document.createDocumentFragment();
    let last = 0, m;
    while ((m = RE.exec(val)) !== null) {
      if (m.index > last) frag.appendChild(document.createTextNode(val.slice(last, m.index)));
      const clean = m[0].replace(/\uFE0F/g, '');
      const key = MAP[clean];
      if (key) {
        const tmp = document.createElement('span');
        tmp.innerHTML = mkSvg(key);
        if (tmp.firstChild) frag.appendChild(tmp.firstChild);
      } else {
        frag.appendChild(document.createTextNode(m[0]));
      }
      last = RE.lastIndex;
    }
    if (last < val.length) frag.appendChild(document.createTextNode(val.slice(last)));
    node.parentNode && node.parentNode.replaceChild(frag, node);
  };

  const upgradeTree = (root) => {
    if (!root) return;
    if (root.nodeType === 3) {
      const p = root.parentElement;
      if (p && !SKIP.has(p.tagName) && !p.closest('.kz-svg-ico,svg')) upgradeTextNode(root);
      return;
    }
    if (root.nodeType !== 1) return;
    if (SKIP.has(root.tagName) || root.classList?.contains('kz-svg-ico')) return;

    // Clean emojis out of placeholders cleanly
    if (root.querySelectorAll) {
      root.querySelectorAll('input[placeholder],textarea[placeholder]').forEach(el => {
        const ph = el.getAttribute('placeholder');
        if (ph && RE.test(ph)) { RE.lastIndex = 0; el.setAttribute('placeholder', ph.replace(STRIP_RE, '').trim()); }
      });
    }

    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        const p = n.parentElement;
        if (!p || SKIP.has(p.tagName) || p.closest('.kz-svg-ico,svg')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    const toFix = [];
    let cur;
    while ((cur = walker.nextNode())) {
      if (cur.nodeValue && RE.test(cur.nodeValue)) { RE.lastIndex = 0; toFix.push(cur); }
    }
    for (let i = 0; i < toFix.length; i++) upgradeTextNode(toFix[i]);
  };

  // Batched MutationObserver for instant zero-jank upgrades on dynamic renders
  const pending = new Set();
  let scheduled = false;
  const flush = () => {
    scheduled = false;
    const nodes = [...pending];
    pending.clear();
    for (let i = 0; i < nodes.length; i++) {
      if (nodes[i] && nodes[i].isConnected) upgradeTree(nodes[i]);
    }
    upgradeErpTopbar();
  };

  const mo = new MutationObserver(muts => {
    for (let i = 0; i < muts.length; i++) {
      const m = muts[i];
      if (m.type === 'characterData' && m.target) {
        pending.add(m.target);
      } else if (m.addedNodes && m.addedNodes.length) {
        for (let j = 0; j < m.addedNodes.length; j++) {
          const n = m.addedNodes[j];
          if (n.nodeType === 1 && n.classList?.contains('kz-svg-ico')) continue;
          pending.add(n);
        }
      }
    }
    if (pending.size && !scheduled) {
      scheduled = true;
      queueMicrotask(flush);
    }
  });

  // Upgrade ERP Topbar icons to IMG_4175 ultra-modern sky-blue glass aesthetic
  const TOP_SVGS = {
    home: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5"/><path d="M9 21v-6a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v6"/></svg>',
    grid: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/></svg>',
    cmd:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"><path d="M18 3a3 3 0 0 0-3 3v12a3 3 0 0 0 3 3 3 3 0 0 0 3-3 3 3 0 0 0-3-3H6a3 3 0 0 0-3 3 3 3 0 0 0 3 3 3 3 0 0 0 3-3V6a3 3 0 0 0-3-3 3 3 0 0 0-3 3 3 3 0 0 0 3 3h12a3 3 0 0 0 3-3 3 3 0 0 0-3-3z"/></svg>',
    bell: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>',
    ai:   '<svg viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M10.5 3.5c.3-.8 1.4-.8 1.7 0l1.6 4.2 4.2 1.6c.8.3.8 1.4 0 1.7l-4.2 1.6-1.6 4.2c-.3.8-1.4.8-1.7 0l-1.6-4.2-4.2-1.6c-.8-.3-.8-1.4 0-1.7l4.2-1.6 1.6-4.2z"/><path d="M18.4 14.5c.2-.5.9-.5 1.1 0l.8 2 2 .8c.5.2.5.9 0 1.1l-2 .8-.8 2c-.2.5-.9.5-1.1 0l-.8-2-2-.8c-.5-.2-.5-.9 0-1.1l2-.8.8-2z"/></svg>',
    theme:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10c1.05 0 1.9-.85 1.9-1.9 0-.47-.18-.9-.48-1.24-.29-.33-.46-.75-.46-1.22 0-1.05.85-1.9 1.9-1.9H17c2.76 0 5-2.24 5-5 0-4.96-4.48-8.74-10-8.74Z"/><circle cx="7.5" cy="11.5" r="1.25" fill="currentColor" stroke="none"/><circle cx="10.5" cy="7.5" r="1.25" fill="currentColor" stroke="none"/><circle cx="15.5" cy="8.5" r="1.25" fill="currentColor" stroke="none"/><circle cx="17.5" cy="12" r="1.25" fill="currentColor" stroke="none"/></svg>',
    lock: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2.5"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/><circle cx="12" cy="16" r="1" fill="currentColor" stroke="none"/></svg>',
    bldg: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/></svg>',
  };

  const upgradeErpTopbar = () => {
    const tb = document.getElementById('kzOsTopbar');
    if (!tb) return;
    const setBtn = (id, svg, title) => {
      const b = document.getElementById(id);
      if (!b || b.dataset.kzTopUpd === '1') return;
      b.dataset.kzTopUpd = '1';
      if (title) b.title = title;
      b.innerHTML = svg;
    };
    setBtn('kzOsDockHome', TOP_SVGS.home, 'Home / Launchpad');
    setBtn('kzOsOpenMkt',  TOP_SVGS.grid, 'App Market & Modules');
    setBtn('kzOsCmdBtn',   TOP_SVGS.cmd,  'Command Palette (Ctrl+K)');
    setBtn('kzOsAiBtn',    TOP_SVGS.ai,   'Klynzo AI Copilot');
    setBtn('kzOsThemeBtn', TOP_SVGS.theme,'Theme & Appearance');
    setBtn('kzOsLockBtn',  TOP_SVGS.lock, 'Biometric / PIN Lock');

    const al = document.getElementById('kzOsAlerts');
    if (al && al.dataset.kzTopUpd !== '1') {
      al.dataset.kzTopUpd = '1';
      al.title = 'Notifications';
      let cnt = 9;
      try {
        const nf = JSON.parse(localStorage.getItem('klynzo-st-notifs-v1') || 'null');
        if (nf && Array.isArray(nf.list)) {
          const unread = nf.list.filter(x => x.status !== 'Read').length;
          if (unread > 0) cnt = Math.max(unread, 9);
        }
      } catch (e) {}
      al.innerHTML = TOP_SVGS.bell + '<span class="kz-os-badge" id="kzOsAlertBdg"></span><span class="kz-os-nbdg" id="kzOsNotifPill">' + (cnt >= 9 ? '9+' : cnt) + '</span>';
    }

    const biz = document.getElementById('kzOsBiz');
    if (biz && !biz.querySelector('svg')) {
      const txt = (biz.textContent || 'Klynzo').trim();
      biz.innerHTML = TOP_SVGS.bldg + '<span>' + txt + '</span>';
    }

    // Add sleek IMG_4175 Language selector right after Theme Palette icon
    const tr = tb.querySelector('.kz-os-tr');
    const thBtn = document.getElementById('kzOsThemeBtn');
    if (tr && !document.getElementById('kzOsLangSel')) {
      const sel = document.createElement('select');
      sel.id = 'kzOsLangSel';
      sel.setAttribute('aria-label', 'Language');
      sel.innerHTML = '<option value="en">English</option><option value="bn">বাংলা</option>';
      try { sel.value = localStorage.getItem('klynzo-erp-lang') || 'en'; } catch (e) {}
      sel.addEventListener('change', () => {
        try { localStorage.setItem('klynzo-erp-lang', sel.value); } catch (e) {}
        document.documentElement.lang = sel.value;
      });
      if (thBtn && thBtn.nextSibling) tr.insertBefore(sel, thBtn.nextSibling);
      else tr.appendChild(sel);
    }
  };

  const boot = () => {
    if (document.body) {
      upgradeTree(document.body);
      upgradeErpTopbar();
      setTimeout(upgradeErpTopbar, 500);
      setTimeout(upgradeErpTopbar, 1500);
      mo.observe(document.body, { childList: true, subtree: true, characterData: true });
    }
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.KlynzoIcons = {
    svg: (k) => mkSvg(MAP[k] || k),
    upgrade: upgradeTree,
    upgradeTopbar: upgradeErpTopbar,
  };
})();
</script>
"""

for arg in sys.argv[1:]:
    p = Path(arg)
    if not p.exists():
        continue
    html = p.read_text(encoding="utf-8")
    if 'id="klynzo-svg-icons"' not in html:
        if "</body>" not in html:
            raise SystemExit(f"Could not find </body> in {p}")
        html = html.replace("</body>", svg_block + "</body>", 1)
        p.write_text(html, encoding="utf-8")
        print(f"[SVG ICONS] Injected into {p}")
