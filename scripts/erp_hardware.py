import pathlib, sys
p = pathlib.Path(sys.argv[1])
html = p.read_text(encoding="utf-8")
hw_block = r"""
<style id="klynzo-erp-hardware-style">
.kz-hw-sec{margin-top:16px;padding-top:16px;border-top:1px solid #e2e8f0;display:grid;gap:12px}
body.kz-os-dark .kz-hw-sec{border-top-color:#334155}
.kz-hw-hd{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.kz-hw-hd h3{margin:0;font-size:15.5px;font-weight:800;display:flex;align-items:center;gap:8px}
.kz-hw-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}
.kz-hw-card{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:14px;display:grid;gap:9px}
body.kz-os-dark .kz-hw-card{background:#0f172a;border-color:#334155;color:#e2e8f0}
.kz-hw-card.is-def{border-color:var(--kz-accent,#0284c7);box-shadow:0 0 0 2px var(--kz-accent-soft,rgba(2,132,199,.15))}
.kz-hw-tags{display:flex;flex-wrap:wrap;gap:6px;align-items:center;align-content:start;font-size:11px;font-weight:750}
.kz-hw-tag{padding:3px 9px;border-radius:999px;background:#f1f5f9;color:#475569;line-height:1.3}
body.kz-os-dark .kz-hw-tag{background:#1e293b;color:#cbd5e1}
.kz-hw-tag.ok{background:#dcfce7;color:#15803d}
body.kz-os-dark .kz-hw-tag.ok{background:rgba(22,163,74,.2);color:#86efac}
.kz-hw-tag.pri{background:var(--kz-accent-soft,rgba(2,132,199,.15));color:var(--kz-accent,#0284c7)}
.kz-hw-acts{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px;align-items:center}
.kz-hw-acts button{height:30px;padding:0 10px;border-radius:9px;border:1px solid #cbd5e1;background:#f8fafc;color:#0f172a;font-family:inherit;font-size:11.5px;font-weight:700;cursor:pointer}
body.kz-os-dark .kz-hw-acts button{background:#1e293b;border-color:#334155;color:#e2e8f0}
.kz-hw-acts button.pri,body.kz-os-dark .kz-hw-acts button.pri{background:var(--kz-accent,#0284c7)!important;border-color:var(--kz-accent,#0284c7)!important;color:#fff!important}
.kz-hw-acts button.del{color:#dc2626;border-color:#fecaca;background:#fef2f2}
body.kz-os-dark .kz-hw-acts button.del{background:rgba(220,38,38,.14);border-color:rgba(220,38,38,.35);color:#fca5a5}
.kz-hw-chks{display:flex;flex-wrap:wrap;gap:14px;align-items:center;font-size:12.5px;font-weight:650;grid-column:1/-1}
.kz-hw-chks label{display:inline-flex;align-items:center;gap:6px;cursor:pointer;flex-direction:row!important}
body.kz-os-dark .kz-hw-chks label,body.kz-os-dark .kz-mod-form label{color:#cbd5e1!important}
body.kz-os-dark .table-wrap,body.kz-os-dark .table-wrap table,body.kz-os-dark .table-wrap tbody{background:#0f172a!important;border-color:#334155!important;color:#e2e8f0!important}
body.kz-os-dark.kz-os-inapp #portalView .module-link span{background:transparent!important;color:#cbd5e1!important}
body.kz-os-dark.kz-os-inapp #portalView .module-link.active span{color:var(--kz-accent,#38bdf8)!important}
.kz-hw-chks input[type="checkbox"]{width:16px;height:16px;margin:0;accent-color:var(--kz-accent,#0284c7)}
.kz-hw-toast{padding:9px 12px;border-radius:11px;font-size:12.5px;font-weight:700;background:#eff6ff;color:#1d4ed8;border:1px solid #bfdbfe;display:none}
body.kz-os-dark .kz-hw-toast{background:rgba(37,99,235,.16);color:#93c5fd;border-color:rgba(59,130,246,.35)}
.kz-hw-toast.show{display:block}
.kz-hw-toast.ok{background:#f0fdf4;color:#15803d;border-color:#bbf7d0}
body.kz-os-dark .kz-hw-toast.ok{background:rgba(22,163,74,.16);color:#86efac;border-color:rgba(34,197,94,.35)}

/* POS Header Printer Pill & Direct Print */
.kz-pos-prtpill{height:34px;padding:0 12px;border-radius:999px;border:1px solid #cbd5e1;background:#fff;color:#0f172a;font-family:inherit;font-size:12px;font-weight:750;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
body.kz-os-dark .kz-pos-prtpill{background:#1e293b;border-color:#334155;color:#f8fafc}
.kz-pos-prtpill .dot{width:8px;height:8px;border-radius:999px;background:#22c55e}

/* Fingerprint Biometric Lock & Scanner Overlay */
#kzBioOverlay{
  position:fixed;inset:0;z-index:2147480950;display:none;align-items:center;justify-content:center;padding:18px;
  background:rgba(5,9,20,.78);backdrop-filter:blur(26px);-webkit-backdrop-filter:blur(26px);
}
#kzBioOverlay.open{display:flex}
.kz-bio-modal{
  width:100%;max-width:380px;border-radius:24px;padding:26px 22px;text-align:center;
  background:rgba(15,23,42,.92);border:1px solid rgba(148,163,184,.28);color:#f8fafc;
  box-shadow:0 30px 70px -18px rgba(0,0,0,.65);display:grid;gap:14px;justify-items:center;
  font-family:"DM Sans",Inter,system-ui,sans-serif;
}
.kz-fp-btn{
  width:96px;height:96px;border-radius:999px;border:2px solid rgba(56,189,248,.55);
  background:radial-gradient(circle at 30% 30%,rgba(56,189,248,.24),rgba(15,23,42,.9));
  color:#38bdf8;display:grid;place-items:center;cursor:pointer;position:relative;
  transition:transform .16s,border-color .2s,color .2s;
}
.kz-fp-btn:hover{transform:scale(1.05)}
.kz-fp-btn.scanning{border-color:#22c55e;color:#4ade80;animation:kzFpPulse 1.1s infinite}
@keyframes kzFpPulse{0%{box-shadow:0 0 0 0 rgba(56,189,248,.5)}70%{box-shadow:0 0 0 22px rgba(56,189,248,0)}100%{box-shadow:0 0 0 0 rgba(56,189,248,0)}}
.kz-fp-pin{display:flex;gap:8px;width:100%;max-width:250px}
.kz-fp-pin input{flex:1;height:38px;border-radius:10px;border:1px solid #334155;background:#0b1120;color:#fff;text-align:center;font-size:15px;letter-spacing:.25em;font-weight:800}
.kz-fp-pin button{height:38px;padding:0 14px;border-radius:10px;border:0;background:var(--kz-accent,#0284c7);color:#fff;font-family:inherit;font-size:12.5px;font-weight:750;cursor:pointer}

/* HRM Biometric Attendance Bar */
.kz-hrm-bio{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:12px 14px;border-radius:15px;border:1px solid #e2e8f0;background:#f8fafc}
body.kz-os-dark .kz-hrm-bio{background:#1e293b;border-color:#334155}
.kz-bio-log{display:flex;flex-wrap:wrap;gap:6px;font-size:11.5px}
.kz-bio-chip{padding:4px 9px;border-radius:999px;background:#dcfce7;color:#15803d;font-weight:700}
body.kz-os-dark .kz-bio-chip{background:rgba(22,163,74,.2);color:#86efac}

/* Dynamic thermal receipt paper width */
body.kz-paper-58mm .kz-rcpt-wrap{width:58mm!important}
@media print{
  body.kz-paper-58mm .kz-rcpt-wrap{width:58mm!important;font-size:11px!important}
  body.kz-paper-80mm .kz-rcpt-wrap{width:80mm!important}
}
</style>
<script id="klynzo-erp-hardware">
(() => {
  if (document.getElementById('kzPrinterHub')) return;
  const PRT_KEY = 'klynzo-erp-printers-v1';
  const BIO_KEY = 'klynzo-erp-biometrics-v1';
  const BIO_LOG_KEY = 'klynzo-erp-bio-punches-v1';
  const HRM_KEY = 'klynzo-erp-hrm-v1';
  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const readJSON = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k) || 'null'); return x ?? d; } catch (e) { return d; } };
  const saveJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const FP_SVG = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"/><path d="M14 13.12c0 2.38 0 6.38-1 8.88"/><path d="M17.29 21.02c.12-.6.43-2.3.5-3.02"/><path d="M2 12a10 10 0 0 1 18-6"/><path d="M2 16h.01"/><path d="M21.8 16c.2-2 .131-5.354 0-6"/><path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"/><path d="M8.65 22c.21-.66.45-1.32.57-2"/><path d="M9 6.8a6 6 0 0 1 9 5.2v2"/></svg>';

  // Live paired hardware handles (kept in session memory)
  const liveDevices = {};

  // ─── PRINTER STORE & ESC/POS ENGINE ─────────────────
  const loadPrinters = () => {
    let list = readJSON(PRT_KEY, null);
    if (!Array.isArray(list) || !list.length) {
      list = [
        { id: 'prt-1', name: 'Front Counter Thermal 80mm', type: 'System Driver', paper: '80mm', ip: '', autoCut: true, drawer: false, autoPrint: false, isDefault: true },
      ];
      saveJSON(PRT_KEY, list);
    }
    return list;
  };
  const getDefaultPrinter = () => {
    const list = loadPrinters();
    return list.find(x => x.isDefault) || list[0];
  };
  const applyPaperClass = () => {
    const def = getDefaultPrinter();
    document.body.classList.remove('kz-paper-58mm', 'kz-paper-80mm');
    if (def?.paper === '58mm') document.body.classList.add('kz-paper-58mm');
    else document.body.classList.add('kz-paper-80mm');
    const pill = $('kzPosPrtName');
    if (pill && def) pill.textContent = def.name + ' (' + def.paper + ')';
  };

  const buildEscPosBytes = (lines, opts = {}) => {
    const enc = new TextEncoder();
    const chunks = [new Uint8Array([0x1B, 0x40])]; // ESC @ init
    chunks.push(new Uint8Array([0x1B, 0x61, 0x01])); // center
    chunks.push(new Uint8Array([0x1B, 0x45, 0x01])); // bold on
    chunks.push(enc.encode((lines[0] || 'KLYNZO ERP') + '\n'));
    chunks.push(new Uint8Array([0x1B, 0x45, 0x00])); // bold off
    chunks.push(new Uint8Array([0x1B, 0x61, 0x00])); // left align
    lines.slice(1).forEach(l => chunks.push(enc.encode(l + '\n')));
    chunks.push(enc.encode('\n\n\n'));
    if (opts.autoCut) chunks.push(new Uint8Array([0x1D, 0x56, 0x42, 0x00])); // GS V 66 0 cut
    if (opts.drawer) chunks.push(new Uint8Array([0x1B, 0x70, 0x00, 0x19, 0xFA])); // cash drawer kick
    const len = chunks.reduce((s, c) => s + c.length, 0);
    const out = new Uint8Array(len);
    let off = 0;
    chunks.forEach(c => { out.set(c, off); off += c.length; });
    return out;
  };

  const sendRawThermal = async (prt, lines) => {
    const bytes = buildEscPosBytes(lines, prt);
    const handle = liveDevices[prt.id];
    if (handle?.kind === 'usb' && handle.device) {
      const dev = handle.device;
      if (!dev.opened) await dev.open();
      if (!dev.configuration) await dev.selectConfiguration(1);
      const iface = dev.configuration.interfaces[0];
      await dev.claimInterface(iface.interfaceNumber);
      const ep = iface.alternate.endpoints.find(e => e.direction === 'out');
      if (ep) { await dev.transferOut(ep.endpointNumber, bytes); return 'Printed via USB Thermal (' + prt.name + ')'; }
    }
    if (handle?.kind === 'ble' && handle.char) {
      for (let i = 0; i < bytes.length; i += 100) {
        await handle.char.writeValue(bytes.slice(i, i + 100));
      }
      return 'Printed via Bluetooth Thermal (' + prt.name + ')';
    }
    return null;
  };

  const showToast = (id, msg, ok) => {
    const el = $(id); if (!el) return;
    el.textContent = msg;
    el.className = 'kz-hw-toast show' + (ok ? ' ok' : '');
    clearTimeout(el._t);
    el._t = setTimeout(() => el.classList.remove('show'), 4500);
  };

  const pairPrinterHardware = async prt => {
    if (prt.type === 'USB Thermal (WebUSB)') {
      if (!navigator.usb) return showToast('kzPrtToast', 'WebUSB requires Chrome/Edge on Desktop or Android. You can still print via System Driver.', false);
      try {
        const device = await navigator.usb.requestDevice({ filters: [] });
        liveDevices[prt.id] = { kind: 'usb', device };
        showToast('kzPrtToast', 'USB Thermal Printer connected: ' + (device.productName || prt.name), true);
        renderPrinters();
      } catch (e) { showToast('kzPrtToast', 'USB pairing cancelled or blocked.', false); }
    } else if (prt.type === 'Bluetooth Thermal (BLE)') {
      if (!navigator.bluetooth) return showToast('kzPrtToast', 'Web Bluetooth requires Chrome/Edge over HTTPS. You can use System Driver for OS printers.', false);
      try {
        const svcs = ['000018f0-0000-1000-8000-00805f9b34fb', 'e7810a71-73ae-499d-8c15-faa9aef0c3f2', '49535343-fe7d-4ae5-8fa9-9fafd205e455'];
        const dev = await navigator.bluetooth.requestDevice({ acceptAllDevices: true, optionalServices: svcs });
        const srv = await dev.gatt.connect();
        let ch = null;
        for (const s of svcs) {
          try {
            const service = await srv.getPrimaryService(s);
            const chars = await service.getCharacteristics();
            ch = chars.find(c => c.properties.write || c.properties.writeWithoutResponse);
            if (ch) break;
          } catch (e) {}
        }
        liveDevices[prt.id] = { kind: 'ble', device: dev, char: ch };
        showToast('kzPrtToast', 'Bluetooth Printer paired: ' + (dev.name || prt.name), true);
        renderPrinters();
      } catch (e) { showToast('kzPrtToast', 'Bluetooth pairing cancelled.', false); }
    } else {
      showToast('kzPrtToast', prt.name + ' is configured (' + prt.type + (prt.ip ? ' · ' + prt.ip : '') + '). Ready for thermal receipt printing!', true);
    }
  };

  const triggerTestPrint = async prt => {
    const cfg = readJSON('klynzo-erp-settings-v1', {});
    const biz = cfg.biz || 'KLYNZO';
    const lines = [
      biz.toUpperCase(),
      '------------------------------',
      'POS PRINTER TEST RECEIPT',
      'Printer : ' + prt.name,
      'Type    : ' + prt.type,
      'Paper   : ' + prt.paper,
      'Time    : ' + new Date().toLocaleString(),
      '------------------------------',
      'Status  : READY TO PRINT OK',
    ];
    const direct = await sendRawThermal(prt, lines);
    if (direct) return showToast('kzPrtToast', direct, true);
    // Formatted thermal receipt preview via #kzPosModal
    const m = $('kzPosModal'), b = $('kzRcptBody');
    if (m && b) {
      b.innerHTML =
        '<div class="kz-rcpt-hd"><h3>' + esc(biz) + '</h3><p>POS Thermal Test · ' + esc(prt.paper) + '</p></div>' +
        '<div class="kz-rcpt-meta"><span>Printer: ' + esc(prt.name) + '</span><span>' + esc(prt.type) + '</span></div>' +
        '<div class="kz-rcpt-items"><div><span>Test Line 1 (Auto-cut: ' + (prt.autoCut ? 'ON' : 'OFF') + ')</span><b>OK</b></div><div><span>Cash Drawer Pulse: ' + (prt.drawer ? 'ON' : 'OFF') + '</span><b>OK</b></div></div>' +
        '<div class="kz-rcpt-tot"><span>Receipt Ref</span><b>KZ-TEST-01</b></div>' +
        '<div class="kz-rcpt-ft">' + esc(cfg.footer || 'Thank you for shopping with Klynzo!') + '</div>';
      m.classList.add('open');
      showToast('kzPrtToast', 'Thermal test receipt opened (' + prt.paper + '). Click Print Receipt to send to printer.', true);
    }
  };

  // ─── FINGERPRINT / BIOMETRIC ENGINE (WebAuthn + Salted SHA-256 PIN) ──
  const WEAK_PINS = new Set(['0000','1111','2222','3333','4444','5555','6666','7777','8888','9999','1234','4321','123456','654321','000000','111111','0123','3210','2580']);
  const genSalt = () => Array.from(crypto.getRandomValues(new Uint8Array(16))).map(b => b.toString(16).padStart(2, '0')).join('');
  const sha256Hex = async (str) => {
    const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(str));
    return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
  };
  const ctEq = (a, b) => {
    if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
    let diff = 0;
    for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
    return diff === 0;
  };
  const isStrongPin = p => /^\d{4,8}$/.test(p) && !WEAK_PINS.has(p);
  const hashBioPin = async (pin) => {
    const pinSalt = genSalt();
    const pinHash = await sha256Hex(pinSalt + ':' + pin);
    return { pinSalt, pinHash };
  };
  const checkBioPin = async (pin, bio) => {
    if (!bio?.pinSalt || !bio?.pinHash) return false;
    const h = await sha256Hex(bio.pinSalt + ':' + pin);
    return ctEq(h, bio.pinHash);
  };

  const loadBio = () => {
    const d = readJSON(BIO_KEY, null);
    if (!d || typeof d !== 'object') {
      const init = { pinSalt: '', pinHash: '', autoLock: false, creds: [], failCount: 0, lockUntil: 0 };
      saveJSON(BIO_KEY, init);
      return init;
    }
    return { pinSalt: '', pinHash: '', autoLock: false, creds: [], failCount: 0, lockUntil: 0, ...d };
  };
  // Migrate or drop any legacy plaintext PIN automatically
  (async () => {
    const b = loadBio();
    if (typeof b.pin === 'string') {
      const legacy = b.pin.trim();
      delete b.pin;
      if (isStrongPin(legacy) && !b.pinHash) {
        const hp = await hashBioPin(legacy);
        b.pinSalt = hp.pinSalt; b.pinHash = hp.pinHash;
      }
      saveJSON(BIO_KEY, b);
    }
  })();

  const b64 = buf => btoa(String.fromCharCode(...new Uint8Array(buf)));
  const fromB64 = str => Uint8Array.from(atob(str), c => c.charCodeAt(0));

  const webAuthnAvailable = async () => {
    try {
      return !!(window.PublicKeyCredential && navigator.credentials && await PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable());
    } catch (e) { return false; }
  };

  const enrollFingerprint = async (label, role, staffName) => {
    const bio = loadBio();
    const hasPlatform = await webAuthnAvailable();
    let credId = '', mode = 'Device Sensor';
    if (hasPlatform && location.protocol === 'https:') {
      try {
        const chal = crypto.getRandomValues(new Uint8Array(32));
        const uid = crypto.getRandomValues(new Uint8Array(16));
        const cred = await navigator.credentials.create({
          publicKey: {
            challenge: chal,
            rp: { name: 'Klynzo Seller ERP', id: location.hostname },
            user: { id: uid, name: (staffName || label || 'admin') + '@klynzo.erp', displayName: label || 'Admin Fingerprint' },
            pubKeyCredParams: [{ alg: -7, type: 'public-key' }, { alg: -257, type: 'public-key' }],
            authenticatorSelection: { authenticatorAttachment: 'platform', userVerification: 'required' },
            timeout: 45000,
          }
        });
        if (cred?.rawId) { credId = b64(cred.rawId); mode = 'WebAuthn Hardware'; }
      } catch (e) {
        return showToast('kzBioToast', 'Biometric enrollment cancelled or unavailable on this device.', false);
      }
    }
    const entry = {
      id: 'fp-' + Date.now(),
      label: label || 'Admin Fingerprint',
      role: role || 'ERP Unlock',
      staff: staffName || '',
      credId,
      mode,
      createdAt: new Date().toISOString().slice(0, 10),
    };
    bio.creds.unshift(entry);
    saveJSON(BIO_KEY, bio);
    renderBio();
    renderHrmBio();
    showToast('kzBioToast', 'Fingerprint enrolled: ' + entry.label + ' (' + mode + ')', true);
    return entry;
  };

  const verifyFingerprint = async (targetCredId) => {
    const bio = loadBio();
    const hwCreds = bio.creds.filter(c => c.credId && (!targetCredId || c.credId === targetCredId));
    if (hwCreds.length && window.PublicKeyCredential && navigator.credentials && location.protocol === 'https:') {
      try {
        const chal = crypto.getRandomValues(new Uint8Array(32));
        const assertion = await navigator.credentials.get({
          publicKey: {
            challenge: chal,
            allowCredentials: hwCreds.map(c => ({ id: fromB64(c.credId), type: 'public-key', transports: ['internal'] })),
            userVerification: 'required',
            timeout: 45000,
          }
        });
        return { ok: !!assertion, reason: assertion ? '' : 'cancelled' };
      } catch (e) {
        return { ok: false, reason: 'failed' };
      }
    }
    // Fail closed: never bypass verification when no hardware WebAuthn credential is enrolled
    return { ok: false, reason: 'no_hardware' };
  };

  // ─── BUILD HARDWARE SECTIONS INSIDE SETTINGS VIEW ───
  const setView = $('settingsView');
  if (setView) {
    const prtSec = document.createElement('div');
    prtSec.id = 'kzPrinterHub'; prtSec.className = 'kz-hw-sec';
    prtSec.innerHTML =
      '<div class="kz-hw-hd"><h3>POS Thermal Printers</h3><span style="font-size:12px;opacity:.7">USB (WebUSB) · Bluetooth (BLE) · LAN · 58mm / 80mm ESC/POS</span></div>' +
      '<div id="kzPrtToast" class="kz-hw-toast"></div>' +
      '<form class="kz-mod-form" id="kzPrtForm">' +
        '<label>Printer Name<input name="name" required placeholder="e.g. Counter Xprinter 80mm"></label>' +
        '<label>Connection<select name="type"><option>USB Thermal (WebUSB)</option><option>Bluetooth Thermal (BLE)</option><option>LAN / IP (Port 9100)</option><option>System Driver</option></select></label>' +
        '<label>Paper Size<select name="paper"><option>80mm</option><option>58mm</option><option>A4</option></select></label>' +
        '<label>IP : Port (LAN)<input name="ip" placeholder="192.168.1.200:9100"></label>' +
        '<button type="submit">+ Add Printer</button>' +
        '<div class="kz-hw-chks">' +
          '<label><input type="checkbox" name="autoCut" checked> Auto-cut paper</label>' +
          '<label><input type="checkbox" name="drawer"> Open Cash Drawer</label>' +
          '<label><input type="checkbox" name="autoPrint"> Auto-print on POS checkout</label>' +
        '</div>' +
      '</form>' +
      '<div class="kz-hw-grid" id="kzPrtList"></div>';
    setView.appendChild(prtSec);

    const bioSec = document.createElement('div');
    bioSec.id = 'kzBioHub'; bioSec.className = 'kz-hw-sec';
    bioSec.innerHTML =
      '<div class="kz-hw-hd"><h3>Fingerprint &amp; Biometric Security</h3><button type="button" class="kz-po-btn pri" id="kzBioLockNow">Lock ERP Now</button></div>' +
      '<div id="kzBioToast" class="kz-hw-toast"></div>' +
      '<form class="kz-mod-form" id="kzBioForm">' +
        '<label>Fingerprint Label<input name="label" required placeholder="e.g. Owner Touch ID / Counter Scanner"></label>' +
        '<label>Usage<select name="role"><option>ERP Unlock</option><option>POS Refund Approval</option><option>Staff Attendance</option></select></label>' +
        '<label>Fallback Lock PIN (4–8 digits)<input name="pin" id="kzBioPinIn" type="password" inputmode="numeric" maxlength="8" autocomplete="new-password" placeholder="Set 4–8 digit PIN"></label>' +
        '<button type="submit">Scan &amp; Enroll Fingerprint</button>' +
      '</form>' +
      '<div class="kz-hw-grid" id="kzBioList"></div>';
    setView.appendChild(bioSec);
  }

  const renderPrinters = () => {
    const el = $('kzPrtList'); if (!el) return;
    const list = loadPrinters();
    el.innerHTML = list.map(pr => {
      const live = !!liveDevices[pr.id];
      return '<div class="kz-hw-card' + (pr.isDefault ? ' is-def' : '') + '">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><b style="font-size:14px">' + esc(pr.name) + '</b><span class="kz-hw-tag ' + (live ? 'ok' : (pr.isDefault ? 'pri' : '')) + '">' + (live ? 'Connected' : (pr.isDefault ? 'Default' : 'Saved')) + '</span></div>' +
        '<div class="kz-hw-tags"><span class="kz-hw-tag">' + esc(pr.type) + '</span><span class="kz-hw-tag">' + esc(pr.paper) + '</span>' + (pr.autoCut ? '<span class="kz-hw-tag">Auto-Cut</span>' : '') + (pr.drawer ? '<span class="kz-hw-tag">Cash Drawer</span>' : '') + (pr.autoPrint ? '<span class="kz-hw-tag ok">Auto-Print</span>' : '') + (pr.ip ? '<span class="kz-hw-tag">' + esc(pr.ip) + '</span>' : '') + '</div>' +
        '<div class="kz-hw-acts">' +
          '<button type="button" class="pri" data-ppair="' + esc(pr.id) + '">Pair</button>' +
          '<button type="button" data-ptest="' + esc(pr.id) + '">Test Print</button>' +
          (!pr.isDefault ? '<button type="button" data-pdef="' + esc(pr.id) + '">Set Default</button>' : '') +
          (list.length > 1 ? '<button type="button" class="del" data-pdel="' + esc(pr.id) + '">Delete</button>' : '') +
        '</div>' +
      '</div>';
    }).join('');
    applyPaperClass();
  };

  const renderBio = () => {
    const el = $('kzBioList'); if (!el) return;
    const bio = loadBio();
    if ($('kzBioPinIn')) {
      $('kzBioPinIn').value = '';
      $('kzBioPinIn').placeholder = bio.pinHash ? 'Configured (hashed) — enter to change' : 'Set 4–8 digit PIN';
    }
    el.innerHTML = bio.creds.length ? bio.creds.map(c =>
      '<div class="kz-hw-card">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><b style="font-size:14px">' + esc(c.label) + '</b><span class="kz-hw-tag ok">' + esc(c.mode) + '</span></div>' +
        '<div class="kz-hw-tags"><span class="kz-hw-tag pri">' + esc(c.role) + '</span>' + (c.staff ? '<span class="kz-hw-tag">' + esc(c.staff) + '</span>' : '') + '<span class="kz-hw-tag">' + esc(c.createdAt) + '</span></div>' +
        '<div class="kz-hw-acts">' +
          '<button type="button" class="pri" data-bver="' + esc(c.id) + '">Verify</button>' +
          '<button type="button" class="del" data-bdel="' + esc(c.id) + '">Remove</button>' +
        '</div>' +
      '</div>'
    ).join('') : '<div class="kz-hw-card" style="grid-column:1/-1;text-align:center;opacity:.75">No fingerprints enrolled yet. Click <b>Scan &amp; Enroll Fingerprint</b> above to register Touch ID, Face ID, Android Fingerprint, or Windows Hello.</div>';
  };

  // ─── BIOMETRIC LOCK / VERIFICATION OVERLAY ──────────
  const bioOv = document.createElement('div');
  bioOv.id = 'kzBioOverlay';
  bioOv.innerHTML =
    '<div class="kz-bio-modal">' +
      '<div style="font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#38bdf8" id="kzBioModeLbl">KLYNZO BIOMETRIC SECURITY</div>' +
      '<h3 style="margin:0;font-size:20px;font-weight:800" id="kzBioTitle">ERP Workspace Locked</h3>' +
      '<p style="margin:0;font-size:13px;color:#94a3b8" id="kzBioSub">Touch the fingerprint sensor to verify your identity</p>' +
      '<button type="button" class="kz-fp-btn" id="kzFpScanBtn" aria-label="Verify fingerprint">' + FP_SVG + '</button>' +
      '<div style="font-size:12.5px;font-weight:700;min-height:18px;color:#4ade80" id="kzBioStatus"></div>' +
      '<div class="kz-fp-pin" id="kzBioPinRow"><input type="password" inputmode="numeric" id="kzBioPinChk" maxlength="8" autocomplete="off" placeholder="Enter PIN"><button type="button" id="kzBioPinGo">Unlock</button></div>' +
      '<button type="button" id="kzBioCancel" style="border:0;background:transparent;color:#94a3b8;font-size:12.5px;cursor:pointer;display:none">Cancel</button>' +
    '</div>';
  document.body.appendChild(bioOv);

  let bioOnSuccess = null, bioCanCancel = false, bioSetupMode = false, bioTimer = null;
  const clearBioTimer = () => { if (bioTimer) { clearInterval(bioTimer); bioTimer = null; } };
  const updateCooldownUi = () => {
    const bio = loadBio();
    const rem = Math.ceil(((bio.lockUntil || 0) - Date.now()) / 1000);
    if (rem > 0) {
      $('kzBioPinGo').disabled = true;
      $('kzBioPinChk').disabled = true;
      $('kzBioStatus').style.color = '#f87171';
      $('kzBioStatus').textContent = 'Too many wrong attempts. Try again in ' + rem + 's.';
      if (!bioTimer) {
        bioTimer = setInterval(() => {
          const left = Math.ceil(((loadBio().lockUntil || 0) - Date.now()) / 1000);
          if (left <= 0) {
            clearBioTimer();
            $('kzBioPinGo').disabled = false;
            $('kzBioPinChk').disabled = false;
            $('kzBioStatus').textContent = '';
          } else {
            $('kzBioStatus').style.color = '#f87171';
            $('kzBioStatus').textContent = 'Too many wrong attempts. Try again in ' + left + 's.';
          }
        }, 500);
      }
      return true;
    }
    clearBioTimer();
    $('kzBioPinGo').disabled = false;
    $('kzBioPinChk').disabled = false;
    return false;
  };
  const openBioModal = (title, sub, allowCancel, onSuccess) => {
    const bio = loadBio();
    const hasHw = bio.creds.some(c => !!c.credId);
    const hasPin = !!(bio.pinSalt && bio.pinHash);
    bioOnSuccess = onSuccess;
    bioSetupMode = !allowCancel && !hasPin && !hasHw;
    bioCanCancel = allowCancel || bioSetupMode;
    clearBioTimer();
    $('kzBioPinChk').value = '';
    if (bioSetupMode) {
      $('kzBioModeLbl').textContent = 'FIRST-TIME SECURITY SETUP';
      $('kzBioTitle').textContent = 'Set a Custom Lock PIN';
      $('kzBioSub').textContent = 'Create a strong 4–8 digit PIN before locking your ERP workspace. Weak PINs like 1234 are blocked.';
      $('kzFpScanBtn').style.display = 'none';
      $('kzBioPinChk').placeholder = 'New 4–8 digit PIN';
      $('kzBioPinGo').textContent = 'Save & Lock';
      $('kzBioPinRow').style.display = 'flex';
      $('kzBioCancel').style.display = 'inline-block';
      $('kzBioStatus').textContent = '';
    } else {
      $('kzBioModeLbl').textContent = 'KLYNZO BIOMETRIC SECURITY';
      $('kzBioTitle').textContent = title;
      $('kzBioSub').textContent = sub;
      $('kzFpScanBtn').style.display = '';
      $('kzBioPinChk').placeholder = 'Enter PIN';
      $('kzBioPinGo').textContent = 'Unlock';
      $('kzBioPinRow').style.display = allowCancel ? 'none' : (hasPin ? 'flex' : 'none');
      $('kzBioCancel').style.display = allowCancel ? 'inline-block' : 'none';
      $('kzBioStatus').textContent = '';
      if (!allowCancel) updateCooldownUi();
    }
    bioOv.classList.add('open');
  };
  const closeBioModal = () => { clearBioTimer(); bioOv.classList.remove('open'); $('kzFpScanBtn').classList.remove('scanning'); };

  $('kzFpScanBtn').addEventListener('click', async () => {
    const btn = $('kzFpScanBtn');
    btn.classList.add('scanning');
    $('kzBioStatus').style.color = '#38bdf8';
    $('kzBioStatus').textContent = 'Verifying biometric credential…';
    const res = await verifyFingerprint();
    setTimeout(() => {
      btn.classList.remove('scanning');
      if (res.ok) {
        const b = loadBio(); b.failCount = 0; b.lockUntil = 0; saveJSON(BIO_KEY, b);
        $('kzBioStatus').style.color = '#4ade80';
        $('kzBioStatus').textContent = 'Verified';
        setTimeout(() => { closeBioModal(); bioOnSuccess?.(); }, 240);
      } else if (res.reason === 'no_hardware') {
        $('kzBioStatus').style.color = '#fbbf24';
        $('kzBioStatus').textContent = 'No hardware biometric enrolled on this device — unlock with your custom PIN or enroll Touch ID / Fingerprint in Settings.';
      } else {
        $('kzBioStatus').style.color = '#f87171';
        $('kzBioStatus').textContent = 'Biometric verification cancelled or failed. Try again or use your custom PIN.';
      }
    }, 320);
  });
  $('kzBioPinGo').addEventListener('click', async () => {
    const pin = $('kzBioPinChk').value.trim();
    if (bioSetupMode) {
      if (!isStrongPin(pin)) {
        $('kzBioStatus').style.color = '#f87171';
        $('kzBioStatus').textContent = 'Choose a strong 4–8 digit PIN (common sequences like 1234 or 0000 are blocked).';
        return;
      }
      const bio = loadBio();
      const hp = await hashBioPin(pin);
      bio.pinSalt = hp.pinSalt; bio.pinHash = hp.pinHash; bio.failCount = 0; bio.lockUntil = 0;
      delete bio.pin;
      saveJSON(BIO_KEY, bio);
      renderBio();
      openBioModal('ERP Workspace Locked', 'Touch the fingerprint sensor or enter your custom PIN to unlock', false, null);
      $('kzBioStatus').style.color = '#4ade80';
      $('kzBioStatus').textContent = 'Custom PIN saved & workspace locked.';
      return;
    }
    if (updateCooldownUi()) return;
    const bio = loadBio();
    const ok = await checkBioPin(pin, bio);
    if (ok) {
      bio.failCount = 0; bio.lockUntil = 0; saveJSON(BIO_KEY, bio);
      closeBioModal(); bioOnSuccess?.();
    } else {
      bio.failCount = (bio.failCount || 0) + 1;
      $('kzBioPinChk').value = '';
      if (bio.failCount >= 5) {
        bio.failCount = 0;
        bio.lockUntil = Date.now() + 30000;
        saveJSON(BIO_KEY, bio);
        updateCooldownUi();
      } else {
        saveJSON(BIO_KEY, bio);
        $('kzBioStatus').style.color = '#f87171';
        $('kzBioStatus').textContent = 'Incorrect PIN (' + (5 - bio.failCount) + ' attempts remaining).';
      }
    }
  });
  $('kzBioCancel').addEventListener('click', () => { if (bioCanCancel) closeBioModal(); });

  // Add Lock button to OS Topbar & Account Popover
  const tr = document.querySelector('#kzOsTopbar .kz-os-tr');
  const thBtn = $('kzOsThemeBtn');
  if (tr && !$('kzOsLockBtn')) {
    const lb = document.createElement('button');
    lb.id = 'kzOsLockBtn'; lb.type = 'button'; lb.className = 'kz-os-ibtn';
    lb.title = 'Fingerprint Lock ERP'; lb.textContent = '🔒';
    tr.insertBefore(lb, thBtn || tr.firstChild);
    lb.addEventListener('click', () => openBioModal('ERP Workspace Locked', 'Touch the fingerprint sensor or enter your custom PIN to unlock', false, null));
  }

  // ─── POS TERMINAL PRINTER PILL & DIRECT PRINT ───────
  const posView = $('posView');
  if (posView) {
    const hd = posView.querySelector('.kz-pos-hd, .kz-mod-hd, h2')?.parentElement;
    if (hd && !$('kzPosPrtBtn')) {
      const pb = document.createElement('button');
      pb.id = 'kzPosPrtBtn'; pb.type = 'button'; pb.className = 'kz-pos-prtpill';
      pb.innerHTML = '<span class="dot"></span><span>🖨 <span id="kzPosPrtName">Printer</span></span>';
      pb.addEventListener('click', () => {
        const navSet = document.querySelector('#moduleNav [data-module="settings"]');
        if (navSet) navSet.click();
        setTimeout(() => $('kzPrinterHub')?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 180);
      });
      hd.appendChild(pb);
    }
  }
  const rcptBtns = document.querySelector('#kzPosModal .kz-rcpt-btns');
  if (rcptBtns && !$('kzRcptDirect')) {
    const db = document.createElement('button');
    db.id = 'kzRcptDirect'; db.type = 'button'; db.textContent = '⚡ Thermal Print';
    db.style.cssText = 'background:#0284c7;color:#fff;border:0';
    rcptBtns.appendChild(db);
    db.addEventListener('click', async () => {
      const def = getDefaultPrinter();
      const txtLines = ($('kzRcptBody')?.innerText || '').split('\n').map(s => s.trim()).filter(Boolean);
      const sent = def ? await sendRawThermal(def, txtLines) : null;
      if (!sent) window.print();
    });
  }

  // ─── HRM BIOMETRIC STAFF ATTENDANCE BAR ─────────────
  const renderHrmBio = () => {
    const sel = $('kzHrmBioStaff'), logEl = $('kzHrmBioLog');
    if (!sel || !logEl) return;
    const staff = readJSON(HRM_KEY, []);
    const bio = loadBio();
    const enrolledSet = new Set(bio.creds.filter(c => c.staff).map(c => c.staff));
    sel.innerHTML = staff.length ? staff.map(s => '<option value="' + esc(s.name) + '">' + esc(s.name) + (enrolledSet.has(s.name) ? ' (👆 Enrolled)' : '') + '</option>').join('') : '<option value="Admin">Admin</option>';
    const logs = readJSON(BIO_LOG_KEY, []).slice(0, 5);
    logEl.innerHTML = logs.length ? logs.map(l => '<span class="kz-bio-chip">👆 ' + esc(l.staff) + ' · ' + esc(l.time) + '</span>').join('') : '<span style="font-size:12px;opacity:.65">No biometric punches today.</span>';
  };
  const hrmView = $('hrmView');
  if (hrmView && !$('kzHrmBioBar')) {
    const hb = document.createElement('div');
    hb.id = 'kzHrmBioBar'; hb.className = 'kz-hrm-bio';
    hb.innerHTML =
      '<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">' +
        '<b style="font-size:13.5px">👆 Biometric Attendance</b>' +
        '<select id="kzHrmBioStaff" style="height:34px;border-radius:9px;border:1px solid #cbd5e1;padding:0 10px;font-size:12.5px"></select>' +
        '<button type="button" class="kz-po-btn" id="kzHrmEnrollBtn" style="height:34px">Enroll Fingerprint</button>' +
        '<button type="button" class="kz-po-btn pri" id="kzHrmPunchBtn" style="height:34px">✓ Biometric Punch-In</button>' +
      '</div>' +
      '<div class="kz-bio-log" id="kzHrmBioLog"></div>';
    hrmView.insertBefore(hb, $('kzHrmForm'));
    $('kzHrmEnrollBtn').addEventListener('click', () => {
      const nm = $('kzHrmBioStaff').value || 'Staff';
      enrollFingerprint(nm + ' Fingerprint', 'Staff Attendance', nm);
    });
    $('kzHrmPunchBtn').addEventListener('click', () => {
      const nm = $('kzHrmBioStaff').value || 'Staff';
      openBioModal('Biometric Attendance Punch', 'Verify fingerprint for ' + nm, true, () => {
        const staff = readJSON(HRM_KEY, []);
        const today = new Date().toISOString().slice(0, 10);
        const hit = staff.find(s => s.name === nm);
        if (hit) {
          if (!hit.att) hit.att = {};
          hit.att[today] = 'Present';
          saveJSON(HRM_KEY, staff);
        }
        const logs = readJSON(BIO_LOG_KEY, []);
        const tstr = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        logs.unshift({ staff: nm, time: tstr, date: today });
        saveJSON(BIO_LOG_KEY, logs.slice(0, 20));
        renderHrmBio();
        if (document.body.classList.contains('kz-ent-mode')) window.KlynzoEnt?.rerender();
        else document.querySelector('#moduleNav [data-module="hrm"]')?.click();
      });
    });
    if ($('kzHrmRows')) new MutationObserver(renderHrmBio).observe($('kzHrmRows'), { childList: true });
  }

  // ─── WIRE SETTINGS FORMS & BUTTONS ──────────────────
  $('kzPrtForm')?.addEventListener('submit', e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const list = loadPrinters();
    list.unshift({
      id: 'prt-' + Date.now(),
      name: String(fd.get('name')).trim(),
      type: String(fd.get('type')),
      paper: String(fd.get('paper')),
      ip: String(fd.get('ip') || '').trim(),
      autoCut: !!fd.get('autoCut'),
      drawer: !!fd.get('drawer'),
      autoPrint: !!fd.get('autoPrint'),
      isDefault: false,
    });
    saveJSON(PRT_KEY, list);
    e.target.reset();
    renderPrinters();
    showToast('kzPrtToast', 'POS Printer added! Click ⚡ Pair or 🖨 Test Print.', true);
  });
  $('kzPrtList')?.addEventListener('click', e => {
    const list = loadPrinters();
    const pair = e.target.closest('[data-ppair]');
    if (pair) { const pr = list.find(x => x.id === pair.dataset.ppair); if (pr) pairPrinterHardware(pr); return; }
    const tst = e.target.closest('[data-ptest]');
    if (tst) { const pr = list.find(x => x.id === tst.dataset.ptest); if (pr) triggerTestPrint(pr); return; }
    const def = e.target.closest('[data-pdef]');
    if (def) { list.forEach(x => { x.isDefault = x.id === def.dataset.pdef; }); saveJSON(PRT_KEY, list); renderPrinters(); return; }
    const del = e.target.closest('[data-pdel]');
    if (del) {
      const next = list.filter(x => x.id !== del.dataset.pdel);
      if (next.length && !next.some(x => x.isDefault)) next[0].isDefault = true;
      saveJSON(PRT_KEY, next); renderPrinters();
    }
  });

  $('kzBioForm')?.addEventListener('submit', async e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const pin = String(fd.get('pin') || '').trim();
    if (pin) {
      if (!isStrongPin(pin)) {
        showToast('kzBioToast', 'Choose a strong 4–8 digit PIN (common PINs like 1234 or 0000 are blocked).', false);
        return;
      }
      const b = loadBio();
      const hp = await hashBioPin(pin);
      b.pinSalt = hp.pinSalt; b.pinHash = hp.pinHash; b.failCount = 0; b.lockUntil = 0;
      delete b.pin;
      saveJSON(BIO_KEY, b);
    }
    enrollFingerprint(String(fd.get('label')).trim(), String(fd.get('role')), '');
    e.target.reset();
  });
  $('kzBioLockNow')?.addEventListener('click', () => openBioModal('ERP Workspace Locked', 'Touch the fingerprint sensor or enter your custom PIN to unlock', false, null));
  $('kzBioList')?.addEventListener('click', e => {
    const ver = e.target.closest('[data-bver]');
    if (ver) {
      const bio = loadBio(); const c = bio.creds.find(x => x.id === ver.dataset.bver);
      if (c) openBioModal('Verify Fingerprint', 'Testing biometric credential: ' + c.label, true, () => showToast('kzBioToast', 'Fingerprint verified successfully: ' + c.label, true));
      return;
    }
    const del = e.target.closest('[data-bdel]');
    if (del) { const bio = loadBio(); bio.creds = bio.creds.filter(x => x.id !== del.dataset.bdel); saveJSON(BIO_KEY, bio); renderBio(); renderHrmBio(); }
  });

  // Ensure switching to HRM/Sales/Store/POS via sidebar cleanly hides OS extra views
  const OS_EXTRA_IDS = ['purchaseView','shipmentView','marketingView','marketView','accountingView','tasksView','excelView','calculatorView','chatView','supportView','notesView','settingsView'];
  document.addEventListener('click', e => {
    const btn = e.target.closest('#moduleNav [data-module]');
    if (!btn) return;
    const mod = btn.dataset.module;
    if (!OS_EXTRA_IDS.includes(mod + 'View')) {
      OS_EXTRA_IDS.forEach(vid => $(vid)?.classList.add('hide'));
      const tt = $('kzOsTopTitle');
      if (tt) tt.textContent = btn.title || mod.toUpperCase();
    }
  }, true);

  renderPrinters();
  renderBio();
  renderHrmBio();
  window.KlynzoHW = {
    pairPrinter: pr => pairPrinterHardware(pr),
    testPrint: pr => triggerTestPrint(pr),
    enrollFingerprint: async (label, role, staffName) => { await enrollFingerprint(label, role, staffName); window.KlynzoEnt?.rerender(); },
    openLock: () => openBioModal('ERP Workspace Locked', 'Touch the fingerprint sensor or enter your PIN to unlock', false, null),
    renderPrinters,
    renderBio,
    renderHrmBio,
  };
})();
</script>
"""
if 'id="klynzo-erp-hardware"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for ERP Hardware")
    html = html.replace("</body>", hw_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
