#!/usr/bin/env python3
"""Multi-Tenant Isolated Workspaces + Strict Admin vs Seller Role Separation for Klynzo ERP.

Features:
1. Early <head> localStorage Namespace Proxy:
   - Scopes all ERP module keys (klynzo-*, kz-*, erp-*) under `kzws::<user_id>::<workspace_id>::<key>`
   - Guarantees 100% data isolation between different accounts AND between multiple workspaces of the same account
   - Never touches Supabase auth keys (klynzo-erp-auth-v1, sb-*, klynzo-b2b-auth-v1) or workspace index keys (kz-ws-*)
2. Live Supabase Multi-Workspace Sync (public.erp_workspaces + public.erp_workspace_data):
   - Auto-provisions a personal default workspace for every ERP user via RPC ensure_default_erp_workspace()
   - Users can create unlimited separate workspaces (e.g., Branch 1, Wholesale, Factory), switch, rename, or delete
   - Debounce-syncs each workspace's module data to Supabase (owner_id = auth.uid() RLS) and restores on login/switch
3. Strict Admin vs Seller Role Separation:
   - Platform Admins (app_metadata.role === 'admin') keep full Admin Control Center + B2B Control access
   - All other accounts are strictly 'seller': Admin Control tile/module is completely hidden & blocked,
     and their account header shows their real name, email, and Seller badge (never "Klynzo Admin")

Usage:
  python3 scripts/erp_workspaces.py <path/to/seller.html> [...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HEAD_MARKER = 'id="klynzo-erp-ws-ns"'
BODY_MARKER = 'id="klynzo-erp-workspaces"'

HEAD_BLOCK = r"""<style id="klynzo-erp-ws-role-css">
html[data-kz-role="seller"] [data-openapp="admin"],
html[data-kz-role="seller"] [data-tpopen="admin"],
html[data-kz-role="seller"] [data-app="admin"],
html[data-kz-role="seller"] [data-mod="admin"],
html[data-kz-role="seller"] .kz-os-app[data-openapp="admin"],
html[data-kz-role="seller"] .kz-tp-tile[data-openapp="admin"],
html[data-kz-role="seller"] .kz-tp-app[data-openapp="admin"]{display:none!important}
</style>
<script id="klynzo-erp-ws-ns">
(() => {
  if (window.__kzWsNsInstalled) return;
  window.__kzWsNsInstalled = true;

  const rawGet = Storage.prototype.getItem;
  const rawSet = Storage.prototype.setItem;
  const rawDel = Storage.prototype.removeItem;

  const readBootAuth = () => {
    try {
      const s = JSON.parse(rawGet.call(localStorage, 'klynzo-erp-auth-v1') || 'null');
      const u = s?.user || s?.currentSession?.user || null;
      if (u && u.id) {
        const role = (u.app_metadata?.role === 'admin') ? 'admin' : 'seller';
        return { uid: String(u.id), role, user: u };
      }
    } catch (e) {}
    return { uid: 'anon', role: 'seller', user: null };
  };

  const boot = readBootAuth();
  window.__kzErpRole = boot.role;
  window.__kzErpUser = boot.user;
  document.documentElement.dataset.kzRole = boot.role;

  const activeWsKey = (uid) => 'kz-ws-active-' + uid;
  let curUid = boot.uid;
  let curWsId = rawGet.call(localStorage, activeWsKey(curUid)) || 'default';

  const isScopedKey = (k) => {
    if (typeof k !== 'string' || !k) return false;
    if (k === 'klynzo-erp-auth-v1' || k === 'klynzo-b2b-auth-v1') return false;
    if (k.startsWith('kz-ws-') || k.startsWith('kzws::') || k.startsWith('sb-')) return false;
    return /^(klynzo-|kz-|erp-|pos_|hrm_|sales_|inv_|crm_|acc_)/i.test(k);
  };

  const nsKey = (k) => 'kzws::' + curUid + '::' + curWsId + '::' + k;

  window.__kzWsRaw = {
    get: (k) => rawGet.call(localStorage, k),
    set: (k, v) => rawSet.call(localStorage, k, v),
    del: (k) => rawDel.call(localStorage, k),
    getCtx: () => ({ uid: curUid, wsId: curWsId }),
    setCtx: (uid, wsId) => {
      curUid = String(uid || 'anon');
      curWsId = String(wsId || 'default');
      if (curUid !== 'anon' && curWsId && curWsId !== 'default') {
        rawSet.call(localStorage, activeWsKey(curUid), curWsId);
      }
    },
    isScopedKey,
    nsKey,
  };

  const pendingSync = new Map();
  let syncTimer = null;
  const scheduleSync = (key, val) => {
    if (curUid === 'anon' || !curWsId || curWsId === 'default') return;
    pendingSync.set(key, val);
    clearTimeout(syncTimer);
    syncTimer = setTimeout(() => {
      if (typeof window.__kzWsFlushCloud === 'function') {
        const batch = Array.from(pendingSync.entries());
        pendingSync.clear();
        window.__kzWsFlushCloud(batch);
      }
    }, 900);
  };

  Storage.prototype.getItem = function(key) {
    if (this === localStorage && isScopedKey(key)) {
      return rawGet.call(this, nsKey(key));
    }
    return rawGet.call(this, key);
  };
  Storage.prototype.setItem = function(key, value) {
    if (this === localStorage && isScopedKey(key)) {
      const s = String(value);
      rawSet.call(this, nsKey(key), s);
      scheduleSync(key, s);
      return;
    }
    return rawSet.call(this, key, value);
  };
  Storage.prototype.removeItem = function(key) {
    if (this === localStorage && isScopedKey(key)) {
      rawDel.call(this, nsKey(key));
      scheduleSync(key, null);
      return;
    }
    return rawDel.call(this, key);
  };
})();
</script>
"""

BODY_BLOCK = r"""
<style id="klynzo-erp-ws-ui-css">
.kz-ws-pill{
  display:inline-flex;align-items:center;gap:7px;height:32px;padding:0 11px;border-radius:999px;
  border:1px solid rgba(255,255,255,.22);background:rgba(15,23,42,.55);color:#fff;
  font-size:12px;font-weight:750;cursor:pointer;backdrop-filter:blur(10px);
  flex:0 0 auto;max-width:240px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
  transition:transform .15s ease,background .15s ease,border-color .15s ease;
}
.kz-ws-pill:hover{background:rgba(15,23,42,.78);border-color:rgba(249,115,22,.65);transform:translateY(-1px)}
.kz-ws-pill svg{width:14px;height:14px;flex:0 0 auto}
.kz-ws-pill-name{overflow:hidden;text-overflow:ellipsis;max-width:130px}
@media (max-width:600px){
  .kz-ws-pill{max-width:144px;height:28px;padding:0 8px;gap:5px;font-size:11px}
  .kz-ws-pill-name{max-width:68px}
  .kz-ws-role{font-size:9px;padding:1px 5px}
}
.kz-ws-role{
  font-size:10px;font-weight:800;letter-spacing:.04em;padding:2px 6px;border-radius:999px;
  text-transform:uppercase;flex:0 0 auto;
}
.kz-ws-role.admin{background:#f59e0b;color:#0f172a}
.kz-ws-role.seller{background:#10b981;color:#052e16}

.kz-ws-backdrop{
  position:fixed;inset:0;z-index:10020;background:rgba(2,6,23,.60);backdrop-filter:blur(6px);
  display:none;align-items:center;justify-content:center;padding:14px;
  font-family:Inter,system-ui,-apple-system,sans-serif;
}
.kz-ws-backdrop.open{display:flex}
.kz-ws-modal{
  width:min(540px,100%);max-height:min(86vh,680px);display:flex;flex-direction:column;
  background:#ffffff;color:#0f172a;border-radius:20px;border:1px solid rgba(15,23,42,.10);
  box-shadow:0 24px 64px rgba(2,6,23,.32);overflow:hidden;
}
[data-theme="dark"] .kz-ws-modal, body.dark .kz-ws-modal{background:#0f172a;color:#f1f5f9;border-color:rgba(148,163,184,.22)}
.kz-ws-head{
  display:flex;align-items:center;justify-content:space-between;gap:10px;
  padding:15px 18px;border-bottom:1px solid rgba(15,23,42,.08);
}
.kz-ws-head h3{margin:0;font-size:15.5px;font-weight:800;display:flex;align-items:center;gap:8px}
.kz-ws-close{
  width:32px;height:32px;border-radius:9px;border:1px solid rgba(15,23,42,.14);
  background:transparent;color:inherit;cursor:pointer;display:grid;place-items:center;
}
.kz-ws-body{padding:15px 18px;overflow-y:auto;display:grid;gap:12px}
.kz-ws-acct{
  display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;
  border-radius:12px;background:#f8fafc;border:1px solid rgba(15,23,42,.08);font-size:12.5px;
}
[data-theme="dark"] .kz-ws-acct, body.dark .kz-ws-acct{background:#1e293b;border-color:rgba(148,163,184,.2)}
.kz-ws-list{display:grid;gap:8px}
.kz-ws-item{
  display:flex;align-items:center;justify-content:space-between;gap:10px;padding:11px 13px;
  border-radius:13px;border:1.5px solid rgba(15,23,42,.10);background:#fff;cursor:pointer;
  transition:border-color .15s ease,transform .15s ease;
}
[data-theme="dark"] .kz-ws-item, body.dark .kz-ws-item{background:#1e293b;border-color:rgba(148,163,184,.2)}
.kz-ws-item:hover{border-color:#f97316;transform:translateY(-1px)}
.kz-ws-item.active{border-color:#10b981;background:rgba(16,185,129,.07)}
.kz-ws-item-meta{display:grid;gap:2px;min-width:0}
.kz-ws-item-meta strong{font-size:13.5px;font-weight:800;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kz-ws-item-meta small{font-size:11.5px;color:#64748b}
.kz-ws-actions{display:flex;align-items:center;gap:6px;flex:0 0 auto}
.kz-ws-iconbtn{
  width:28px;height:28px;border-radius:8px;border:1px solid rgba(15,23,42,.12);
  background:transparent;color:inherit;cursor:pointer;display:grid;place-items:center;
}
.kz-ws-iconbtn:hover{border-color:#ef4444;color:#ef4444}
.kz-ws-form{
  padding:13px;border-radius:14px;background:#f8fafc;border:1px solid rgba(15,23,42,.09);
  display:grid;gap:9px;
}
[data-theme="dark"] .kz-ws-form, body.dark .kz-ws-form{background:#1e293b;border-color:rgba(148,163,184,.2)}
.kz-ws-form-row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media (max-width:480px){.kz-ws-form-row{grid-template-columns:1fr}}
.kz-ws-in,.kz-ws-sel{
  width:100%;height:37px;padding:0 10px;border-radius:9px;border:1px solid rgba(15,23,42,.16);
  background:#fff;color:#0f172a;font-size:13px;font-weight:600;outline:none;
}
[data-theme="dark"] .kz-ws-in,[data-theme="dark"] .kz-ws-sel,body.dark .kz-ws-in,body.dark .kz-ws-sel{
  background:#0f172a;color:#f8fafc;border-color:rgba(148,163,184,.28);
}
.kz-ws-btn{
  height:37px;padding:0 14px;border-radius:10px;border:none;background:#f97316;color:#fff;
  font-size:13px;font-weight:750;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;white-space:nowrap;
}
.kz-ws-btn svg{width:15px;height:15px;flex:0 0 auto}
.kz-ws-iconbtn svg,.kz-ws-close svg{width:16px;height:16px;flex:0 0 auto}
.kz-ws-btn:disabled{opacity:.6;cursor:wait}
.kz-ws-note{font-size:11.5px;color:#64748b;line-height:1.45}
</style>
<script id="klynzo-erp-workspaces">
(() => {
  if (window.__kzErpWorkspacesLoaded) return;
  window.__kzErpWorkspacesLoaded = true;

  const sb = window.__kzErpClient;
  const raw = window.__kzWsRaw;
  if (!sb || !raw) return;

  const SVG = {
    layers: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    chev: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>',
    plus: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>',
    trash: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
  };

  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  const wsState = {
    user: null,
    role: 'seller',
    workspaces: [],
    active: null,
    bootedUid: null,
  };

  // Cloud flush hook for debounced per-workspace localStorage writes
  window.__kzWsFlushCloud = async (entries) => {
    try {
      if (!wsState.user || !wsState.active?.id || !entries.length) return;
      const upserts = [];
      const deletes = [];
      for (const [k, v] of entries) {
        if (v === null) {
          deletes.push(k);
        } else {
          let payload = v;
          try { payload = JSON.parse(v); } catch (e) { payload = { _raw: v }; }
          upserts.push({
            workspace_id: wsState.active.id,
            owner_id: wsState.user.id,
            data_key: k,
            payload,
            updated_at: new Date().toISOString(),
          });
        }
      }
      if (upserts.length) {
        await sb.from('erp_workspace_data').upsert(upserts, { onConflict: 'workspace_id,data_key' });
      }
      if (deletes.length) {
        await sb.from('erp_workspace_data')
          .delete()
          .eq('workspace_id', wsState.active.id)
          .eq('owner_id', wsState.user.id)
          .in('data_key', deletes);
      }
    } catch (e) {}
  };

  const hydrateWorkspaceFromCloud = async (uid, wsId) => {
    try {
      const { data, error } = await sb
        .from('erp_workspace_data')
        .select('data_key,payload')
        .eq('workspace_id', wsId)
        .eq('owner_id', uid);
      if (error || !Array.isArray(data)) return;
      for (const row of data) {
        if (!row?.data_key || !raw.isScopedKey(row.data_key)) continue;
        const val = (row.payload && typeof row.payload === 'object' && '_raw' in row.payload && Object.keys(row.payload).length === 1)
          ? String(row.payload._raw)
          : JSON.stringify(row.payload);
        raw.set('kzws::' + uid + '::' + wsId + '::' + row.data_key, val);
      }
    } catch (e) {}
  };

  const enforceRoleUI = () => {
    const isAdmin = wsState.role === 'admin';
    window.__kzErpRole = wsState.role;
    window.__kzErpUser = wsState.user;
    document.documentElement.dataset.kzRole = wsState.role;

    // Hide Admin Control tiles everywhere for non-admin seller accounts
    document.querySelectorAll('[data-openapp="admin"],[data-tpopen="admin"],[data-app="admin"],[data-mod="admin"]').forEach((el) => {
      el.style.display = isAdmin ? '' : 'none';
    });

    // Update Account popover / avatar with REAL user identity (never hardcoded admin@klynzo.com)
    if (wsState.user) {
      const email = wsState.user.email || '';
      const nm = wsState.user.user_metadata?.full_name || wsState.user.user_metadata?.name || email.split('@')[0] || 'Seller';
      const initial = (nm[0] || 'K').toUpperCase();
      const roleLbl = isAdmin ? 'Admin' : 'Seller';
      const apName = document.getElementById('kzApName');
      const apMail = document.getElementById('kzApMail');
      const apAv = document.getElementById('kzApAv');
      const osAv = document.getElementById('kzOsAvatar');
      if (apName) apName.textContent = nm;
      if (apMail) apMail.textContent = email + ' · ' + roleLbl;
      if (apAv) apAv.textContent = initial;
      if (osAv) osAv.textContent = initial;
    }
    updateTopbarPill();
  };

  const updateTopbarPill = () => {
    const pill = document.getElementById('kzWsTopPill');
    if (!pill) return;
    const wsName = wsState.active?.name || 'My Workspace';
    const isAdmin = wsState.role === 'admin';
    pill.innerHTML =
      SVG.layers +
      '<span class="kz-ws-pill-name">' + esc(wsName) + '</span>' +
      '<span class="kz-ws-role ' + (isAdmin ? 'admin' : 'seller') + '">' + (isAdmin ? 'ADMIN' : 'SELLER') + '</span>' +
      SVG.chev;
    pill.title = wsName + ' (' + (isAdmin ? 'Admin' : 'Seller') + ') — Click to switch or create workspace';
  };

  const mountTopbarPill = () => {
    const tr = document.querySelector('#kzOsTopbar .kz-os-tr') || document.querySelector('#kzOsTopbar');
    if (!tr || document.getElementById('kzWsTopPill')) return;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'kzWsTopPill';
    btn.className = 'kz-ws-pill';
    btn.onclick = () => openModal();
    tr.insertBefore(btn, tr.firstChild);
    updateTopbarPill();
  };

  const renderModal = () => {
    const body = document.getElementById('kzWsBody');
    if (!body) return;
    const isAdmin = wsState.role === 'admin';
    const email = wsState.user?.email || '';
    const items = wsState.workspaces.map((w) => {
      const act = wsState.active && wsState.active.id === w.id;
      const canDel = wsState.workspaces.length > 1;
      return `
        <div class="kz-ws-item ${act ? 'active' : ''}" data-wsid="${esc(w.id)}">
          <div class="kz-ws-item-meta">
            <strong>${esc(w.name)} ${act ? '<span style="color:#10b981;font-size:11.5px">● Active</span>' : ''}</strong>
            <small>${esc(w.business_type || 'Retail & Wholesale')} · ${esc(w.currency || 'BDT')}</small>
          </div>
          <div class="kz-ws-actions">
            ${canDel ? `<button type="button" class="kz-ws-iconbtn" data-wsdel="${esc(w.id)}" title="Delete workspace">${SVG.trash}</button>` : ''}
          </div>
        </div>`;
    }).join('') || '<div class="kz-ws-note">Loading your workspaces…</div>';

    body.innerHTML = `
      <div class="kz-ws-acct">
        <div><strong>${esc(email || 'Signed in')}</strong><div style="font-size:11.5px;color:#64748b">Isolated personal ERP account · ${wsState.workspaces.length} workspace(s)</div></div>
        <span class="kz-ws-role ${isAdmin ? 'admin' : 'seller'}">${isAdmin ? 'ADMIN' : 'SELLER'}</span>
      </div>
      <div class="kz-ws-list">${items}</div>
      <form class="kz-ws-form" id="kzWsCreateForm">
        <strong style="font-size:13px">Create New Separate Workspace</strong>
        <input class="kz-ws-in" name="name" required maxlength="72" placeholder="Workspace Name (e.g. Dhaka Wholesale Branch)">
        <div class="kz-ws-form-row">
          <select class="kz-ws-sel" name="business_type">
            <option value="Retail & Wholesale">Retail &amp; Wholesale</option>
            <option value="B2B Wholesale">B2B Wholesale</option>
            <option value="Garments & Fashion">Garments &amp; Fashion</option>
            <option value="Electronics & Mobile">Electronics &amp; Mobile</option>
            <option value="Super Shop & Grocery">Super Shop &amp; Grocery</option>
            <option value="Pharmacy & Health">Pharmacy &amp; Health</option>
            <option value="Restaurant & Cafe">Restaurant &amp; Cafe</option>
            <option value="Custom Business">Custom Business</option>
          </select>
          <select class="kz-ws-sel" name="currency">
            <option value="BDT">BDT (৳)</option>
            <option value="USD">USD ($)</option>
            <option value="CNY">CNY (¥)</option>
            <option value="EUR">EUR (€)</option>
            <option value="GBP">GBP (£)</option>
            <option value="INR">INR (₹)</option>
          </select>
        </div>
        <button type="submit" class="kz-ws-btn" id="kzWsCreateBtn">${SVG.plus}<span>Create &amp; Switch Workspace</span></button>
        <div id="kzWsMsg" class="kz-ws-note">Every workspace has completely separate POS, Sales, Inventory, HRM, Customers &amp; Settings synced to your private account.</div>
      </form>`;

    body.querySelectorAll('.kz-ws-item').forEach((el) => {
      el.addEventListener('click', async (ev) => {
        if (ev.target.closest('[data-wsdel]')) return;
        const id = el.dataset.wsid;
        if (!id || id === wsState.active?.id) return closeModal();
        await switchWorkspace(id);
      });
    });

    body.querySelectorAll('[data-wsdel]').forEach((btn) => {
      btn.addEventListener('click', async (ev) => {
        ev.stopPropagation();
        const id = btn.dataset.wsdel;
        if (!id || wsState.workspaces.length <= 1) return;
        if (!confirm('Delete this workspace and all its saved data?')) return;
        const { error } = await sb.from('erp_workspaces').delete().eq('id', id).eq('owner_id', wsState.user.id);
        if (!error) {
          wsState.workspaces = wsState.workspaces.filter((w) => w.id !== id);
          if (wsState.active?.id === id && wsState.workspaces[0]) {
            await switchWorkspace(wsState.workspaces[0].id);
          } else {
            renderModal();
          }
        }
      });
    });

    document.getElementById('kzWsCreateForm')?.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      if (!wsState.user) return;
      const fd = new FormData(ev.target);
      const name = String(fd.get('name') || '').trim();
      const business_type = String(fd.get('business_type') || 'Retail & Wholesale');
      const currency = String(fd.get('currency') || 'BDT');
      if (!name) return;
      const btn = document.getElementById('kzWsCreateBtn');
      const msg = document.getElementById('kzWsMsg');
      btn.disabled = true;
      btn.textContent = 'Creating workspace…';
      try {
        const initMods = wsState.role === 'admin' ? MARKET_CATALOG.map((m) => m.id) : CORE_MODS;
        const { data, error } = await sb
          .from('erp_workspaces')
          .insert({ owner_id: wsState.user.id, name, business_type, currency, is_default: false, installed_modules: initMods })
          .select()
          .single();
        if (error) throw error;
        wsState.workspaces.push(data);
        await switchWorkspace(data.id);
      } catch (err) {
        btn.disabled = false;
        btn.innerHTML = SVG.plus + '<span>Create &amp; Switch Workspace</span>';
        if (msg) msg.textContent = 'Could not create workspace: ' + (err?.message || 'Try again');
      }
    });
  };

  const switchWorkspace = async (wsId) => {
    if (!wsState.user || !wsId) return;
    raw.setCtx(wsState.user.id, wsId);
    const target = wsState.workspaces.find((w) => w.id === wsId) || wsState.active;
    if (target && Array.isArray(target.installed_modules) && target.installed_modules.length) {
      raw.set('kzws::' + wsState.user.id + '::' + wsId + '::klynzo-erp-installed-apps-v2', JSON.stringify(target.installed_modules));
    }
    await hydrateWorkspaceFromCloud(wsState.user.id, wsId);
    location.reload();
  };

  const ensureModalDom = () => {
    if (document.getElementById('kzWsBackdrop')) return;
    const bd = document.createElement('div');
    bd.id = 'kzWsBackdrop';
    bd.className = 'kz-ws-backdrop';
    bd.innerHTML = `
      <div class="kz-ws-modal" role="dialog" aria-modal="true" aria-label="Klynzo ERP Workspaces">
        <div class="kz-ws-head">
          <h3>${SVG.layers}<span>Your ERP Workspaces</span></h3>
          <button type="button" class="kz-ws-close" id="kzWsClose" aria-label="Close">${SVG.x}</button>
        </div>
        <div class="kz-ws-body" id="kzWsBody"></div>
      </div>`;
    document.body.appendChild(bd);
    document.getElementById('kzWsClose').onclick = closeModal;
    bd.addEventListener('click', (e) => { if (e.target === bd) closeModal(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
  };

  const openModal = () => { ensureModalDom(); renderModal(); document.getElementById('kzWsBackdrop')?.classList.add('open'); };
  const closeModal = () => document.getElementById('kzWsBackdrop')?.classList.remove('open');

  const CORE_MODS = ['dashboard', 'market', 'products', 'profile', 'settings'];
  const MARKET_CATALOG = [
    { id: 'dashboard',  name: 'Dashboard',           cat: 'Core',         price: 0,    core: true,  desc: 'Live KPIs, daily revenue & workspace overview' },
    { id: 'products',   name: 'Products & B2B Sync', cat: 'Core',         price: 0,    core: true,  desc: 'Browse Admin catalog & publish your products live to B2B Market' },
    { id: 'market',     name: 'App Market',          cat: 'Core',         price: 0,    core: true,  desc: 'Buy and activate ERP modules for this workspace' },
    { id: 'profile',    name: 'Workspace Profile',   cat: 'Core',         price: 0,    core: true,  desc: 'Account, business identity & connected hardware' },
    { id: 'settings',   name: 'Settings & Hardware', cat: 'Core',         price: 0,    core: true,  desc: 'Appearance, POS printers, barcode & fingerprint devices' },
    { id: 'sales',      name: 'Sales & POS Terminal',cat: 'Operations',   price: 490,  core: false, desc: 'POS billing, barcode scanner, thermal receipts & sales analytics' },
    { id: 'orders',     name: 'Orders Management',   cat: 'Operations',   price: 390,  core: false, desc: 'Track, confirm, ship & deliver customer and B2B orders' },
    { id: 'purchase',   name: 'Purchase & Suppliers',cat: 'Operations',   price: 390,  core: false, desc: 'Purchase orders, supplier ledger & restock bills' },
    { id: 'store',      name: 'Inventory & Stores',  cat: 'Operations',   price: 490,  core: false, desc: 'Multi-branch warehouse stock, transfers & low-stock alerts' },
    { id: 'accounting', name: 'Accounting & Ledger', cat: 'Finance',      price: 590,  core: false, desc: 'Income, expense, cashbook, P&L & financial reports' },
    { id: 'hrm',        name: 'HRM & Payroll',       cat: 'Productivity', price: 590,  core: false, desc: 'Employees, biometric attendance, shifts, leave & payroll' },
    { id: 'customers',  name: 'CRM & Customers',     cat: 'Operations',   price: 350,  core: false, desc: 'Customer profiles, due balance, pipeline & follow-ups' },
    { id: 'shipment',   name: 'Shipment & Courier',  cat: 'Operations',   price: 290,  core: false, desc: 'Steadfast/courier dispatch, waybills & delivery tracking' },
    { id: 'b2b',        name: 'B2B Wholesale Sync',  cat: 'Platform',     price: 690,  core: false, desc: 'Wholesale tiers, RFQ quotes & B2B storefront controls' },
    { id: 'marketing',  name: 'Marketing & Promos',  cat: 'Operations',   price: 290,  core: false, desc: 'Coupons, flash deals & SMS/WhatsApp campaigns' },
    { id: 'ai',         name: 'Klynzo AI Copilot',   cat: 'Platform',     price: 490,  core: false, desc: 'Bangla/English Voice AI assistant & smart business insights' },
    { id: 'tasks',      name: 'Work & Tasks Kanban', cat: 'Productivity', price: 250,  core: false, desc: 'Team tasks, boards, deadlines & daily checklists' },
    { id: 'chat',       name: 'Team Chat',           cat: 'Platform',     price: 190,  core: false, desc: 'Internal staff messaging & branch coordination' },
    { id: 'support',    name: 'Support Desk',        cat: 'Platform',     price: 250,  core: false, desc: 'Customer tickets, returns & SLA tracking' },
    { id: 'excel',      name: 'Excel & Sheets',      cat: 'Productivity', price: 190,  core: false, desc: 'Spreadsheet editor & .xlsx report exports' },
    { id: 'calculator', name: 'Business Calculator', cat: 'Productivity', price: 0,    core: false, desc: 'Fast margin, tax & wholesale calculator' },
    { id: 'notes',      name: 'Quick Notes',         cat: 'Productivity', price: 0,    core: false, desc: 'Workspace memos & pinned reminders' },
  ];

  const readLocalMods = () => {
    try {
      const x = JSON.parse(localStorage.getItem('klynzo-erp-installed-apps-v2') || 'null');
      return Array.isArray(x) ? x : null;
    } catch (e) { return null; }
  };

  const getActiveInstalledSet = () => {
    const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
    if (isAdmin) return new Set(MARKET_CATALOG.map((m) => m.id).concat(['admin']));
    const wsMods = Array.isArray(wsState.active?.installed_modules) && wsState.active.installed_modules.length
      ? wsState.active.installed_modules
      : null;
    const localMods = readLocalMods();
    const base = wsMods || localMods || CORE_MODS;
    return new Set([...CORE_MODS, ...base]);
  };

  const applyWorkspaceModules = () => {
    const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
    const allowed = getActiveInstalledSet();
    document.querySelectorAll('[data-openapp],[data-tpopen],[data-app],[data-mod]').forEach((el) => {
      const id = el.dataset.openapp || el.dataset.tpopen || el.dataset.app || el.dataset.mod;
      if (!id) return;
      if (id === 'admin') {
        el.style.display = isAdmin ? '' : 'none';
        return;
      }
      if (!isAdmin && MARKET_CATALOG.some((m) => m.id === id)) {
        el.style.display = allowed.has(id) ? '' : 'none';
      } else if (isAdmin) {
        el.style.display = '';
      }
    });
  };

  const saveWorkspaceModules = async (nextMods) => {
    const clean = Array.from(new Set([...CORE_MODS, ...(Array.isArray(nextMods) ? nextMods : [])]));
    if (!wsState.active) {
      wsState.active = { id: null, name: 'My Workspace', installed_modules: clean };
    } else {
      wsState.active.installed_modules = clean;
    }
    try { localStorage.setItem('klynzo-erp-installed-apps-v2', JSON.stringify(clean)); } catch (e) {}
    applyWorkspaceModules();
    window.dispatchEvent(new Event('klynzo-apps-updated'));
    setTimeout(applyWorkspaceModules, 60);
    if (wsState.user && wsState.active?.id) {
      try {
        await sb.from('erp_workspaces')
          .update({ installed_modules: clean, updated_at: new Date().toISOString() })
          .eq('id', wsState.active.id)
          .eq('owner_id', wsState.user.id);
      } catch (e) {}
    }
    return clean;
  };

  // Keep Profile -> Installed Modules (+ Install) in sync with workspace installed_modules
  document.addEventListener('click', (e) => {
    const pfBtn = e.target.closest('[data-pfinst]');
    if (!pfBtn) return;
    const modId = String(pfBtn.dataset.pfinst || '').trim();
    if (!modId) return;
    const s = getActiveInstalledSet();
    s.add(modId);
    saveWorkspaceModules([...s]);
  }, true);

  // Full-screen mandatory Workspace Creation Onboarding for brand-new accounts (0 workspaces)
  const showOnboardingOverlay = () => {
    if (document.getElementById('kzWsOnboardOverlay')) return;
    const ov = document.createElement('div');
    ov.id = 'kzWsOnboardOverlay';
    ov.className = 'kz-ws-backdrop open';
    ov.style.zIndex = '10080';
    const email = wsState.user?.email || '';
    const suggested = (wsState.user?.user_metadata?.full_name || email.split('@')[0] || 'My') + ' Store';
    ov.innerHTML = `
      <div class="kz-ws-modal" role="dialog" aria-modal="true" aria-label="Create Your First ERP Workspace">
        <div class="kz-ws-head">
          <h3>${SVG.layers}<span>Create Your First ERP Workspace</span></h3>
          <span class="kz-ws-role ${wsState.role === 'admin' ? 'admin' : 'seller'}">${wsState.role === 'admin' ? 'ADMIN' : 'SELLER'}</span>
        </div>
        <div class="kz-ws-body">
          <div class="kz-ws-acct">
            <div><strong>Welcome, ${esc(email)}</strong><div style="font-size:11.5px;color:#64748b">Create your private workspace to start. You can buy modules from App Market &amp; add your own business products (and optionally publish to B2B)!</div></div>
          </div>
          <form class="kz-ws-form" id="kzWsOnboardForm">
            <label style="font-size:12px;font-weight:750">Workspace / Business Name</label>
            <input class="kz-ws-in" name="name" required maxlength="72" value="${esc(suggested)}" placeholder="e.g. Rahim Wholesale BD">
            <div class="kz-ws-form-row">
              <div>
                <label style="font-size:11.5px;font-weight:700;display:block;margin-bottom:4px">Business Type</label>
                <select class="kz-ws-sel" name="business_type">
                  <option value="Retail & Wholesale">Retail &amp; Wholesale</option>
                  <option value="B2B Wholesale">B2B Wholesale</option>
                  <option value="Garments & Fashion">Garments &amp; Fashion</option>
                  <option value="Electronics & Mobile">Electronics &amp; Mobile</option>
                  <option value="Super Shop & Grocery">Super Shop &amp; Grocery</option>
                  <option value="Pharmacy & Health">Pharmacy &amp; Health</option>
                  <option value="Restaurant & Cafe">Restaurant &amp; Cafe</option>
                  <option value="Custom Business">Custom Business</option>
                </select>
              </div>
              <div>
                <label style="font-size:11.5px;font-weight:700;display:block;margin-bottom:4px">Currency</label>
                <select class="kz-ws-sel" name="currency">
                  <option value="BDT">BDT (৳)</option>
                  <option value="USD">USD ($)</option>
                  <option value="CNY">CNY (¥)</option>
                  <option value="EUR">EUR (€)</option>
                  <option value="GBP">GBP (£)</option>
                  <option value="INR">INR (₹)</option>
                </select>
              </div>
            </div>
            <button type="submit" class="kz-ws-btn" id="kzWsOnboardBtn">${SVG.plus}<span>Create Workspace &amp; Enter ERP</span></button>
            <div id="kzWsOnboardMsg" class="kz-ws-note">Starts clean with Core Modules (Dashboard, Products, App Market, Profile, Settings) &amp; 0 products. Install more modules anytime from App Market!</div>
          </form>
        </div>
      </div>`;
    document.body.appendChild(ov);
    document.getElementById('kzWsOnboardForm')?.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      if (!wsState.user) return;
      const fd = new FormData(ev.target);
      const name = String(fd.get('name') || '').trim();
      const business_type = String(fd.get('business_type') || 'Retail & Wholesale');
      const currency = String(fd.get('currency') || 'BDT');
      if (!name) return;
      const btn = document.getElementById('kzWsOnboardBtn');
      const msg = document.getElementById('kzWsOnboardMsg');
      btn.disabled = true;
      btn.textContent = 'Creating your workspace…';
      try {
        const initMods = wsState.role === 'admin' ? MARKET_CATALOG.map((m) => m.id) : CORE_MODS;
        const { data, error } = await sb
          .from('erp_workspaces')
          .insert({
            owner_id: wsState.user.id,
            name,
            business_type,
            currency,
            is_default: true,
            installed_modules: initMods,
          })
          .select()
          .single();
        if (error) throw error;
        wsState.workspaces = [data];
        wsState.active = data;
        ov.remove();
        await switchWorkspace(data.id);
      } catch (err) {
        btn.disabled = false;
        btn.innerHTML = SVG.plus + '<span>Create Workspace &amp; Enter ERP</span>';
        if (msg) msg.textContent = 'Error: ' + (err?.message || 'Could not create workspace');
      }
    });
  };

  // Upgrade App Market & Products modules inside window.KlynzoEnt
  const upgradeEnterpriseModules = () => {
    const E = window.KlynzoEnt;
    if (!E || typeof E.register !== 'function' || window.__kzWsModsRegistered) return;
    window.__kzWsModsRegistered = true;

    // 1. Upgraded App Market (Buy & Install Modules per Workspace — instant + cloud saved)
    let mkCat = 'All', mkQ = '', mkMsg = '';
    E.register('market', {
      title: 'App Market',
      items: [
        ['browse',    'Buy Modules',       SVG.layers],
        ['installed', 'Installed Modules', SVG.plus],
      ],
      render(sub, main) {
        const inst = getActiveInstalledSet();
        const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
        const list = MARKET_CATALOG.filter((m) => {
          const okSub = sub === 'installed' ? inst.has(m.id) : (mkCat === 'All' || m.cat === mkCat);
          const okQ = !mkQ || m.name.toLowerCase().includes(mkQ.toLowerCase()) || m.desc.toLowerCase().includes(mkQ.toLowerCase());
          return okSub && okQ;
        });
        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>' + (sub === 'installed' ? 'Installed Workspace Modules' : 'Klynzo ERP Module Market') + '</h2>' +
            '<span>Workspace: <b>' + esc(wsState.active?.name || 'My Workspace') + '</b> · ' + inst.size + ' of ' + MARKET_CATALOG.length + ' active</span></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap;min-width:0;max-width:100%">' +
              '<input id="kzMkSearch" type="search" value="' + esc(mkQ) + '" placeholder="Search modules…" style="height:34px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px;max-width:100%">' +
              (sub === 'browse' ? '<div class="kz-e-seg">' + ['All','Core','Operations','Finance','Productivity','Platform'].map((c) => '<button type="button" class="' + (mkCat === c ? 'active' : '') + '" data-mkcat="' + c + '">' + c + '</button>').join('') + '</div>' : '') +
            '</div></div>' +
          (mkMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:#10b981;color:#047857;font-size:12.5px;font-weight:750;margin-bottom:10px">✓ ' + esc(mkMsg) + '</div>' : '') +
          '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(255px,1fr));gap:12px">' +
            list.map((m) => {
              const on = inst.has(m.id);
              const priceLbl = m.core ? 'CORE · INCLUDED' : (m.price > 0 ? '৳' + m.price + '/mo' : 'FREE');
              return '<div class="kz-e-card" style="display:flex;flex-direction:column;justify-content:space-between;gap:10px">' +
                '<div><div class="kz-e-hd" style="margin-bottom:4px"><b style="font-size:14.5px">' + esc(m.name) + '</b><span class="kz-e-pill ' + (on ? 'ok' : '') + '">' + esc(m.cat) + '</span></div>' +
                '<div style="font-size:12px;color:#64748b;line-height:1.45">' + esc(m.desc) + '</div></div>' +
                '<div class="kz-e-hd" style="margin-top:4px"><span style="font-size:12px;font-weight:800;color:' + (m.price > 0 && !m.core ? '#ea580c' : '#059669') + '">' + priceLbl + '</span>' +
                  '<div style="display:flex;gap:6px">' +
                    (on ? '<button type="button" class="kz-e-btn pri" style="height:29px;font-size:11.5px" data-mkopen="' + m.id + '">Open</button>' : '') +
                    (!m.core && !isAdmin
                      ? '<button type="button" class="kz-e-btn ' + (on ? 'del' : 'ok') + '" style="height:29px;font-size:11.5px" data-mkbuy="' + m.id + '">' + (on ? 'Remove' : (m.price > 0 ? 'Buy & Install' : 'Install Free')) + '</button>'
                      : '') +
                  '</div></div></div>';
            }).join('') +
          '</div>';
      },
      onClick(e) {
        const c = e.target.closest('[data-mkcat]'); if (c) { mkCat = c.dataset.mkcat; E.rerender(); return true; }
        const o = e.target.closest('[data-mkopen]'); if (o) { E.open(o.dataset.mkopen); return true; }
        const b = e.target.closest('[data-mkbuy]');
        if (b) {
          const id = b.dataset.mkbuy;
          const mod = MARKET_CATALOG.find((x) => x.id === id);
          const s = getActiveInstalledSet();
          if (s.has(id)) {
            s.delete(id);
            mkMsg = (mod?.name || id) + ' removed from ' + (wsState.active?.name || 'workspace') + '.';
          } else {
            s.add(id);
            mkMsg = (mod?.name || id) + ' installed & unlocked in ' + (wsState.active?.name || 'workspace') + '! Click Open or check Touchpad.';
          }
          saveWorkspaceModules([...s]).then(() => {
            applyWorkspaceModules();
            E.rerender();
          });
          E.rerender();
          return true;
        }
      },
      onInput(e) {
        if (e.target.id === 'kzMkSearch') {
          mkQ = e.target.value;
          E.rerender();
          setTimeout(() => { const el = document.getElementById('kzMkSearch'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0);
          return true;
        }
      },
    });

    // 2. Isolated Workspace Products Studio
    //    - Seller sees ONLY their own workspace's products (0 Admin products, clean empty slate!)
    //    - Seller can optionally publish any product live to Klynzo B2B Market (active = true) or keep ERP-only (active = false)
    //    - Admin sees all global catalog products
    let prFilter = 'all', prQ = '', prCache = [], prLoaded = false, prLoading = false, prLoadedKey = '', prMsg = '', prBusy = false;
    window.__kzWsProducts = [];

    const loadLiveProducts = async (force = false) => {
      const uid = wsState.user?.id || '';
      const wsId = wsState.active?.id || '';
      const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
      const key = (isAdmin ? 'admin' : uid + ':' + wsId);
      if (prLoading && !force) return prCache;
      if (prLoaded && prLoadedKey === key && !force) return prCache;
      prLoading = true;
      try {
        if (!isAdmin && !uid) {
          prCache = [];
          window.__kzWsProducts = [];
          return prCache;
        }
        let q = sb
          .from('products')
          .select('id,name,category,price,original_price,stock,moq,image_url,description,seller_id,workspace_id,supplier_name,active,created_at')
          .order('created_at', { ascending: false })
          .limit(150);
        if (!isAdmin) {
          q = q.eq('seller_id', uid);
        }
        const { data, error } = await q;
        if (!error && Array.isArray(data)) {
          prCache = isAdmin
            ? data
            : data.filter((p) => !wsId || !p.workspace_id || p.workspace_id === wsId);
          window.__kzWsProducts = prCache;
        }
      } catch (e) {
      } finally {
        prLoading = false;
        prLoaded = true;
        prLoadedKey = key;
      }
      return prCache;
    };

    E.register('products', {
      title: 'My Products',
      items: [
        ['catalog', 'Workspace Products', SVG.layers],
        ['add_b2b', '+ Add Product',      SVG.plus],
      ],
      render(sub, main) {
        const uid = wsState.user?.id || '';
        const wsId = wsState.active?.id || '';
        const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
        const expectedKey = isAdmin ? 'admin' : (uid + ':' + wsId);
        if ((!prLoaded || prLoadedKey !== expectedKey) && !prLoading) {
          loadLiveProducts(false).then(() => E.rerender());
        }
        if (sub === 'add_b2b') {
          const wsName = wsState.active?.name || 'My Business';
          main.innerHTML =
            '<div class="kz-e-hd"><div class="kz-e-title"><h2>+ Add Product to ' + esc(wsName) + '</h2>' +
              '<span>Manage in your ERP inventory &amp; POS — and optionally publish live to <code>b2b.klynzo.pages.dev</code></span></div>' +
              '<button type="button" class="kz-e-btn" data-prsub="catalog">← Back to Products</button></div>' +
            (prMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:#10b981;color:#047857;font-size:12.5px;font-weight:750;margin-bottom:10px">' + prMsg + '</div>' : '') +
            '<form id="kzAddB2bProdForm" class="kz-e-card" style="display:grid;gap:12px;max-width:720px">' +
              '<div class="kz-ws-form-row">' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Product Name *</label><input class="kz-ws-in" name="name" required placeholder="e.g. Cotton Polo T-Shirt (Wholesale Pack)"></div>' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Category *</label>' +
                  '<select class="kz-ws-sel" name="category">' +
                    ['Electronics','Fashion','Women Fashion','Drones','Beauty','Home & Living','Bags & Travel','Accessories','Groceries','Industrial','General'].map((c) => '<option value="' + c + '">' + c + '</option>').join('') +
                  '</select></div>' +
              '</div>' +
              '<div class="kz-ws-form-row">' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Price (BDT ৳) *</label><input class="kz-ws-in" name="price" type="number" min="1" step="1" required placeholder="850"></div>' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Original / MRP Price (BDT ৳)</label><input class="kz-ws-in" name="original_price" type="number" min="0" step="1" placeholder="1100"></div>' +
              '</div>' +
              '<div class="kz-ws-form-row">' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">MOQ (Min Order Qty)</label><input class="kz-ws-in" name="moq" type="number" min="1" value="5"></div>' +
                '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Stock Quantity *</label><input class="kz-ws-in" name="stock" type="number" min="0" value="50" required></div>' +
              '</div>' +
              '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Product Image URL (HTTPS, optional)</label><input class="kz-ws-in" name="image_url" type="url" placeholder="https://images.unsplash.com/..."></div>' +
              '<div><label style="font-size:11.5px;font-weight:750;display:block;margin-bottom:4px">Description</label><textarea class="kz-ws-in" name="description" style="height:72px;padding:8px 10px;resize:vertical" placeholder="Specs, packaging, warranty &amp; wholesale details…"></textarea></div>' +
              '<label style="display:flex;align-items:center;gap:9px;padding:10px 12px;border-radius:11px;border:1px solid rgba(16,185,129,.35);background:rgba(16,185,129,.07);cursor:pointer;font-size:12.5px;font-weight:750">' +
                '<input type="checkbox" name="publish_b2b" checked style="width:17px;height:17px;accent-color:#10b981">' +
                '<span>Also publish this product LIVE on Klynzo B2B Market (b2b.klynzo.pages.dev)</span>' +
              '</label>' +
              '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">' +
                '<button type="submit" class="kz-ws-btn" id="kzAddB2bSubmit" ' + (prBusy ? 'disabled' : '') + '>' + SVG.plus + '<span>' + (prBusy ? 'Saving Product…' : 'Save Product') + '</span></button>' +
                '<a href="https://b2b.klynzo.pages.dev/#/sourcing" target="_blank" rel="noopener" style="font-size:12.5px;font-weight:750;color:#ea580c;text-decoration:none">Open Live B2B Market ↗</a>' +
              '</div>' +
            '</form>';
          document.getElementById('kzAddB2bProdForm')?.addEventListener('submit', async (ev) => {
            ev.preventDefault();
            if (!wsState.user || prBusy) return;
            prBusy = true;
            const fd = new FormData(ev.target);
            const price = Math.max(1, Number(fd.get('price') || 0));
            const orig = Math.max(price, Number(fd.get('original_price') || 0));
            const pubB2b = fd.get('publish_b2b') === 'on';
            const row = {
              name: String(fd.get('name') || '').trim(),
              category: String(fd.get('category') || 'General'),
              price,
              original_price: orig,
              moq: Math.max(1, parseInt(fd.get('moq') || '5', 10) || 5),
              stock: Math.max(0, parseInt(fd.get('stock') || '50', 10) || 0),
              image_url: String(fd.get('image_url') || '').trim() || null,
              description: String(fd.get('description') || '').trim() || null,
              seller_id: wsState.user.id,
              workspace_id: wsState.active?.id || null,
              supplier_name: wsState.active?.name || 'Klynzo Verified Seller',
              active: pubB2b,
              verified_supplier: true,
              rating: 4.8,
              lead_time: '24–48h Dispatch',
            };
            try {
              const { data, error } = await sb.from('products').insert(row).select().single();
              if (error) throw error;
              prCache.unshift(data);
              window.__kzWsProducts = prCache;
              prMsg = pubB2b
                ? '✓ "' + esc(data.name) + '" added to your ERP workspace & published LIVE on B2B Market!'
                : '✓ "' + esc(data.name) + '" added to your private ERP workspace (ERP Only).';
              prBusy = false;
              E.rerender();
            } catch (err) {
              prMsg = 'Error: ' + esc(err?.message || 'Could not save product');
              prBusy = false;
              E.rerender();
            }
          });
          return;
        }

        const b2bLiveCount = prCache.filter((p) => p.active).length;
        const erpOnlyCount = prCache.filter((p) => !p.active).length;
        const list = prCache.filter((p) => {
          if (prFilter === 'b2b' && !p.active) return false;
          if (prFilter === 'erp' && p.active) return false;
          if (prQ && !String(p.name || '').toLowerCase().includes(prQ.toLowerCase()) && !String(p.category || '').toLowerCase().includes(prQ.toLowerCase())) return false;
          return true;
        }).slice(0, 60);

        const emptyHtml =
          '<div class="kz-e-card" style="padding:36px 20px;text-align:center;display:grid;gap:10px;justify-items:center">' +
            '<div style="width:48px;height:48px;border-radius:14px;background:rgba(249,115,22,.12);color:#ea580c;display:grid;place-items:center">' + SVG.layers + '</div>' +
            '<h3 style="margin:0;font-size:16.5px;font-weight:800">No products in ' + esc(wsState.active?.name || 'this workspace') + ' yet</h3>' +
            '<p style="margin:0;max-width:440px;font-size:13px;color:#64748b">Your ERP workspace is completely private &amp; clean. Add your own business products for POS/Inventory — and choose whether to publish them live on Klynzo B2B Market.</p>' +
            '<button type="button" class="kz-ws-btn" data-prsub="add_b2b">' + SVG.plus + '<span>Add Your First Product</span></button>' +
          '</div>';

        main.innerHTML =
          '<div class="kz-e-hd"><div class="kz-e-title"><h2>' + (isAdmin ? 'All Platform Products (Admin)' : esc(wsState.active?.name || 'My Workspace') + ' — Products') + '</h2>' +
            '<span>' + prCache.length + ' products · ' + b2bLiveCount + ' Live on B2B · ' + erpOnlyCount + ' ERP Only</span></div>' +
            '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
              '<button type="button" class="kz-e-btn" id="kzPrRefresh">↻ Refresh</button>' +
              '<button type="button" class="kz-e-btn pri" data-prsub="add_b2b">+ Add Product</button>' +
            '</div></div>' +
          (prMsg ? '<div class="kz-e-card" style="padding:10px 14px;border-color:#10b981;color:#047857;font-size:12.5px;font-weight:750;margin-bottom:10px">' + prMsg + '</div>' : '') +
          (prCache.length === 0 ? emptyHtml : (
            '<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:12px">' +
              '<input id="kzPrSearch" type="search" value="' + esc(prQ) + '" placeholder="Search your products…" style="height:34px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;font-size:12.5px;min-width:200px">' +
              '<div class="kz-e-seg">' +
                '<button type="button" class="' + (prFilter === 'all' ? 'active' : '') + '" data-prflt="all">All (' + prCache.length + ')</button>' +
                '<button type="button" class="' + (prFilter === 'b2b' ? 'active' : '') + '" data-prflt="b2b">Live on B2B (' + b2bLiveCount + ')</button>' +
                '<button type="button" class="' + (prFilter === 'erp' ? 'active' : '') + '" data-prflt="erp">ERP Only (' + erpOnlyCount + ')</button>' +
              '</div>' +
            '</div>' +
            '<div class="kz-epos-grid">' +
              list.map((p) => {
                const badge = p.active
                  ? '<button type="button" data-prb2b="' + esc(p.id) + '" title="Click to set ERP Only" style="border:none;cursor:pointer;background:#10b981;color:#fff;font-size:10px;font-weight:800;padding:3px 7px;border-radius:999px">B2B LIVE ✓</button>'
                  : '<button type="button" data-prb2b="' + esc(p.id) + '" title="Click to publish to B2B Market" style="border:none;cursor:pointer;background:#64748b;color:#fff;font-size:10px;font-weight:800;padding:3px 7px;border-radius:999px">ERP ONLY · + B2B</button>';
                return '<div class="kz-epos-card">' +
                  '<div class="kz-epos-pic">' + (p.image_url ? '<img src="' + esc(p.image_url) + '" alt="" loading="lazy">' : '<div class="kz-epos-mono">' + esc(String(p.name || 'P').slice(0,2).toUpperCase()) + '</div>') +
                  '<span class="kz-epos-stk">' + Number(p.stock || 0) + ' pcs</span><span class="kz-epos-price">৳' + Number(p.price || 0).toLocaleString() + '</span></div>' +
                  '<div style="display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:6px">' + badge +
                    '<button type="button" class="kz-ws-iconbtn" data-prdel="' + esc(p.id) + '" title="Delete product">' + SVG.trash + '</button>' +
                  '</div>' +
                  '<div class="kz-epos-name" title="' + esc(p.name) + '">' + esc(p.name) + '</div>' +
                  '<div class="kz-epos-meta"><span>' + esc(p.category || 'General') + '</span><span>MOQ ' + Number(p.moq || 1) + '</span></div>' +
                '</div>';
              }).join('') +
            '</div>'
          ));
      },
      onClick(e) {
        const subBtn = e.target.closest('[data-prsub]'); if (subBtn) { prMsg = ''; E.open('products', subBtn.dataset.prsub); return true; }
        const flt = e.target.closest('[data-prflt]'); if (flt) { prFilter = flt.dataset.prflt; E.rerender(); return true; }
        if (e.target.closest('#kzPrRefresh')) { loadLiveProducts(true).then(() => E.rerender()); return true; }
        const tog = e.target.closest('[data-prb2b]');
        if (tog) {
          const pid = tog.dataset.prb2b;
          const item = prCache.find((x) => String(x.id) === String(pid));
          if (!item) return true;
          const nextActive = !item.active;
          sb.from('products').update({ active: nextActive }).eq('id', pid).then(({ error }) => {
            if (!error) {
              item.active = nextActive;
              prMsg = nextActive ? '✓ Product is now LIVE on B2B Market!' : '✓ Product switched to Private ERP Only.';
              E.rerender();
            }
          });
          return true;
        }
        const del = e.target.closest('[data-prdel]');
        if (del) {
          const pid = del.dataset.prdel;
          if (!confirm('Delete this product from your workspace?')) return true;
          sb.from('products').delete().eq('id', pid).then(({ error }) => {
            if (!error) {
              prCache = prCache.filter((x) => String(x.id) !== String(pid));
              window.__kzWsProducts = prCache;
              prMsg = '✓ Product deleted.';
              E.rerender();
            }
          });
          return true;
        }
      },
      onInput(e) {
        if (e.target.id === 'kzPrSearch') {
          prQ = e.target.value;
          E.rerender();
          setTimeout(() => { const el = document.getElementById('kzPrSearch'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); } }, 0);
          return true;
        }
      },
    });
  };

  const syncUserWorkspaces = async (session) => {
    if (!session?.user) {
      wsState.user = null;
      wsState.role = 'seller';
      wsState.workspaces = [];
      wsState.active = null;
      wsState.bootedUid = null;
      window.__kzWsProducts = [];
      raw.setCtx('anon', 'default');
      document.getElementById('kzWsOnboardOverlay')?.remove();
      enforceRoleUI();
      return;
    }

    const u = session.user;
    const role = (u.app_metadata?.role === 'admin') ? 'admin' : 'seller';
    wsState.user = u;
    wsState.role = role;
    enforceRoleUI();
    upgradeEnterpriseModules();

    if (wsState.bootedUid === u.id && wsState.workspaces.length) return;
    wsState.bootedUid = u.id;

    try {
      const { data, error } = await sb
        .from('erp_workspaces')
        .select('*')
        .eq('owner_id', u.id)
        .order('is_default', { ascending: false })
        .order('created_at', { ascending: true });
      if (error) return;
      if (!Array.isArray(data) || data.length === 0) {
        wsState.workspaces = [];
        wsState.active = null;
        showOnboardingOverlay();
        return;
      }
      document.getElementById('kzWsOnboardOverlay')?.remove();
      wsState.workspaces = data;
      const savedId = raw.get('kz-ws-active-' + u.id);
      const chosen = data.find((w) => w.id === savedId) || data.find((w) => w.is_default) || data[0];
      wsState.active = chosen;
      const prev = raw.getCtx();
      const needsContextSwitch = (prev.uid !== u.id || prev.wsId !== chosen.id);
      raw.setCtx(u.id, chosen.id);
      const syncedMods = Array.from(getActiveInstalledSet());
      try { localStorage.setItem('klynzo-erp-installed-apps-v2', JSON.stringify(syncedMods)); } catch (e) {}
      updateTopbarPill();
      applyWorkspaceModules();
      window.dispatchEvent(new Event('klynzo-apps-updated'));
      await hydrateWorkspaceFromCloud(u.id, chosen.id);
      if (needsContextSwitch && !sessionStorage.getItem('kz-ws-reloaded-' + chosen.id)) {
        sessionStorage.setItem('kz-ws-reloaded-' + chosen.id, '1');
        location.reload();
        return;
      }
    } catch (e) {}
  };

  window.KlynzoWorkspaces = {
    open: openModal,
    close: closeModal,
    switchTo: switchWorkspace,
    showOnboarding: showOnboardingOverlay,
    applyModules: applyWorkspaceModules,
    saveModules: saveWorkspaceModules,
    state: wsState,
  };

  sb.auth.onAuthStateChange((event, session) => {
    if (event === 'SIGNED_OUT') {
      syncUserWorkspaces(null);
    } else if (session?.user) {
      syncUserWorkspaces(session);
    }
  });
  sb.auth.getSession().then(({ data }) => {
    if (data?.session) syncUserWorkspaces(data.session);
  });

  const mo = new MutationObserver(() => {
    mountTopbarPill();
    upgradeEnterpriseModules();
    applyWorkspaceModules();
  });
  mo.observe(document.documentElement, { childList: true, subtree: true });
  setTimeout(() => { mountTopbarPill(); upgradeEnterpriseModules(); applyWorkspaceModules(); }, 250);
  setTimeout(() => { mountTopbarPill(); upgradeEnterpriseModules(); applyWorkspaceModules(); }, 900);
  mountTopbarPill();
  upgradeEnterpriseModules();
  enforceRoleUI();
  applyWorkspaceModules();
})();
</script>
"""


def inject(path: Path) -> bool:
    if not path.exists():
        return False
    html = path.read_text(encoding="utf-8")
    changed = False
    if HEAD_MARKER not in html and "</head>" in html:
        # Insert early in <head> right after <head> so localStorage proxy wraps BEFORE any module script runs
        if "<head>" in html:
            html = html.replace("<head>", "<head>\n" + HEAD_BLOCK, 1)
        else:
            html = html.replace("</head>", HEAD_BLOCK + "\n</head>", 1)
        changed = True
    if BODY_MARKER not in html and "</body>" in html:
        html = html.replace("</body>", BODY_BLOCK + "\n</body>", 1)
        changed = True
    if changed:
        path.write_text(html, encoding="utf-8")
        print(f"[erp-workspaces] injected Multi-Workspace + Role Isolation into: {path}")
    return changed


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/erp_workspaces.py <seller.html> [...]")
    for arg in sys.argv[1:]:
        inject(Path(arg))


if __name__ == "__main__":
    main()
