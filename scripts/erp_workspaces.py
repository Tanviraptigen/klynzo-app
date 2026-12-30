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
  max-width:240px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
  transition:transform .15s ease,background .15s ease,border-color .15s ease;
}
.kz-ws-pill:hover{background:rgba(15,23,42,.78);border-color:rgba(249,115,22,.65);transform:translateY(-1px)}
.kz-ws-pill svg{width:14px;height:14px;flex:0 0 auto}
.kz-ws-pill-name{overflow:hidden;text-overflow:ellipsis;max-width:130px}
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
  font-size:13px;font-weight:750;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;
}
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
        const { data, error } = await sb
          .from('erp_workspaces')
          .insert({ owner_id: wsState.user.id, name, business_type, currency, is_default: false })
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

  const syncUserWorkspaces = async (session) => {
    if (!session?.user) {
      wsState.user = null;
      wsState.role = 'seller';
      wsState.workspaces = [];
      wsState.active = null;
      raw.setCtx('anon', 'default');
      enforceRoleUI();
      return;
    }

    const u = session.user;
    const role = (u.app_metadata?.role === 'admin') ? 'admin' : 'seller';
    wsState.user = u;
    wsState.role = role;
    enforceRoleUI();

    if (wsState.bootedUid === u.id && wsState.workspaces.length) return;
    wsState.bootedUid = u.id;

    try {
      const { data, error } = await sb.rpc('ensure_default_erp_workspace');
      if (error || !Array.isArray(data) || !data.length) return;
      wsState.workspaces = data;
      const savedId = raw.get('kz-ws-active-' + u.id);
      const chosen = data.find((w) => w.id === savedId) || data.find((w) => w.is_default) || data[0];
      wsState.active = chosen;
      const prev = raw.getCtx();
      const needsContextSwitch = (prev.uid !== u.id || prev.wsId !== chosen.id);
      raw.setCtx(u.id, chosen.id);
      updateTopbarPill();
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
    const isAdmin = (wsState.role === 'admin' || document.documentElement.dataset.kzRole === 'admin');
    if (!isAdmin) {
      document.querySelectorAll('[data-openapp="admin"],[data-tpopen="admin"],[data-app="admin"],[data-mod="admin"]').forEach((el) => {
        el.style.display = 'none';
      });
    }
  });
  mo.observe(document.documentElement, { childList: true, subtree: true });
  setTimeout(mountTopbarPill, 250);
  setTimeout(mountTopbarPill, 900);
  mountTopbarPill();
  enforceRoleUI();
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
