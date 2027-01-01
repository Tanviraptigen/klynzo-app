#!/usr/bin/env python3
"""Apply MoveOn-inspired Pure White B2B Marketplace Editorial UI to Klynzo B2B (b2b.klynzo.pages.dev & B2B Apps).

Design language (light mode default; dark mode preserved cleanly when toggled):
- Pure crisp #FFFFFF canvas, header, sections & bottom navigation bar (zero grey/cream tint)
- Borderless, shadowless product cards sitting directly on #FFFFFF
- Rounded-xl (14px) 1:1 product imagery with subtle dark-glass origin pill
- 2-line crisp #111827 title, yellow star + muted Sold count row
- Vibrant MoveOn Emerald (#00A859) BDT wholesale price
- Signature supplier verification badges (Gold Factory / Coral Top Rated / Emerald Verified)
- Clean muted MOQ line below badge
- Responsive 2-col mobile, 3-col tablet/iPad, 5-col desktop grid
- Emerald (#00A859) active bottom-nav & header accents

Usage:
  python3 scripts/b2b_moveon_white_ui.py <path/to/index.html> [...]
"""
from __future__ import annotations

import sys
from pathlib import Path

MARKER = 'id="klynzo-b2b-moveon-white-ui"'

PAYLOAD = r"""
<style id="klynzo-b2b-moveon-white-ui">
/* ── MoveOn-Inspired Pure White B2B Marketplace Theme (Light Mode) ── */
:root:not([data-theme="dark"]){
  --bg:#ffffff!important;
  --bg2:#ffffff!important;
  --surface:#ffffff!important;
  --card:#ffffff!important;
  --panel:#ffffff!important;
  --line:#f1f5f9!important;
  --ink:#111827!important;
  --muted:#6b7280!important;
  --acc:#00a859!important;
  --acc2:#059669!important;
  --shadow:none!important;
  --shadow-lg:none!important;
}
html:not([data-theme="dark"]),
html:not([data-theme="dark"]) body,
html:not([data-theme="dark"]) #app,
html:not([data-theme="dark"]) .page,
html:not([data-theme="dark"]) .sec,
html:not([data-theme="dark"]) .wrap,
html:not([data-theme="dark"]) .main{
  background:#ffffff!important;
  background-image:none!important;
  color:#111827!important;
}

/* Pure White Header & Clean Search Pill */
html:not([data-theme="dark"]) .top,
html:not([data-theme="dark"]) .top.plain{
  background:rgba(255,255,255,.98)!important;
  border-bottom:1px solid #f1f5f9!important;
  box-shadow:none!important;
}
html:not([data-theme="dark"]) .top .searchbox,
html:not([data-theme="dark"]) .searchwrap>.searchbox{
  background:#f3f4f6!important;
  border:1px solid #e5e7eb!important;
  box-shadow:none!important;
}
html:not([data-theme="dark"]) .top .searchbox:focus-within{
  background:#ffffff!important;
  border-color:#00a859!important;
  box-shadow:0 0 0 3px rgba(0,168,89,.12)!important;
}
html:not([data-theme="dark"]) .dlinks .dl.on,
html:not([data-theme="dark"]) .top:not(.plain) .dlinks .dl.on{
  color:#00a859!important;
  background:#ecfdf5!important;
  box-shadow:none!important;
}

/* Pure White Bottom Navigation Bar with Emerald Active State */
html:not([data-theme="dark"]) .bnav,
html:not([data-theme="dark"]) nav.bnav{
  background:#ffffff!important;
  border-top:1px solid #f1f5f9!important;
  box-shadow:0 -2px 10px rgba(15,23,42,.03)!important;
}
html:not([data-theme="dark"]) .bnav button,
html:not([data-theme="dark"]) .bnav a{
  color:#374151!important;
}
html:not([data-theme="dark"]) .bnav .on,
html:not([data-theme="dark"]) .bnav .active,
html:not([data-theme="dark"]) .bnav button.on,
html:not([data-theme="dark"]) .bnav a.on{
  color:#00a859!important;
}

/* Borderless, Shadowless MoveOn Editorial Product Grid & Cards */
.grid{
  display:grid!important;
  grid-template-columns:repeat(2,minmax(0,1fr))!important;
  gap:14px 12px!important;
  padding:0 12px!important;
}
@media (min-width:640px){
  .grid{
    grid-template-columns:repeat(3,minmax(0,1fr))!important;
    gap:18px 14px!important;
    padding:0 16px!important;
  }
}
@media (min-width:1024px){
  .grid{
    grid-template-columns:repeat(5,minmax(0,1fr))!important;
    gap:22px 16px!important;
    padding:0 24px!important;
  }
}

html:not([data-theme="dark"]) .card{
  background:#ffffff!important;
  border:none!important;
  border-radius:0!important;
  box-shadow:none!important;
  overflow:visible!important;
}
html:not([data-theme="dark"]) .card:hover{
  box-shadow:none!important;
  transform:none!important;
}
.card .pic{
  border-radius:14px!important;
  overflow:hidden!important;
  aspect-ratio:1/1!important;
  background:#f8fafc!important;
  position:relative!important;
}
.card:hover .pic img{
  transform:scale(1.035)!important;
}
.card .pic::after{display:none!important}

/* Flush Editorial Text Below Image */
.card .cb{
  padding:8px 2px 4px!important;
  background:transparent!important;
}
html:not([data-theme="dark"]) .card .n{
  color:#111827!important;
  font-size:13.5px!important;
  font-weight:500!important;
  line-height:1.36!important;
  margin-bottom:5px!important;
  display:-webkit-box!important;
  -webkit-line-clamp:2!important;
  -webkit-box-orient:vertical!important;
  overflow:hidden!important;
}

/* Rating + Sold Count Row */
.card .kz-card-sales{
  display:flex!important;
  align-items:center!important;
  justify-content:space-between!important;
  font-size:12px!important;
  color:#6b7280!important;
  margin:3px 0 4px!important;
}

/* Vibrant MoveOn Emerald BDT Price */
html:not([data-theme="dark"]) .card .price,
html:not([data-theme="dark"]) .card .pr{
  color:#00a859!important;
  font-size:16.5px!important;
  font-weight:800!important;
  letter-spacing:-.01em!important;
  font-variant-numeric:tabular-nums!important;
}
html:not([data-theme="dark"]) .card .old,
html:not([data-theme="dark"]) .card .mrp{
  color:#9ca3af!important;
  font-size:11.5px!important;
  font-weight:500!important;
}

/* Signature Supplier Verification Badges & Clean Muted MOQ */
.card .kz-card-b2b{
  display:flex!important;
  flex-direction:column!important;
  align-items:flex-start!important;
  gap:4px!important;
  margin-top:5px!important;
  padding-right:34px!important;
}
.card .kz-ver-pill{
  display:inline-flex!important;
  align-items:center!important;
  gap:4px!important;
  padding:2.5px 7px!important;
  border-radius:6px!important;
  font-size:10.5px!important;
  font-weight:750!important;
  color:#ffffff!important;
  border:none!important;
  background:linear-gradient(90deg,#00a859,#10b981)!important;
}
.card:nth-child(3n+1) .kz-ver-pill{
  background:linear-gradient(90deg,#b8860b,#d99b1e)!important;
}
.card:nth-child(3n+2) .kz-ver-pill{
  background:linear-gradient(90deg,#dc2626,#f43f5e)!important;
}
html:not([data-theme="dark"]) .card .kz-moq-pill{
  background:transparent!important;
  border:none!important;
  padding:0!important;
  color:#6b7280!important;
  font-size:12px!important;
  font-weight:500!important;
}

/* Origin Glass Pill at Bottom-Left of Product Photo */
.card .pic .kz-b2b-badge{
  top:auto!important;
  bottom:8px!important;
  left:8px!important;
  right:auto!important;
  background:rgba(15,23,42,.68)!important;
  backdrop-filter:blur(6px)!important;
  color:#ffffff!important;
  font-size:10.5px!important;
  font-weight:700!important;
  padding:3px 8px!important;
  border-radius:999px!important;
  border:1px solid rgba(255,255,255,.16)!important;
}

/* Subtle Clean Quick-Add Button */
html:not([data-theme="dark"]) .card .qa{
  background:#ecfdf5!important;
  color:#00a859!important;
  border:1px solid #d1fae5!important;
  box-shadow:none!important;
}
html:not([data-theme="dark"]) .card .qa:hover{
  background:#00a859!important;
  color:#ffffff!important;
}

/* Clean White Categories, Banners & Sections */
html:not([data-theme="dark"]) .trust,
html:not([data-theme="dark"]) .cat,
html:not([data-theme="dark"]) .chip,
html:not([data-theme="dark"]) .pill{
  background:#f8fafc!important;
  border-color:#e5e7eb!important;
  box-shadow:none!important;
}
html:not([data-theme="dark"]) .chip.on,
html:not([data-theme="dark"]) .pill.on{
  background:#00a859!important;
  color:#ffffff!important;
  border-color:#00a859!important;
}
html:not([data-theme="dark"]) .kz-api-pill.primary{
  background:#00a859!important;
  border-color:#00a859!important;
  color:#ffffff!important;
}
html:not([data-theme="dark"]) .kz-api-pill{
  background:#ffffff!important;
  border:1px solid #e5e7eb!important;
  box-shadow:0 4px 14px rgba(15,23,42,.08)!important;
}
</style>
"""


def inject(path: Path) -> bool:
    if not path.exists():
        return False
    html = path.read_text(encoding="utf-8")
    if MARKER in html:
        print(f"[b2b-moveon-white] already present: {path}")
        return False
    if "</body>" not in html:
        raise SystemExit(f"Could not find </body> in {path}")
    html = html.replace("</body>", PAYLOAD + "\n</body>", 1)
    path.write_text(html, encoding="utf-8")
    print(f"[b2b-moveon-white] injected MoveOn Pure White B2B UI into: {path}")
    return True


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 scripts/b2b_moveon_white_ui.py <index.html> [...]")
    for arg in sys.argv[1:]:
        inject(Path(arg))


if __name__ == "__main__":
    main()
