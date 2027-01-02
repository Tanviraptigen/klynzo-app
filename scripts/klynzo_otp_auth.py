#!/usr/bin/env python3
"""Unified Klynzo OTP Verification, Phone SMS OTP, Forgot Password & 18+ Age Verification System.

Injected idempotently into BOTH:
  - Klynzo ERP (seller.html / erp.html / erp.klynzo.pages.dev + Android/Desktop ERP)
  - Klynzo B2B Market (index.html / b2b.html / b2b.klynzo.pages.dev + Android/Desktop B2B)

Features:
  1. 18+ Age Verification during Account Creation (Date of Birth >= 18 exact calendar check + 18+ checkbox,
     enforced both client-side and server-side, saved to Supabase user_metadata & erp_profiles).
  2. Account Creation OTP Flow (Email OTP LIVE via Supabase Auth + Phone Number +880 SMS OTP ready via
     klynzo-otp Edge Function for BulkSMSBD / AlphaSMS / GreenWeb / SSL Wireless / Twilio).
  3. Forgot Password OTP Flow on Login screen & ERP Profile -> Account (Email OTP/Reset Link LIVE +
     Phone SMS OTP ready + automatic Set New Password modal on PASSWORD_RECOVERY redirect).
  4. Crisp 6-box auto-advancing OTP input (paste support, Backspace navigation, Bangla digit conversion,
     60s resend countdown, show/hide password toggle, pure SVG icons, dark & light themes).

Usage:
  python3 scripts/klynzo_otp_auth.py <file1.html> [file2.html ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

MARKER = 'id="klynzo-otp-auth-system"'

PAYLOAD = r"""
<style id="klynzo-otp-auth-style">
:root{
  --kz-otp-acc:#2563eb;
  --kz-otp-acc-soft:rgba(37,99,235,.10);
  --kz-otp-ok:#059669;
  --kz-otp-ok-bg:#ecfdf5;
  --kz-otp-warn:#b45309;
  --kz-otp-warn-bg:#fffbeb;
  --kz-otp-err:#dc2626;
  --kz-otp-err-bg:#fef2f2;
}
body:has(#af),html:has(#af){
  --kz-otp-acc:#00a859;
  --kz-otp-acc-soft:rgba(0,168,89,.10);
}
.kz-otp-forgot-row{
  display:flex;align-items:center;justify-content:flex-end;margin:-4px 0 4px;
}
.kz-otp-link{
  display:inline-flex;align-items:center;gap:5px;border:0;background:transparent;padding:4px 2px;
  color:var(--kz-otp-acc);font:700 12.5px/1.2 "Plus Jakarta Sans",Inter,system-ui,sans-serif;
  cursor:pointer;text-decoration:none;transition:opacity .15s;
}
.kz-otp-link:hover{text-decoration:underline;opacity:.88}
.kz-otp-link svg{width:14px;height:14px;flex:0 0 14px}

/* Sign-Up Extra Fields (Phone + 18+ Verification + OTP Channel) */
.kz-otp-su-wrap{
  display:grid;gap:11px;margin:2px 0 4px;
}
.kz-otp-su-wrap.hide{display:none!important}
.kz-otp-field{
  display:grid;gap:5px;font:650 12.5px/1.25 "Plus Jakarta Sans",Inter,system-ui,sans-serif;
  color:#334155;text-align:left;
}
.kz-otp-phone-row{
  display:flex;align-items:center;border:1.5px solid #cbd5e1;border-radius:11px;
  background:#fff;overflow:hidden;transition:border-color .15s,box-shadow .15s;
}
.kz-otp-phone-row:focus-within{
  border-color:var(--kz-otp-acc);box-shadow:0 0 0 3px var(--kz-otp-acc-soft);
}
.kz-otp-cc{
  display:inline-flex;align-items:center;gap:5px;padding:0 11px;height:42px;
  background:#f8fafc;border-right:1px solid #e2e8f0;color:#0f172a;
  font:750 12.5px/1 Inter,system-ui,sans-serif;white-space:nowrap;flex:0 0 auto;
}
.kz-otp-phone-row input{
  flex:1;min-width:0;height:42px;border:0!important;box-shadow:none!important;outline:none!important;
  padding:0 12px!important;background:transparent!important;color:#0f172a!important;
  font:600 14px/1.2 Inter,system-ui,sans-serif!important;
}

/* 18+ Verification Card */
.kz-age-box{
  padding:11px 12px;border-radius:12px;border:1.5px solid #dbeafe;
  background:linear-gradient(180deg,#f8fafc,#f1f5f9);display:grid;gap:9px;
}
body:has(#af) .kz-age-box{border-color:#d1fae5;background:#f8fafc}
.kz-age-head{
  display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;
}
.kz-age-badge{
  display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:999px;
  background:#0f172a;color:#fff;font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.04em;
}
.kz-age-badge.ok{background:#059669}
.kz-age-badge.bad{background:#dc2626}
.kz-age-badge svg{width:12px;height:12px;flex:0 0 12px}
.kz-age-dob{
  width:100%;height:40px;padding:0 11px;border-radius:10px;border:1.5px solid #cbd5e1;
  background:#fff;color:#0f172a;font:600 13.5px/1 Inter,system-ui,sans-serif;outline:none;
}
.kz-age-dob:focus{border-color:var(--kz-otp-acc);box-shadow:0 0 0 3px var(--kz-otp-acc-soft)}
.kz-age-chk{
  display:flex!important;align-items:flex-start;gap:8px;cursor:pointer;
  font:600 12px/1.4 "Plus Jakarta Sans",Inter,system-ui,sans-serif;color:#1e293b;
}
.kz-age-chk input[type="checkbox"]{
  width:16px!important;height:16px!important;margin-top:1px;accent-color:var(--kz-otp-acc);
  flex:0 0 16px;cursor:pointer;
}

/* OTP Channel Switcher (Email OTP Live / Phone SMS OTP) */
.kz-otp-chan{
  display:grid;grid-template-columns:1fr 1fr;gap:7px;
}
.kz-otp-cbtn{
  display:flex;flex-direction:column;align-items:flex-start;gap:3px;padding:9px 10px;
  border-radius:11px;border:1.5px solid #cbd5e1;background:#fff;color:#0f172a;
  cursor:pointer;text-align:left;transition:border-color .15s,background-color .15s,box-shadow .15s;
}
.kz-otp-cbtn.active{
  border-color:var(--kz-otp-acc);background:var(--kz-otp-acc-soft);
  box-shadow:0 0 0 2px var(--kz-otp-acc-soft);
}
.kz-otp-cbtn-top{
  display:flex;align-items:center;justify-content:space-between;width:100%;gap:4px;
  font:750 12px/1.1 Inter,system-ui,sans-serif;
}
.kz-otp-cbtn-top span:first-child{display:inline-flex;align-items:center;gap:5px}
.kz-otp-cbtn svg{width:14px;height:14px;flex:0 0 14px;color:var(--kz-otp-acc)}
.kz-otp-cbtn small{font:600 10.5px/1.2 Inter,system-ui,sans-serif;color:#64748b}
.kz-otp-tag{
  display:inline-flex;align-items:center;padding:2px 6px;border-radius:999px;white-space:nowrap;flex:0 0 auto;
  font:800 9.5px/1 Inter,system-ui,sans-serif;letter-spacing:.03em;text-transform:uppercase;
}
.kz-otp-tag.live{background:#dcfce7;color:#15803d}
.kz-otp-tag.ready{background:#fef3c7;color:#b45309}
.kz-otp-sms-note{
  padding:8px 10px;border-radius:10px;background:var(--kz-otp-warn-bg);
  border:1px solid #fde68a;color:#92400e;font:600 11.5px/1.4 Inter,system-ui,sans-serif;
  display:none;gap:6px;align-items:center;justify-content:space-between;flex-wrap:wrap;
}
.kz-otp-sms-note.show{display:flex}
.kz-otp-mini-btn{
  border:0;border-radius:8px;padding:5px 9px;background:#0f172a;color:#fff;
  font:750 11px/1 Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap;
}

/* Modal Overlay (OTP Verification + Forgot Password + Set New Password) */
#kzOtpBackdrop{
  position:fixed;inset:0;z-index:2147482500;background:rgba(2,6,23,.62);
  backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px);
  display:none;align-items:center;justify-content:center;padding:14px;
  font-family:"Plus Jakarta Sans",Inter,system-ui,-apple-system,sans-serif;
}
#kzOtpBackdrop.open{display:flex}
.kz-otp-modal{
  width:min(440px,100%);max-height:min(92dvh,680px);overflow-y:auto;
  background:#fff;color:#0f172a;border-radius:20px;border:1px solid #e2e8f0;
  box-shadow:0 28px 70px -20px rgba(2,6,23,.45);padding:20px;display:grid;gap:14px;
  animation:kzOtpPop .18s cubic-bezier(.22,1,.36,1);
}
@keyframes kzOtpPop{from{opacity:0;transform:translateY(10px) scale(.97)}to{opacity:1;transform:none}}
body.kz-os-dark .kz-otp-modal,[data-theme="dark"] .kz-otp-modal{
  background:#0f172a;color:#f8fafc;border-color:#26354d;
}
.kz-otp-mhd{
  display:flex;align-items:flex-start;justify-content:space-between;gap:10px;
}
.kz-otp-mtitle{display:grid;gap:4px}
.kz-otp-mtitle h3{
  margin:0;font-size:17px;font-weight:800;letter-spacing:-.02em;display:flex;align-items:center;gap:8px;
}
.kz-otp-mtitle h3 svg{width:19px;height:19px;color:var(--kz-otp-acc);flex:0 0 19px}
.kz-otp-mtitle p{margin:0;font-size:12.5px;color:#64748b;line-height:1.45}
body.kz-os-dark .kz-otp-mtitle p,[data-theme="dark"] .kz-otp-mtitle p{color:#94a3b8}
.kz-otp-close{
  width:32px;height:32px;border-radius:10px;border:1px solid #e2e8f0;background:transparent;
  color:inherit;cursor:pointer;display:grid;place-items:center;flex:0 0 32px;
}
body.kz-os-dark .kz-otp-close,[data-theme="dark"] .kz-otp-close{border-color:#334155}
.kz-otp-close svg{width:16px;height:16px}

.kz-otp-inp{
  width:100%;height:42px;padding:0 12px;border-radius:11px;border:1.5px solid #cbd5e1;
  background:#fff;color:#0f172a;font:600 14px/1 Inter,system-ui,sans-serif;outline:none;
}
.kz-otp-inp:focus{border-color:var(--kz-otp-acc);box-shadow:0 0 0 3px var(--kz-otp-acc-soft)}
body.kz-os-dark #kzOtpBackdrop .kz-otp-inp,[data-theme="dark"] .kz-otp-inp{
  background:#1e293b;border-color:#334155;color:#f8fafc;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-phone-row,[data-theme="dark"] .kz-otp-phone-row{
  background:#1e293b;border-color:#334155;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-cc,[data-theme="dark"] .kz-otp-cc{
  background:#0f172a;border-color:#334155;color:#f8fafc;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-phone-row input,[data-theme="dark"] .kz-otp-phone-row input{
  color:#f8fafc!important;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-cbtn,[data-theme="dark"] .kz-otp-cbtn{
  background:#1e293b;border-color:#334155;color:#f8fafc;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-cbtn.active,[data-theme="dark"] .kz-otp-cbtn.active{
  background:rgba(37,99,235,.22);border-color:#3b82f6;
}
body.kz-os-dark #kzOtpBackdrop .kz-otp-field,[data-theme="dark"] .kz-otp-field{color:#cbd5e1}
[data-theme="dark"] .kz-age-box{background:#111c30;border-color:#26354d}
[data-theme="dark"] .kz-age-dob{background:#1e293b;border-color:#334155;color:#f8fafc}
[data-theme="dark"] .kz-age-chk{color:#e2e8f0}
/* Keep white #loginView card inputs crisp even when body.kz-os-dark is active before ERP login */
body.kz-os-dark #loginView .kz-otp-field{color:#334155!important}
body.kz-os-dark #loginView .kz-age-dob{background:#ffffff!important;color:#0f172a!important;border-color:#cbd5e1!important}
body.kz-os-dark #loginView .kz-otp-phone-row{background:#ffffff!important;border-color:#cbd5e1!important}
body.kz-os-dark #loginView .kz-otp-phone-row input{background:transparent!important;color:#0f172a!important}
body.kz-os-dark #loginView .kz-otp-cc{background:#f8fafc!important;color:#0f172a!important;border-color:#e2e8f0!important}
body.kz-os-dark #loginView .kz-otp-cbtn{background:#ffffff!important;color:#0f172a!important;border-color:#cbd5e1!important}
body.kz-os-dark #loginView .kz-otp-cbtn.active{background:var(--kz-otp-acc-soft)!important;border-color:var(--kz-otp-acc)!important}

/* 6-Box OTP Input Row */
.kz-otp-boxes{
  display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin:2px 0;
}
.kz-otp-digit{
  width:100%;height:48px;border-radius:12px;border:1.5px solid #cbd5e1;background:#f8fafc;
  color:#0f172a;text-align:center;font:800 20px/1 Inter,system-ui,sans-serif;outline:none;
  font-variant-numeric:tabular-nums;transition:border-color .14s,box-shadow .14s,background .14s;
}
.kz-otp-digit:focus{
  border-color:var(--kz-otp-acc);background:#fff;box-shadow:0 0 0 3px var(--kz-otp-acc-soft);
}
body.kz-os-dark .kz-otp-digit,[data-theme="dark"] .kz-otp-digit{
  background:#1e293b;border-color:#334155;color:#f8fafc;
}

.kz-otp-pwdwrap{position:relative;display:flex;align-items:center}
.kz-otp-pwdwrap .kz-otp-inp{padding-right:42px}
.kz-otp-eye{
  position:absolute;right:8px;width:30px;height:30px;border:0;border-radius:8px;
  background:transparent;color:#64748b;cursor:pointer;display:grid;place-items:center;
}
.kz-otp-eye svg{width:17px;height:17px}

.kz-otp-pbtn{
  width:100%;height:44px;border:0;border-radius:12px;background:var(--kz-otp-acc);color:#fff;
  font:750 14px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif;cursor:pointer;
  display:inline-flex;align-items:center;justify-content:center;gap:8px;
  transition:opacity .15s,transform .14s;
}
.kz-otp-pbtn:disabled{opacity:.6;cursor:wait}
.kz-otp-pbtn:active:not(:disabled){transform:scale(.98)}
.kz-otp-sbtn{
  width:100%;height:38px;border-radius:10px;border:1px solid #cbd5e1;background:transparent;
  color:inherit;font:700 12.5px/1 Inter,system-ui,sans-serif;cursor:pointer;
}
body.kz-os-dark .kz-otp-sbtn,[data-theme="dark"] .kz-otp-sbtn{border-color:#334155}
.kz-otp-msg{
  padding:9px 11px;border-radius:10px;font:650 12.5px/1.4 Inter,system-ui,sans-serif;display:none;
}
.kz-otp-msg.show{display:block}
.kz-otp-msg.err{background:var(--kz-otp-err-bg);border:1px solid #fecaca;color:#b91c1c}
.kz-otp-msg.ok{background:var(--kz-otp-ok-bg);border:1px solid #a7f3d0;color:#047857}
.kz-otp-msg.info{background:#eff6ff;border:1px solid #bfdbfe;color:#1d4ed8}
.kz-otp-foot{
  display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;
  font-size:12px;color:#64748b;
}
@media (max-width:420px){
  .kz-otp-chan{grid-template-columns:1fr}
  .kz-otp-boxes{gap:6px}
  .kz-otp-digit{height:44px;font-size:18px}
}
</style>
<script id="klynzo-otp-auth-system">
(() => {
  if (window.__kzOtpAuthLoaded) return;
  window.__kzOtpAuthLoaded = true;

  const OTP_FN_URL = 'https://qratwfobqkbdwkyvbxol.supabase.co/functions/v1/klynzo-otp';
  const PENDING_SIGNUP_KEY = 'kz-pending-signup-v1';

  const IC = {
    shield: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    mail: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>',
    phone: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><line x1="12" x2="12.01" y1="18" y2="18"/></svg>',
    key: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
    eye: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>',
  };

  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const toAsciiDigits = (s) => String(s || '').replace(/[০-৯]/g, (d) => String('০১২৩৪৫৬৭৮৯'.indexOf(d)));

  const normalizePhone = (raw) => {
    let s = toAsciiDigits(raw).trim().replace(/[\s\-()]/g, '');
    if (!s) return null;
    if (s.startsWith('00')) s = '+' + s.slice(2);
    if (/^01[3-9]\d{8}$/.test(s)) return '+88' + s;
    if (/^8801[3-9]\d{8}$/.test(s)) return '+' + s;
    if (/^1[3-9]\d{8}$/.test(s)) return '+880' + s;
    if (/^\+[1-9]\d{7,14}$/.test(s)) return s;
    return null;
  };

  const maxDobFor18 = () => {
    const d = new Date();
    d.setFullYear(d.getFullYear() - 18);
    return d.toISOString().slice(0, 10);
  };

  const calcAge = (dobStr) => {
    const m = String(dobStr || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
    if (!m) return null;
    const y = Number(m[1]), mo = Number(m[2]), dy = Number(m[3]);
    const dt = new Date(Date.UTC(y, mo - 1, dy));
    if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== mo - 1 || dt.getUTCDate() !== dy) return null;
    const now = new Date();
    let age = now.getUTCFullYear() - y;
    const md = (now.getUTCMonth() + 1) - mo;
    if (md < 0 || (md === 0 && now.getUTCDate() < dy)) age--;
    return age;
  };

  const getClient = () => window.__kzErpClient || window.__kzB2bClient || null;
  const isErpSurface = () => !!window.__kzErpClient || !!document.getElementById('loginView');
  const getPortalName = () => (isErpSurface() ? 'erp' : 'b2b');
  const getRedirectUrl = (param) => {
    const base = (location.protocol.startsWith('http') && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1')
      ? (location.origin + (location.pathname || '/'))
      : (isErpSurface() ? 'https://erp.klynzo.pages.dev/' : 'https://b2b.klynzo.pages.dev/');
    return base + (base.includes('?') ? '&' : '?') + param;
  };

  // Live SMS gateway status from klynzo-otp Edge Function
  const smsState = { checked: false, configured: false, provider: 'not_configured' };
  const fetchSmsStatus = async () => {
    if (smsState.checked) return smsState;
    smsState.checked = true;
    try {
      const r = await fetch(OTP_FN_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'status' }),
      });
      if (r.ok) {
        const j = await r.json();
        smsState.configured = !!j.sms_configured;
        smsState.provider = j.provider || 'not_configured';
      }
    } catch (e) {}
    document.querySelectorAll('[data-kz-sms-tag]').forEach((el) => {
      el.textContent = smsState.configured ? 'LIVE' : 'KEY NEEDED';
      el.className = 'kz-otp-tag ' + (smsState.configured ? 'live' : 'ready');
    });
    return smsState;
  };

  const callOtpFn = async (payload) => {
    const r = await fetch(OTP_FN_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    const j = await r.json().catch(() => ({ ok: false, error: 'Server returned invalid response.' }));
    if (!r.ok || !j.ok) {
      const err = new Error(j.error || 'OTP request failed.');
      err.code = j.code || ('HTTP_' + r.status);
      err.retry_after = j.retry_after;
      throw err;
    }
    return j;
  };

  // ── SHARED MODAL INFRASTRUCTURE ──
  let modalTimer = null;
  const ensureBackdrop = () => {
    let bd = document.getElementById('kzOtpBackdrop');
    if (bd) return bd;
    bd = document.createElement('div');
    bd.id = 'kzOtpBackdrop';
    bd.innerHTML = '<div class="kz-otp-modal" id="kzOtpModal" role="dialog" aria-modal="true"></div>';
    bd.addEventListener('click', (e) => {
      if (e.target === bd) closeModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && bd.classList.contains('open')) closeModal();
    });
    document.body.appendChild(bd);
    return bd;
  };

  const closeModal = () => {
    clearInterval(modalTimer);
    modalTimer = null;
    const bd = document.getElementById('kzOtpBackdrop');
    if (bd) bd.classList.remove('open');
  };

  const wireOtpBoxes = (container) => {
    const boxes = [...container.querySelectorAll('.kz-otp-digit')];
    const getCode = () => boxes.map((b) => toAsciiDigits(b.value).replace(/\D/g, '')).join('');
    boxes.forEach((box, idx) => {
      box.addEventListener('input', () => {
        const clean = toAsciiDigits(box.value).replace(/\D/g, '');
        if (clean.length > 1) {
          clean.slice(0, 6).split('').forEach((ch, k) => { if (boxes[k]) boxes[k].value = ch; });
          const next = boxes[Math.min(clean.length, 5)];
          if (next) next.focus();
          return;
        }
        box.value = clean;
        if (clean && boxes[idx + 1]) boxes[idx + 1].focus();
      });
      box.addEventListener('keydown', (e) => {
        if (e.key === 'Backspace' && !box.value && boxes[idx - 1]) {
          boxes[idx - 1].value = '';
          boxes[idx - 1].focus();
        }
      });
      box.addEventListener('paste', (e) => {
        e.preventDefault();
        const txt = toAsciiDigits((e.clipboardData || window.clipboardData).getData('text')).replace(/\D/g, '').slice(0, 6);
        txt.split('').forEach((ch, k) => { if (boxes[k]) boxes[k].value = ch; });
        const focusEl = boxes[Math.min(txt.length, 5)];
        if (focusEl) focusEl.focus();
      });
    });
    setTimeout(() => boxes[0]?.focus(), 40);
    return getCode;
  };

  const wirePasswordEyes = (container) => {
    container.querySelectorAll('[data-kz-eye]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const inp = btn.parentElement?.querySelector('input');
        if (!inp) return;
        inp.type = inp.type === 'password' ? 'text' : 'password';
      });
    });
  };

  const startResendCountdown = (btn, seconds = 60) => {
    clearInterval(modalTimer);
    let left = seconds;
    const tick = () => {
      if (!btn || !btn.isConnected) { clearInterval(modalTimer); return; }
      if (left <= 0) {
        clearInterval(modalTimer);
        btn.disabled = false;
        btn.textContent = 'Resend OTP';
      } else {
        btn.disabled = true;
        btn.textContent = `Resend OTP (${left}s)`;
        left--;
      }
    };
    tick();
    modalTimer = setInterval(tick, 1000);
  };

  const setModalMsg = (el, text, kind = 'err') => {
    if (!el) return;
    if (!text) { el.className = 'kz-otp-msg'; el.textContent = ''; return; }
    el.className = 'kz-otp-msg show ' + kind;
    el.textContent = text;
  };

  const otpBoxesHtml = () =>
    '<div class="kz-otp-boxes">' +
      Array.from({ length: 6 }, (_, i) =>
        `<input class="kz-otp-digit" type="text" inputmode="numeric" maxlength="6" autocomplete="${i === 0 ? 'one-time-code' : 'off'}" aria-label="OTP digit ${i + 1}">`
      ).join('') +
    '</div>';

  // ── 1. SIGNUP OTP VERIFICATION MODAL ──
  const openSignupOtpModal = (ctx) => {
    const bd = ensureBackdrop();
    const modal = document.getElementById('kzOtpModal');
    const isPhone = ctx.channel === 'phone';
    const target = isPhone ? ctx.phone : ctx.email;

    modal.innerHTML =
      '<div class="kz-otp-mhd">' +
        '<div class="kz-otp-mtitle">' +
          `<h3>${IC.shield}<span>Verify Your Account (OTP)</span></h3>` +
          `<p>${isPhone
            ? `6-digit SMS OTP sent to <b>${esc(target)}</b>. Enter the code below to activate your 18+ verified account.`
            : `Verification sent to <b>${esc(target)}</b>. Enter the 6-digit OTP code from your email — or click the confirmation link in your inbox.`
          }</p>` +
        '</div>' +
        `<button type="button" class="kz-otp-close" id="kzOtpClose" aria-label="Close">${IC.x}</button>` +
      '</div>' +
      '<div class="kz-otp-field"><span>Enter 6-Digit OTP Code</span>' + otpBoxesHtml() + '</div>' +
      '<div class="kz-otp-msg" id="kzOtpMsg"></div>' +
      '<button type="button" class="kz-otp-pbtn" id="kzOtpVerifyBtn">Verify OTP &amp; Create Account</button>' +
      '<div class="kz-otp-foot">' +
        `<span>18+ Verified · DOB ${esc(ctx.date_of_birth)}</span>` +
        '<button type="button" class="kz-otp-link" id="kzOtpResendBtn">Resend OTP</button>' +
      '</div>';

    bd.classList.add('open');
    document.getElementById('kzOtpClose')?.addEventListener('click', closeModal);
    const getCode = wireOtpBoxes(modal);
    const msgEl = document.getElementById('kzOtpMsg');
    const verifyBtn = document.getElementById('kzOtpVerifyBtn');
    const resendBtn = document.getElementById('kzOtpResendBtn');
    startResendCountdown(resendBtn, 60);

    resendBtn?.addEventListener('click', async () => {
      setModalMsg(msgEl, '', 'info');
      resendBtn.disabled = true;
      try {
        if (isPhone) {
          await callOtpFn({ action: 'send_phone_otp', phone: ctx.phone, purpose: 'signup', date_of_birth: ctx.date_of_birth, portal: getPortalName() });
        } else {
          const sb = getClient();
          const { error } = await sb.auth.signInWithOtp({
            email: ctx.email,
            options: {
              emailRedirectTo: getRedirectUrl('kz_signup_verify=1'),
              shouldCreateUser: true,
              data: { full_name: ctx.full_name, phone: ctx.phone || '', date_of_birth: ctx.date_of_birth, age_verified_18_plus: true },
            },
          });
          if (error) throw error;
        }
        setModalMsg(msgEl, `New OTP sent to ${target}.`, 'ok');
        startResendCountdown(resendBtn, 60);
      } catch (err) {
        setModalMsg(msgEl, err?.message || 'Could not resend OTP.', 'err');
        resendBtn.disabled = false;
      }
    });

    verifyBtn?.addEventListener('click', async () => {
      const code = getCode();
      if (code.length < 6) {
        setModalMsg(msgEl, 'Please enter all 6 digits of your OTP code.', 'err');
        return;
      }
      setModalMsg(msgEl, '', 'info');
      verifyBtn.disabled = true;
      verifyBtn.textContent = 'Verifying OTP…';
      try {
        const sb = getClient();
        if (!sb) throw new Error('Auth client not ready.');

        if (isPhone) {
          const res = await callOtpFn({
            action: 'verify_phone_signup',
            phone: ctx.phone,
            otp: code,
            password: ctx.password,
            full_name: ctx.full_name,
            email: ctx.email || '',
            date_of_birth: ctx.date_of_birth,
          });
          if (res.session?.access_token && res.session?.refresh_token) {
            await sb.auth.setSession(res.session);
          } else {
            await sb.auth.signInWithPassword({ email: res.email, password: ctx.password });
          }
        } else {
          let ver = await sb.auth.verifyOtp({ email: ctx.email, token: code, type: 'email' });
          if (ver.error) {
            ver = await sb.auth.verifyOtp({ email: ctx.email, token: code, type: 'signup' });
          }
          if (ver.error) throw ver.error;
          const upd = await sb.auth.updateUser({
            password: ctx.password,
            data: {
              full_name: ctx.full_name,
              phone: ctx.phone || '',
              date_of_birth: ctx.date_of_birth,
              age_verified_18_plus: true,
            },
          });
          if (upd.error) throw upd.error;
          try { sessionStorage.removeItem(PENDING_SIGNUP_KEY); } catch (e) {}
        }

        setModalMsg(msgEl, 'Account verified & created successfully! Signing in…', 'ok');
        setTimeout(() => closeModal(), 650);
      } catch (err) {
        setModalMsg(msgEl, err?.message || 'Invalid or expired OTP code.', 'err');
        verifyBtn.disabled = false;
        verifyBtn.textContent = 'Verify OTP & Create Account';
      }
    });
  };

  // ── 2. FORGOT PASSWORD VIA OTP MODAL (Email Live + Phone SMS Ready) ──
  const openForgotPasswordModal = (prefill = {}) => {
    const bd = ensureBackdrop();
    const modal = document.getElementById('kzOtpModal');
    let chan = prefill.channel === 'phone' ? 'phone' : 'email';
    let step = 1; // 1 = request OTP, 2 = verify OTP & set new password
    let targetEmail = prefill.email || '';
    let targetPhone = prefill.phone || '';

    const render = () => {
      const smsTag = smsState.configured ? '<span class="kz-otp-tag live" data-kz-sms-tag>LIVE</span>' : '<span class="kz-otp-tag ready" data-kz-sms-tag>KEY NEEDED</span>';
      if (step === 1) {
        modal.innerHTML =
          '<div class="kz-otp-mhd">' +
            '<div class="kz-otp-mtitle">' +
              `<h3>${IC.key}<span>Forgot Password · OTP Reset</span></h3>` +
              '<p>Choose Email or Phone Number to receive a verification OTP and set a new password.</p>' +
            '</div>' +
            `<button type="button" class="kz-otp-close" id="kzOtpClose" aria-label="Close">${IC.x}</button>` +
          '</div>' +
          '<div class="kz-otp-chan">' +
            `<button type="button" class="kz-otp-cbtn ${chan === 'email' ? 'active' : ''}" data-fpchan="email">` +
              `<div class="kz-otp-cbtn-top"><span>${IC.mail}Email OTP</span><span class="kz-otp-tag live">LIVE</span></div>` +
              '<small>Instant Gmail / Email reset</small>' +
            '</button>' +
            `<button type="button" class="kz-otp-cbtn ${chan === 'phone' ? 'active' : ''}" data-fpchan="phone">` +
              `<div class="kz-otp-cbtn-top"><span>${IC.phone}Phone OTP</span>${smsTag}</div>` +
              '<small>+880 BD / Int\'l SMS OTP</small>' +
            '</button>' +
          '</div>' +
          (chan === 'email'
            ? '<label class="kz-otp-field"><span>Registered Email Address</span>' +
                `<input class="kz-otp-inp" id="kzFpEmail" type="email" inputmode="email" autocomplete="email" placeholder="you@example.com" value="${esc(targetEmail)}">` +
              '</label>'
            : '<label class="kz-otp-field"><span>Registered Phone Number</span>' +
                '<div class="kz-otp-phone-row"><span class="kz-otp-cc">BD +880</span>' +
                `<input id="kzFpPhone" type="tel" inputmode="tel" autocomplete="tel" placeholder="017XXXXXXXX" value="${esc(targetPhone)}"></div>` +
              '</label>' +
              (!smsState.configured
                ? '<div class="kz-otp-sms-note show"><span>SMS API key not configured yet. Add BulkSMSBD / AlphaSMS / Twilio key in Supabase secrets, or use Email OTP now.</span><button type="button" class="kz-otp-mini-btn" id="kzFpSwitchEmail">Use Email OTP</button></div>'
                : '')) +
          '<div class="kz-otp-msg" id="kzFpMsg"></div>' +
          `<button type="button" class="kz-otp-pbtn" id="kzFpSendBtn">${chan === 'email' ? 'Send Password Reset Email / OTP' : 'Send 6-Digit SMS OTP'}</button>`;

        document.getElementById('kzOtpClose')?.addEventListener('click', closeModal);
        modal.querySelectorAll('[data-fpchan]').forEach((b) => {
          b.addEventListener('click', () => {
            targetEmail = document.getElementById('kzFpEmail')?.value?.trim() || targetEmail;
            targetPhone = document.getElementById('kzFpPhone')?.value?.trim() || targetPhone;
            chan = b.dataset.fpchan;
            render();
          });
        });
        document.getElementById('kzFpSwitchEmail')?.addEventListener('click', () => { chan = 'email'; render(); });

        const sendBtn = document.getElementById('kzFpSendBtn');
        const msgEl = document.getElementById('kzFpMsg');
        sendBtn?.addEventListener('click', async () => {
          setModalMsg(msgEl, '');
          const sb = getClient();
          if (!sb) { setModalMsg(msgEl, 'Auth client not ready.', 'err'); return; }

          if (chan === 'email') {
            targetEmail = (document.getElementById('kzFpEmail')?.value || '').trim().toLowerCase();
            if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(targetEmail)) {
              setModalMsg(msgEl, 'Please enter a valid registered email address.', 'err');
              return;
            }
            sendBtn.disabled = true;
            sendBtn.textContent = 'Sending Reset Email…';
            try {
              const { error } = await sb.auth.resetPasswordForEmail(targetEmail, {
                redirectTo: getRedirectUrl('kz_recovery=1'),
              });
              if (error) throw error;
              step = 2;
              render();
            } catch (err) {
              setModalMsg(msgEl, err?.message || 'Could not send reset email.', 'err');
              sendBtn.disabled = false;
              sendBtn.textContent = 'Send Password Reset Email / OTP';
            }
          } else {
            const rawPhone = document.getElementById('kzFpPhone')?.value || '';
            const norm = normalizePhone(rawPhone);
            if (!norm) {
              setModalMsg(msgEl, 'Enter a valid Bangladesh phone (e.g. 017XXXXXXXX) or +country number.', 'err');
              return;
            }
            targetPhone = norm;
            sendBtn.disabled = true;
            sendBtn.textContent = 'Sending SMS OTP…';
            try {
              await callOtpFn({ action: 'send_phone_otp', phone: norm, purpose: 'forgot_password', portal: getPortalName() });
              step = 2;
              render();
            } catch (err) {
              setModalMsg(msgEl, err?.message || 'Could not send SMS OTP.', 'err');
              sendBtn.disabled = false;
              sendBtn.textContent = 'Send 6-Digit SMS OTP';
            }
          }
        });
        return;
      }

      // STEP 2: Enter 6-digit OTP + New Password
      const target = chan === 'phone' ? targetPhone : targetEmail;
      modal.innerHTML =
        '<div class="kz-otp-mhd">' +
          '<div class="kz-otp-mtitle">' +
            `<h3>${IC.shield}<span>Verify OTP &amp; New Password</span></h3>` +
            `<p>${chan === 'phone'
              ? `Enter the 6-digit SMS OTP sent to <b>${esc(target)}</b> and choose your new password.`
              : `Reset email sent to <b>${esc(target)}</b>! Click the <b>Reset password</b> link in your email — or enter the 6-digit OTP code below.`
            }</p>` +
          '</div>' +
          `<button type="button" class="kz-otp-close" id="kzOtpClose" aria-label="Close">${IC.x}</button>` +
        '</div>' +
        '<div class="kz-otp-field"><span>6-Digit OTP Code</span>' + otpBoxesHtml() + '</div>' +
        '<label class="kz-otp-field"><span>New Password (min 6 characters)</span>' +
          `<div class="kz-otp-pwdwrap"><input class="kz-otp-inp" id="kzFpNewPwd" type="password" minlength="6" autocomplete="new-password" placeholder="Enter new password"><button type="button" class="kz-otp-eye" data-kz-eye aria-label="Show password">${IC.eye}</button></div>` +
        '</label>' +
        '<label class="kz-otp-field"><span>Confirm New Password</span>' +
          `<div class="kz-otp-pwdwrap"><input class="kz-otp-inp" id="kzFpConfPwd" type="password" minlength="6" autocomplete="new-password" placeholder="Re-enter new password"><button type="button" class="kz-otp-eye" data-kz-eye aria-label="Show password">${IC.eye}</button></div>` +
        '</label>' +
        '<div class="kz-otp-msg" id="kzFpMsg"></div>' +
        '<button type="button" class="kz-otp-pbtn" id="kzFpResetBtn">Verify OTP &amp; Update Password</button>' +
        '<div class="kz-otp-foot">' +
          '<button type="button" class="kz-otp-link" id="kzFpBackBtn">← Change Email / Phone</button>' +
          '<button type="button" class="kz-otp-link" id="kzFpResendBtn">Resend OTP</button>' +
        '</div>';

      document.getElementById('kzOtpClose')?.addEventListener('click', closeModal);
      wirePasswordEyes(modal);
      const getCode = wireOtpBoxes(modal);
      const msgEl = document.getElementById('kzFpMsg');
      const resetBtn = document.getElementById('kzFpResetBtn');
      const resendBtn = document.getElementById('kzFpResendBtn');
      startResendCountdown(resendBtn, 60);

      document.getElementById('kzFpBackBtn')?.addEventListener('click', () => { step = 1; render(); });
      resendBtn?.addEventListener('click', async () => {
        setModalMsg(msgEl, '');
        resendBtn.disabled = true;
        try {
          if (chan === 'phone') {
            await callOtpFn({ action: 'send_phone_otp', phone: targetPhone, purpose: 'forgot_password', portal: getPortalName() });
          } else {
            const { error } = await getClient().auth.resetPasswordForEmail(targetEmail, { redirectTo: getRedirectUrl('kz_recovery=1') });
            if (error) throw error;
          }
          setModalMsg(msgEl, `New reset OTP sent to ${target}.`, 'ok');
          startResendCountdown(resendBtn, 60);
        } catch (err) {
          setModalMsg(msgEl, err?.message || 'Could not resend OTP.', 'err');
          resendBtn.disabled = false;
        }
      });

      resetBtn?.addEventListener('click', async () => {
        const code = getCode();
        const np = document.getElementById('kzFpNewPwd')?.value || '';
        const cp = document.getElementById('kzFpConfPwd')?.value || '';
        if (code.length < 6) { setModalMsg(msgEl, 'Please enter all 6 digits of your OTP code.', 'err'); return; }
        if (np.length < 6) { setModalMsg(msgEl, 'New password must be at least 6 characters.', 'err'); return; }
        if (np !== cp) { setModalMsg(msgEl, 'Passwords do not match.', 'err'); return; }

        setModalMsg(msgEl, '');
        resetBtn.disabled = true;
        resetBtn.textContent = 'Updating Password…';
        try {
          const sb = getClient();
          if (chan === 'phone') {
            await callOtpFn({ action: 'verify_phone_reset_password', phone: targetPhone, otp: code, new_password: np });
          } else {
            const ver = await sb.auth.verifyOtp({ email: targetEmail, token: code, type: 'recovery' });
            if (ver.error) throw ver.error;
            const upd = await sb.auth.updateUser({ password: np });
            if (upd.error) throw upd.error;
          }
          setModalMsg(msgEl, 'Password updated successfully! You can now sign in with your new password.', 'ok');
          setTimeout(() => closeModal(), 1200);
        } catch (err) {
          setModalMsg(msgEl, err?.message || 'Invalid or expired OTP code.', 'err');
          resetBtn.disabled = false;
          resetBtn.textContent = 'Verify OTP & Update Password';
        }
      });
    };

    bd.classList.add('open');
    render();
    fetchSmsStatus();
  };

  // ── 3. DIRECT SET NEW PASSWORD MODAL (when user clicks Supabase Recovery Email Link) ──
  const openSetNewPasswordModal = () => {
    const bd = ensureBackdrop();
    const modal = document.getElementById('kzOtpModal');
    modal.innerHTML =
      '<div class="kz-otp-mhd">' +
        '<div class="kz-otp-mtitle">' +
          `<h3>${IC.key}<span>Set New Password</span></h3>` +
          '<p>Your reset link is verified. Enter your new Klynzo password below.</p>' +
        '</div>' +
        `<button type="button" class="kz-otp-close" id="kzOtpClose" aria-label="Close">${IC.x}</button>` +
      '</div>' +
      '<label class="kz-otp-field"><span>New Password (min 6 characters)</span>' +
        `<div class="kz-otp-pwdwrap"><input class="kz-otp-inp" id="kzRecPwd1" type="password" minlength="6" autocomplete="new-password" placeholder="Enter new password"><button type="button" class="kz-otp-eye" data-kz-eye aria-label="Show password">${IC.eye}</button></div>` +
      '</label>' +
      '<label class="kz-otp-field"><span>Confirm New Password</span>' +
        `<div class="kz-otp-pwdwrap"><input class="kz-otp-inp" id="kzRecPwd2" type="password" minlength="6" autocomplete="new-password" placeholder="Re-enter new password"><button type="button" class="kz-otp-eye" data-kz-eye aria-label="Show password">${IC.eye}</button></div>` +
      '</label>' +
      '<div class="kz-otp-msg" id="kzRecMsg"></div>' +
      '<button type="button" class="kz-otp-pbtn" id="kzRecSaveBtn">Save New Password</button>';

    bd.classList.add('open');
    document.getElementById('kzOtpClose')?.addEventListener('click', closeModal);
    wirePasswordEyes(modal);
    const msgEl = document.getElementById('kzRecMsg');
    const saveBtn = document.getElementById('kzRecSaveBtn');

    saveBtn?.addEventListener('click', async () => {
      const p1 = document.getElementById('kzRecPwd1')?.value || '';
      const p2 = document.getElementById('kzRecPwd2')?.value || '';
      if (p1.length < 6) { setModalMsg(msgEl, 'Password must be at least 6 characters.', 'err'); return; }
      if (p1 !== p2) { setModalMsg(msgEl, 'Passwords do not match.', 'err'); return; }
      saveBtn.disabled = true;
      saveBtn.textContent = 'Saving…';
      try {
        const sb = getClient();
        const { error } = await sb.auth.updateUser({ password: p1 });
        if (error) throw error;
        setModalMsg(msgEl, 'New password saved successfully!', 'ok');
        try {
          const u = new URL(location.href);
          u.searchParams.delete('kz_recovery');
          u.searchParams.delete('code');
          history.replaceState(null, '', u.pathname + (u.search || '') + (u.hash || ''));
        } catch (e) {}
        setTimeout(() => closeModal(), 900);
      } catch (err) {
        setModalMsg(msgEl, err?.message || 'Could not update password.', 'err');
        saveBtn.disabled = false;
        saveBtn.textContent = 'Save New Password';
      }
    });
  };

  window.KlynzoOtpAuth = {
    openForgotPassword: openForgotPasswordModal,
    openSetNewPassword: openSetNewPasswordModal,
    normalizePhone,
    calcAge,
    fetchSmsStatus,
  };

  // ── 4. BUILD SIGN-UP 18+ & OTP CHANNEL BLOCK ──
  const buildSignupExtras = (form, isB2b) => {
    const wrap = document.createElement('div');
    wrap.className = 'kz-otp-su-wrap';
    wrap.dataset.kzSuWrap = '1';
    const maxDob = maxDobFor18();
    const smsTag = smsState.configured ? '<span class="kz-otp-tag live" data-kz-sms-tag>LIVE</span>' : '<span class="kz-otp-tag ready" data-kz-sms-tag>KEY NEEDED</span>';

    wrap.innerHTML =
      '<label class="kz-otp-field">' +
        `<span>${isB2b ? 'মোবাইল নম্বর / Phone Number (+880)' : 'Phone Number (+880 · For OTP & Account Recovery)'}</span>` +
        '<div class="kz-otp-phone-row"><span class="kz-otp-cc">BD +880</span>' +
        '<input type="tel" name="kz_phone" inputmode="tel" autocomplete="tel" placeholder="017XXXXXXXX"></div>' +
      '</label>' +
      '<div class="kz-age-box">' +
        '<div class="kz-age-head">' +
          `<span style="font:750 12.5px/1.2 Inter,system-ui,sans-serif;color:#0f172a">${isB2b ? 'বয়স যাচাই (18+ Verification)' : '18+ Age Verification (Required)'}</span>` +
          `<span class="kz-age-badge" data-kz-age-badge>${IC.shield}<span>18+ ONLY</span></span>` +
        '</div>' +
        '<label class="kz-otp-field">' +
          `<span>${isB2b ? 'জন্ম তারিখ (Date of Birth)' : 'Date of Birth'}</span>` +
          `<input class="kz-age-dob" type="date" name="kz_dob" max="${maxDob}" aria-label="Date of Birth">` +
        '</label>' +
        '<label class="kz-age-chk">' +
          '<input type="checkbox" name="kz_age18">' +
          `<span>${isB2b ? 'আমি নিশ্চিত করছি আমার বয়স ১৮ বছর বা তার বেশি (18+ Required)।' : 'I confirm that I am at least 18 years old (18+ required to create an account).'}</span>` +
        '</label>' +
      '</div>' +
      '<div class="kz-otp-field">' +
        `<span>${isB2b ? 'OTP ভেরিফিকেশন মাধ্যম (Account Activation)' : 'Verify Account via OTP'}</span>` +
        '<input type="hidden" name="kz_otp_channel" value="email">' +
        '<div class="kz-otp-chan">' +
          '<button type="button" class="kz-otp-cbtn active" data-kz-suchan="email">' +
            `<div class="kz-otp-cbtn-top"><span>${IC.mail}Email OTP</span><span class="kz-otp-tag live">LIVE</span></div>` +
            '<small>Instant email verification</small>' +
          '</button>' +
          '<button type="button" class="kz-otp-cbtn" data-kz-suchan="phone">' +
            `<div class="kz-otp-cbtn-top"><span>${IC.phone}Phone OTP</span>${smsTag}</div>` +
            '<small>+880 SMS OTP</small>' +
          '</button>' +
        '</div>' +
        '<div class="kz-otp-sms-note" data-kz-su-sms-note>' +
          '<span>SMS gateway API key not added yet. Use Email OTP now (100% live) — Phone SMS activates immediately once API key is set.</span>' +
          '<button type="button" class="kz-otp-mini-btn" data-kz-su-to-email>Switch to Email OTP</button>' +
        '</div>' +
      '</div>';

    const dobInp = wrap.querySelector('input[name="kz_dob"]');
    const badge = wrap.querySelector('[data-kz-age-badge]');
    const chanInp = wrap.querySelector('input[name="kz_otp_channel"]');
    const smsNote = wrap.querySelector('[data-kz-su-sms-note]');
    const emailInp = form.querySelector('input[name="email"]');
    const phoneInp = wrap.querySelector('input[name="kz_phone"]');

    dobInp?.addEventListener('change', () => {
      const age = calcAge(dobInp.value);
      if (age === null) {
        badge.className = 'kz-age-badge';
        badge.innerHTML = `${IC.shield}<span>18+ ONLY</span>`;
      } else if (age >= 18 && age <= 120) {
        badge.className = 'kz-age-badge ok';
        badge.innerHTML = `${IC.shield}<span>18+ VERIFIED (${age}y)</span>`;
        const errBox = isB2b ? document.getElementById('aerr') : document.getElementById('authMessage');
        if (errBox && /18|১৮/.test(errBox.textContent || '')) {
          errBox.textContent = '';
          errBox.classList.remove('error');
        }
      } else {
        badge.className = 'kz-age-badge bad';
        badge.innerHTML = `${IC.shield}<span>UNDER 18 (${age}y)</span>`;
      }
    });

    const selectChannel = (ch) => {
      chanInp.value = ch;
      wrap.querySelectorAll('[data-kz-suchan]').forEach((b) => b.classList.toggle('active', b.dataset.kzSuchan === ch));
      smsNote?.classList.toggle('show', ch === 'phone' && !smsState.configured);
      if (emailInp) emailInp.required = (ch === 'email');
      if (phoneInp) phoneInp.required = (ch === 'phone');
    };

    wrap.querySelectorAll('[data-kz-suchan]').forEach((b) => {
      b.addEventListener('click', () => {
        selectChannel(b.dataset.kzSuchan);
        fetchSmsStatus().then(() => {
          smsNote?.classList.toggle('show', chanInp.value === 'phone' && !smsState.configured);
        });
      });
    });
    wrap.querySelector('[data-kz-su-to-email]')?.addEventListener('click', () => selectChannel('email'));
    return wrap;
  };

  // ── 5. HANDLE SIGN-UP SUBMISSION (18+ + OTP) FOR BOTH ERP & B2B ──
  const handleSignupSubmit = async (form, isB2b) => {
    const sb = getClient();
    const msgEl = isB2b ? document.getElementById('aerr') : document.getElementById('authMessage');
    const subBtn = isB2b ? document.getElementById('asub') : document.getElementById('authSubmit');
    const setErr = (t) => {
      if (!msgEl) return;
      msgEl.textContent = t;
      msgEl.style.color = '';
      if (!isB2b) msgEl.classList.toggle('error', !!t);
    };

    setErr('');
    if (!sb) { setErr('Auth client not ready. Please reload.'); return; }

    const fullName = (form.querySelector('input[name="name"]')?.value || '').trim();
    const email = (form.querySelector('input[name="email"]')?.value || '').trim().toLowerCase();
    const password = form.querySelector('input[name="password"]')?.value || '';
    const phoneRaw = (form.querySelector('input[name="kz_phone"]')?.value || '').trim();
    const dob = (form.querySelector('input[name="kz_dob"]')?.value || '').trim();
    const age18 = !!form.querySelector('input[name="kz_age18"]')?.checked;
    const channel = form.querySelector('input[name="kz_otp_channel"]')?.value || 'email';

    if (!fullName) { setErr(isB2b ? 'আপনার নাম লিখুন।' : 'Please enter your business or full name.'); return; }
    if (password.length < 6) { setErr(isB2b ? 'পাসওয়ার্ড কমপক্ষে ৬ অক্ষরের হতে হবে।' : 'Password must be at least 6 characters.'); return; }

    const age = calcAge(dob);
    if (age === null) { setErr(isB2b ? '১৮+ যাচাইয়ের জন্য সঠিক জন্ম তারিখ দিন।' : 'Please select your Date of Birth for 18+ verification.'); return; }
    if (age < 18) { setErr(isB2b ? 'অ্যাকাউন্ট খোলার জন্য বয়স কমপক্ষে ১৮ বছর (18+) হতে হবে।' : 'You must be at least 18 years old (18+) to create a Klynzo account.'); return; }
    if (age > 120) { setErr('Please enter a valid Date of Birth.'); return; }
    if (!age18) { setErr(isB2b ? 'অনুগ্রহ করে ১৮+ নিশ্চিতকরণ বক্সে টিক দিন।' : 'Please confirm the 18+ age verification checkbox.'); return; }

    const normPhone = phoneRaw ? normalizePhone(phoneRaw) : null;
    if (phoneRaw && !normPhone) {
      setErr(isB2b ? 'সঠিক ফোন নম্বর দিন (যেমন 017XXXXXXXX)।' : 'Please enter a valid phone number (e.g. 017XXXXXXXX or +88017XXXXXXXX).');
      return;
    }

    if (channel === 'phone') {
      if (!normPhone) { setErr(isB2b ? 'Phone OTP-এর জন্য মোবাইল নম্বর দিন।' : 'Phone number is required for Phone SMS OTP.'); return; }
      if (subBtn) subBtn.disabled = true;
      try {
        await callOtpFn({
          action: 'send_phone_otp',
          phone: normPhone,
          purpose: 'signup',
          date_of_birth: dob,
          portal: getPortalName(),
        });
        openSignupOtpModal({ channel: 'phone', phone: normPhone, email, password, full_name: fullName, date_of_birth: dob });
      } catch (err) {
        setErr(err?.message || 'Could not send Phone SMS OTP.');
      } finally {
        if (subBtn) subBtn.disabled = false;
      }
      return;
    }

    // Email OTP Channel (100% Live via Supabase Auth)
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setErr(isB2b ? 'সঠিক ইমেইল ঠিকানা লিখুন।' : 'Please enter a valid email address.');
      return;
    }
    if (subBtn) subBtn.disabled = true;
    try {
      try {
        sessionStorage.setItem(PENDING_SIGNUP_KEY, JSON.stringify({
          email, password, full_name: fullName, phone: normPhone || '', date_of_birth: dob, ts: Date.now(),
        }));
      } catch (e) {}

      const { error } = await sb.auth.signInWithOtp({
        email,
        options: {
          emailRedirectTo: getRedirectUrl('kz_signup_verify=1'),
          shouldCreateUser: true,
          data: {
            full_name: fullName,
            phone: normPhone || '',
            date_of_birth: dob,
            age_verified_18_plus: true,
          },
        },
      });
      if (error) throw error;
      openSignupOtpModal({ channel: 'email', email, phone: normPhone || '', password, full_name: fullName, date_of_birth: dob });
    } catch (err) {
      setErr(err?.message || 'Could not send Email OTP. Please try again.');
    } finally {
      if (subBtn) subBtn.disabled = false;
    }
  };

  // ── 6. MOUNT ON ERP (#authForm) & B2B (#af) ──
  const mountErpForm = () => {
    const form = document.getElementById('authForm');
    if (!form || form.dataset.kzOtpWired === '1') return;
    form.dataset.kzOtpWired = '1';

    const nameField = document.getElementById('nameField');
    const pwdInput = form.querySelector('input[name="password"]');
    const pwdField = pwdInput?.closest('.field');

    // Forgot Password link right below Password field (visible in Login mode)
    const fpRow = document.createElement('div');
    fpRow.className = 'kz-otp-forgot-row';
    fpRow.id = 'kzErpForgotRow';
    fpRow.innerHTML = `<button type="button" class="kz-otp-link" id="kzErpForgotBtn">${IC.key}<span>Forgot Password? (OTP Reset)</span></button>`;
    if (pwdField) pwdField.insertAdjacentElement('afterend', fpRow);
    else form.insertBefore(fpRow, document.getElementById('authMessage'));

    fpRow.querySelector('#kzErpForgotBtn')?.addEventListener('click', () => {
      const email = form.querySelector('input[name="email"]')?.value?.trim() || '';
      openForgotPasswordModal({ email, channel: 'email' });
    });

    // Sign-up 18+ & OTP extras right after #nameField
    const suWrap = buildSignupExtras(form, false);
    if (nameField) nameField.insertAdjacentElement('afterend', suWrap);
    else form.insertBefore(suWrap, document.getElementById('authMessage'));

    const syncMode = () => {
      const isSignup = !!(nameField && !nameField.classList.contains('hide'));
      suWrap.classList.toggle('hide', !isSignup);
      fpRow.style.display = isSignup ? 'none' : 'flex';
      form.noValidate = isSignup;
      const subBtn = document.getElementById('authSubmit');
      if (subBtn && isSignup) subBtn.textContent = 'Verify OTP & Create 18+ Account';
      if (!isSignup) {
        const emailInp = form.querySelector('input[name="email"]');
        if (emailInp) emailInp.required = true;
      }
    };
    syncMode();
    if (nameField) new MutationObserver(syncMode).observe(nameField, { attributes: true, attributeFilter: ['class'] });
    document.getElementById('authToggle')?.addEventListener('click', () => setTimeout(syncMode, 0));

    // Intercept Sign Up submission in capture phase (keeps Login 100% untouched!)
    form.addEventListener('submit', (e) => {
      const isSignup = !!(nameField && !nameField.classList.contains('hide'));
      if (!isSignup) return;
      e.preventDefault();
      e.stopImmediatePropagation();
      handleSignupSubmit(form, false);
    }, true);

    fetchSmsStatus();
  };

  const mountB2bForm = () => {
    const form = document.getElementById('af');
    if (!form || form.dataset.kzOtpWired === '1') return;
    form.dataset.kzOtpWired = '1';

    const isSignup = !!form.querySelector('input[name="name"]');
    const pwdField = form.querySelector('input[name="password"]')?.closest('.field');
    const errEl = form.querySelector('#aerr');

    if (!isSignup) {
      const fpRow = document.createElement('div');
      fpRow.className = 'kz-otp-forgot-row';
      fpRow.innerHTML = `<button type="button" class="kz-otp-link" id="kzB2bForgotBtn">${IC.key}<span>পাসওয়ার্ড ভুলে গেছেন? (Forgot Password)</span></button>`;
      if (pwdField) pwdField.insertAdjacentElement('afterend', fpRow);
      else if (errEl) form.insertBefore(fpRow, errEl);
      fpRow.querySelector('#kzB2bForgotBtn')?.addEventListener('click', () => {
        const email = form.querySelector('input[name="email"]')?.value?.trim() || '';
        openForgotPasswordModal({ email, channel: 'email' });
      });
    } else {
      const suWrap = buildSignupExtras(form, true);
      if (errEl) form.insertBefore(suWrap, errEl);
      else form.appendChild(suWrap);
      const subBtn = form.querySelector('#asub');
      if (subBtn) subBtn.textContent = 'OTP যাচাই করে অ্যাকাউন্ট খুলুন (18+)';
    }
    fetchSmsStatus();
  };

  // Capture-phase submit interception for B2B #af Sign-Up (works across SPA route re-renders!)
  document.addEventListener('submit', (e) => {
    const form = e.target;
    if (!form || form.id !== 'af') return;
    const isSignup = !!form.querySelector('input[name="name"]');
    if (!isSignup) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    handleSignupSubmit(form, true);
  }, true);

  // Also upgrade ERP Profile -> Account "Forgot password" button to open the full OTP modal
  document.addEventListener('click', (e) => {
    const btn = e.target?.closest?.('#kzPfForgotBtn');
    if (!btn) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    const sb = getClient();
    sb?.auth?.getSession?.().then(({ data }) => {
      const u = data?.session?.user;
      openForgotPasswordModal({
        email: u?.email || '',
        phone: u?.user_metadata?.phone || u?.phone || '',
        channel: 'email',
      });
    }).catch(() => openForgotPasswordModal({}));
  }, true);

  // ── 7. HANDLE PASSWORD RECOVERY & EMAIL-VERIFY REDIRECT LINKS ──
  const wireAuthRecovery = () => {
    const sb = getClient();
    if (!sb || window.__kzOtpAuthStateWired) return;
    window.__kzOtpAuthStateWired = true;

    const urlParams = new URLSearchParams(location.search || '');
    const hashStr = location.hash || '';
    const wantsRecovery = urlParams.get('kz_recovery') === '1' || hashStr.includes('type=recovery');
    const wantsSignupApply = urlParams.get('kz_signup_verify') === '1';

    // B2B client has detectSessionInUrl:false, so exchange ?code= if returning from email reset/verify link
    if (!isErpSurface() && (wantsRecovery || wantsSignupApply) && urlParams.get('code')) {
      const code = urlParams.get('code');
      sb.auth.exchangeCodeForSession(code).then(({ data }) => {
        if (wantsRecovery && data?.session) openSetNewPasswordModal();
      }).catch(() => {});
    }

    const applyPendingSignup = async (session) => {
      if (!session?.user) return;
      let raw = null;
      try { raw = sessionStorage.getItem(PENDING_SIGNUP_KEY); } catch (e) {}
      if (!raw) return;
      try {
        const pending = JSON.parse(raw);
        if (!pending || (Date.now() - (pending.ts || 0)) > 30 * 60_000) return;
        if (pending.email && session.user.email && pending.email !== session.user.email.toLowerCase()) return;
        sessionStorage.removeItem(PENDING_SIGNUP_KEY);
        await sb.auth.updateUser({
          password: pending.password,
          data: {
            full_name: pending.full_name,
            phone: pending.phone || '',
            date_of_birth: pending.date_of_birth,
            age_verified_18_plus: true,
          },
        });
        const u = new URL(location.href);
        u.searchParams.delete('kz_signup_verify');
        u.searchParams.delete('code');
        history.replaceState(null, '', u.pathname + (u.search || '') + (u.hash || ''));
      } catch (e) {}
    };

    sb.auth.onAuthStateChange((event, session) => {
      if (event === 'PASSWORD_RECOVERY') {
        openSetNewPasswordModal();
        return;
      }
      if (session && (event === 'SIGNED_IN' || event === 'INITIAL_SESSION')) {
        if (wantsRecovery && !window.__kzRecOpenedOnce) {
          window.__kzRecOpenedOnce = true;
          openSetNewPasswordModal();
        }
        if (wantsSignupApply || sessionStorage.getItem(PENDING_SIGNUP_KEY)) {
          applyPendingSignup(session);
        }
      }
    });
  };

  const scan = () => {
    mountErpForm();
    mountB2bForm();
    wireAuthRecovery();
  };

  const mo = new MutationObserver(scan);
  mo.observe(document.documentElement, { childList: true, subtree: true });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan, { once: true });
  scan();
  setTimeout(scan, 400);
})();
</script>
"""


def inject_file(path: Path) -> bool:
    html = path.read_text(encoding="utf-8")
    if MARKER in html:
        print(f"[klynzo-otp-auth] already present: {path}")
        return False
    if "</body>" not in html:
        raise SystemExit(f"Could not find </body> in {path}")
    html = html.replace("</body>", PAYLOAD + "\n</body>", 1)
    path.write_text(html, encoding="utf-8")
    print(f"[klynzo-otp-auth] injected: {path}")
    return True


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/klynzo_otp_auth.py <html_file> [...]")
    for arg in sys.argv[1:]:
        inject_file(Path(arg))


if __name__ == "__main__":
    main()
