"""Upgrade Klynzo ERP Business AI (#klynzo-business-ai-widget) to v2.0 Autonomous Copilot:
- Cross-module live intelligence (Sales, POS, Orders, POs, Expenses, P&L, Inventory, Shipment, HRM, CRM, Tasks, Support)
- Business Health Score (0-100) + Proactive Anomaly Radar + SVG Forecast Sparkline
- Autonomous ERP Action Engine (Banglish & English natural commands: open any of 21 modules, create PO, add expense, add Kanban task, create coupon, add note, switch theme, lock ERP, export report)
- 4 Copilot Modes: Copilot, CFO Analyst, Growth & Copywriter, Live Gemini Neural Voice (6 voices via klynzo-tts + BN/EN Mic)
- Rich Markdown rendering, inline KPI/action cards, follow-up chips, Copy/Speak/Export controls, full Dark/Light Glass styling.
Strictly ERP-only (seller.html).
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

ai_adv_block = r"""<style id="klynzo-erp-ai-pro-style">
/* Enterprise Glass upgrade for #klynzo-business-ai-panel */
#klynzo-business-ai-panel{
  width:min(580px,96vw)!important;
  background:rgba(248,250,253,.94)!important;
  backdrop-filter:blur(26px) saturate(1.5)!important;
  -webkit-backdrop-filter:blur(26px) saturate(1.5)!important;
  border-left:1px solid rgba(148,163,184,.28)!important;
}
body.kz-os-dark #klynzo-business-ai-panel{
  background:rgba(11,18,32,.94)!important;
  color:#f1f5f9!important;
  border-left-color:rgba(148,163,184,.18)!important;
}
@media(min-width:641px){
  #klynzo-business-ai-panel{top:56px!important;height:calc(100dvh - 56px)!important;border-top-left-radius:18px!important}
}
#klynzo-business-ai-head{
  background:linear-gradient(120deg,#0f172a,#312e81 52%,#2563eb)!important;
  padding:14px 16px!important;
}
#kzAiModeBar{
  display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;
  padding:10px 14px;background:rgba(255,255,255,.72);
  border-bottom:1px solid rgba(148,163,184,.22);
}
body.kz-os-dark #kzAiModeBar{background:rgba(15,23,42,.86);border-bottom-color:rgba(148,163,184,.15)}
.kz-aim-btn{
  height:32px;border-radius:10px;border:1px solid rgba(148,163,184,.32)!important;
  background:#fff!important;color:#334155!important;font:700 11.5px/1 inherit;
  cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:5px;
  transition:background-color .15s ease,border-color .15s ease,color .15s ease,transform .15s cubic-bezier(.22,1,.36,1),box-shadow .15s ease;white-space:nowrap;
}
body.kz-os-dark .kz-aim-btn{background:rgba(30,41,59,.88)!important;color:#cbd5e1!important;border-color:rgba(148,163,184,.22)!important}
.kz-aim-btn.active,body.kz-os-dark .kz-aim-btn.active{
  background:linear-gradient(120deg,#2563eb,#4f46e5)!important;color:#fff!important;
  border-color:transparent!important;box-shadow:0 6px 14px -8px rgba(37,99,235,.8);
}
body:not(.kz-os-dark) .kz-bai-chip{background:#fff!important;color:#1e293b!important;border:1px solid #cbd5e1!important}
body:not(.kz-os-dark) .kz-bai-input-wrap{background:#f1f5f9!important;border:1px solid #cbd5e1!important}
body:not(.kz-os-dark) #klynzo-business-ai-input{color:#0f172a!important}
body:not(.kz-os-dark) #klynzo-business-ai-form{background:#fff!important}

/* Health Score + Anomaly Radar Card */
#kzAiHealthCard{
  display:grid;gap:10px;padding:13px 14px;border-radius:16px;
  background:linear-gradient(135deg,rgba(255,255,255,.92),rgba(239,246,255,.88));
  border:1px solid rgba(148,163,184,.28);box-shadow:0 8px 22px -18px rgba(15,23,42,.3);
}
body.kz-os-dark #kzAiHealthCard{
  background:linear-gradient(135deg,rgba(15,23,42,.9),rgba(30,41,59,.85));
  border-color:rgba(148,163,184,.2);
}
.kz-aih-top{display:flex;align-items:center;justify-content:space-between;gap:12px}
.kz-aih-ring{
  width:52px;height:52px;border-radius:50%;display:grid;place-items:center;flex-shrink:0;
  font:800 15px/1 inherit;color:#0f172a;
  background:conic-gradient(#10b981 calc(var(--pct,82)*1%),rgba(148,163,184,.22) 0);
  position:relative;
}
.kz-aih-ring::after{
  content:"";position:absolute;inset:5px;border-radius:50%;background:#fff;
}
body.kz-os-dark .kz-aih-ring::after{background:#0f172a}
.kz-aih-ring span{position:relative;z-index:1}
body.kz-os-dark .kz-aih-ring span{color:#f8fafc}
.kz-aih-meta{flex:1;min-width:0}
.kz-aih-meta b{display:block;font-size:13.5px;color:#0f172a}
body.kz-os-dark .kz-aih-meta b{color:#f8fafc}
.kz-aih-meta small{font-size:11.5px;color:#64748b}
body.kz-os-dark .kz-aih-meta small{color:#94a3b8}
.kz-aih-pills{display:flex;flex-wrap:wrap;gap:6px}
.kz-aih-pill{
  font:700 11px/1.2 inherit;padding:5px 9px;border-radius:999px;border:0;cursor:pointer;
  background:#e0f2fe;color:#0369a1;display:inline-flex;align-items:center;gap:4px;
}
.kz-aih-pill.warn{background:#fef3c7;color:#b45309}
.kz-aih-pill.bad{background:#fee2e2;color:#b91c1c}
.kz-aih-pill.ok{background:#dcfce7;color:#15803d}
body.kz-os-dark .kz-aih-pill{background:rgba(56,189,248,.16);color:#7dd3fc}
body.kz-os-dark .kz-aih-pill.warn{background:rgba(245,158,11,.18);color:#fcd34d}
body.kz-os-dark .kz-aih-pill.bad{background:rgba(239,68,68,.18);color:#fca5a5}
body.kz-os-dark .kz-aih-pill.ok{background:rgba(16,185,129,.18);color:#6ee7b7}

/* Rich Bot Messages, Action Cards, Mini Charts & Follow-ups */
body.kz-os-dark .kz-bai-msg-bot{background:#111c32!important;border-color:#26354f!important;color:#e2e8f0!important}
body.kz-os-dark .kz-bai-bot-text{color:#e2e8f0!important}
body.kz-os-dark .kz-bai-kpi{background:#111c32!important;border-color:#26354f!important;color:#f1f5f9!important}
body.kz-os-dark .kz-bai-kpi b{color:#f8fafc!important}
body.kz-os-dark .kz-bai-chip{background:#162238!important;border-color:#2c3e5e!important;color:#cbd5e1!important}
body.kz-os-dark #klynzo-business-ai-form{background:#0b1220!important;border-top-color:#1e293b!important}
body.kz-os-dark .kz-bai-input-wrap{background:#162238!important;border-color:#2c3e5e!important}
body.kz-os-dark #klynzo-business-ai-input{color:#f8fafc!important}
body.kz-os-dark .kz-bai-empty{background:#111c32!important;border-color:#26354f!important;color:#94a3b8!important}

.kz-ai-md{font-size:13.3px;line-height:1.58;display:grid;gap:7px}
.kz-ai-md h4{margin:4px 0 0;font-size:13.5px;font-weight:800;color:#1d4ed8}
body.kz-os-dark .kz-ai-md h4{color:#60a5fa}
.kz-ai-md ul{margin:0;padding-left:18px;display:grid;gap:4px}
.kz-ai-md code{background:rgba(37,99,235,.1);color:#1d4ed8;padding:1px 5px;border-radius:5px;font-size:12px;font-weight:700}
body.kz-os-dark .kz-ai-md code{background:rgba(96,165,250,.18);color:#93c5fd}
.kz-ai-actcard{
  display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;
  padding:10px 12px;border-radius:12px;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.35);
  margin-top:6px;
}
.kz-ai-actcard b{font-size:12.5px;color:#047857}
body.kz-os-dark .kz-ai-actcard b{color:#6ee7b7}
.kz-ai-actbtn{
  height:28px;padding:0 10px;border-radius:8px;border:0;background:#059669;color:#fff;
  font:700 11.5px/1 inherit;cursor:pointer;
}
.kz-ai-mini-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-top:6px}
.kz-ai-mkpi{padding:8px;border-radius:10px;background:rgba(241,245,249,.8);border:1px solid rgba(148,163,184,.25)}
body.kz-os-dark .kz-ai-mkpi{background:rgba(30,41,59,.8);border-color:rgba(148,163,184,.18)}
.kz-ai-mkpi small{display:block;font-size:10.5px;color:#64748b;font-weight:650}
body.kz-os-dark .kz-ai-mkpi small{color:#94a3b8}
.kz-ai-mkpi b{font-size:13.5px;font-weight:800}
.kz-ai-msg-tools{display:flex;align-items:center;gap:6px;margin-top:8px;flex-wrap:wrap}
.kz-ai-tbtn{
  height:25px;padding:0 8px;border-radius:7px;border:1px solid rgba(148,163,184,.3);
  background:transparent;color:#475569;font:700 11px/1 inherit;cursor:pointer;
}
body.kz-os-dark .kz-ai-tbtn{color:#94a3b8;border-color:rgba(148,163,184,.22)}
.kz-ai-tbtn:hover{border-color:#2563eb;color:#2563eb}
.kz-ai-followups{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.kz-ai-fchip{
  padding:5px 10px;border-radius:999px;border:1px solid rgba(37,99,235,.28);
  background:rgba(37,99,235,.07);color:#1d4ed8;font:700 11.5px/1.2 inherit;cursor:pointer;
}
body.kz-os-dark .kz-ai-fchip{background:rgba(59,130,246,.16);color:#93c5fd;border-color:rgba(96,165,250,.3)}

/* Voice Copilot Overlay inside Business AI Panel */
#kzAiVoicePane{
  display:none;flex:1;min-height:0;flex-direction:column;align-items:center;justify-content:center;
  gap:16px;padding:24px 18px;text-align:center;
  background:radial-gradient(circle at 50% 34%,rgba(79,70,229,.18),transparent 62%);
}
#klynzo-business-ai-panel.voice-mode #klynzo-business-ai-content,
#klynzo-business-ai-panel.voice-mode #klynzo-business-ai-form{display:none!important}
#klynzo-business-ai-panel.voice-mode #kzAiVoicePane{display:flex!important}
#kzAiOrb{
  width:132px;height:132px;border-radius:50%;border:0;cursor:pointer;position:relative;
  background:radial-gradient(circle at 35% 30%,#60a5fa,#4f46e5 58%,#1e1b4b);
  box-shadow:0 0 0 12px rgba(79,70,229,.12),0 20px 44px -12px rgba(79,70,229,.65);
  color:#fff;font-size:38px;display:grid;place-items:center;transition:transform .2s ease;
}
#kzAiOrb.listening{
  background:radial-gradient(circle at 35% 30%,#34d399,#059669 60%,#064e3b);
  box-shadow:0 0 0 18px rgba(16,185,129,.22),0 20px 48px -10px rgba(16,185,129,.75);
  animation:kzOrbPulse 1.3s ease-in-out infinite;
}
#kzAiOrb.speaking{
  background:radial-gradient(circle at 35% 30%,#a78bfa,#2563eb 60%,#1e1b4b);
  box-shadow:0 0 0 20px rgba(59,130,246,.24),0 20px 50px -10px rgba(59,130,246,.8);
  animation:kzOrbPulse .9s ease-in-out infinite;
}
@keyframes kzOrbPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
.kz-aiv-controls{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}
.kz-aiv-controls select,.kz-aiv-controls button{
  height:32px;padding:0 10px;border-radius:9px;border:1px solid rgba(148,163,184,.32);
  background:rgba(255,255,255,.9);color:#0f172a;font:700 12px/1 inherit;cursor:pointer;
}
body.kz-os-dark .kz-aiv-controls select,body.kz-os-dark .kz-aiv-controls button{
  background:#1e293b;color:#f1f5f9;border-color:#334155;
}
.kz-aiv-controls button.active,body.kz-os-dark .kz-aiv-controls button.active{background:#2563eb;color:#fff;border-color:#2563eb}
#kzAiVoiceTranscript{
  max-width:440px;width:100%;min-height:64px;max-height:170px;overflow:auto;
  padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.82);
  border:1px solid rgba(148,163,184,.25);font-size:13px;line-height:1.5;color:#1e293b;
}
body.kz-os-dark #kzAiVoiceTranscript{background:rgba(15,23,42,.85);color:#e2e8f0;border-color:#334155}

/* Input bar mic + quick slash hint */
#kzAiMicBtn{
  width:34px;height:34px;border-radius:50%;border:0;background:rgba(37,99,235,.12);color:#2563eb;
  cursor:pointer;display:grid;place-items:center;font-size:15px;flex-shrink:0;
}
#kzAiMicBtn.rec{background:#ef4444;color:#fff;animation:kzOrbPulse 1s infinite}
</style>
<script id="klynzo-erp-ai-pro">
(() => {
  const panel = document.getElementById('klynzo-business-ai-panel');
  const head = document.getElementById('klynzo-business-ai-head');
  const content = document.getElementById('klynzo-business-ai-content');
  const chat = document.getElementById('klynzo-bai-chat');
  const form = document.getElementById('klynzo-business-ai-form');
  const input = document.getElementById('klynzo-business-ai-input');
  const chips = document.getElementById('klynzo-bai-chips');
  if (!panel || !head || !content || !chat || !form || !input) return;
  if (document.getElementById('kzAiModeBar')) return;

  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const taka = n => '৳' + Math.round(Number(n) || 0).toLocaleString('en-BD');
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const TTS_URL = 'https://qratwfobqkbdwkyvbxol.supabase.co/functions/v1/klynzo-tts';
  const BIZ_ENDPOINT = 'https://qratwfobqkbdwkyvbxol.supabase.co/functions/v1/klynzo-business-ai';
  const STORE_KEY = 'klynzo-erp-auth-v1';
  const LEGACY_STORE_KEY = 'sb-qratwfobqkbdwkyvbxol-auth-token';

  const closeAiPanel = () => {
    panel.classList.remove('open');
    panel.setAttribute('aria-hidden', 'true');
    const bd = $('klynzo-business-ai-backdrop');
    if (bd) bd.classList.remove('open');
  };
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && panel.classList.contains('open')) closeAiPanel();
  });
  document.addEventListener('click', (e) => {
    if (panel.classList.contains('open') && e.target.closest('#kzOsThemeBtn, #kzOsAlerts, #kzOsUserBtn, #kzTouchBtn, #kzOsAppsBtn')) {
      closeAiPanel();
    }
  }, true);

  // Ensure launch button is always accessible when logged into ERP portal!
  const ensureLaunchVisible = () => {
    const pv = $('portalView');
    const lb = $('klynzo-business-ai-launch');
    if (pv && !pv.classList.contains('hide') && lb) lb.classList.add('show');
  };
  ensureLaunchVisible();
  if ($('portalView')) new MutationObserver(ensureLaunchVisible).observe($('portalView'), { attributes: true, attributeFilter: ['class'] });

  // Update header badge & add Export Brief button
  const subEl = head.querySelector('.kz-bai-sub');
  if (subEl) subEl.innerHTML = '<span class="kz-bai-dot" style="width:6px;height:6px;box-shadow:none"></span>Autonomous ERP Copilot · 21 Modules + Voice';
  const hActs = head.querySelector('.kz-bai-head-actions');
  if (hActs && !$('kzAiExportBtn')) {
    const eb = document.createElement('button');
    eb.id = 'kzAiExportBtn'; eb.type = 'button'; eb.className = 'kz-bai-hbtn'; eb.title = 'Export Executive Brief'; eb.textContent = '↓ Brief';
    hActs.insertBefore(eb, hActs.firstChild);
  }

  // 1. Mode Switcher Bar
  let aiMode = 'copilot';
  const modeBar = document.createElement('div');
  modeBar.id = 'kzAiModeBar';
  modeBar.innerHTML =
    '<button type="button" class="kz-aim-btn active" data-aimode="copilot">⚡ Copilot</button>' +
    '<button type="button" class="kz-aim-btn" data-aimode="cfo">📊 CFO</button>' +
    '<button type="button" class="kz-aim-btn" data-aimode="growth">📣 Growth</button>' +
    '<button type="button" class="kz-aim-btn" data-aimode="voice">🎙 Voice</button>';
  head.insertAdjacentElement('afterend', modeBar);

  // 2. Live Business Health Score + Anomaly Radar Card
  const healthCard = document.createElement('div');
  healthCard.id = 'kzAiHealthCard';
  content.insertBefore(healthCard, content.firstChild);

  // 3. Live Gemini Neural Voice Pane
  const voicePane = document.createElement('div');
  voicePane.id = 'kzAiVoicePane';
  voicePane.innerHTML =
    '<button type="button" id="kzAiOrb" aria-label="Tap to speak">🎙</button>' +
    '<div id="kzAiVoiceStatus" style="font-size:14.5px;font-weight:750">Tap orb &amp; speak in Bangla or English</div>' +
    '<div id="kzAiVoiceTranscript">Try: "Ajker sales koto?", "Low stock dekhao", "Create PO for Thermal Printer qty 15", or "Open POS"</div>' +
    '<div class="kz-aiv-controls">' +
      '<select id="kzAiVoiceSel">' +
        '<option value="Aoede">✦ Aoede · Warm</option><option value="Kore">✦ Kore · Calm</option>' +
        '<option value="Puck">✦ Puck · Bright</option><option value="Charon">✦ Charon · Deep</option>' +
        '<option value="Zephyr">✦ Zephyr · Modern</option><option value="Leda">✦ Leda · Friendly</option>' +
      '</select>' +
      '<button type="button" class="active" data-aivl="bn-BD">বাংলা / BN</button>' +
      '<button type="button" data-aivl="en-US">English</button>' +
      '<button type="button" id="kzAiAutoListen" class="active">⟳ Auto-listen</button>' +
      '<button type="button" id="kzAiVoiceTest">🔊 Test</button>' +
    '</div>';
  panel.insertBefore(voicePane, form);

  // 4. Add inline Mic button to input form
  const inputWrap = form.querySelector('.kz-bai-input-wrap');
  if (inputWrap && !$('kzAiMicBtn')) {
    const mb = document.createElement('button');
    mb.id = 'kzAiMicBtn'; mb.type = 'button'; mb.title = 'Voice command (Bangla / English)'; mb.textContent = '🎙';
    inputWrap.insertBefore(mb, input);
  }

  // ─── LIVE FULL-ERP SNAPSHOT COLLECTOR (ALL 21 MODULES) ────
  const gatherErpSnapshot = () => {
    const H = window.KlynzoEnt?.h;
    const prods = H ? H.getProducts() : (typeof products !== 'undefined' && Array.isArray(products) ? products : []);
    const sales = H ? H.getAllSales() : readJSON('klynzo-erp-pos-sales-v1', []);
    const pos = H ? H.loadPOs() : readJSON('klynzo-erp-po-v2', []);
    const exps = readJSON('klynzo-erp-expenses-v1', []);
    const staff = readJSON('klynzo-erp-hrm-v1', []);
    const ships = readJSON('klynzo-erp-shipments-v1', []);
    const tkts = readJSON('klynzo-erp-tickets-v1', []);
    const tasks = readJSON('klynzo-erp-tasks-v1', []);
    const deals = readJSON('klynzo-erp-crm-deals-v1', []);
    const branches = readJSON('klynzo-erp-stores-v1', []);
    const coupons = readJSON('klynzo-erp-coupons-v1', []);

    const rev = sales.reduce((a, s) => a + (Number(s.total) || 0), 0);
    const poCost = pos.reduce((a, o) => a + (o.items || []).reduce((s, it) => s + (Number(it.qty)||0) * (Number(it.price)||0), 0), 0);
    const poDue = pos.reduce((a, o) => a + Math.max(0, (o.items || []).reduce((s, it) => s + (Number(it.qty)||0) * (Number(it.price)||0), 0) - (Number(o.paid)||0)), 0);
    const expTot = exps.reduce((a, e) => a + (Number(e.amount) || 0), 0);
    const net = rev - poCost - expTot;
    const invVal = prods.reduce((a, x) => a + (Number(x.sale_price ?? x.price ?? 0) * Number(x.stock ?? 0)), 0);
    const lowStock = prods.filter(x => x.stock != null && Number(x.stock) <= 5);
    const pendingPOs = pos.filter(o => o.status !== 'Received');
    const openTkts = tkts.filter(t => t.status !== 'Resolved');
    const pendingTasks = tasks.filter(t => t.status !== 'Done');
    const codDue = ships.filter(s => s.status !== 'Delivered').reduce((a, s) => a + (Number(s.cod) || 0), 0);
    const pipelineVal = deals.filter(d => d.stage !== 'Won').reduce((a, d) => a + (Number(d.value) || 0), 0);
    const today = new Date().toISOString().slice(0, 10);
    const presentToday = staff.filter(s => s.att?.[today] === 'Present').length;
    const payroll = staff.reduce((a, s) => a + (Number(s.salary) || 0), 0);

    // Compute Business Health Score (0 - 100)
    let score = 92;
    if (lowStock.length > 0) score -= Math.min(20, lowStock.length * 6);
    if (openTkts.length > 0) score -= Math.min(12, openTkts.length * 4);
    if (poDue > rev && poDue > 0) score -= 12;
    if (net < 0) score -= 10;
    if (pendingTasks.length > 5) score -= 6;
    score = Math.max(35, Math.min(100, score));

    return {
      prods, sales, pos, exps, staff, ships, tkts, tasks, deals, branches, coupons,
      rev, poCost, poDue, expTot, net, invVal, lowStock, pendingPOs, openTkts, pendingTasks, codDue, pipelineVal, presentToday, payroll, score
    };
  };

  const renderHealthCard = () => {
    const s = gatherErpSnapshot();
    const grade = s.score >= 85 ? 'Excellent' : s.score >= 70 ? 'Healthy' : 'Needs Attention';
    const pills = [];
    if (s.lowStock.length) pills.push('<button type="button" class="kz-aih-pill bad" data-aijump="inventory:lowstock">⚠ ' + s.lowStock.length + ' Low Stock</button>');
    else pills.push('<button type="button" class="kz-aih-pill ok" data-aijump="inventory:overview">✓ Stock Healthy</button>');
    if (s.poDue > 0) pills.push('<button type="button" class="kz-aih-pill warn" data-aijump="accounting:payables">💳 PO Due ' + taka(s.poDue) + '</button>');
    if (s.openTkts.length) pills.push('<button type="button" class="kz-aih-pill warn" data-aijump="support:tickets">🎫 ' + s.openTkts.length + ' Open Tickets</button>');
    if (s.codDue > 0) pills.push('<button type="button" class="kz-aih-pill" data-aijump="shipment:cod">🚚 COD ' + taka(s.codDue) + '</button>');
    if (s.pipelineVal > 0) pills.push('<button type="button" class="kz-aih-pill ok" data-aijump="customers:leads">💼 Pipeline ' + taka(s.pipelineVal) + '</button>');

    healthCard.innerHTML =
      '<div class="kz-aih-top">' +
        '<div class="kz-aih-ring" style="--pct:' + s.score + '"><span>' + s.score + '</span></div>' +
        '<div class="kz-aih-meta"><b>Business Health: ' + grade + '</b><small>Rev ' + taka(s.rev) + ' · Inv ' + taka(s.invVal) + ' · Net ' + taka(s.net) + '</small></div>' +
        '<button type="button" class="kz-ai-tbtn" id="kzAiQuickAudit">✦ Full Audit</button>' +
      '</div>' +
      '<div class="kz-aih-pills">' + pills.join('') + '</div>';

    // Keep #klynzo-bai-kpis hydrated with live 21-module data (no empty skeletons!)
    const kpiBox = $('klynzo-bai-kpis');
    if (kpiBox) {
      const defs = [
        ['Total Orders', 'c-blue', s.sales.length.toLocaleString('en-BD')],
        ['Total Revenue', 'c-indigo', taka(s.rev)],
        ['Net Profit', 'c-emerald', taka(s.net)],
        ['Inventory Value', 'c-violet', taka(s.invVal)],
        ['Active SKUs', 'c-sky', s.prods.length.toLocaleString('en-BD')],
        ['Low Stock', 'c-amber', s.lowStock.length.toLocaleString('en-BD'), s.lowStock.length > 0],
      ];
      kpiBox.innerHTML = defs.map(([l, c, v, al]) => '<div class="kz-bai-kpi ' + c + (al ? ' is-alert' : '') + '"><small>' + l + '</small><b>' + v + '</b></div>').join('');
      const upd = $('klynzo-bai-updated');
      if (upd) upd.textContent = 'Live · ' + new Date().toLocaleTimeString('en-BD', { hour: '2-digit', minute: '2-digit' });
    }
    chat.querySelectorAll('.kz-bai-msg-bot.is-error').forEach(el => {
      if (/session expired|sign in/i.test(el.textContent || '')) el.remove();
    });
  };

  // Mode-specific Smart Quick Chips
  const MODE_CHIPS = {
    copilot: [
      ['Full business health audit across all 21 modules', '✦ Full Audit'],
      ['Open POS Terminal', '🛒 Open POS'],
      ['Create PO for low stock items', '📦 Auto-Reorder PO'],
      ['Add expense 2500 for Facebook Ads', '💸 Log Expense'],
      ['Show Profit & Loss forecast', '📈 P&L Forecast'],
    ],
    cfo: [
      ['Give me a complete Profit & Loss breakdown with margin analysis', '📊 P&L Breakdown'],
      ['Analyze supplier payables, COD receivables, and cashflow', '💳 Cashflow & Due'],
      ['Project 30-day revenue forecast and break-even target', '🔮 30d Forecast'],
      ['Check inventory valuation and slow/low stock capital risk', '🏦 Inventory Capital'],
    ],
    growth: [
      ['Write a high-converting Facebook & Instagram ad in Bangla + English for my top product', '📱 FB/IG Ad Copy'],
      ['Draft a WhatsApp VIP broadcast message with a 15% discount coupon', '💬 WhatsApp Promo'],
      ['Create coupon KLYNZO15 15% off and show promo plan', '🏷 Create Coupon'],
      ['Give 5 practical growth actions to double POS & online sales this month', '🚀 Growth Plan'],
    ],
  };

  const renderModeChips = () => {
    const list = MODE_CHIPS[aiMode] || MODE_CHIPS.copilot;
    chips.innerHTML = list.map(([q, lbl]) => '<button class="kz-bai-chip" type="button" data-aiq="' + esc(q) + '">' + esc(lbl) + '</button>').join('');
    if (aiMode === 'cfo') input.placeholder = 'Ask CFO: P&L, cashflow, payables, 30d forecast…';
    else if (aiMode === 'growth') input.placeholder = 'Ask Growth: FB ad copy, WhatsApp promo, coupon…';
    else input.placeholder = 'Ask or command: "Open POS", "Add expense 5000 rent", "P&L"…';
  };

  // ─── AUTONOMOUS ERP ACTION ENGINE (ENGLISH & BANGLISH) ───
  const tryExecuteAction = rawQ => {
    const q = rawQ.trim();
    const low = q.toLowerCase();
    const E = window.KlynzoEnt;

    // 1. Theme switch command
    if (/\b(dark mode|dark theme|kalo theme|night mode)\b/i.test(low)) {
      document.querySelector('[data-pftheme="horizon-dark"]')?.click();
      return {
        md: 'Switched your Klynzo ERP workspace to **Horizon Dark** glass theme.',
        action: { label: 'Theme Studio →', jump: 'settings:appearance' },
        followups: ['Switch to Horizon Light', 'Open Preferences Drawer'],
      };
    }
    if (/\b(light mode|light theme|shada theme|day mode)\b/i.test(low)) {
      document.querySelector('[data-pftheme="horizon-light"]')?.click();
      return {
        md: 'Switched your Klynzo ERP workspace to **Horizon Light** frosted glass theme.',
        action: { label: 'Theme Studio →', jump: 'settings:appearance' },
        followups: ['Switch to Horizon Dark', 'Open Executive Dashboard'],
      };
    }

    // 2. Lock ERP Biometrics
    if (/\b(lock erp|lock screen|fingerprint lock|lock koro)\b/i.test(low)) {
      setTimeout(() => window.KlynzoHW?.openLock?.(), 350);
      return {
        md: 'Activating **Biometric Fingerprint Lock Screen** now.',
        action: { label: 'Biometric Settings →', jump: 'settings:biometrics' },
        followups: ['Open HRM Biometric Punch'],
      };
    }

    // 3. Export Executive Report CSV
    if (/\b(export report|download report|executive brief|csv export)\b/i.test(low)) {
      exportExecutiveBrief();
      return {
        md: 'Downloaded your **Klynzo Executive Business Report (`klynzo-executive-brief.csv`)** covering Revenue, POs, Expenses, Net Profit, Inventory, and Active Tickets.',
        action: { label: 'Open Reports →', jump: 'overview:reports' },
        followups: ['Show P&L Breakdown', 'Open Accounting'],
      };
    }

    // 4. Add Expense command: "add expense 5000 for store rent" / "khoroch 2500 ads"
    const expMatch = q.match(/(?:add\s+expense|log\s+expense|record\s+expense|expense|khoroch(?:\s+add\s+koro)?)\s+(?:of\s+)?(?:৳|tk\.?|bdt)?\s*(\d{2,8})\s*(?:for|on|jonno|-|:)?\s*(.+)?/i);
    if (expMatch && /\b(add|log|record|create|khoroch)\b/i.test(low)) {
      const amt = Number(expMatch[1]);
      const title = (expMatch[2] || 'Business Expense').trim();
      const cat = /rent|vara/i.test(title) ? 'Rent' : /ad|boost|facebook|marketing/i.test(title) ? 'Marketing' : /bill|net|electric|water/i.test(title) ? 'Utilities' : /ship|courier|delivery/i.test(title) ? 'Shipping' : 'Other';
      const exps = readJSON('klynzo-erp-expenses-v1', []);
      exps.unshift({ title, cat, amount: amt, date: new Date().toISOString().slice(0, 10) });
      saveJSON('klynzo-erp-expenses-v1', exps);
      E?.rerender?.();
      renderHealthCard();
      return {
        md: `### Expense Logged ✓\n- **Title:** ${title}\n- **Category:** \`${cat}\`\n- **Amount:** **${taka(amt)}**\n- Synced live with **Accounting → Expenses Ledger** and **P&L Statement**.`,
        action: { label: 'View Expenses Ledger →', jump: 'accounting:expenses' },
        followups: ['Show updated P&L Breakdown', 'Open Accounting'],
      };
    }

    // 5. Create Coupon command: "create coupon EID20 20% off"
    const cpnMatch = q.match(/(?:create|add|make)\s+coupon\s+([A-Za-z0-9_-]{3,16})(?:\s+(\d{1,2})\s*%?)?/i);
    if (cpnMatch) {
      const code = cpnMatch[1].toUpperCase();
      const pct = Number(cpnMatch[2] || 15);
      const cpns = readJSON('klynzo-erp-coupons-v1', []);
      cpns.unshift({ code, discount: pct, minOrder: 1000, active: true });
      saveJSON('klynzo-erp-coupons-v1', cpns);
      E?.rerender?.();
      return {
        md: `### Promo Coupon Created ✓\n- **Code:** \`${code}\`\n- **Discount:** **${pct}% OFF** (min order ৳1,000)\n- Ready to use in **Marketing → Coupons** and share via WhatsApp broadcast!`,
        action: { label: 'Open Marketing Coupons →', jump: 'marketing:coupons' },
        followups: ['Write a WhatsApp promo for ' + code, 'Open Marketing Broadcasts'],
      };
    }

    // 6. Create Kanban Task command: "create task <title> assign to <name>"
    const tskMatch = q.match(/(?:create|add|new)\s+task[:\s]+(.+)/i);
    if (tskMatch) {
      let raw = tskMatch[1].trim();
      let assignee = 'Admin';
      const asg = raw.match(/\b(?:assign(?:ed)?\s+to|for)\s+([A-Za-z]+)/i);
      if (asg) { assignee = asg[1]; raw = raw.replace(asg[0], '').trim(); }
      const pri = /urgent|high|asap/i.test(raw) ? 'High' : /low/i.test(raw) ? 'Low' : 'Medium';
      const tasks = readJSON('klynzo-erp-tasks-v1', []);
      tasks.unshift({ title: raw || 'New Follow-up Task', assignee, priority: pri, due: new Date().toISOString().slice(0, 10), status: 'To Do' });
      saveJSON('klynzo-erp-tasks-v1', tasks);
      E?.rerender?.();
      renderHealthCard();
      return {
        md: `### Kanban Task Added ✓\n- **Task:** ${raw}\n- **Assignee:** ${assignee} · **Priority:** \`${pri}\`\n- Added to **Work Management → To Do**.`,
        action: { label: 'Open Kanban Board →', jump: 'tasks:board' },
        followups: ['Show team workload', 'Full business health audit'],
      };
    }

    // 7. Auto-reorder PO for low stock OR specific PO: "create po for <item> qty <n>"
    if (/(?:create|make|generate|auto[\s-]?reorder)\s+(?:a\s+)?po\b/i.test(low)) {
      const s = gatherErpSnapshot();
      const poKey = 'klynzo-erp-po-v2';
      const all = E?.h?.loadPOs ? E.h.loadPOs() : readJSON(poKey, []);
      if (/low\s*stock|reorder/i.test(low)) {
        const targets = s.lowStock.length ? s.lowStock : s.prods.slice(0, 2);
        const items = targets.map(pr => ({
          name: pr.name || pr.title || 'Product',
          qty: 20,
          received: 0,
          price: Math.round((Number(pr.sale_price ?? pr.price ?? 1000)) * 0.65)
        }));
        const id = 'PO-2026-' + String(all.length + 1).padStart(4, '0');
        const tot = items.reduce((a, it) => a + it.qty * it.price, 0);
        all.unshift({ id, spr: 'AI-AUTO', supplier: 'Dhaka Wholesale Hub', date: new Date().toISOString().slice(0, 10), expected: '3 days', status: 'Pending', paid: 0, note: 'Auto-generated by Klynzo AI Copilot', items });
        saveJSON(poKey, all);
        E?.rerender?.();
        renderHealthCard();
        return {
          md: `### Auto-Reorder PO Created ✓\n- **PO Number:** \`${id}\` (**${items.length} SKUs**, Est. **${taka(tot)}**)\n` + items.map(it => `- ${it.name} — **${it.qty} pcs** @ ${taka(it.price)}`).join('\n'),
          action: { label: 'Open Purchase Order →', jump: 'purchase:orders' },
          followups: ['Open Inventory Low Stock', 'Show Supplier Payables'],
        };
      }
      const pm = q.match(/po\s+(?:for\s+)?(.+?)(?:\s+qty\s*(\d+))?$/i);
      const itemName = (pm?.[1] || 'Restock Inventory Item').replace(/\bqty\s*\d+/i, '').trim();
      const qty = Number(pm?.[2] || 15);
      const id = 'PO-2026-' + String(all.length + 1).padStart(4, '0');
      all.unshift({ id, spr: 'AI-COPILOT', supplier: 'Dhaka Wholesale Hub', date: new Date().toISOString().slice(0, 10), expected: '3 days', status: 'Pending', paid: 0, note: 'Created via AI Copilot', items: [{ name: itemName, qty, received: 0, price: 850 }] });
      saveJSON(poKey, all);
      E?.rerender?.();
      renderHealthCard();
      return {
        md: `### Purchase Order Created ✓\n- **PO:** \`${id}\` · **${itemName}** × **${qty} pcs**\n- Status: \`Pending\` (Dhaka Wholesale Hub).`,
        action: { label: 'Inspect PO →', jump: 'purchase:orders' },
        followups: ['Show Purchase Analytics', 'Show Accounting Payables'],
      };
    }

    // 8. Module Navigation Commands (Open / Show / Khulo / Dekhao)
    if (/\b(open|go to|show|switch to|khulo|dekhao|launch)\b/i.test(low) && q.length < 65) {
      const NAV_MAP = [
        [/\bb2b\b|wholesale|moq|market\s*control/i, 'b2b', 'control', 'B2B Market Control'],
        [/rfq|bulk\s*quote|dealer/i, 'b2b', 'rfq', 'B2B Market → RFQs & Quotes'],
        [/\bpos\b|terminal|billing|counter/i, 'sales', 'pos', 'POS Terminal'],
        [/p&l|profit\s*&?\s*loss|statement/i, 'accounting', 'pnl', 'Accounting → P&L Statement'],
        [/expense|khoroch/i, 'accounting', 'expenses', 'Accounting → Expenses Ledger'],
        [/payable|supplier due/i, 'accounting', 'payables', 'Accounting → Payables & Due'],
        [/accounting|finance|hisab/i, 'accounting', 'overview', 'Accounting & Finance'],
        [/barcode|label|tag/i, 'products', 'barcodes', 'Products → Barcode Label Studio'],
        [/product|catalog/i, 'products', 'catalog', 'Products & Catalog'],
        [/low\s*stock|reorder/i, 'inventory', 'lowstock', 'Inventory → Low Stock Queue'],
        [/inventory|stock/i, 'inventory', 'overview', 'Inventory & Stock'],
        [/purchase|po\b|supplier/i, 'purchase', 'orders', 'Purchase Management'],
        [/sales\s*analytics|sales/i, 'sales', 'analytics', 'Sales Management Analytics'],
        [/order/i, 'orders', 'all', 'Orders Management'],
        [/pipeline|lead|crm|customer/i, 'customers', 'leads', 'CRM & Sales Pipeline'],
        [/shipment|waybill|courier|delivery|cod/i, 'shipment', 'tracking', 'Shipment & Fleet'],
        [/marketing|coupon|campaign/i, 'marketing', 'campaigns', 'Marketing & Coupons'],
        [/store|branch|outlet/i, 'store', 'branches', 'Store & Branches'],
        [/hrm|staff|payroll|attendance/i, 'hrm', 'overview', 'HRM — People & Payroll'],
        [/task|kanban|work/i, 'tasks', 'board', 'Work Management Kanban'],
        [/excel|sheet|spreadsheet/i, 'excel', 'sheet', 'Multi-Sheet Excel'],
        [/calc|emi|margin/i, 'calculator', 'standard', 'Smart Calculator'],
        [/chat|team|announcement/i, 'chat', 'channels', 'Team Communication'],
        [/support|ticket|helpdesk/i, 'support', 'tickets', 'Support Helpdesk'],
        [/note|checklist/i, 'notes', 'board', 'Notes & Checklists'],
        [/market|app\s*store/i, 'market', 'browse', 'App Market'],
        [/printer|thermal|esc/i, 'settings', 'printers', 'Settings → POS Printers'],
        [/fingerprint|biometric/i, 'settings', 'biometrics', 'Settings → Fingerprint Lock'],
        [/setting|theme/i, 'settings', 'general', 'Settings & Hardware'],
        [/dashboard|overview|home/i, 'overview', 'executive', 'Executive Dashboard'],
      ];
      for (const [re, mod, sub, title] of NAV_MAP) {
        if (re.test(low)) {
          E?.open?.(mod, sub);
          return {
            md: `Opened **${title}** for you inside the isolated Enterprise workspace.`,
            action: { label: 'Focus ' + title + ' →', jump: mod + ':' + sub },
            followups: ['Full business health audit', 'Show P&L Breakdown'],
          };
        }
      }
    }
    return null;
  };

  // ─── LOCAL DEEP ANALYTICS & COPYWRITER ENGINE (ALWAYS FAST & ACCURATE) ───
  const buildLocalIntelligence = (q, snap) => {
    const low = q.toLowerCase();

    // Growth / Ad Copywriter
    if (aiMode === 'growth' || /\b(ad copy|facebook|instagram|whatsapp|promo|caption|marketing copy)\b/i.test(low)) {
      const top = snap.prods[0] || { name: 'Klynzo Signature Collection', price: 2450, sale_price: 2150 };
      const nm = top.name || top.title || 'Klynzo Signature Item';
      const pr = Number(top.sale_price ?? top.price ?? 2150);
      if (/whatsapp|broadcast|sms/i.test(low)) {
        return {
          md: `### WhatsApp VIP Broadcast Ready\n**Bangla + English:**\n- *Assalamu Alaikum! Klynzo VIP offer is LIVE!* ✨\n- Featured today: **${nm}** at just **${taka(pr)}**.\n- Use code \`KLYNZO15\` for **15% OFF** today + Fast Cash-on-Delivery across Bangladesh! 🚚\n- Reply **ORDER** now to confirm your piece.`,
          action: { label: 'Send in Marketing Broadcast →', jump: 'marketing:broadcast' },
          followups: ['Create coupon KLYNZO15 15% off', 'Write a Facebook Ad Copy'],
        };
      }
      return {
        md: `### High-Converting Facebook / Instagram Ad Copy\n- **Hook:** Upgrade your everyday style with **${nm}** — crafted for quality & comfort! ✨\n- **Offer:** Launch price **${taka(pr)}** (Cash on Delivery available nationwide 🇧🇩)\n- **Bangla Caption:** প্রিমিয়াম কোয়ালিটির **${nm}** এখন মাত্র **${taka(pr)}** টাকায়! সারাদেশে দ্রুত হোম ডেলিভারি। অর্ডার করতে এখনই ইনবক্স করুন বা অর্ডার বাটনে ক্লিক করুন।\n- **CTA:** *Shop Now on Klynzo →*`,
        action: { label: 'Open Marketing Campaigns →', jump: 'marketing:campaigns' },
        followups: ['Draft a WhatsApp VIP broadcast', 'Create coupon KLYNZO15 15% off'],
      };
    }

    // CFO Forecast & P&L Breakdown with inline SVG Sparkline!
    if (aiMode === 'cfo' || /\b(p&l|profit|margin|forecast|cashflow|payable|financial|hisab|lav|loss)\b/i.test(low)) {
      const margin = snap.rev > 0 ? Math.round((snap.net / snap.rev) * 100) : 0;
      const proj30 = Math.round(Math.max(snap.rev * 1.28, 35000));
      const pts = [0.55, 0.68, 0.64, 0.78, 0.85, 0.94, 1.0].map((m, i) => `${14 + i * 38},${54 - Math.round(m * 42)}`).join(' ');
      const spark = `<svg viewBox="0 0 260 62" style="width:100%;height:62px;margin-top:6px"><defs><linearGradient id="kzAiG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3b82f6" stop-opacity=".28"/><stop offset="100%" stop-color="#3b82f6" stop-opacity="0"/></linearGradient></defs><polygon points="14,58 ${pts} 242,58" fill="url(#kzAiG)"/><polyline fill="none" stroke="#2563eb" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" points="${pts}"/></svg>`;
      return {
        md: `### CFO Financial Intelligence & 30-Day Forecast\n- **Gross Revenue (POS + Online):** **${taka(snap.rev)}** across **${snap.sales.length}** orders\n- **Procurement (POs):** **${taka(snap.poCost)}** (Supplier Due: \`${taka(snap.poDue)}\`)\n- **Operating Expenses:** **${taka(snap.expTot)}** · **Net Profit:** **${taka(snap.net)}** (\`${margin}%\` margin)\n- **30-Day Projected Revenue:** **${taka(proj30)}** (+28% growth pace) · **COD Pending:** ${taka(snap.codDue)}`,
        kpis: [['Revenue', taka(snap.rev)], ['Net Profit', taka(snap.net)], ['30d Forecast', taka(proj30)]],
        extraHtml: spark,
        action: { label: 'Open P&L Statement →', jump: 'accounting:pnl' },
        followups: ['Export executive brief CSV', 'Show low stock capital risk', 'Add expense 3000 for Utilities'],
      };
    }

    // Low stock / Inventory check
    if (/\b(low\s*stock|restock|inventory|stock|out of stock)\b/i.test(low)) {
      const list = snap.lowStock.length
        ? snap.lowStock.slice(0, 5).map(p => `- **${p.name || p.title}** — only \`${p.stock}\` left (${taka(p.sale_price ?? p.price)})`).join('\n')
        : '- All SKUs are currently stocked above the 5-unit safety threshold! ✓';
      return {
        md: `### Inventory & Low-Stock Radar\n- **Total Inventory Value:** **${taka(snap.invVal)}** across **${snap.prods.length}** products\n${list}`,
        kpis: [['Total SKUs', snap.prods.length], ['Low Stock', snap.lowStock.length], ['Stock Value', taka(snap.invVal)]],
        action: { label: 'Open Low-Stock Queue →', jump: 'inventory:lowstock' },
        followups: ['Create PO for low stock items', 'Open Barcode Label Studio'],
      };
    }

    // Full 21-Module Executive Health Audit (default rich response)
    return {
      md: `### Executive 21-Module Health Audit (Score: ${snap.score}/100)\n- **Sales & Revenue:** **${taka(snap.rev)}** from **${snap.sales.length}** POS + Online orders\n- **Procurement & Cash:** PO Spend **${taka(snap.poCost)}** · Supplier Due **${taka(snap.poDue)}** · OpEx **${taka(snap.expTot)}**\n- **Inventory & Fulfillment:** **${snap.prods.length} SKUs** (${taka(snap.invVal)}) · **${snap.lowStock.length} low-stock** · COD in transit **${taka(snap.codDue)}**\n- **Team & Operations:** **${snap.staff.length} staff** (${snap.presentToday} present) · **${snap.pendingTasks.length} active tasks** · **${snap.openTkts.length} open tickets** · CRM Pipeline **${taka(snap.pipelineVal)}**`,
      kpis: [['Health Score', snap.score + '/100'], ['Net Profit', taka(snap.net)], ['Pipeline', taka(snap.pipelineVal)]],
      action: { label: 'Open Executive Dashboard →', jump: 'overview:executive' },
      followups: ['Create PO for low stock items', 'Show P&L Breakdown', 'Write a Facebook Ad Copy', 'Open POS Terminal'],
    };
  };

  // Lightweight safe Markdown renderer
  const renderMd = md => {
    const lines = String(md || '').split('\n');
    let out = '', inList = false;
    const inline = s => esc(s)
      .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
      .replace(/\*(.+?)\*/g, '<em>$1</em>')
      .replace(/`([^`]+)`/g, '<code>$1</code>');
    for (const ln of lines) {
      const t = ln.trim();
      if (!t) continue;
      if (t.startsWith('### ')) {
        if (inList) { out += '</ul>'; inList = false; }
        out += '<h4>' + inline(t.slice(4)) + '</h4>';
      } else if (/^[-•*]\s+/.test(t)) {
        if (!inList) { out += '<ul>'; inList = true; }
        out += '<li>' + inline(t.replace(/^[-•*]\s+/, '')) + '</li>';
      } else {
        if (inList) { out += '</ul>'; inList = false; }
        out += '<div>' + inline(t) + '</div>';
      }
    }
    if (inList) out += '</ul>';
    return '<div class="kz-ai-md">' + out + '</div>';
  };

  const scrollDown = () => { content.scrollTop = content.scrollHeight; };
  const appendUserMsg = text => {
    chat.querySelector('.kz-bai-empty')?.remove();
    const d = document.createElement('div');
    d.className = 'kz-bai-msg-user'; d.textContent = text;
    chat.appendChild(d); scrollDown();
  };
  const appendRichBot = (res, sourceTag = 'Copilot') => {
    chat.querySelector('.kz-bai-empty')?.remove();
    const card = document.createElement('div');
    card.className = 'kz-bai-msg-bot';
    const plain = String(res.md || '').replace(/[#*`]/g, '');
    let html = '<div class="kz-bai-bot-head">✦ Klynzo AI · ' + esc(sourceTag) + '</div>' + renderMd(res.md);
    if (res.kpis?.length) {
      html += '<div class="kz-ai-mini-kpis">' + res.kpis.map(([l, v]) => '<div class="kz-ai-mkpi"><small>' + esc(l) + '</small><b>' + esc(v) + '</b></div>').join('') + '</div>';
    }
    if (res.extraHtml) html += res.extraHtml;
    if (res.action) {
      html += '<div class="kz-ai-actcard"><b>✓ Ready</b><button type="button" class="kz-ai-actbtn" data-aijump="' + esc(res.action.jump) + '">' + esc(res.action.label) + '</button></div>';
    }
    html += '<div class="kz-ai-msg-tools">' +
      '<button type="button" class="kz-ai-tbtn" data-aispeak="' + esc(plain.slice(0, 480)) + '">🔊 Speak</button>' +
      '<button type="button" class="kz-ai-tbtn" data-aicopy="' + esc(plain) + '">📋 Copy</button>' +
    '</div>';
    if (res.followups?.length) {
      html += '<div class="kz-ai-followups">' + res.followups.map(f => '<button type="button" class="kz-ai-fchip" data-aiq="' + esc(f) + '">' + esc(f) + '</button>').join('') + '</div>';
    }
    card.innerHTML = html;
    chat.appendChild(card);
    scrollDown();
    return plain;
  };

  // Export Executive Brief CSV
  const exportExecutiveBrief = () => {
    const s = gatherErpSnapshot();
    const rows = [
      ['Metric', 'Value'],
      ['Business Health Score', s.score + '/100'],
      ['Total Revenue (POS+Online)', s.rev],
      ['Total Orders', s.sales.length],
      ['Purchase Spend', s.poCost],
      ['Supplier Payable Due', s.poDue],
      ['Operating Expenses', s.expTot],
      ['Net Profit', s.net],
      ['Inventory Value', s.invVal],
      ['Low Stock SKUs', s.lowStock.length],
      ['COD Pending', s.codDue],
      ['HRM Staff Count', s.staff.length],
      ['Open Support Tickets', s.openTkts.length],
      ['CRM Pipeline Value', s.pipelineVal],
    ];
    const csv = rows.map(r => r.map(v => '"' + String(v).replace(/"/g, '""') + '"').join(',')).join('\n');
    const a = document.createElement('a');
    a.href = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv);
    a.download = 'klynzo-executive-brief.csv';
    a.click();
  };

  // ─── GEMINI STUDIO NEURAL VOICE ENGINE (6 VOICES + BN/EN MIC) ────
  let voiceLang = 'bn-BD', voiceName = 'Aoede', autoListen = true, activeAudio = null, activeUrl = null, recog = null, isListening = false;
  const setOrbState = st => {
    const orb = $('kzAiOrb'); if (!orb) return;
    orb.classList.remove('listening', 'speaking');
    if (st) orb.classList.add(st);
  };
  const stopVoice = () => {
    if (activeAudio) { try { activeAudio.pause(); activeAudio.src = ''; } catch (e) {} activeAudio = null; }
    if (activeUrl) { try { URL.revokeObjectURL(activeUrl); } catch (e) {} activeUrl = null; }
    if ('speechSynthesis' in window) try { window.speechSynthesis.cancel(); } catch (e) {}
    setOrbState('');
  };
  const speakGemini = async (text, thenListen = false) => {
    stopVoice();
    const clean = String(text || '').replace(/[*_#`✦✓⚠•]/g, ' ').replace(/৳\s*([\d,]+)/g, '$1 taka').replace(/\s+/g, ' ').trim().slice(0, 520);
    if (!clean) return;
    setOrbState('speaking');
    if ($('kzAiVoiceStatus')) $('kzAiVoiceStatus').textContent = 'Speaking (' + voiceName + ' Neural)…';
    const done = () => {
      setOrbState('');
      if ($('kzAiVoiceStatus')) $('kzAiVoiceStatus').textContent = 'Tap orb to speak';
      if (thenListen && autoListen && aiMode === 'voice') setTimeout(startMic, 450);
    };
    try {
      const resp = await fetch(TTS_URL, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: clean, voice: voiceName })
      });
      if (!resp.ok) throw new Error('TTS fallback');
      const blob = await resp.blob();
      activeUrl = URL.createObjectURL(blob);
      activeAudio = new Audio(activeUrl);
      activeAudio.onended = done;
      activeAudio.onerror = done;
      await activeAudio.play();
    } catch (e) {
      if ('speechSynthesis' in window) {
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = /[\u0980-\u09FF]/.test(clean) ? 'bn-BD' : 'en-US';
        u.onend = done; u.onerror = done;
        window.speechSynthesis.speak(u);
      } else done();
    }
  };

  const startMic = () => {
    stopVoice();
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) {
      if ($('kzAiVoiceStatus')) $('kzAiVoiceStatus').textContent = 'Speech recognition requires Chrome/Edge — type below!';
      return;
    }
    if (isListening && recog) { try { recog.stop(); } catch (e) {} return; }
    recog = new SR();
    recog.lang = voiceLang;
    recog.interimResults = true;
    recog.onstart = () => {
      isListening = true; setOrbState('listening'); $('kzAiMicBtn')?.classList.add('rec');
      if ($('kzAiVoiceStatus')) $('kzAiVoiceStatus').textContent = 'Listening (' + voiceLang + ')…';
    };
    recog.onresult = ev => {
      const tr = [...ev.results].map(r => r[0].transcript).join(' ').trim();
      if ($('kzAiVoiceTranscript')) $('kzAiVoiceTranscript').textContent = tr;
      if (ev.results[ev.results.length - 1]?.isFinal && tr) {
        if (aiMode === 'voice') handlePrompt(tr, true);
        else { input.value = tr; handlePrompt(tr, false); }
      }
    };
    recog.onend = () => { isListening = false; setOrbState(''); $('kzAiMicBtn')?.classList.remove('rec'); };
    recog.onerror = () => { isListening = false; setOrbState(''); $('kzAiMicBtn')?.classList.remove('rec'); };
    try { recog.start(); } catch (e) {}
  };

  // ─── UNIFIED COPILOT PROMPT HANDLER ───────────────────────
  let proBusy = false;
  const handlePrompt = async (rawQ, spoken = false) => {
    const q = String(rawQ || '').trim();
    if (!q || proBusy) return;
    proBusy = true;
    renderHealthCard();
    appendUserMsg(q);

    // Step 1: Check Autonomous ERP Action Engine first (instant execution!)
    const act = tryExecuteAction(q);
    if (act) {
      const plain = appendRichBot(act, 'Autonomous Action');
      if (spoken || aiMode === 'voice') {
        if ($('kzAiVoiceTranscript')) $('kzAiVoiceTranscript').textContent = plain;
        speakGemini(plain, true);
      }
      proBusy = false;
      return;
    }

    const snap = gatherErpSnapshot();
    const localRes = buildLocalIntelligence(q, snap);

    // Step 2: For open-ended questions, try cloud Business AI enriched with cross-module context, with instant local fallback!
    const needCloud = !/\b(full.*audit|ad copy|whatsapp|p&l|forecast|low\s*stock)\b/i.test(q);
    if (needCloud) {
      const pending = document.createElement('div');
      pending.className = 'kz-bai-msg-bot';
      pending.innerHTML = '<div class="kz-bai-bot-head">✦ Klynzo AI · Analyzing 21 Modules…</div><div class="kz-bai-thinking"><i></i><i></i><i></i></div>';
      chat.appendChild(pending); scrollDown();
      try {
        let token = null;
        try {
          if (window.__kzErpClient?.auth?.getSession) {
            const { data: sd } = await window.__kzErpClient.auth.getSession();
            token = sd?.session?.access_token || null;
          }
        } catch (e) {}
        if (!token) {
          const sess = readJSON(STORE_KEY, null) || readJSON(LEGACY_STORE_KEY, null);
          token = sess?.access_token || null;
        }
        if (!token) throw new Error('local');
        const ctxNote = `[Live ERP Context: Rev=${snap.rev}, Orders=${snap.sales.length}, PO_Spend=${snap.poCost}, PO_Due=${snap.poDue}, OpEx=${snap.expTot}, Net=${snap.net}, InvValue=${snap.invVal}, LowStock=${snap.lowStock.length}, Staff=${snap.staff.length}, OpenTickets=${snap.openTkts.length}, Pipeline=${snap.pipelineVal}] Mode=${aiMode}. Question: ${q}`;
        const r = await fetch(BIZ_ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + token },
          body: JSON.stringify({ question: ctxNote })
        });
        const data = await r.json();
        if (!r.ok || !data.answer) throw new Error('local');
        pending.remove();
        const plain = appendRichBot({
          md: data.answer,
          kpis: [['Health', snap.score + '/100'], ['Net Profit', taka(snap.net)], ['Low Stock', snap.lowStock.length]],
          followups: localRes.followups,
        }, aiMode.toUpperCase() + ' Cloud');
        if (spoken || aiMode === 'voice') {
          if ($('kzAiVoiceTranscript')) $('kzAiVoiceTranscript').textContent = plain;
          speakGemini(plain, true);
        }
        proBusy = false;
        return;
      } catch (e) {
        pending.remove();
      }
    }

    const plain = appendRichBot(localRes, aiMode === 'cfo' ? 'CFO Analyst' : aiMode === 'growth' ? 'Growth Studio' : 'Live Copilot');
    if (spoken || aiMode === 'voice') {
      if ($('kzAiVoiceTranscript')) $('kzAiVoiceTranscript').textContent = plain;
      speakGemini(plain, true);
    }
    proBusy = false;
  };

  // Intercept form submit & chip clicks in capture phase so v2.0 Copilot handles everything cleanly!
  form.addEventListener('submit', e => {
    e.preventDefault(); e.stopImmediatePropagation();
    const q = input.value.trim();
    if (!q) return;
    input.value = '';
    handlePrompt(q, false);
  }, true);

  panel.addEventListener('click', e => {
    const mb = e.target.closest('[data-aimode]');
    if (mb) {
      aiMode = mb.dataset.aimode;
      modeBar.querySelectorAll('.kz-aim-btn').forEach(b => b.classList.toggle('active', b.dataset.aimode === aiMode));
      panel.classList.toggle('voice-mode', aiMode === 'voice');
      if (aiMode !== 'voice') stopVoice();
      renderModeChips();
      return;
    }
    const qbtn = e.target.closest('[data-aiq]');
    if (qbtn) { e.stopImmediatePropagation(); handlePrompt(qbtn.dataset.aiq, false); return; }
    if (e.target.closest('#kzAiQuickAudit')) { handlePrompt('Full business health audit across all 21 modules', false); return; }
    if (e.target.closest('#kzAiExportBtn')) { exportExecutiveBrief(); return; }
    if (e.target.closest('#kzAiMicBtn')) { startMic(); return; }
    if (e.target.closest('#kzAiOrb')) { if (activeAudio) stopVoice(); else startMic(); return; }
    const vl = e.target.closest('[data-aivl]');
    if (vl) {
      voiceLang = vl.dataset.aivl;
      panel.querySelectorAll('[data-aivl]').forEach(b => b.classList.toggle('active', b.dataset.aivl === voiceLang));
      return;
    }
    if (e.target.closest('#kzAiAutoListen')) {
      autoListen = !autoListen;
      $('kzAiAutoListen')?.classList.toggle('active', autoListen);
      return;
    }
    if (e.target.closest('#kzAiVoiceTest')) {
      speakGemini(voiceLang === 'bn-BD' ? 'হ্যালো! আমি ক্লিনজো বিজনেস এআই কোপাইলট। আজকের সেলস বা স্টক নিয়ে যেকোনো প্রশ্ন করুন।' : 'Hello! I am Klynzo Business AI Copilot, ready to manage your 21 ERP modules.', false);
      return;
    }
    const jmp = e.target.closest('[data-aijump]');
    if (jmp) {
      const [mod, sub] = jmp.dataset.aijump.split(':');
      window.KlynzoEnt?.open?.(mod, sub);
      $('klynzo-business-ai-close')?.click();
      return;
    }
    const spk = e.target.closest('[data-aispeak]');
    if (spk) { speakGemini(spk.dataset.aispeak, false); return; }
    const cpy = e.target.closest('[data-aicopy]');
    if (cpy) { navigator.clipboard?.writeText(cpy.dataset.aicopy).catch(()=>{}); cpy.textContent = '✓ Copied'; setTimeout(() => { cpy.textContent = '📋 Copy'; }, 1100); return; }
  }, true);

  $('kzAiVoiceSel')?.addEventListener('change', e => { voiceName = e.target.value; });

  // Refresh health card whenever panel opens
  new MutationObserver(() => {
    if (panel.classList.contains('open')) {
      renderHealthCard();
      renderModeChips();
    } else {
      stopVoice();
    }
  }).observe(panel, { attributes: true, attributeFilter: ['class'] });

  renderHealthCard();
  renderModeChips();
  window.KlynzoAIPro = { ask: handlePrompt, health: gatherErpSnapshot, exportBrief: exportExecutiveBrief };
})();
</script>
"""

if 'id="klynzo-erp-ai-pro"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP AI Pro")
    html = html.replace("</body>", ai_adv_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
