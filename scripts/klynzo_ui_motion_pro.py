"""Idempotent UI/UX Pro Max & UI Animation upgrade injector for Klynzo web surfaces.

Applies across Portal (klynzo.pages.dev), B2B Market (b2b.klynzo.pages.dev),
ERP OS (erp.klynzo.pages.dev), and Downloads:
  - Decisive custom easing tokens (--kz-ease-enter/move/drawer/press)
  - touch-action: manipulation & instant :active tactile feedback
  - @media (hover: hover) and (pointer: fine) hover gating (no stuck touch hover)
  - font-variant-numeric: tabular-nums on KPIs, prices, counts, POS totals
  - Paired GPU-only modal/drawer/popover entrances (@keyframes kzSurfaceIn)
  - Crisp :focus-visible keyboard outlines across interactive controls
  - Instant theme-switch transition suppression ([data-theme-switching])
  - Complete prefers-reduced-motion: reduce compliance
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
  --kz-ease-press:cubic-bezier(0.25,0.46,0.45,0.94);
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

/* Touch discipline: kill 300ms tap delay & give crisp tactile press feedback */
button,a,[role="button"],.card,.cat,.pill,.tab,.kz-os-app,.kz-os-dock-btn,.kz-p-card,.kz-app-tile,.kz-e-btn,.kz-hw-acts button{
  touch-action:manipulation;
}
button:not(:disabled):active,
.pill:active,
.cat:active,
.tab:active,
.kz-os-dock-btn:active,
.kz-app-tile:active,
.kz-e-btn:active{
  transform:scale(0.975);
  transition:transform 90ms var(--kz-ease-press);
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
    transition:transform 180ms var(--kz-ease-enter),box-shadow 180ms var(--kz-ease-enter),border-color 180ms ease;
  }
  .card:hover,.kz-p-card:hover,.kz-cat-card:hover{
    transform:translateY(-2px);
  }
  .card img,.kz-p-card img{
    transition:transform 260ms var(--kz-ease-enter);
  }
  .card:hover img,.kz-p-card:hover img{
    transform:scale(1.035);
  }
}
@media (hover:none){
  .card:hover,.kz-p-card:hover,.kz-cat-card:hover,.cat:hover,.pill:hover,.kz-e-btn:hover,.kz-app-tile:hover{
    transform:none;
  }
}

/* Paired GPU-only modal / drawer / popover entrances */
@keyframes kzSurfaceIn{
  from{opacity:0;transform:scale(0.96) translateY(8px);}
  to{opacity:1;transform:scale(1) translateY(0);}
}
@keyframes kzBackdropIn{
  from{opacity:0;}
  to{opacity:1;}
}
.kz-bio-modal,
.kz-adm-pincard,
.kz-rfq-card,
.kz-modal-card,
.kz-cmd-box{
  animation:kzSurfaceIn 220ms var(--kz-ease-enter) both;
}
#kzBioOverlay.open,
.kz-adm-pinoverlay,
.kz-rfq-ov.open{
  animation:kzBackdropIn 180ms ease-out both;
}

/* Full reduced-motion compliance: drop spatial travel, pause decorative loops */
@media (prefers-reduced-motion:reduce){
  .kz-bio-modal,.kz-adm-pincard,.kz-rfq-card,.kz-modal-card,.kz-cmd-box,
  #kzBioOverlay.open,.kz-adm-pinoverlay,.kz-rfq-ov.open{
    animation-duration:0.01ms!important;
    animation-iteration-count:1!important;
  }
  .card,.kz-p-card,.kz-cat-card,.kz-app-tile,.card img,.kz-p-card img,
  button:not(:disabled):active,.pill:active,.cat:active,.tab:active,
  .kz-os-dock-btn:active,.kz-app-tile:active,.kz-e-btn:active{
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
  var root = document.documentElement;
  var timer = null;
  var suppress = function(){
    if (root.hasAttribute('data-theme-switching')) return;
    root.setAttribute('data-theme-switching', '');
    try { void document.body && document.body.offsetHeight; } catch (e) {}
    if (timer) cancelAnimationFrame(timer);
    timer = requestAnimationFrame(function(){
      timer = requestAnimationFrame(function(){
        root.removeAttribute('data-theme-switching');
      });
    });
  };
  document.addEventListener('click', function(e){
    if (e.target && e.target.closest && e.target.closest('#kz-theme-btn,#kzOsThemeBtn,[data-theme-toggle],.kz-theme-btn')) {
      suppress();
    }
  }, true);
  var lastTheme = root.getAttribute('data-theme') || '';
  var lastDark = root.classList.contains('dark') || (document.body && document.body.classList.contains('kz-dark'));
  var obs = new MutationObserver(function(){
    var nextTheme = root.getAttribute('data-theme') || '';
    var nextDark = root.classList.contains('dark') || (document.body && document.body.classList.contains('kz-dark'));
    if (nextTheme !== lastTheme || nextDark !== lastDark) {
      lastTheme = nextTheme; lastDark = nextDark;
      suppress();
    }
  });
  obs.observe(root, { attributes: true, attributeFilter: ['data-theme', 'class'] });
  if (document.body) obs.observe(document.body, { attributes: true, attributeFilter: ['class', 'data-theme'] });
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
