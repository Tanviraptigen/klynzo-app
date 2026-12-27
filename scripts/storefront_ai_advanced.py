"""Upgrade Klynzo Storefront AI (#klynzo-ai-widget in index.html) to Shopping AI Pro:
- Smart Shopping Tools Strip: Budget & Gift Finder (interactive slider + occasion pills), Visual Photo Match (color/keyword analyzer), Side-by-Side Product Comparator
- Unlock all 6 Gemini Studio Neural Voices (adds Zephyr & Leda to voice picker)
- Interactive Follow-up Smart Chips after AI replies
Strictly Storefront-only (index.html). Never touches Business AI.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
html = p.read_text(encoding="utf-8")

sf_ai_block = r"""<style id="klynzo-sf-ai-pro-style">
#kzSfAiTools{
  display:flex;align-items:center;gap:6px;padding:8px 14px;
  border-bottom:1px solid rgba(52,211,153,.14);
  background:rgba(7,24,19,.95);flex-wrap:wrap;
}
.kz-sfa-pill{
  height:29px;padding:0 11px;border-radius:999px;border:1px solid rgba(52,211,153,.24);
  background:rgba(16,42,34,.85);color:#d1fae5;font:700 11.5px/1 inherit;cursor:pointer;
  display:inline-flex;align-items:center;gap:5px;transition:background-color .15s ease,border-color .15s ease,color .15s ease,transform .15s cubic-bezier(.22,1,.36,1);
}
.kz-sfa-pill:hover,.kz-sfa-pill.active{
  background:linear-gradient(120deg,#059669,#10b981);color:#022c22;border-color:transparent;
}
#kzSfAiDrawer{
  display:none;padding:11px 14px;border-bottom:1px solid rgba(52,211,153,.18);
  background:rgba(11,34,27,.96);font-size:12.5px;color:#ecfdf5;gap:9px;
}
#kzSfAiDrawer.open{display:grid}
.kz-sfa-row{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.kz-sfa-tags{display:flex;gap:5px;flex-wrap:wrap}
.kz-sfa-tag{
  padding:4px 10px;border-radius:999px;border:1px solid rgba(52,211,153,.25);
  background:rgba(16,42,34,.9);color:#a7f3d0;font:700 11px/1.2 inherit;cursor:pointer;
}
.kz-sfa-tag.active{background:#10b981;color:#022c22;border-color:#10b981}
.kz-sfa-go{
  height:30px;padding:0 12px;border-radius:9px;border:0;background:linear-gradient(120deg,#10b981,#34d399);
  color:#022c22;font:800 12px/1 inherit;cursor:pointer;
}
.kz-sfa-cmp{width:100%;border-collapse:collapse;font-size:11.5px;background:rgba(6,20,16,.9);border-radius:10px;overflow:hidden;color:#ecfdf5}
.kz-sfa-cmp th,.kz-sfa-cmp td{padding:6px 8px;border-bottom:1px solid rgba(52,211,153,.14);text-align:left}
.kz-sfa-cmp th{font-size:10.5px;text-transform:uppercase;color:#6ee7b7}
#kzSfAiFollow{
  display:flex;gap:6px;flex-wrap:wrap;padding:6px 12px 4px;
}
.kz-sfa-fchip{
  padding:5px 10px;border-radius:999px;border:1px solid rgba(52,211,153,.28);
  background:rgba(16,185,129,.12);color:#a7f3d0;font:700 11px/1.2 inherit;cursor:pointer;
}
.kz-sfa-fchip:hover{background:rgba(16,185,129,.24);color:#ecfdf5}
#klynzo-ai-panel.voice-active #kzSfAiTools,#klynzo-ai-panel.voice-active #kzSfAiDrawer,#klynzo-ai-panel.voice-active #kzSfAiFollow{display:none!important}
</style>
<script id="klynzo-sf-ai-pro">
(() => {
  const panel = document.getElementById('klynzo-ai-panel');
  const msgs = document.getElementById('klynzo-ai-messages');
  const form = document.getElementById('klynzo-ai-form');
  const input = document.getElementById('klynzo-ai-input');
  const bottom = document.getElementById('klynzo-ai-bottom');
  if (!panel || !msgs || !form || !input) return;
  if (document.getElementById('kzSfAiTools')) return;

  const $ = id => document.getElementById(id);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  // 1. Unlock all 6 Gemini Studio Neural Voices (add Zephyr & Leda)
  const addExtraVoices = () => {
    const sel = $('klynzo-ai-voice-select');
    if (!sel) return;
    const ng = sel.querySelector('optgroup');
    if (!ng) return;
    [['gemini:Zephyr','✦ Zephyr · Airy & Modern'], ['gemini:Leda','✦ Leda · Soft & Friendly']].forEach(([val, lbl]) => {
      if (![...sel.options].some(o => o.value === val)) {
        const o = document.createElement('option'); o.value = val; o.textContent = lbl; ng.appendChild(o);
      }
    });
  };
  addExtraVoices();
  setTimeout(addExtraVoices, 800);

  // 2. Smart Shopping Tools Strip + Expandable Drawer
  const tools = document.createElement('div');
  tools.id = 'kzSfAiTools';
  tools.innerHTML =
    '<button type="button" class="kz-sfa-pill" data-sfatool="budget">🎯 Budget Finder</button>' +
    '<button type="button" class="kz-sfa-pill" data-sfatool="visual">📷 Visual Match</button>' +
    '<button type="button" class="kz-sfa-pill" data-sfatool="compare">⚖ Compare (<span id="kzSfaCmpCnt">0</span>)</button>' +
    '<input type="file" id="kzSfaFile" accept="image/*" style="display:none">';

  const drawer = document.createElement('div');
  drawer.id = 'kzSfAiDrawer';

  msgs.parentNode.insertBefore(tools, msgs);
  msgs.parentNode.insertBefore(drawer, msgs);

  // 3. Follow-up Smart Chips bar above input
  const follow = document.createElement('div');
  follow.id = 'kzSfAiFollow';
  follow.innerHTML =
    ['Gifts under ৳1500', 'Best value picks', 'Compare top products', 'Show new arrivals'].map(q =>
      '<button type="button" class="kz-sfa-fchip" data-sfaq="' + esc(q) + '">' + esc(q) + '</button>'
    ).join('');
  if (bottom) bottom.insertBefore(follow, bottom.firstChild);

  const vv = $('klynzo-ai-voiceview');
  if (vv) {
    const syncVV = () => panel.classList.toggle('voice-active', vv.classList.contains('active'));
    new MutationObserver(syncVV).observe(vv, { attributes: true, attributeFilter: ['class'] });
    syncVV();
  }

  const sendPrompt = text => {
    input.value = text;
    form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }));
  };

  let activeTool = '', budgetVal = 2500, occVal = 'Gift';
  const collectedProducts = [];

  const scanDisplayedCards = () => {
    const seen = new Set(collectedProducts.map(x => x.name));
    msgs.querySelectorAll('.klynzo-ai-card, [data-product-name], a[href*="product"]').forEach(card => {
      const nm = card.querySelector('h4, strong, .title, .name')?.textContent?.trim();
      const pr = card.textContent?.match(/৳\s*[\d,]+/)?.[0] || '';
      if (nm && pr && !seen.has(nm)) {
        seen.add(nm);
        collectedProducts.unshift({ name: nm, price: pr });
        if (collectedProducts.length > 6) collectedProducts.pop();
      }
    });
    const cnt = $('kzSfaCmpCnt');
    if (cnt) cnt.textContent = String(collectedProducts.length);
  };
  new MutationObserver(scanDisplayedCards).observe(msgs, { childList: true, subtree: true });

  const renderDrawer = () => {
    tools.querySelectorAll('.kz-sfa-pill').forEach(b => b.classList.toggle('active', b.dataset.sfatool === activeTool));
    if (!activeTool) { drawer.classList.remove('open'); drawer.innerHTML = ''; return; }
    drawer.classList.add('open');
    if (activeTool === 'budget') {
      drawer.innerHTML =
        '<div class="kz-sfa-row"><b>Max Budget: <span id="kzSfaBval">৳' + budgetVal.toLocaleString('en-BD') + '</span></b><button type="button" class="kz-sfa-go" id="kzSfaFindBtn">Find Picks →</button></div>' +
        '<input type="range" id="kzSfaRange" min="500" max="15000" step="250" value="' + budgetVal + '" style="width:100%;accent-color:#10b981">' +
        '<div class="kz-sfa-tags">' + ['Gift', 'Fashion', 'Electronics', 'Accessories', 'Beauty', 'All'].map(t => '<button type="button" class="kz-sfa-tag' + (occVal===t?' active':'') + '" data-sfaocc="' + t + '">' + t + '</button>').join('') + '</div>';
    } else if (activeTool === 'visual') {
      drawer.innerHTML =
        '<div class="kz-sfa-row"><div><b>Visual Product Match</b><div style="font-size:11px;opacity:.75">Upload a photo — AI detects color &amp; style to find matching Klynzo items</div></div><button type="button" class="kz-sfa-go" id="kzSfaPickImg">📷 Upload Photo</button></div>' +
        '<div id="kzSfaVisRes" style="font-size:11.5px;opacity:.85"></div>';
    } else if (activeTool === 'compare') {
      scanDisplayedCards();
      if (collectedProducts.length < 2) {
        drawer.innerHTML = '<div class="kz-sfa-row"><span>Ask AI for products first — once 2+ items appear, compare them side-by-side here!</span><button type="button" class="kz-sfa-go" data-sfaq="Compare your top 3 products with prices">Auto Compare</button></div>';
      } else {
        drawer.innerHTML =
          '<div class="kz-sfa-row"><b>Side-by-Side Comparison</b><button type="button" class="kz-sfa-go" data-sfaq="Compare ' + esc(collectedProducts.slice(0,3).map(x=>x.name).join(' vs ')) + '">Ask AI Verdict →</button></div>' +
          '<table class="kz-sfa-cmp"><thead><tr><th>Product</th><th>Price</th></tr></thead><tbody>' +
          collectedProducts.slice(0, 4).map(x => '<tr><td><b>' + esc(x.name) + '</b></td><td><b>' + esc(x.price) + '</b></td></tr>').join('') +
          '</tbody></table>';
      }
    }
  };

  tools.addEventListener('click', e => {
    const b = e.target.closest('[data-sfatool]');
    if (!b) return;
    activeTool = activeTool === b.dataset.sfatool ? '' : b.dataset.sfatool;
    renderDrawer();
  });

  drawer.addEventListener('input', e => {
    if (e.target.id === 'kzSfaRange') {
      budgetVal = Number(e.target.value);
      const bv = $('kzSfaBval'); if (bv) bv.textContent = '৳' + budgetVal.toLocaleString('en-BD');
    }
  });
  drawer.addEventListener('click', e => {
    const oc = e.target.closest('[data-sfaocc]');
    if (oc) { occVal = oc.dataset.sfaocc; renderDrawer(); return; }
    if (e.target.closest('#kzSfaFindBtn')) {
      const cat = occVal === 'All' ? 'best products' : (occVal === 'Gift' ? 'gift ideas' : occVal.toLowerCase() + ' products');
      activeTool = ''; renderDrawer();
      sendPrompt('Show me ' + cat + ' under ৳' + budgetVal);
      return;
    }
    if (e.target.closest('#kzSfaPickImg')) { $('kzSfaFile')?.click(); return; }
    const fq = e.target.closest('[data-sfaq]');
    if (fq) { activeTool = ''; renderDrawer(); sendPrompt(fq.dataset.sfaq); return; }
  });

  follow.addEventListener('click', e => {
    const b = e.target.closest('[data-sfaq]');
    if (b) sendPrompt(b.dataset.sfaq);
  });

  // Visual Match: analyze dominant color via Canvas + filename hint
  $('kzSfaFile')?.addEventListener('change', e => {
    const f = e.target.files?.[0];
    if (!f) return;
    const hint = f.name.replace(/\.[^.]+$/, '').replace(/[_-]+/g, ' ').replace(/\b(img|photo|screenshot|dsc|pxl|\d+)\b/gi, '').trim();
    const img = new Image();
    img.onload = () => {
      let color = '';
      try {
        const c = document.createElement('canvas'); c.width = 24; c.height = 24;
        const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0, 24, 24);
        const d = ctx.getImageData(0, 0, 24, 24).data;
        let r = 0, g = 0, b = 0, n = 0;
        for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i+1]; b += d[i+2]; n++; }
        r /= n; g /= n; b /= n;
        if (r < 55 && g < 55 && b < 55) color = 'black';
        else if (r > 205 && g > 205 && b > 205) color = 'white';
        else if (r > g + 35 && r > b + 35) color = 'red';
        else if (g > r + 25 && g > b + 20) color = 'green';
        else if (b > r + 25 && b > g + 20) color = 'blue';
        else if (r > 160 && g > 120 && b < 90) color = 'gold';
      } catch (err) {}
      const q = hint ? `Find ${color ? color + ' ' : ''}${hint} products` : `Suggest ${color || 'stylish'} products from Klynzo catalog`;
      activeTool = ''; renderDrawer();
      sendPrompt(q);
    };
    img.src = URL.createObjectURL(f);
    e.target.value = '';
  });
})();
</script>
"""

if 'id="klynzo-sf-ai-pro"' not in html:
    if "</body>" not in html:
        raise SystemExit("Could not find </body> for Storefront AI Pro")
    html = html.replace("</body>", sf_ai_block + "</body>", 1)
p.write_text(html, encoding="utf-8")
