"""Upgrade Klynzo ERP Sales & POS with a complete Barcode & QR Scanner Suite:
- Live Camera Barcode/QR Scanner modal (getUserMedia + native BarcodeDetector API for EAN-13, EAN-8, CODE-128, CODE-39, UPC-A, QR)
- Automatic USB / Bluetooth HID Barcode Scanner Gun listener (rapid keystroke burst capture even without focusing search box)
- Enter-to-scan inside #kzEposQ search input
- Web Audio API crisp supermarket POS beep feedback + Continuous Scan Mode + Camera Switch
- Custom Barcode-to-Product SKU Mapper (persisted in localStorage) + 1-click Test Scan simulator + Recent Scan Log
- Enforces Admin Control POS policies (max discount %, beep enabled, HID enabled) from klynzo-admin-control-v1
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

scanner_block = r"""<style id="klynzo-pos-scanner-style">
.kz-scan-btn{
  display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 13px;border-radius:10px;
  border:1px solid rgba(37,99,235,.32);background:linear-gradient(120deg,#1d4ed8,#2563eb);
  color:#fff;font:750 12.5px/1 inherit;cursor:pointer;white-space:nowrap;
  box-shadow:0 8px 18px -10px rgba(37,99,235,.7);transition:transform .12s ease;
}
.kz-scan-btn:hover{transform:translateY(-1px)}
.kz-hid-pill{
  display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 11px;border-radius:999px;
  background:#ecfdf5;border:1px solid #a7f3d0;color:#047857;font:750 11.5px/1 inherit;cursor:pointer;white-space:nowrap;
}
.kz-hid-pill::before{content:"";width:7px;height:7px;border-radius:50%;background:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.22)}
.kz-hid-pill.off{background:#f1f5f9;border-color:#cbd5e1;color:#64748b}
.kz-hid-pill.off::before{background:#94a3b8;box-shadow:none}
body.kz-os-dark .kz-hid-pill{background:rgba(16,185,129,.16);border-color:rgba(16,185,129,.35);color:#6ee7b7}
body.kz-os-dark .kz-hid-pill.off{background:rgba(148,163,184,.12);border-color:rgba(148,163,184,.25);color:#94a3b8}

#kzPosScanModal{
  position:fixed;inset:0;z-index:2147482600;display:none;place-items:center;padding:16px;
  background:rgba(2,6,23,.68);backdrop-filter:blur(10px);
  font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;
}
#kzPosScanModal.open{display:grid}
.kz-scm-card{
  width:min(820px,96vw);max-height:92vh;overflow-y:auto;border-radius:22px;
  background:#fff;color:#0f172a;border:1px solid #e2e8f0;
  box-shadow:0 32px 80px -24px rgba(2,6,23,.55);display:grid;gap:14px;padding:18px 20px;
}
body.kz-os-dark .kz-scm-card{background:#0f172a;color:#f8fafc;border-color:#1e293b}
.kz-scm-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.kz-scm-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:16px;align-items:start}
@media(max-width:740px){.kz-scm-grid{grid-template-columns:1fr}}
.kz-scm-view{
  position:relative;aspect-ratio:4/3;border-radius:16px;overflow:hidden;
  background:radial-gradient(circle at 50% 40%,#1e293b,#020617);
  border:1.5px solid #334155;display:grid;place-items:center;color:#94a3b8;
}
.kz-scm-view video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.kz-scm-reticle{
  position:relative;z-index:2;width:76%;height:54%;border:2px solid rgba(56,189,248,.85);
  border-radius:14px;box-shadow:0 0 0 999px rgba(2,6,23,.45);overflow:hidden;pointer-events:none;
}
.kz-scm-laser{
  position:absolute;left:4%;right:4%;height:2.5px;background:linear-gradient(90deg,transparent,#ef4444,#f87171,#ef4444,transparent);
  box-shadow:0 0 12px #ef4444;top:12%;animation:kzLaser 2.1s ease-in-out infinite;
}
@keyframes kzLaser{0%,100%{top:12%}50%{top:86%}}
.kz-scm-status{
  position:absolute;bottom:10px;left:10px;right:10px;z-index:3;
  padding:6px 12px;border-radius:10px;background:rgba(2,6,23,.78);color:#e2e8f0;
  font-size:12px;font-weight:700;text-align:center;backdrop-filter:blur(6px);
}
.kz-scm-toast{
  position:fixed;top:18px;right:18px;z-index:2147482900;padding:11px 16px;border-radius:12px;
  background:#064e3b;color:#ecfdf5;font:750 13px/1.3 "Plus Jakarta Sans",system-ui,sans-serif;
  box-shadow:0 16px 36px -14px rgba(2,6,23,.5);display:none;align-items:center;gap:8px;
}
.kz-scm-toast.err{background:#991b1b;color:#fef2f2}
.kz-scm-toast.show{display:flex}
.kz-scm-log{display:grid;gap:6px;max-height:175px;overflow-y:auto}
.kz-scm-logi{
  display:flex;align-items:center;justify-content:space-between;gap:8px;padding:7px 10px;
  border-radius:10px;background:#f8fafc;border:1px solid #e2e8f0;font-size:12px;
}
body.kz-os-dark .kz-scm-logi{background:#1e293b;border-color:#334155}
.kz-scm-maplist{display:grid;gap:6px;max-height:165px;overflow-y:auto}
.kz-scm-mapi{
  display:flex;align-items:center;justify-content:space-between;gap:8px;padding:7px 10px;
  border-radius:10px;border:1px solid #e2e8f0;font-size:12px;background:#fff;
}
body.kz-os-dark .kz-scm-mapi{background:#1e293b;border-color:#334155}
.kz-scm-assign{
  display:grid;grid-template-columns:1fr 1fr auto;gap:8px;align-items:center;padding:10px;
  border-radius:12px;background:#f8fafc;border:1px solid #e2e8f0;
}
body.kz-os-dark .kz-scm-assign{background:#1e293b;border-color:#334155}
.kz-scm-card input,.kz-scm-card select{background:#fff;color:#0f172a;border:1px solid #cbd5e1}
body.kz-os-dark .kz-scm-card input,body.kz-os-dark .kz-scm-card select{background:#0f172a;color:#f8fafc;border-color:#334155}
</style>
<script id="klynzo-pos-scanner">
(() => {
  const E = window.KlynzoEnt;
  if (!E || !E.h) return;
  const { $, esc, taka, readJSON, saveJSON, getProducts } = E.h;

  const MAP_KEY = 'klynzo-pos-barcodes-v1';
  const LOG_KEY = 'klynzo-pos-scanlog-v1';
  const ADM_KEY = 'klynzo-admin-control-v1';

  const getAdminPosCfg = () => {
    const a = readJSON(ADM_KEY, {}) || {};
    return {
      hidOn: a.posHidOn !== false,
      camOn: a.posCamOn !== false,
      beepOn: a.posBeepOn !== false,
      continuousOn: a.posContinuousOn !== false,
      maxDiscPct: Number(a.posMaxDiscPct ?? 50),
    };
  };

  let hidEnabled = getAdminPosCfg().hidOn;
  let continuousMode = getAdminPosCfg().continuousOn;
  let facingMode = 'environment';
  let mediaStream = null;
  let scanRaf = null;
  let lastScanCode = '';
  let lastScanAt = 0;

  const defaultBarcodeFor = (pr, idx) => {
    const raw = pr.barcode || pr.sku || '';
    if (raw) return String(raw).trim();
    const digits = String(pr.id || (idx + 1)).replace(/\D/g, '').padStart(6, '0').slice(-6);
    return '880100' + digits;
  };

  const getBarcodeMap = () => {
    const custom = readJSON(MAP_KEY, {}) || {};
    const prods = getProducts();
    const out = {};
    prods.forEach((pr, idx) => {
      const id = String(pr.id);
      out[id] = custom[id] || defaultBarcodeFor(pr, idx);
    });
    return out;
  };

  const playBeep = (ok = true) => {
    if (!getAdminPosCfg().beepOn) return;
    try {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      const ctx = new AC();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = ok ? 'sine' : 'sawtooth';
      osc.frequency.setValueAtTime(ok ? 1860 : 340, ctx.currentTime);
      gain.gain.setValueAtTime(0.09, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + (ok ? 0.11 : 0.22));
      osc.connect(gain); gain.connect(ctx.destination);
      osc.start(); osc.stop(ctx.currentTime + (ok ? 0.12 : 0.23));
    } catch (e) {}
  };

  let toastEl = document.getElementById('kzPosScanToast');
  if (!toastEl) {
    toastEl = document.createElement('div');
    toastEl.id = 'kzPosScanToast';
    toastEl.className = 'kz-scm-toast';
    document.body.appendChild(toastEl);
  }
  let toastTimer = null;
  const showToast = (msg, isErr = false) => {
    toastEl.textContent = msg;
    toastEl.className = 'kz-scm-toast show' + (isErr ? ' err' : '');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2600);
  };

  const recordLog = (code, productName, matched) => {
    const logs = readJSON(LOG_KEY, []);
    logs.unshift({
      code: String(code),
      name: productName || 'Unmatched Barcode',
      matched: !!matched,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })
    });
    saveJSON(LOG_KEY, logs.slice(0, 25));
    renderModalPanels();
  };

  const findProductByCode = (rawCode) => {
    const q = String(rawCode || '').trim().toLowerCase();
    if (!q) return null;
    const prods = getProducts();
    const map = getBarcodeMap();
    // 1. Exact custom/default barcode match
    for (const pr of prods) {
      const bc = String(map[String(pr.id)] || '').toLowerCase();
      if (bc === q || String(pr.id).toLowerCase() === q || String(pr.sku || '').toLowerCase() === q || String(pr.barcode || '').toLowerCase() === q) {
        return pr;
      }
    }
    // 2. Partial name/SKU fallback
    return prods.find(pr => (pr.name || pr.title || '').toLowerCase().includes(q)) || null;
  };

  const addScannedToPosCart = (rawCode, source = 'Scanner') => {
    const code = String(rawCode || '').trim();
    if (!code) return false;
    const now = Date.now();
    if (code === lastScanCode && now - lastScanAt < 850) return false;
    lastScanCode = code; lastScanAt = now;

    const pr = findProductByCode(code);
    if (!pr) {
      playBeep(false);
      recordLog(code, 'Not Found — Assign SKU', false);
      showToast('⚠ Barcode not found: ' + code, true);
      const assignInp = $('kzScmAssignCode');
      if (assignInp) assignInp.value = code;
      return false;
    }

    // Add directly to the active POS cart by triggering the POS card button (works cleanly even if filtered)
    const addBtn = document.querySelector('#kzEntMain [data-eadd="' + CSS.escape(String(pr.id)) + '"]');
    if (addBtn) {
      addBtn.click();
    } else {
      // Clear filter if hidden, rerender, then click
      const qInp = $('kzEposQ');
      if (qInp && qInp.value) {
        qInp.value = '';
        qInp.dispatchEvent(new Event('input', { bubbles: true }));
      }
      setTimeout(() => {
        const b2 = document.querySelector('#kzEntMain [data-eadd="' + CSS.escape(String(pr.id)) + '"]');
        if (b2) b2.click();
      }, 30);
    }

    playBeep(true);
    const nm = pr.name || pr.title || 'Product';
    recordLog(code, nm, true);
    showToast('✓ [' + source + '] Added ' + nm + ' (' + code + ')');
    if (!continuousMode && modal.classList.contains('open')) closeModal();
    return true;
  };

  // Build Camera & Barcode Scanner Modal
  let modal = document.getElementById('kzPosScanModal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'kzPosScanModal';
    modal.innerHTML =
      '<div class="kz-scm-card">' +
        '<div class="kz-scm-hd">' +
          '<div><b style="font-size:17px">📷 POS Barcode &amp; QR Scanner</b><div style="font-size:12px;color:#64748b">Camera Detector (EAN-13 / CODE-128 / QR) · USB / Bluetooth HID Gun Ready</div></div>' +
          '<div style="display:flex;gap:8px;align-items:center">' +
            '<label style="display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;cursor:pointer"><input type="checkbox" id="kzScmCont" checked style="width:15px;height:15px;accent-color:#2563eb"> Continuous</label>' +
            '<button type="button" class="kz-e-btn" id="kzScmFlip" style="height:32px;font-size:12px">🔄 Camera</button>' +
            '<button type="button" class="kz-e-btn del" id="kzScmClose" style="height:32px;font-size:12px">✕ Close</button>' +
          '</div>' +
        '</div>' +
        '<div class="kz-scm-grid">' +
          '<div style="display:grid;gap:10px">' +
            '<div class="kz-scm-view">' +
              '<video id="kzScmVideo" playsinline muted autoplay></video>' +
              '<div class="kz-scm-reticle"><div class="kz-scm-laser"></div></div>' +
              '<div class="kz-scm-status" id="kzScmStatus">Starting camera barcode scanner…</div>' +
            '</div>' +
            '<form id="kzScmManualForm" style="display:flex;gap:8px">' +
              '<input id="kzScmManualInp" placeholder="Type, paste, or scan USB barcode here &amp; press Enter…" style="flex:1;height:38px;padding:0 12px;border-radius:10px;border:1px solid #cbd5e1;font-size:13px;font-weight:650">' +
              '<button type="submit" class="kz-e-btn pri" style="height:38px">⚡ Scan Add</button>' +
            '</form>' +
            '<form id="kzScmAssignForm" class="kz-scm-assign">' +
              '<input id="kzScmAssignCode" placeholder="Custom EAN/Barcode" style="height:34px;padding:0 9px;border-radius:8px;font-size:12px">' +
              '<select id="kzScmAssignProd" style="height:34px;padding:0 8px;border-radius:8px;font-size:12px"></select>' +
              '<button type="submit" class="kz-e-btn" style="height:34px;font-size:12px">🔗 Bind SKU</button>' +
            '</form>' +
          '</div>' +
          '<div style="display:grid;gap:12px">' +
            '<div>' +
              '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px"><b style="font-size:13px">🏷 Catalog Barcodes (1-Click Test Scan)</b></div>' +
              '<div class="kz-scm-maplist" id="kzScmMapList"></div>' +
            '</div>' +
            '<div>' +
              '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px"><b style="font-size:13px">🧾 Live Scan History</b><button type="button" id="kzScmClearLog" style="border:0;background:none;color:#64748b;font-size:11.5px;font-weight:700;cursor:pointer">Clear</button></div>' +
              '<div class="kz-scm-log" id="kzScmLog"></div>' +
            '</div>' +
          '</div>' +
        '</div>' +
      '</div>';
    document.body.appendChild(modal);
  }

  const renderModalPanels = () => {
    const prods = getProducts();
    const map = getBarcodeMap();
    const sel = $('kzScmAssignProd');
    if (sel) {
      sel.innerHTML = prods.map(pr => '<option value="' + esc(pr.id) + '">' + esc(pr.name || pr.title || 'Item') + '</option>').join('');
    }
    const list = $('kzScmMapList');
    if (list) {
      list.innerHTML = prods.slice(0, 12).map(pr => {
        const bc = map[String(pr.id)];
        return '<div class="kz-scm-mapi">' +
          '<div style="min-width:0"><b style="display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:165px">' + esc(pr.name || pr.title) + '</b><code style="font-size:11px;color:#2563eb">' + esc(bc) + '</code></div>' +
          '<button type="button" class="kz-e-btn pri" style="height:27px;padding:0 10px;font-size:11px" data-testscan="' + esc(bc) + '">⚡ Test Scan</button>' +
        '</div>';
      }).join('') || '<div style="font-size:12px;color:#94a3b8;padding:8px">No products found in catalog.</div>';
    }
    const logBox = $('kzScmLog');
    if (logBox) {
      const logs = readJSON(LOG_KEY, []);
      logBox.innerHTML = logs.length ? logs.slice(0, 10).map(l =>
        '<div class="kz-scm-logi"><div><b>' + (l.matched ? '✓ ' : '✕ ') + esc(l.name) + '</b><div style="font-size:11px;color:#64748b">' + esc(l.code) + '</div></div><span style="font-size:11px;color:#64748b">' + esc(l.time) + '</span></div>'
      ).join('') : '<div style="font-size:12px;color:#94a3b8;padding:8px">No scans yet. Point camera or click Test Scan.</div>';
    }
  };

  const stopCamera = () => {
    if (scanRaf) { cancelAnimationFrame(scanRaf); scanRaf = null; }
    if (mediaStream) {
      mediaStream.getTracks().forEach(tr => tr.stop());
      mediaStream = null;
    }
    const v = $('kzScmVideo');
    if (v) v.srcObject = null;
  };

  const startCamera = async () => {
    stopCamera();
    const st = $('kzScmStatus');
    const video = $('kzScmVideo');
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      if (st) st.textContent = 'Camera API unavailable — use USB Scanner, Manual Input, or Test Scan';
      return;
    }
    try {
      mediaStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode } });
      video.srcObject = mediaStream;
      await video.play();
      if ('BarcodeDetector' in window) {
        const detector = new window.BarcodeDetector({ formats: ['ean_13', 'ean_8', 'code_128', 'code_39', 'upc_a', 'upc_e', 'qr_code', 'itf'] });
        if (st) st.textContent = '🟢 Live Camera Scanner Active — Hold barcode inside frame';
        const tick = async () => {
          if (!modal.classList.contains('open') || !mediaStream) return;
          try {
            if (video.readyState >= 2) {
              const codes = await detector.detect(video);
              if (codes && codes.length && codes[0].rawValue) {
                addScannedToPosCart(codes[0].rawValue, 'Camera');
              }
            }
          } catch (e) {}
          scanRaf = requestAnimationFrame(tick);
        };
        scanRaf = requestAnimationFrame(tick);
      } else {
        if (st) st.textContent = '📷 Camera Live (Browser lacks BarcodeDetector — USB Gun & Manual Scan Ready)';
      }
    } catch (err) {
      if (st) st.textContent = '📷 Camera permission denied / no webcam — USB Gun & Manual Scan Ready';
    }
  };

  const openModal = () => {
    const cfg = getAdminPosCfg();
    if (!cfg.camOn) {
      showToast('⚠ Camera Barcode Scanner disabled by Admin Control policy', true);
      return;
    }
    continuousMode = cfg.continuousOn;
    const c = $('kzScmCont'); if (c) c.checked = continuousMode;
    renderModalPanels();
    modal.classList.add('open');
    startCamera();
    setTimeout(() => $('kzScmManualInp')?.focus(), 120);
  };

  const closeModal = () => {
    modal.classList.remove('open');
    stopCamera();
  };

  // Modal events
  modal.addEventListener('click', e => {
    if (e.target === modal || e.target.closest('#kzScmClose')) { closeModal(); return; }
    if (e.target.closest('#kzScmFlip')) { facingMode = facingMode === 'environment' ? 'user' : 'environment'; startCamera(); return; }
    if (e.target.closest('#kzScmClearLog')) { saveJSON(LOG_KEY, []); renderModalPanels(); return; }
    const ts = e.target.closest('[data-testscan]');
    if (ts) { addScannedToPosCart(ts.dataset.testscan, 'TestScan'); return; }
  });
  modal.addEventListener('change', e => {
    if (e.target.id === 'kzScmCont') continuousMode = !!e.target.checked;
  });
  modal.addEventListener('submit', e => {
    e.preventDefault();
    if (e.target.id === 'kzScmManualForm') {
      const inp = $('kzScmManualInp');
      if (inp && inp.value.trim()) {
        addScannedToPosCart(inp.value.trim(), 'Manual');
        inp.value = '';
        inp.focus();
      }
    } else if (e.target.id === 'kzScmAssignForm') {
      const code = ($('kzScmAssignCode')?.value || '').trim();
      const pid = $('kzScmAssignProd')?.value;
      if (code && pid) {
        const custom = readJSON(MAP_KEY, {}) || {};
        custom[String(pid)] = code;
        saveJSON(MAP_KEY, custom);
        $('kzScmAssignCode').value = '';
        renderModalPanels();
        showToast('✓ Barcode ' + code + ' bound to product!');
      }
    }
  });

  // Global USB / Bluetooth HID Barcode Scanner Gun auto-capture when POS is open
  let hidBuf = '';
  let hidLastTs = 0;
  document.addEventListener('keydown', e => {
    if (!hidEnabled) return;
    const posOpen = !!document.getElementById('kzEposQ');
    if (!posOpen) return;
    // Enter directly inside #kzEposQ triggers instant barcode add
    if (e.target && e.target.id === 'kzEposQ' && e.key === 'Enter') {
      const val = e.target.value.trim();
      if (val) {
        e.preventDefault();
        if (addScannedToPosCart(val, 'Barcode')) {
          e.target.value = '';
          e.target.dispatchEvent(new Event('input', { bubbles: true }));
        }
      }
      return;
    }
    // Ignore normal typing inside inputs/textareas/selects
    if (['INPUT', 'TEXTAREA', 'SELECT'].includes((e.target?.tagName || '').toUpperCase())) return;
    const now = Date.now();
    if (now - hidLastTs > 90) hidBuf = '';
    hidLastTs = now;
    if (e.key === 'Enter' && hidBuf.length >= 4) {
      e.preventDefault();
      const scanned = hidBuf;
      hidBuf = '';
      addScannedToPosCart(scanned, 'USB HID');
    } else if (e.key.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) {
      hidBuf += e.key;
    }
  });

  // Inject Scan Barcode button + HID Ready pill into POS toolbar whenever Sales POS renders
  const enhancePosToolbar = () => {
    const qInp = document.getElementById('kzEposQ');
    if (!qInp) return;
    const searchRow = qInp.closest('.kz-epos-searchrow');
    if (searchRow && !document.getElementById('kzPosCamScanBtn')) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.id = 'kzPosCamScanBtn';
      btn.className = 'kz-scan-btn';
      btn.innerHTML = '📷 Scan Barcode';
      btn.addEventListener('click', openModal);
      searchRow.insertBefore(btn, qInp.nextSibling);

      const hidBtn = document.createElement('button');
      hidBtn.type = 'button';
      hidBtn.id = 'kzPosHidToggle';
      hidBtn.className = 'kz-hid-pill' + (hidEnabled ? '' : ' off');
      hidBtn.textContent = hidEnabled ? 'USB HID Ready' : 'USB HID Off';
      hidBtn.title = 'Toggle USB/Bluetooth Hardware Barcode Scanner Gun auto-capture';
      hidBtn.addEventListener('click', () => {
        hidEnabled = !hidEnabled;
        hidBtn.className = 'kz-hid-pill' + (hidEnabled ? '' : ' off');
        hidBtn.textContent = hidEnabled ? 'USB HID Ready' : 'USB HID Off';
      });
      searchRow.insertBefore(hidBtn, btn.nextSibling);
    }

    // Enforce Admin Max Discount Limit % on #kzEposDisc
    const discInp = document.getElementById('kzEposDisc');
    if (discInp && !discInp.dataset.kzPolicyBound) {
      discInp.dataset.kzPolicyBound = '1';
      discInp.addEventListener('change', () => {
        const cfg = getAdminPosCfg();
        const val = Number(discInp.value) || 0;
        const totBar = document.querySelector('.kz-epos-totbar');
        const subText = totBar?.previousElementSibling?.querySelector('b')?.textContent || '0';
        const subNum = Number(String(subText).replace(/[^\d.]/g, '')) || 0;
        const maxTk = Math.round(subNum * (cfg.maxDiscPct / 100));
        if (subNum > 0 && val > maxTk) {
          discInp.value = String(maxTk);
          discInp.dispatchEvent(new Event('input', { bubbles: true }));
          showToast('🔒 Admin Policy: Max discount capped at ' + cfg.maxDiscPct + '% (৳' + maxTk + ')', true);
        }
      });
    }
  };

  window.KlynzoPosScanner = {
    open: openModal,
    close: closeModal,
    scan: addScannedToPosCart,
    getBarcodeMap,
  };

  const mainEl = document.getElementById('kzEntMain');
  if (mainEl) new MutationObserver(enhancePosToolbar).observe(mainEl, { childList: true, subtree: true });
  enhancePosToolbar();
})();
</script>
"""

if 'id="klynzo-pos-scanner"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for POS Barcode Scanner")
    html = html.replace("</body>", scanner_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
