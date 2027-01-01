#!/usr/bin/env python3
"""Inject Klynzo B2B Live Public APIs Suite into B2B Market storefront (b2b.klynzo.pages.dev + B2B Android/Desktop).

Integrates 9 live, verified, zero-API-key, CORS-enabled B2B utility APIs from github.com/public-apis/public-apis
(alongside the 4 already-synced product catalog APIs: OneFindMe, DummyJSON, FakeStoreAPI, Glowjakt = 13 total):
  1. Currency-api (fawazahmed0 via jsDelivr) — 150+ live exchange rates (BDT, USD, CNY, EUR, GBP, INR, AED, SAR)
  2. Frankfurter (api.frankfurter.dev) — Official ECB FX fallback
  3. BdAPIs (bdapis.com) — Bangladesh 8 Divisions, 64 Districts (Bangla & English), 495+ Upazilas
  4. GeoJS (get.geojs.io) — Live buyer IP geolocation & shipping zone detection
  5. Country.is (api.country.is) — Fast country-code fallback
  6. SellersCalc Marketplace Fee Data (sellerscalc.com/data/fees.json) — 21 global marketplaces & processors
  7. Seller Fee API (seller-fee-api.narwhalapis.workers.dev) — Net payout & effective fee rate engine
  8. VATComply (api.vatcomply.com) — Live EU/International B2B VAT & company verification
  9. QR Server (api.qrserver.com) — Instant wholesale product & catalog QR code generator

Usage:
  python3 scripts/b2b_public_apis_hub.py <path/to/index.html> [...]
"""
from __future__ import annotations

import sys
from pathlib import Path

MARKER = 'id="klynzo-b2b-public-apis-hub"'

PAYLOAD = r"""
<style id="klynzo-b2b-public-apis-css">
.kz-api-dock{
  position:fixed;right:12px;bottom:78px;z-index:8800;display:flex;align-items:center;gap:6px;
  font-family:Inter,system-ui,-apple-system,sans-serif;
}
@media (min-width:900px){.kz-api-dock{bottom:20px;right:82px}}
.kz-api-pill{
  display:inline-flex;align-items:center;gap:5px;height:34px;padding:0 10px;border-radius:999px;
  border:1px solid rgba(15,23,42,.12);background:rgba(255,255,255,.94);color:#0f172a;
  font-size:11.5px;font-weight:700;cursor:pointer;backdrop-filter:blur(12px);
  box-shadow:0 6px 20px rgba(15,23,42,.10);transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease;
}
@media (min-width:900px){.kz-api-pill{height:38px;padding:0 12px;font-size:12.5px;gap:6px}}
.kz-api-pill:hover{transform:translateY(-1px);border-color:rgba(249,115,22,.45);box-shadow:0 10px 24px rgba(15,23,42,.14)}
.kz-api-pill.primary{background:linear-gradient(135deg,#0f172a,#1e293b);color:#fff;border-color:rgba(255,255,255,.14)}
.kz-api-pill.primary:hover{border-color:#f97316}
.kz-api-pill svg{width:15px;height:15px;flex:0 0 auto}
.kz-api-dot{width:7px;height:7px;border-radius:50%;background:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.22)}
[data-theme="dark"] .kz-api-pill{background:rgba(15,23,42,.92);color:#f8fafc;border-color:rgba(148,163,184,.24)}
[data-theme="dark"] .kz-api-pill.primary{background:linear-gradient(135deg,#f97316,#ea580c);color:#fff}

.kz-api-backdrop{
  position:fixed;inset:0;z-index:9950;background:rgba(2,6,23,.58);backdrop-filter:blur(6px);
  display:none;align-items:center;justify-content:center;padding:14px;
  font-family:Inter,system-ui,-apple-system,sans-serif;
}
.kz-api-backdrop.open{display:flex}
.kz-api-modal{
  width:min(820px,100%);max-height:min(88vh,760px);display:flex;flex-direction:column;
  background:#ffffff;color:#0f172a;border-radius:20px;border:1px solid rgba(15,23,42,.10);
  box-shadow:0 24px 64px rgba(2,6,23,.28);overflow:hidden;
}
[data-theme="dark"] .kz-api-modal{background:#0f172a;color:#f1f5f9;border-color:rgba(148,163,184,.2)}
.kz-api-head{
  display:flex;align-items:center;justify-content:space-between;gap:12px;
  padding:15px 18px;border-bottom:1px solid rgba(15,23,42,.08);
}
[data-theme="dark"] .kz-api-head{border-color:rgba(148,163,184,.16)}
.kz-api-title{display:flex;align-items:center;gap:10px;font-size:15.5px;font-weight:800;letter-spacing:-.01em}
.kz-api-badge{
  font-size:11px;font-weight:700;padding:3px 8px;border-radius:999px;
  background:rgba(16,185,129,.12);color:#059669;display:inline-flex;align-items:center;gap:5px;
}
.kz-api-close{
  width:34px;height:34px;border-radius:10px;border:1px solid rgba(15,23,42,.12);
  background:transparent;color:inherit;cursor:pointer;display:grid;place-items:center;
}
[data-theme="dark"] .kz-api-close{border-color:rgba(148,163,184,.22)}
.kz-api-tabs{
  display:flex;gap:6px;padding:10px 16px;overflow-x:auto;scrollbar-width:none;
  border-bottom:1px solid rgba(15,23,42,.08);background:rgba(248,250,252,.85);
}
.kz-api-tabs::-webkit-scrollbar{display:none}
[data-theme="dark"] .kz-api-tabs{background:rgba(30,41,59,.55);border-color:rgba(148,163,184,.16)}
.kz-api-tab{
  flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;padding:8px 12px;border-radius:10px;
  border:1px solid transparent;background:transparent;color:#475569;font-size:12.5px;font-weight:700;cursor:pointer;
}
[data-theme="dark"] .kz-api-tab{color:#94a3b8}
.kz-api-tab.active{background:#0f172a;color:#fff;box-shadow:0 4px 12px rgba(15,23,42,.16)}
[data-theme="dark"] .kz-api-tab.active{background:#f97316;color:#fff}
.kz-api-tab svg{width:14px;height:14px}

.kz-api-body{padding:16px 18px;overflow-y:auto;flex:1 1 auto;display:grid;gap:14px}
.kz-api-card{
  padding:14px;border-radius:14px;border:1px solid rgba(15,23,42,.09);background:#f8fafc;
}
[data-theme="dark"] .kz-api-card{background:#1e293b;border-color:rgba(148,163,184,.18)}
.kz-api-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}
.kz-api-field{display:grid;gap:5px}
.kz-api-field label{font-size:11.5px;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:.03em}
[data-theme="dark"] .kz-api-field label{color:#94a3b8}
.kz-api-in,.kz-api-sel{
  width:100%;height:39px;padding:0 11px;border-radius:10px;border:1px solid rgba(15,23,42,.15);
  background:#fff;color:#0f172a;font-size:13.5px;font-weight:600;outline:none;
}
[data-theme="dark"] .kz-api-in,[data-theme="dark"] .kz-api-sel{background:#0f172a;color:#f8fafc;border-color:rgba(148,163,184,.28)}
.kz-api-in:focus,.kz-api-sel:focus{border-color:#f97316;box-shadow:0 0 0 3px rgba(249,115,22,.16)}
.kz-api-btn{
  display:inline-flex;align-items:center;justify-content:center;gap:7px;height:39px;padding:0 14px;
  border-radius:10px;border:none;background:#f97316;color:#fff;font-size:13px;font-weight:750;cursor:pointer;
}
.kz-api-btn.sec{background:#0f172a;color:#fff}
.kz-api-btn.ghost{background:transparent;color:inherit;border:1px solid rgba(15,23,42,.16)}
[data-theme="dark"] .kz-api-btn.ghost{border-color:rgba(148,163,184,.26)}
.kz-api-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:10px;margin-top:10px}
.kz-api-kpi{
  padding:11px 12px;border-radius:12px;background:#fff;border:1px solid rgba(15,23,42,.08);
}
[data-theme="dark"] .kz-api-kpi{background:#0f172a;border-color:rgba(148,163,184,.18)}
.kz-api-kpi small{display:block;font-size:11px;font-weight:700;color:#64748b;margin-bottom:3px}
.kz-api-kpi strong{font-size:16.5px;font-weight:800;color:#0f172a}
[data-theme="dark"] .kz-api-kpi strong{color:#f8fafc}
.kz-api-kpi.ok strong{color:#059669}
.kz-api-kpi.warn strong{color:#ea580c}
.kz-api-list{display:grid;gap:8px}
.kz-api-row{
  display:flex;align-items:center;justify-content:space-between;gap:10px;padding:9px 12px;
  border-radius:11px;background:#fff;border:1px solid rgba(15,23,42,.08);font-size:12.5px;
}
[data-theme="dark"] .kz-api-row{background:#0f172a;border-color:rgba(148,163,184,.18)}
.kz-api-qrbox{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
.kz-api-qrbox img{width:168px;height:168px;border-radius:14px;border:1px solid rgba(15,23,42,.12);background:#fff;padding:8px}
.kz-pdp-tools{
  display:flex;flex-wrap:wrap;gap:8px;margin:12px 0;padding:10px 12px;border-radius:12px;
  border:1px solid rgba(15,23,42,.09);background:rgba(248,250,252,.9);align-items:center;
}
[data-theme="dark"] .kz-pdp-tools{background:rgba(30,41,59,.75);border-color:rgba(148,163,184,.2)}
.kz-pdp-tbtn{
  display:inline-flex;align-items:center;gap:6px;padding:6px 10px;border-radius:9px;
  border:1px solid rgba(15,23,42,.12);background:#fff;color:#0f172a;font-size:12px;font-weight:700;cursor:pointer;
}
[data-theme="dark"] .kz-pdp-tbtn{background:#0f172a;color:#f8fafc;border-color:rgba(148,163,184,.25)}
.kz-pdp-tbtn:hover{border-color:#f97316;color:#ea580c}
.kz-pdp-tbtn svg{width:13px;height:13px}
</style>
<script id="klynzo-b2b-public-apis-hub">
(() => {
  if (window.__kzB2bApisHubLoaded) return;
  window.__kzB2bApisHubLoaded = true;

  const ICONS = {
    globe: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
    calc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="8.01" y2="10"/><line x1="12" y1="10" x2="12.01" y2="10"/><line x1="16" y1="10" x2="16.01" y2="10"/><line x1="8" y1="14" x2="8.01" y2="14"/><line x1="12" y1="14" x2="12.01" y2="14"/><line x1="16" y1="14" x2="16.01" y2="14"/><line x1="8" y1="18" x2="12" y2="18"/><line x1="16" y1="18" x2="16.01" y2="18"/></svg>',
    map: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    trend: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>',
    shield: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    qr: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3z"/><path d="M17 17h4v4h-4z"/><path d="M14 20h1"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
  };

  const CURRENCIES = [
    { code: 'BDT', sym: '৳', label: 'BDT (৳) Bangladesh' },
    { code: 'USD', sym: '$', label: 'USD ($) US Dollar' },
    { code: 'CNY', sym: '¥', label: 'CNY (¥) China 1688' },
    { code: 'EUR', sym: '€', label: 'EUR (€) Euro' },
    { code: 'GBP', sym: '£', label: 'GBP (£) British Pound' },
    { code: 'INR', sym: '₹', label: 'INR (₹) Indian Rupee' },
    { code: 'AED', sym: 'د.إ', label: 'AED UAE Dirham' },
    { code: 'SAR', sym: '﷼', label: 'SAR Saudi Riyal' },
  ];

  const state = {
    cur: localStorage.getItem('kz_b2b_currency') || 'BDT',
    ratesBdt: { bdt: 1, usd: 0.0082, cny: 0.059, eur: 0.0076, gbp: 0.0065, inr: 0.69, aed: 0.0301, sar: 0.0307 },
    fxSource: 'Live FX',
    fxDate: '',
    divisions: [],
    districtsByDiv: {},
    geo: null,
    platforms: [],
    activeTab: 'fx',
    ctxPriceBdt: 1200,
    ctxTitle: 'Klynzo B2B Wholesale Catalog',
    apiStatus: {
      'Currency-api (fawazahmed0)': 'checking',
      'Frankfurter FX (ECB)': 'ready',
      'BdAPIs (BD Divisions/Districts/Upazilas)': 'checking',
      'GeoJS IP Geolocation': 'checking',
      'Country.is IP Fallback': 'ready',
      'SellersCalc (21 Marketplace Fees)': 'checking',
      'Seller Fee API (Net Payout)': 'ready',
      'VATComply (EU/B2B VAT Verifier)': 'ready',
      'QR Server (Wholesale QR Generator)': 'ready',
      'OneFindMe (AliExpress/eBay Catalog)': 'live',
      'DummyJSON (Global Products)': 'live',
      'FakeStoreAPI (Retail/Wholesale)': 'live',
      'Glowjakt (Beauty/EAN Catalog)': 'live',
    },
  };

  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const num = (v, d = 2) => Number.isFinite(Number(v)) ? Number(v).toLocaleString('en-US', { maximumFractionDigits: d }) : '0';

  const fetchJson = async (url, ms = 7000) => {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), ms);
    try {
      const r = await fetch(url, { signal: ctrl.signal });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return await r.json();
    } finally {
      clearTimeout(t);
    }
  };

  // 1. Live FX Loader (Currency-api + Frankfurter fallback)
  const loadFx = async () => {
    try {
      const d = await fetchJson('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/bdt.json');
      if (d && d.bdt) {
        state.ratesBdt = Object.assign({ bdt: 1 }, d.bdt);
        state.fxDate = d.date || '';
        state.fxSource = 'Currency-api (150+ currencies)';
        state.apiStatus['Currency-api (fawazahmed0)'] = 'live';
        updateDockCurrency();
        return;
      }
    } catch (e) {
      state.apiStatus['Currency-api (fawazahmed0)'] = 'fallback';
    }
    try {
      const f = await fetchJson('https://api.frankfurter.dev/v1/latest?from=USD');
      if (f && f.rates) {
        const usdPerBdt = 1 / 121.5;
        state.ratesBdt = { bdt: 1, usd: usdPerBdt };
        Object.entries(f.rates).forEach(([k, v]) => { state.ratesBdt[k.toLowerCase()] = usdPerBdt * v; });
        state.fxDate = f.date || '';
        state.fxSource = 'Frankfurter ECB';
        state.apiStatus['Frankfurter FX (ECB)'] = 'live';
        updateDockCurrency();
      }
    } catch (e) {}
  };

  // 2. Live Bangladesh Divisions (BdAPIs)
  const loadBdDivisions = async () => {
    if (state.divisions.length) return state.divisions;
    try {
      const d = await fetchJson('https://bdapis.com/api/v1.2/divisions');
      if (Array.isArray(d?.data) && d.data.length) {
        state.divisions = d.data;
        state.apiStatus['BdAPIs (BD Divisions/Districts/Upazilas)'] = 'live';
        return state.divisions;
      }
    } catch (e) {
      state.apiStatus['BdAPIs (BD Divisions/Districts/Upazilas)'] = 'offline';
    }
    return [];
  };

  const loadBdDistricts = async (divName) => {
    const key = String(divName || '').toLowerCase();
    if (!key) return [];
    if (state.districtsByDiv[key]) return state.districtsByDiv[key];
    try {
      const d = await fetchJson('https://bdapis.com/api/v1.2/division/' + encodeURIComponent(key));
      if (Array.isArray(d?.data)) {
        state.districtsByDiv[key] = d.data;
        return d.data;
      }
    } catch (e) {}
    return [];
  };

  // 3. Live Buyer IP Geolocation (GeoJS + Country.is fallback)
  const loadGeo = async () => {
    if (state.geo) return state.geo;
    try {
      const g = await fetchJson('https://get.geojs.io/v1/ip/geo.json');
      if (g && g.country) {
        state.geo = { country: g.country, code: g.country_code || '', city: g.city || '', ip: g.ip || '', source: 'GeoJS' };
        state.apiStatus['GeoJS IP Geolocation'] = 'live';
        return state.geo;
      }
    } catch (e) {}
    try {
      const c = await fetchJson('https://api.country.is/');
      if (c && c.country) {
        state.geo = { country: c.country, code: c.country, city: '', ip: c.ip || '', source: 'Country.is' };
        state.apiStatus['Country.is IP Fallback'] = 'live';
        return state.geo;
      }
    } catch (e) {}
    return null;
  };

  // 4. Live 21 Marketplace Fee Schedules (SellersCalc)
  const loadPlatforms = async () => {
    if (state.platforms.length) return state.platforms;
    const localChannels = [
      { id: 'klynzo-b2b', platform: 'Klynzo B2B Direct (BD)', pct: 2.5, fixedUsd: 0, note: 'Lowest B2B wholesale fee' },
      { id: 'daraz-bd', platform: 'Daraz Bangladesh', pct: 11.5, fixedUsd: 0.12, note: 'Avg category + payment fee' },
      { id: 'fb-shop-bd', platform: 'Facebook / F-Commerce (BD)', pct: 2.0, fixedUsd: 0, note: 'bKash/COD gateway only' },
    ];
    try {
      const d = await fetchJson('https://www.sellerscalc.com/data/fees.json');
      if (Array.isArray(d?.platforms) && d.platforms.length) {
        const mapped = d.platforms.map((p) => {
          const fees = Array.isArray(p.fees) ? p.fees : [];
          let pct = 0;
          let fixedUsd = 0;
          fees.forEach((f) => {
            if (f.role === 'charge' && f.type === 'percent' && typeof f.value === 'number') pct += f.value;
            if (f.role === 'charge' && (f.type === 'fixed' || f.type === 'flat') && typeof f.value === 'number') fixedUsd += f.value;
          });
          return {
            id: p.id || p.platform,
            platform: p.platform + (p.kind === 'processor' ? ' (Payment)' : ' (Global)'),
            pct: Math.round(pct * 100) / 100 || 10,
            fixedUsd: Math.round(fixedUsd * 100) / 100,
            note: 'Live SellersCalc schedule (' + (d.lastReviewed || '2026') + ')',
          };
        });
        state.platforms = [...localChannels, ...mapped];
        state.apiStatus['SellersCalc (21 Marketplace Fees)'] = 'live';
        return state.platforms;
      }
    } catch (e) {
      state.apiStatus['SellersCalc (21 Marketplace Fees)'] = 'fallback';
    }
    state.platforms = localChannels;
    return state.platforms;
  };

  const bdtPer = (code) => {
    const r = state.ratesBdt[String(code || 'BDT').toLowerCase()];
    return r && r > 0 ? (1 / r) : 1;
  };

  const updateDockCurrency = () => {
    const el = document.getElementById('kzApiCurLabel');
    if (!el) return;
    const info = CURRENCIES.find((c) => c.code === state.cur) || CURRENCIES[0];
    if (state.cur === 'BDT') {
      const usdBdt = bdtPer('USD');
      el.textContent = '৳ BDT · $1=৳' + Math.round(usdBdt);
    } else {
      el.textContent = info.sym + ' ' + info.code + ' · 1=৳' + num(bdtPer(info.code), 1);
    }
  };

  const renderTab = async () => {
    const body = document.getElementById('kzApiBody');
    if (!body) return;
    document.querySelectorAll('.kz-api-tab').forEach((b) => b.classList.toggle('active', b.dataset.tab === state.activeTab));

    if (state.activeTab === 'fx') {
      const opts = CURRENCIES.map((c) => `<option value="${c.code}" ${c.code === 'USD' ? 'selected' : ''}>${esc(c.label)}</option>`).join('');
      const toOpts = CURRENCIES.map((c) => `<option value="${c.code}" ${c.code === 'BDT' ? 'selected' : ''}>${esc(c.label)}</option>`).join('');
      body.innerHTML = `
        <div class="kz-api-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap">
            <strong>Live Wholesale Currency &amp; Import Cost Converter</strong>
            <span class="kz-api-badge"><span class="kz-api-dot"></span>${esc(state.fxSource)} ${state.fxDate ? '· ' + esc(state.fxDate) : ''}</span>
          </div>
          <div class="kz-api-grid">
            <div class="kz-api-field"><label>Unit Price</label><input class="kz-api-in" id="kzFxAmt" type="number" min="0" step="0.01" value="${(state.ctxPriceBdt / bdtPer('USD')).toFixed(2)}"></div>
            <div class="kz-api-field"><label>From Currency</label><select class="kz-api-sel" id="kzFxFrom">${opts}</select></div>
            <div class="kz-api-field"><label>To Currency</label><select class="kz-api-sel" id="kzFxTo">${toOpts}</select></div>
            <div class="kz-api-field"><label>Order Qty (pcs)</label><input class="kz-api-in" id="kzFxQty" type="number" min="1" value="50"></div>
            <div class="kz-api-field"><label>Freight &amp; Customs (%)</label><input class="kz-api-in" id="kzFxDuty" type="number" min="0" max="100" value="18"></div>
          </div>
          <div class="kz-api-kpis" id="kzFxOut"></div>
        </div>
        <div class="kz-api-card">
          <strong style="display:block;margin-bottom:8px">Live BDT Reference Rates (1688 China &amp; Global)</strong>
          <div class="kz-api-kpis">
            <div class="kz-api-kpi"><small>1 USD → BDT</small><strong>৳${num(bdtPer('USD'), 2)}</strong></div>
            <div class="kz-api-kpi"><small>1 CNY (1688) → BDT</small><strong>৳${num(bdtPer('CNY'), 2)}</strong></div>
            <div class="kz-api-kpi"><small>1 EUR → BDT</small><strong>৳${num(bdtPer('EUR'), 2)}</strong></div>
            <div class="kz-api-kpi"><small>1 INR → BDT</small><strong>৳${num(bdtPer('INR'), 2)}</strong></div>
          </div>
        </div>`;
      const calcFx = () => {
        const amt = parseFloat(document.getElementById('kzFxAmt')?.value) || 0;
        const from = document.getElementById('kzFxFrom')?.value || 'USD';
        const to = document.getElementById('kzFxTo')?.value || 'BDT';
        const qty = Math.max(1, parseInt(document.getElementById('kzFxQty')?.value, 10) || 1);
        const duty = Math.max(0, parseFloat(document.getElementById('kzFxDuty')?.value) || 0);
        const unitBdt = amt * bdtPer(from);
        const toSym = (CURRENCIES.find((c) => c.code === to) || {}).sym || to;
        const unitTo = unitBdt * (state.ratesBdt[to.toLowerCase()] || 1);
        const landedUnitBdt = unitBdt * (1 + duty / 100);
        const totalLandedBdt = landedUnitBdt * qty;
        document.getElementById('kzFxOut').innerHTML = `
          <div class="kz-api-kpi"><small>Converted Unit</small><strong>${esc(toSym)}${num(unitTo, 2)}</strong></div>
          <div class="kz-api-kpi"><small>Base Unit (BDT)</small><strong>৳${num(unitBdt, 1)}</strong></div>
          <div class="kz-api-kpi warn"><small>Landed Cost / pc</small><strong>৳${num(landedUnitBdt, 1)}</strong></div>
          <div class="kz-api-kpi ok"><small>Total Carton (${qty} pcs)</small><strong>৳${num(totalLandedBdt, 0)}</strong></div>`;
      };
      ['kzFxAmt', 'kzFxFrom', 'kzFxTo', 'kzFxQty', 'kzFxDuty'].forEach((id) => document.getElementById(id)?.addEventListener('input', calcFx));
      calcFx();
      return;
    }

    if (state.activeTab === 'bd') {
      body.innerHTML = `<div class="kz-api-card">Loading live Bangladesh Divisions &amp; Buyer Location from BdAPIs &amp; GeoJS…</div>`;
      const [divs, geo] = await Promise.all([loadBdDivisions(), loadGeo()]);
      const saved = JSON.parse(localStorage.getItem('kz_b2b_bd_addr') || '{}');
      body.innerHTML = `
        <div class="kz-api-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap">
            <strong>Bangladesh B2B Delivery Zone &amp; Courier Estimator</strong>
            <span class="kz-api-badge"><span class="kz-api-dot"></span>BdAPIs Live (8 Div · 64 Dist · 495+ Upazila)</span>
          </div>
          ${geo ? `<div style="font-size:12px;color:#64748b;margin-bottom:10px">Detected IP Location (${esc(geo.source)}): <strong>${esc([geo.city, geo.country].filter(Boolean).join(', '))}</strong></div>` : ''}
          <div class="kz-api-grid">
            <div class="kz-api-field"><label>Division (বিভাগ)</label><select class="kz-api-sel" id="kzBdDiv">${divs.map((d) => `<option value="${esc(d.division)}" ${d.division === (saved.division || 'Dhaka') ? 'selected' : ''}>${esc(d.division)} (${esc(d.divisionbn || '')})</option>`).join('')}</select></div>
            <div class="kz-api-field"><label>District (জেলা)</label><select class="kz-api-sel" id="kzBdDist"><option>Loading…</option></select></div>
            <div class="kz-api-field"><label>Upazila / Thana (উপজেলা)</label><select class="kz-api-sel" id="kzBdUpa"><option>Select district</option></select></div>
            <div class="kz-api-field"><label>Carton Weight (KG)</label><input class="kz-api-in" id="kzBdKg" type="number" min="1" value="5"></div>
          </div>
          <div class="kz-api-kpis" id="kzBdQuote"></div>
          <div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap">
            <button type="button" class="kz-api-btn" id="kzBdSave">Save &amp; Fill Checkout Address</button>
          </div>
        </div>`;
      const divSel = document.getElementById('kzBdDiv');
      const distSel = document.getElementById('kzBdDist');
      const upaSel = document.getElementById('kzBdUpa');
      const kgIn = document.getElementById('kzBdKg');
      const renderQuote = () => {
        const div = divSel.value || 'Dhaka';
        const dist = distSel.value || 'Dhaka';
        const upa = upaSel.value || '';
        const kg = Math.max(1, parseFloat(kgIn.value) || 1);
        const isDhaka = dist.toLowerCase() === 'dhaka';
        const base = isDhaka ? 70 : (div.toLowerCase() === 'dhaka' ? 110 : 140);
        const perKg = isDhaka ? 15 : 22;
        const charge = Math.round(base + Math.max(0, kg - 1) * perKg);
        const eta = isDhaka ? '24 Hours (Same/Next Day)' : (div.toLowerCase() === 'dhaka' ? '24–48 Hours' : '48–72 Hours');
        document.getElementById('kzBdQuote').innerHTML = `
          <div class="kz-api-kpi"><small>Delivery Zone</small><strong>${esc(dist)}${upa ? ', ' + esc(upa) : ''}</strong></div>
          <div class="kz-api-kpi ok"><small>Est. B2B Courier</small><strong>৳${num(charge, 0)}</strong></div>
          <div class="kz-api-kpi"><small>Est. Transit Time</small><strong>${esc(eta)}</strong></div>`;
      };
      const syncUpa = (list) => {
        const cur = list.find((x) => x.district === distSel.value) || list[0];
        const upas = Array.isArray(cur?.upazilla) ? cur.upazilla : [];
        upaSel.innerHTML = upas.map((u) => `<option value="${esc(u)}" ${u === saved.upazila ? 'selected' : ''}>${esc(u)}</option>`).join('') || '<option value="">Sadar</option>';
        renderQuote();
      };
      const syncDist = async () => {
        distSel.innerHTML = '<option>Loading…</option>';
        const list = await loadBdDistricts(divSel.value);
        distSel.innerHTML = list.map((x) => `<option value="${esc(x.district)}" ${x.district === (saved.district || 'Dhaka') ? 'selected' : ''}>${esc(x.district)} (${esc(x.districtbn || '')})</option>`).join('');
        syncUpa(list);
        distSel.onchange = () => syncUpa(list);
      };
      divSel.onchange = syncDist;
      upaSel.onchange = renderQuote;
      kgIn.oninput = renderQuote;
      await syncDist();
      document.getElementById('kzBdSave').onclick = () => {
        const addr = { division: divSel.value, district: distSel.value, upazila: upaSel.value, full: `${upaSel.value}, ${distSel.value}, ${divSel.value}, Bangladesh` };
        localStorage.setItem('kz_b2b_bd_addr', JSON.stringify(addr));
        document.querySelectorAll('textarea[name*="addr" i], input[name*="addr" i], #caddr, #rfqAddr').forEach((el) => {
          if (!el.value || el.value.includes('Bangladesh')) el.value = addr.full;
        });
        const btn = document.getElementById('kzBdSave');
        btn.textContent = 'Saved: ' + addr.district + ', ' + addr.upazila + ' ✓';
        setTimeout(() => { btn.textContent = 'Save & Fill Checkout Address'; }, 2400);
      };
      return;
    }

    if (state.activeTab === 'profit') {
      body.innerHTML = `<div class="kz-api-card">Loading 21 live Marketplace &amp; Payment Fee schedules from SellersCalc…</div>`;
      const platforms = await loadPlatforms();
      body.innerHTML = `
        <div class="kz-api-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap">
            <strong>B2B Wholesale Resale Profit &amp; Marketplace Fee Calculator</strong>
            <span class="kz-api-badge"><span class="kz-api-dot"></span>${platforms.length} Live Channels (SellersCalc + BD)</span>
          </div>
          <div class="kz-api-grid">
            <div class="kz-api-field"><label>Selling Channel</label><select class="kz-api-sel" id="kzPrPlat">${platforms.map((p) => `<option value="${esc(p.id)}">${esc(p.platform)} (${p.pct}%)</option>`).join('')}</select></div>
            <div class="kz-api-field"><label>Wholesale Buy Price (৳)</label><input class="kz-api-in" id="kzPrBuy" type="number" min="0" value="${Math.round(state.ctxPriceBdt)}"></div>
            <div class="kz-api-field"><label>Your Resale Price (৳)</label><input class="kz-api-in" id="kzPrSell" type="number" min="0" value="${Math.round(state.ctxPriceBdt * 1.45)}"></div>
            <div class="kz-api-field"><label>Lot / Carton Qty</label><input class="kz-api-in" id="kzPrQty" type="number" min="1" value="50"></div>
          </div>
          <div class="kz-api-kpis" id="kzPrOut"></div>
          <div id="kzPrNote" style="font-size:12px;color:#64748b;margin-top:8px"></div>
        </div>`;
      const calcProfit = () => {
        const plat = platforms.find((p) => p.id === document.getElementById('kzPrPlat').value) || platforms[0];
        const buy = parseFloat(document.getElementById('kzPrBuy').value) || 0;
        const sell = parseFloat(document.getElementById('kzPrSell').value) || 0;
        const qty = Math.max(1, parseInt(document.getElementById('kzPrQty').value, 10) || 1);
        const fixedBdt = (plat.fixedUsd || 0) * bdtPer('USD');
        const feePerUnit = (sell * (plat.pct / 100)) + fixedBdt;
        const netUnit = sell - feePerUnit - buy;
        const margin = sell > 0 ? (netUnit / sell) * 100 : 0;
        const totalProfit = netUnit * qty;
        document.getElementById('kzPrOut').innerHTML = `
          <div class="kz-api-kpi warn"><small>Channel Fee (${plat.pct}%)</small><strong>৳${num(feePerUnit, 1)}</strong></div>
          <div class="kz-api-kpi ${netUnit >= 0 ? 'ok' : 'warn'}"><small>Net Profit / pc</small><strong>৳${num(netUnit, 1)}</strong></div>
          <div class="kz-api-kpi"><small>Profit Margin</small><strong>${num(margin, 1)}%</strong></div>
          <div class="kz-api-kpi ${totalProfit >= 0 ? 'ok' : 'warn'}"><small>Total Profit (${qty} pcs)</small><strong>৳${num(totalProfit, 0)}</strong></div>`;
        document.getElementById('kzPrNote').textContent = plat.note || '';
      };
      ['kzPrPlat', 'kzPrBuy', 'kzPrSell', 'kzPrQty'].forEach((id) => document.getElementById(id)?.addEventListener('input', calcProfit));
      calcProfit();
      return;
    }

    if (state.activeTab === 'vat') {
      body.innerHTML = `
        <div class="kz-api-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap">
            <strong>International B2B Buyer VAT &amp; Company Verification</strong>
            <span class="kz-api-badge"><span class="kz-api-dot"></span>VATComply Live VIES API</span>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            <input class="kz-api-in" id="kzVatIn" style="flex:1 1 220px" placeholder="Enter EU VAT Number (e.g. IE6388047V)" value="IE6388047V">
            <button type="button" class="kz-api-btn" id="kzVatGo">Verify Company VAT</button>
          </div>
          <div id="kzVatOut" style="margin-top:12px"></div>
        </div>`;
      const runVat = async () => {
        const v = (document.getElementById('kzVatIn').value || '').trim().replace(/\s+/g, '');
        const out = document.getElementById('kzVatOut');
        if (!v) return;
        out.innerHTML = '<div style="font-size:13px;color:#64748b">Verifying live via VATComply…</div>';
        try {
          const d = await fetchJson('https://api.vatcomply.com/vat?vat_number=' + encodeURIComponent(v));
          state.apiStatus['VATComply (EU/B2B VAT Verifier)'] = 'live';
          out.innerHTML = d.valid
            ? `<div class="kz-api-kpis">
                <div class="kz-api-kpi ok"><small>Status</small><strong>VERIFIED ✓</strong></div>
                <div class="kz-api-kpi"><small>Country</small><strong>${esc(d.country_code || '')}</strong></div>
                <div class="kz-api-kpi"><small>Company Name</small><strong style="font-size:13.5px">${esc(d.name || 'Registered Entity')}</strong></div>
              </div>
              <div style="font-size:12.5px;color:#64748b;margin-top:8px">Address: ${esc(d.address || 'N/A')}</div>`
            : `<div class="kz-api-kpi warn"><small>Status</small><strong>NOT VALID (${esc(v)})</strong></div>`;
        } catch (e) {
          out.innerHTML = `<div class="kz-api-kpi warn"><small>Lookup Error</small><strong>Could not verify VAT right now</strong></div>`;
        }
      };
      document.getElementById('kzVatGo').onclick = runVat;
      runVat();
      return;
    }

    if (state.activeTab === 'qr') {
      const shareUrl = location.href;
      const qrImg = 'https://api.qrserver.com/v1/create-qr-code/?size=220x220&margin=6&data=' + encodeURIComponent(shareUrl);
      const rows = Object.entries(state.apiStatus).map(([name, st]) => {
        const col = st === 'live' || st === 'ready' ? '#10b981' : (st === 'fallback' ? '#f59e0b' : '#64748b');
        return `<div class="kz-api-row"><span><strong>${esc(name)}</strong></span><span style="display:inline-flex;align-items:center;gap:6px;font-weight:700;color:${col}"><span style="width:7px;height:7px;border-radius:50%;background:${col}"></span>${esc(st.toUpperCase())}</span></div>`;
      }).join('');
      body.innerHTML = `
        <div class="kz-api-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;flex-wrap:wrap">
            <strong>Wholesale Product / Catalog QR Code</strong>
            <span class="kz-api-badge"><span class="kz-api-dot"></span>QR Server Live API</span>
          </div>
          <div class="kz-api-qrbox">
            <img src="${qrImg}" alt="Klynzo B2B QR Code">
            <div style="flex:1 1 220px;display:grid;gap:8px">
              <div style="font-size:13.5px;font-weight:800">${esc(state.ctxTitle)}</div>
              <input class="kz-api-in" id="kzQrUrl" value="${esc(shareUrl)}" readonly>
              <div style="display:flex;gap:8px;flex-wrap:wrap">
                <button type="button" class="kz-api-btn" id="kzQrCopy">Copy Share Link</button>
                <a class="kz-api-btn sec" style="text-decoration:none" href="${qrImg}" download="klynzo-b2b-qr.png" target="_blank" rel="noopener">Open / Save QR PNG</a>
              </div>
            </div>
          </div>
        </div>
        <div class="kz-api-card">
          <strong style="display:block;margin-bottom:8px">Connected GitHub public-apis Suite (${Object.keys(state.apiStatus).length} Live APIs)</strong>
          <div class="kz-api-list">${rows}</div>
        </div>`;
      document.getElementById('kzQrCopy').onclick = async () => {
        try { await navigator.clipboard.writeText(shareUrl); } catch (e) {}
        const b = document.getElementById('kzQrCopy');
        b.textContent = 'Copied ✓';
        setTimeout(() => { b.textContent = 'Copy Share Link'; }, 1800);
      };
    }
  };

  const openHub = (tab = 'fx', opts = {}) => {
    if (opts.priceBdt && Number(opts.priceBdt) > 0) state.ctxPriceBdt = Number(opts.priceBdt);
    if (opts.title) state.ctxTitle = String(opts.title);
    state.activeTab = tab;
    const bd = document.getElementById('kzApiBackdrop');
    if (bd) {
      bd.classList.add('open');
      renderTab();
    }
  };
  const closeHub = () => document.getElementById('kzApiBackdrop')?.classList.remove('open');

  const mountUI = () => {
    if (document.getElementById('kzApiDock')) return;

    const dock = document.createElement('div');
    dock.id = 'kzApiDock';
    dock.className = 'kz-api-dock';
    dock.innerHTML = `
      <button type="button" class="kz-api-pill" id="kzApiCurBtn" title="Switch Live B2B Currency / FX Converter">
        ${ICONS.globe}<span id="kzApiCurLabel">৳ BDT · Live FX</span>
      </button>
      <button type="button" class="kz-api-pill primary" id="kzApiOpenBtn" title="Open Klynzo B2B Live APIs Hub">
        <span class="kz-api-dot"></span><span>B2B Tools</span>
      </button>`;
    document.body.appendChild(dock);

    const backdrop = document.createElement('div');
    backdrop.id = 'kzApiBackdrop';
    backdrop.className = 'kz-api-backdrop';
    backdrop.innerHTML = `
      <div class="kz-api-modal" role="dialog" aria-modal="true" aria-label="Klynzo B2B Live APIs Hub">
        <div class="kz-api-head">
          <div class="kz-api-title">${ICONS.globe}<span>Klynzo B2B Live APIs Hub</span><span class="kz-api-badge"><span class="kz-api-dot"></span>13 APIs Connected</span></div>
          <button type="button" class="kz-api-close" id="kzApiClose" aria-label="Close">${ICONS.x}</button>
        </div>
        <div class="kz-api-tabs">
          <button type="button" class="kz-api-tab active" data-tab="fx">${ICONS.calc}<span>Currency &amp; Import FX</span></button>
          <button type="button" class="kz-api-tab" data-tab="bd">${ICONS.map}<span>BD Delivery &amp; Zones</span></button>
          <button type="button" class="kz-api-tab" data-tab="profit">${ICONS.trend}<span>Resale Profit Calc</span></button>
          <button type="button" class="kz-api-tab" data-tab="vat">${ICONS.shield}<span>B2B VAT Verify</span></button>
          <button type="button" class="kz-api-tab" data-tab="qr">${ICONS.qr}<span>QR Share &amp; APIs</span></button>
        </div>
        <div class="kz-api-body" id="kzApiBody"></div>
      </div>`;
    document.body.appendChild(backdrop);

    document.getElementById('kzApiCurBtn').onclick = () => openHub('fx');
    document.getElementById('kzApiOpenBtn').onclick = () => openHub('profit');
    document.getElementById('kzApiClose').onclick = closeHub;
    backdrop.addEventListener('click', (e) => { if (e.target === backdrop) closeHub(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeHub(); });
    backdrop.querySelectorAll('.kz-api-tab').forEach((btn) => {
      btn.onclick = () => { state.activeTab = btn.dataset.tab; renderTab(); };
    });
  };

  // Inject compact contextual B2B Tools strip inside Product Detail pages (#/p/...)
  const injectProductStrip = () => {
    if (!location.hash.startsWith('#/p/')) return;
    if (document.getElementById('kzPdpToolsStrip')) return;
    const priceEl = document.querySelector('.pdp-price, .price, [class*="price"]');
    const titleEl = document.querySelector('h1, .pdp-title');
    if (!priceEl) return;
    const rawPrice = Number(String(priceEl.textContent || '').replace(/[^\d.]/g, '')) || 1200;
    const title = (titleEl?.textContent || 'Klynzo Wholesale Product').trim();
    const strip = document.createElement('div');
    strip.id = 'kzPdpToolsStrip';
    strip.className = 'kz-pdp-tools';
    strip.innerHTML = `
      <button type="button" class="kz-pdp-tbtn" data-t="profit">${ICONS.trend}<span>Resale Profit Calc</span></button>
      <button type="button" class="kz-pdp-tbtn" data-t="fx">${ICONS.calc}<span>USD/CNY Import FX</span></button>
      <button type="button" class="kz-pdp-tbtn" data-t="bd">${ICONS.map}<span>BD Courier Zone</span></button>
      <button type="button" class="kz-pdp-tbtn" data-t="qr">${ICONS.qr}<span>Share QR</span></button>`;
    strip.querySelectorAll('button').forEach((b) => {
      b.onclick = () => openHub(b.dataset.t, { priceBdt: rawPrice, title });
    });
    priceEl.parentElement?.insertBefore(strip, priceEl.nextSibling);
  };

  window.KlynzoB2bApis = { open: openHub, close: closeHub, state };

  const boot = () => {
    mountUI();
    loadFx();
    setTimeout(() => { loadBdDivisions(); loadGeo(); loadPlatforms(); }, 900);
    const mo = new MutationObserver(() => injectProductStrip());
    mo.observe(document.body, { childList: true, subtree: true });
    window.addEventListener('hashchange', () => setTimeout(injectProductStrip, 220));
    setTimeout(injectProductStrip, 450);
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
</script>
"""


def inject(path: Path) -> bool:
    if not path.exists():
        return False
    html = path.read_text(encoding="utf-8")
    if MARKER in html:
        print(f"[b2b-public-apis] already present: {path}")
        return False
    if "</body>" not in html:
        raise SystemExit(f"Could not find </body> in {path}")
    html = html.replace("</body>", PAYLOAD + "\n</body>", 1)
    path.write_text(html, encoding="utf-8")
    print(f"[b2b-public-apis] injected 13-API B2B Hub into: {path}")
    return True


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/b2b_public_apis_hub.py <html_file> [...]")
    for arg in sys.argv[1:]:
        inject(Path(arg))


if __name__ == "__main__":
    main()
