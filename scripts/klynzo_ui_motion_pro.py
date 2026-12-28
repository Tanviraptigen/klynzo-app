"""Idempotent UI Motion System (v2) injector for Klynzo web, Android & Desktop surfaces.

Applies across Portal (klynzo.pages.dev), B2B Market (b2b.klynzo.pages.dev),
ERP OS (erp.klynzo.pages.dev), Downloads, Android APKs, and Desktop apps:
  - Decisive custom easing tokens (--kz-ease-enter/move/drawer/expo/shake)
  - Instant 0ms :active tactile press (scale 0.97) with springy 170ms release
  - Card & tile stagger choreography (first 8 items only, 30ms step <= 210ms)
  - GPU-only modal, sheet, drawer, toast, active nav icon pop, & error shake
  - @media (hover: hover) and (pointer: fine) hover lift & thumbnail zoom
  - Portal one-shot below-the-fold scroll reveals (IntersectionObserver, unobserve)
  - Lightweight WAAPI micro-interactions (wishlist heart pop, quick-add pulse,
    cart badge bounce, wholesale tier summary swap, error shake trigger)
  - font-variant-numeric: tabular-nums on KPIs, prices, sold counts, POS totals
  - Crisp :focus-visible keyboard outlines across interactive controls
  - Instant theme-switch transition suppression ([data-theme-switching])
  - Strict prefers-reduced-motion: reduce compliance (CSS + JS WAAPI guard)
"""
import pathlib
import sys

STYLE_ID = 'klynzo-ui-motion-pro'
JS_ID = 'klynzo-ui-motion-pro-js'

STYLE_BLOCK = r"""<style id="klynzo-ui-motion-pro">
:root{
  --kz-ease-enter:cubic-bezier(0.22,1,0.36,1);
  --kz-ease-move:cubic-bezier(0.25,1,0.5,1);
  --kz-ease-drawer:cubic-bezier(0.32,0.72,0,1);
  --kz-ease-expo:cubic-bezier(0.19,1,0.22,1);
  --kz-ease-shake:cubic-bezier(0.36,0.07,0.19,0.97);
  --kz-focus-ring:#0f5c46;
}
html[data-theme="dark"],body.kz-dark{
  --kz-focus-ring:#34d399;
}

/* Instant theme-switch guard: prevents muddy all-property animation during flips */
html[data-theme-switching],
html[data-theme-switching] *,
html[data-theme-switching] *::before,
html[data-theme-switching] *::after{
  transition:none!important;
}

/* Touch discipline: kill 300ms tap delay & give instant 0ms tactile press */
button,a,[role="button"],.card,.cat,.pill,.tab,.kz-os-app,.kz-os-dock-btn,.kz-p-card,.kz-app-tile,.kz-e-btn,.kz-hw-acts button,.kz-tier,.wish,.qa{
  touch-action:manipulation;
}
button:not(:disabled),
.pill,
.cat,
.tab,
.kz-os-dock-btn,
.kz-app-tile,
.kz-e-btn,
.kz-tier{
  transition:transform 170ms var(--kz-ease-enter),background-color 160ms ease,color 160ms ease,border-color 160ms ease,opacity 160ms ease,box-shadow 180ms ease;
}
button:not(:disabled):active,
.pill:active,
.cat:active,
.tab:active,
.kz-os-dock-btn:active,
.kz-app-tile:active,
.kz-e-btn:active,
.kz-tier:active,
.qa:active{
  transform:scale(0.97);
  transition-duration:0ms;
}

/* Tabular numerals for stable live KPIs, prices, sold counts, and POS totals */
.price,.stat b,.kz-stat-v,.kz-kpi-v,.kz-kpi b,.kz-e-kpi b,.kz-pos-total,.kz-cart-tot,.kz-sold,.kz-b2b-sold,.kz-s-num,td.num,.num,[data-num]{
  font-variant-numeric:tabular-nums;
}

/* Accessible keyboard-only focus rings (restores visibility where outline:0 was used) */
button:focus-visible,
a:focus-visible,
[role="button"]:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible,
.card:focus-visible,
.cat:focus-visible,
.tab:focus-visible{
  outline:2px solid var(--kz-focus-ring)!important;
  outline-offset:2px!important;
}

/* Hover polish strictly gated to fine pointer devices (prevents sticky hover on touch) */
@media (hover:hover) and (pointer:fine){
  .card,.kz-p-card,.kz-cat-card,.kz-app-tile,.kz-e-card,.kz-hw-card{
    transition:transform 140ms var(--kz-ease-enter),box-shadow 180ms var(--kz-ease-enter),border-color 160ms ease;
  }
  .card:hover,.kz-p-card:hover,.kz-cat-card:hover,.kz-app-tile:hover{
    transform:translateY(-2px);
  }
  .kz-os-dock-btn:hover{
    transform:translateY(-3px) scale(1.04);
  }
  .card img,.kz-p-card img{
    transition:transform 260ms var(--kz-ease-expo);
  }
  .card:hover img,.kz-p-card:hover img{
    transform:scale(1.035);
  }
}
@media (hover:none){
  .card:hover,.kz-p-card:hover,.kz-cat-card:hover,.cat:hover,.pill:hover,.kz-e-btn:hover,.kz-app-tile:hover,.kz-os-dock-btn:hover{
    transform:none;
  }
}

/* Keyframes: GPU-only transform + opacity */
@keyframes kzCardIn{
  from{opacity:0;transform:translateY(10px) scale(0.985);}
  to{opacity:1;transform:translateY(0) scale(1);}
}
@keyframes kzSurfaceIn{
  from{opacity:0;transform:scale(0.96) translateY(8px);}
  to{opacity:1;transform:scale(1) translateY(0);}
}
@keyframes kzSheetUp{
  from{opacity:0;transform:translateY(18px);}
  to{opacity:1;transform:translateY(0);}
}
@keyframes kzBackdropIn{
  from{opacity:0;}
  to{opacity:1;}
}
@keyframes kzNavPop{
  0%{transform:scale(0.88);}
  55%{transform:scale(1.06);}
  100%{transform:scale(1);}
}
@keyframes kzToastIn{
  from{opacity:0;translate:0 10px;}
  to{opacity:1;translate:0 0;}
}
@keyframes kzErrorShake{
  0%{transform:translateX(0);}
  22%{transform:translateX(4px);}
  50%{transform:translateX(-3px);}
  78%{transform:translateX(2px);}
  100%{transform:translateX(0);}
}

/* Card & tile stagger choreography: first 8 items only (30ms step <= 210ms total) */
.grid .card:nth-child(-n+8),
.hrow .card:nth-child(-n+8),
.kz-app-tile:nth-child(-n+8),
.kz-e-kpi:nth-child(-n+8),
.kz-e-card:nth-child(-n+8){
  animation:kzCardIn 240ms var(--kz-ease-enter) both;
}
.grid .card:nth-child(2),.hrow .card:nth-child(2),.kz-app-tile:nth-child(2),.kz-e-kpi:nth-child(2),.kz-e-card:nth-child(2){animation-delay:30ms;}
.grid .card:nth-child(3),.hrow .card:nth-child(3),.kz-app-tile:nth-child(3),.kz-e-kpi:nth-child(3),.kz-e-card:nth-child(3){animation-delay:60ms;}
.grid .card:nth-child(4),.hrow .card:nth-child(4),.kz-app-tile:nth-child(4),.kz-e-kpi:nth-child(4),.kz-e-card:nth-child(4){animation-delay:90ms;}
.grid .card:nth-child(5),.hrow .card:nth-child(5),.kz-app-tile:nth-child(5),.kz-e-kpi:nth-child(5),.kz-e-card:nth-child(5){animation-delay:120ms;}
.grid .card:nth-child(6),.hrow .card:nth-child(6),.kz-app-tile:nth-child(6),.kz-e-kpi:nth-child(6),.kz-e-card:nth-child(6){animation-delay:150ms;}
.grid .card:nth-child(7),.hrow .card:nth-child(7),.kz-app-tile:nth-child(7),.kz-e-kpi:nth-child(7),.kz-e-card:nth-child(7){animation-delay:180ms;}
.grid .card:nth-child(8),.hrow .card:nth-child(8),.kz-app-tile:nth-child(8),.kz-e-kpi:nth-child(8),.kz-e-card:nth-child(8){animation-delay:210ms;}
.grid .card:nth-child(n+9),
.hrow .card:nth-child(n+9),
.kz-app-tile:nth-child(n+9),
.kz-e-kpi:nth-child(n+9),
.kz-e-card:nth-child(n+9){
  animation:none;
}

/* Paired GPU-only modal, sheet, drawer, toast & active nav icon motion */
.kz-bio-modal,
.kz-adm-pincard,
.kz-rfq-card,
.kz-rfqm-card,
.kz-modal-card,
.kz-cmd-box{
  animation:kzSurfaceIn 220ms var(--kz-ease-enter) both;
}
#klynzo-ai-panel.open,
#klynzo-business-ai-panel.open,
.kz-drawer.open,
.kz-sheet.open{
  animation:kzSheetUp 260ms var(--kz-ease-drawer) both;
}
#kzBioOverlay.open,
.kz-adm-pinoverlay,
.kz-rfq-ov.open,
.kz-rfqm.open{
  animation:kzBackdropIn 180ms ease-out both;
}
.toast,.kz-toast.show,.kz-hw-toast.show{
  animation:kzToastIn 220ms var(--kz-ease-enter) both;
}
.nav button.on svg,
.dlinks button.on svg,
.side button.on .kz-cat-ic{
  animation:kzNavPop 220ms var(--kz-ease-enter) both;
}
.kz-shake{
  animation:kzErrorShake 220ms var(--kz-ease-shake) both!important;
}

/* Portal below-the-fold one-shot scroll reveals (marketing surface only) */
.kz-reveal{
  opacity:0;
  transform:translateY(18px);
  transition:opacity 420ms var(--kz-ease-expo),transform 420ms var(--kz-ease-expo);
}
.kz-reveal.kz-revealed{
  opacity:1;
  transform:translateY(0);
}

/* Strict reduced-motion compliance: drop spatial travel, pause decorative loops */
@media (prefers-reduced-motion:reduce){
  .grid .card:nth-child(-n+8),.hrow .card:nth-child(-n+8),.kz-app-tile:nth-child(-n+8),
  .kz-e-kpi:nth-child(-n+8),.kz-e-card:nth-child(-n+8),
  .kz-bio-modal,.kz-adm-pincard,.kz-rfq-card,.kz-rfqm-card,.kz-modal-card,.kz-cmd-box,
  #klynzo-ai-panel.open,#klynzo-business-ai-panel.open,.kz-drawer.open,.kz-sheet.open,
  #kzBioOverlay.open,.kz-adm-pinoverlay,.kz-rfq-ov.open,.kz-rfqm.open,
  .toast,.kz-toast.show,.kz-hw-toast.show,
  .nav button.on svg,.dlinks button.on svg,.side button.on .kz-cat-ic,.kz-shake{
    animation-duration:0.01ms!important;
    animation-delay:0ms!important;
    animation-iteration-count:1!important;
  }
  .kz-reveal{
    opacity:1!important;
    transform:none!important;
    transition:none!important;
  }
  .card,.kz-p-card,.kz-cat-card,.kz-app-tile,.kz-os-dock-btn,.card img,.kz-p-card img,
  button:not(:disabled),button:not(:disabled):active,.pill:active,.cat:active,.tab:active,
  .kz-os-dock-btn:active,.kz-app-tile:active,.kz-e-btn:active,.kz-tier:active,.qa:active{
    transform:none!important;
    transition:opacity 120ms ease,color 120ms ease,background-color 120ms ease,border-color 120ms ease!important;
  }
  [class*="pulse"],[class*="shimmer"],[class*="spin"],[class*="float"],[class*="marquee"]{
    animation-play-state:paused!important;
  }
}
</style>"""

JS_BLOCK = r"""<script id="klynzo-ui-motion-pro-js">
(function(){
  if (window.__kzMotionProInit) return;
  window.__kzMotionProInit = true;
  window.__kzMotionVersion = 2;
  var root = document.documentElement;

  var isReduced = function(){
    try { return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); }
    catch (e) { return false; }
  };

  var play = function(el, frames, opts){
    if (!el || isReduced() || typeof el.animate !== 'function') return;
    try { el.animate(frames, opts); } catch (e) {}
  };

  // 1. Instant theme-switch transition guard
  var timer = null;
  var suppress = function(){
    if (root.hasAttribute('data-theme-switching')) return;
    root.setAttribute('data-theme-switching', '');
    try { void (document.body && document.body.offsetHeight); } catch (e) {}
    if (timer) cancelAnimationFrame(timer);
    timer = requestAnimationFrame(function(){
      timer = requestAnimationFrame(function(){
        root.removeAttribute('data-theme-switching');
      });
    });
  };
  document.addEventListener('click', function(e){
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest('#kz-theme-btn,#kzOsThemeBtn,[data-theme-toggle],.kz-theme-btn')) {
      suppress();
    }
    // 2. Wishlist heart spring pop
    var wish = t.closest('.wish,[data-act="wish"]');
    if (wish) {
      var ico = wish.querySelector('svg') || wish;
      play(ico, [
        { transform: 'scale(0.75)' },
        { transform: 'scale(1.32)', offset: 0.42 },
        { transform: 'scale(0.95)', offset: 0.72 },
        { transform: 'scale(1)' }
      ], { duration: 320, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
    }
    // 3. Quick-add / Add-to-cart tactile pulse
    var addBtn = t.closest('.qa,[data-act="add"],#kzBulkAddBtn');
    if (addBtn) {
      play(addBtn, [
        { transform: 'scale(1)' },
        { transform: 'scale(1.16)', offset: 0.45 },
        { transform: 'scale(1)' }
      ], { duration: 240, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
    }
    // 4. Wholesale tier summary cross-swap
    if (t.closest('[data-kz-tier]')) {
      requestAnimationFrame(function(){
        var sum = document.getElementById('kzBulkSum');
        if (sum) {
          play(sum, [
            { opacity: 0.35, transform: 'translateY(5px)' },
            { opacity: 1, transform: 'translateY(0)' }
          ], { duration: 180, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
        }
      });
    }
  }, true);

  var lastTheme = root.getAttribute('data-theme') || '';
  var lastDark = root.classList.contains('dark') || (document.body && document.body.classList.contains('kz-dark'));
  var themeObs = new MutationObserver(function(){
    var nextTheme = root.getAttribute('data-theme') || '';
    var nextDark = root.classList.contains('dark') || (document.body && document.body.classList.contains('kz-dark'));
    if (nextTheme !== lastTheme || nextDark !== lastDark) {
      lastTheme = nextTheme; lastDark = nextDark;
      suppress();
    }
  });
  themeObs.observe(root, { attributes: true, attributeFilter: ['data-theme', 'class'] });
  if (document.body) themeObs.observe(document.body, { attributes: true, attributeFilter: ['class', 'data-theme'] });

  // 5. Cart badge bounce on count changes
  var lastBadgeMap = new WeakMap();
  var bounceBadges = function(){
    document.querySelectorAll('.badge').forEach(function(b){
      var val = (b.textContent || '').trim();
      var prev = lastBadgeMap.get(b);
      if (val && prev !== val) {
        lastBadgeMap.set(b, val);
        play(b, [
          { transform: 'scale(0.65)' },
          { transform: 'scale(1.26)', offset: 0.5 },
          { transform: 'scale(1)' }
        ], { duration: 300, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
      }
    });
  };

  // 6. Error shake helper for invalid PIN / auth notes
  var lastErrText = '';
  var shakeEl = function(el){
    if (!el || isReduced()) return;
    el.classList.remove('kz-shake');
    void el.offsetWidth;
    el.classList.add('kz-shake');
    el.addEventListener('animationend', function(){ el.classList.remove('kz-shake'); }, { once: true });
  };
  var checkErrors = function(){
    var bioStatus = document.getElementById('kzBioStatus');
    if (bioStatus) {
      var bt = (bioStatus.textContent || '').trim();
      var bc = (bioStatus.style && bioStatus.style.color) || '';
      if (bt && bt !== lastErrText && (/f87171|248,\s*113,\s*113|red/i.test(bc) || /incorrect|blocked|too many|failed/i.test(bt))) {
        lastErrText = bt;
        shakeEl(document.querySelector('.kz-bio-modal'));
      } else if (!bt) {
        lastErrText = '';
      }
    }
    var loginErr = document.querySelector('#loginView .note.error');
    if (loginErr && (loginErr.textContent || '').trim()) {
      if (!loginErr.dataset.kzShook) {
        loginErr.dataset.kzShook = '1';
        shakeEl(loginErr);
      }
    }
    var admPin = document.querySelector('.kz-adm-pincard');
    if (admPin && admPin.querySelector('[style*="fee2e2"]')) {
      if (!admPin.dataset.kzShook) {
        admPin.dataset.kzShook = '1';
        shakeEl(admPin);
      }
    }
  };

  var uiObs = new MutationObserver(function(){
    bounceBadges();
    checkErrors();
  });
  var startUiObs = function(){
    if (!document.body) return;
    uiObs.observe(document.body, { childList: true, subtree: true, characterData: true });
  };
  if (document.body) startUiObs();
  else document.addEventListener('DOMContentLoaded', startUiObs);

  // 7. Portal one-shot below-the-fold scroll reveals (#kzViewRoot only)
  var initPortalReveals = function(){
    var vr = document.getElementById('kzViewRoot');
    if (!vr) return;
    var vh = window.innerHeight || 900;
    var cands = vr.querySelectorAll('section, .kz-sec, .kz-bento, .kz-grid-wrap');
    if (!cands.length) return;
    if (isReduced() || typeof IntersectionObserver !== 'function') return;
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(ent){
        if (ent.isIntersecting) {
          ent.target.classList.add('kz-revealed');
          io.unobserve(ent.target);
        }
      });
    }, { threshold: 0.1 });
    cands.forEach(function(el){
      if (el.classList.contains('kz-reveal') || el.classList.contains('kz-revealed')) return;
      var rect = el.getBoundingClientRect();
      // Never hide above-the-fold hero content
      if (rect.top > vh * 0.92) {
        el.classList.add('kz-reveal');
        io.observe(el);
      }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initPortalReveals);
  else initPortalReveals();
})();
</script>"""


def inject_file(fp: str) -> None:
    p = pathlib.Path(fp)
    if not p.exists():
        print(f"[ui-motion-pro] skip missing: {fp}")
        return
    html = p.read_text(encoding="utf-8")
    changed = False
    if f'id="{STYLE_ID}"' not in html and "</head>" in html:
        html = html.replace("</head>", STYLE_BLOCK + "\n</head>", 1)
        changed = True
    if f'id="{JS_ID}"' not in html and "</body>" in html:
        html = html.replace("</body>", JS_BLOCK + "\n</body>", 1)
        changed = True
    if changed:
        p.write_text(html, encoding="utf-8")
        print(f"[ui-motion-pro] injected: {fp}")
    else:
        print(f"[ui-motion-pro] already present: {fp}")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        inject_file(arg)
