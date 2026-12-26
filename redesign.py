#!/usr/bin/env python3
"""MusePrime redesign layer, applied to the pinned upstream checkout.

Direction (from GitHub awesome-design-systems: Apple HIG materials,
Radix color/focus discipline, Primer borders, Carbon spacing/type):
deep emerald + champagne gold on warm porcelain (light) and
green-black (dark). Token-first override appended to the existing
stylesheets; layout and functionality are untouched.
"""
import pathlib
import sys

ROOT = pathlib.Path.cwd()

STYLES_OVERRIDE = r"""

/* ==========================================================================
   MusePrime redesign — Emerald & Champagne design layer
   Ideas: Apple HIG (materials, SF type), Radix (color scales, focus rings),
   Primer (hairline borders), Carbon (spacing & type discipline).
   ========================================================================== */
:root {
  --rail-bg: #eef0e9;
  --rail-hover: #e4e8dc;
  --rail-active: #dcebe2;
  --list-bg: #fffdf8;
  --stage-bg: #f6f4ee;
  --card-hover: #f8f6f0;
  --card-active: #e9f3ec;
  --card-active-border: #b9d8c6;
  --border: #e6e1d3;
  --border-strong: #d3ccb8;
  --text-main: #13211a;
  --text-sub: #55665c;
  --text-muted: #8b978e;
  --primary: #0b6b4f;
  --primary-hover: #08573f;
  --primary-soft: rgba(11, 107, 79, 0.10);
  --gold: #c8a24a;
  --gold-soft: rgba(200, 162, 74, 0.16);
  --online: #0e9f6e;
  --danger: #d64545;
  --danger-hover: #b93636;
  --danger-soft: #fdf0f0;
  --warn-bg: #fdf6e3;
  --warn-border: #ecd9a0;
  --warn-text: #7c5c10;
  font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Microsoft YaHei", sans-serif;
  font-feature-settings: "tnum" 1, "cv05" 1;
  letter-spacing: -0.006em;
}

:root[data-theme="dark"] {
  --rail-bg: #0b110e;
  --rail-hover: #16211b;
  --rail-active: #173528;
  --list-bg: #101713;
  --stage-bg: #090e0b;
  --card-hover: #16211b;
  --card-active: #143024;
  --card-active-border: #256b4e;
  --border: #203028;
  --border-strong: #2e4438;
  --text-main: #edf3ee;
  --text-sub: #a9bbae;
  --text-muted: #718276;
  --primary: #2fbf8f;
  --primary-hover: #27a87c;
  --primary-soft: rgba(47, 191, 143, 0.16);
  --gold: #d4af5f;
  --gold-soft: rgba(212, 175, 95, 0.18);
  --online: #2fbf8f;
  --danger: #f07676;
  --danger-hover: #e85d5d;
  --danger-soft: rgba(214, 69, 69, 0.16);
  --warn-bg: rgba(200, 162, 74, 0.14);
  --warn-border: rgba(200, 162, 74, 0.38);
  --warn-text: #ecd9a0;
}

::selection { background: var(--gold-soft); }

/* Hairline scrollbars, Radix-style */
* { scrollbar-width: thin; scrollbar-color: var(--border-strong) transparent; }
*::-webkit-scrollbar { width: 8px; height: 8px; }
*::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 8px; border: 2px solid transparent; background-clip: content-box; }
*::-webkit-scrollbar-track { background: transparent; }

/* Focus: visible gold ring, never removed */
:focus-visible {
  outline: 2px solid var(--gold);
  outline-offset: 2px;
  border-radius: 6px;
}

/* Rail */
.service-rail {
  background: linear-gradient(180deg, var(--rail-bg), var(--stage-bg));
  border-right: 1px solid var(--border);
}
.rail-brand-img { border-radius: 12px; box-shadow: 0 4px 14px rgba(11, 107, 79, 0.22); }
.rail-btn { border-radius: 14px; transition: background 0.16s ease, color 0.16s ease, transform 0.12s ease; }
.rail-btn.active { background: var(--rail-active); color: var(--primary); }
.rail-btn.active::before { background: var(--gold); width: 3px; height: 22px; border-radius: 0 4px 4px 0; }
.rail-logo-box { border-radius: 13px; border-color: var(--border); box-shadow: 0 2px 6px rgba(19, 33, 26, 0.06); }
.rail-btn.active .rail-logo-box {
  border-color: var(--card-active-border);
  box-shadow: 0 4px 12px rgba(11, 107, 79, 0.16);
}

/* Account cards */
.account-row {
  border-radius: 14px;
  border: 1px solid var(--border);
  background: var(--list-bg);
  padding: 9px 12px;
  box-shadow: 0 1px 2px rgba(19, 33, 26, 0.03);
}
.account-row:hover {
  background: var(--card-hover);
  border-color: var(--border-strong);
  box-shadow: 0 4px 14px rgba(19, 33, 26, 0.05);
}
.account-row.active {
  background: linear-gradient(180deg, var(--card-active), var(--list-bg));
  border-color: var(--card-active-border);
  box-shadow: inset 3px 0 0 var(--gold), 0 4px 14px rgba(11, 107, 79, 0.10);
}
.account-alias { letter-spacing: -0.01em; }

/* Buttons */
.btn {
  border-radius: 10px;
  border-color: var(--border-strong);
  background: var(--list-bg);
  font-weight: 580;
  letter-spacing: -0.004em;
  transition: background 0.15s ease, border-color 0.15s ease, transform 0.1s ease, box-shadow 0.15s ease;
}
.btn:hover { background: var(--card-hover); }
.btn:active { transform: scale(0.98); }
.btn.primary {
  background: linear-gradient(180deg, var(--primary), var(--primary-hover));
  border-color: var(--primary-hover);
  box-shadow: 0 3px 10px rgba(11, 107, 79, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.18);
}
.btn.primary:hover { background: linear-gradient(180deg, var(--primary-hover), var(--primary-hover)); }

/* Modals & inputs */
.modal-card {
  background: var(--list-bg);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 20px;
  box-shadow: 0 24px 64px rgba(9, 20, 15, 0.18), 0 4px 16px rgba(9, 20, 15, 0.08);
}
.modal-title { font-size: 15.5px; font-weight: 680; letter-spacing: -0.014em; }
.modal-input {
  height: 38px;
  border-radius: 11px;
  border-color: var(--border-strong);
  background: var(--stage-bg);
}
.modal-input:focus {
  background: var(--list-bg);
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-soft);
}

/* Pills, chips, badges */
.status-pill, .count-badge, .shortcut-status-pill, .rail-pending-tag {
  border-radius: 999px;
  letter-spacing: 0.01em;
}

/* Headings get editorial tightness */
h1, h2, h3, .column-header, .account-section-title {
  letter-spacing: -0.016em;
}

@media (prefers-reduced-motion: reduce) {
  * { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
}
"""

PRIME_HUB_OVERRIDE = r"""

/* MusePrime redesign — Emerald & Champagne tokens for Prime Hub */
:root {
  --ph-bg: #f6f4ee;
  --ph-surface: #fffdf8;
  --ph-surface-2: #f8f6f0;
  --ph-border: rgba(19, 33, 26, 0.09);
  --ph-border-strong: rgba(19, 33, 26, 0.16);
  --ph-text: #13211a;
  --ph-text-muted: #55665c;
  --ph-accent: #0b6b4f;
  --ph-accent-soft: rgba(11, 107, 79, 0.10);
  --ph-emerald: #0b6b4f;
  --ph-emerald-soft: rgba(11, 107, 79, 0.12);
  --ph-amber: #b8860b;
  --ph-rose: #c2414b;
  --ph-shadow-sm: 0 2px 10px rgba(19, 33, 26, 0.05);
  --ph-shadow-md: 0 10px 32px rgba(19, 33, 26, 0.09);
}
html[data-theme="dark"], :root.dark {
  --ph-bg: #090e0b;
  --ph-surface: #101713;
  --ph-surface-2: #16211b;
  --ph-border: rgba(237, 243, 238, 0.09);
  --ph-border-strong: rgba(237, 243, 238, 0.17);
  --ph-text: #edf3ee;
  --ph-text-muted: #a9bbae;
  --ph-accent: #2fbf8f;
  --ph-accent-soft: rgba(47, 191, 143, 0.16);
  --ph-emerald: #2fbf8f;
  --ph-emerald-soft: rgba(47, 191, 143, 0.16);
  --ph-amber: #d4af5f;
  --ph-rose: #f07676;
  --ph-shadow-sm: 0 2px 12px rgba(0, 0, 0, 0.30);
  --ph-shadow-md: 0 14px 36px rgba(0, 0, 0, 0.42);
}
@media (prefers-color-scheme: dark) {
  html:not([data-theme="light"]) {
    --ph-bg: #090e0b;
    --ph-surface: #101713;
    --ph-surface-2: #16211b;
    --ph-border: rgba(237, 243, 238, 0.09);
    --ph-border-strong: rgba(237, 243, 238, 0.17);
    --ph-text: #edf3ee;
    --ph-text-muted: #a9bbae;
    --ph-accent: #2fbf8f;
    --ph-accent-soft: rgba(47, 191, 143, 0.16);
    --ph-emerald: #2fbf8f;
    --ph-emerald-soft: rgba(47, 191, 143, 0.16);
    --ph-amber: #d4af5f;
    --ph-rose: #f07676;
  }
}
.ph-root { letter-spacing: -0.006em; }
"""

for rel, css in [("src/styles.css", STYLES_OVERRIDE), ("src/prime_hub.css", PRIME_HUB_OVERRIDE)]:
    p = ROOT / rel
    if not p.exists():
        sys.exit(f"REDESIGN FAILED: {rel} not found")
    s = p.read_text()
    if "Emerald & Champagne" in s:
        print(f"{rel} already redesigned, skipping")
        continue
    p.write_text(s.rstrip() + "\n" + css)
    print(f"redesigned {rel} (+{len(css)} chars)")

print("Redesign layer applied.")
