# VÉRITÉ — DESIGN.md (theme v1)

Direction: **The Label.** The real bottle label (ivory paper, double rule, short centre rule, tracked Latin capitals) is the grammar of the whole store. Black glass, marble, ivory paper and amber light. Nothing else.

Grounding: identity lock of 7 Dec 2026 (colours, fonts, slow motion, dark header with the white wordmark) plus Sultan's font exception of 23 Dec 2026. References studied: Aesop's published token set (one ink colour, ivory/sand surfaces, 0 radius, no shadows, 96–160 px section gaps); Byredo (black #000 and off-white, a single sans, object-first photography); Frédéric Malle and Hermès (service layer, film hero, one quiet CTA). UXKIN was not connected in this session, so no UXKIN design systems were used.

## Colour (CSS variables in `assets/css/verite.css`)
| Token | Value | Role |
|---|---|---|
| `--vr-black` | #000000 | header, footer, hero, guarantee band |
| `--vr-glass` | #0d0c0b | dark chapters (bottle lacquer) |
| `--vr-ivory` | #f4eee4 | page background (label paper) |
| `--vr-paper` | #ece5d8 | product stages, cart summary |
| `--vr-ink` | #1b1917 | text, primary button |
| `--vr-ink-soft` | #5e5850 | secondary text (6.0:1 on ivory) |
| `--vr-amber` | #8a6a3e | amber text on ivory (4.9:1) |
| `--vr-amber-light` | #d6b27a | amber light on black (10:1) |
| `--vr-rule` / `--vr-rule-dark` | ink 20% / ivory 18% | hairlines |
No other hues. Colour from fragrance worlds lives only in the real photography.

## Typography (approved exception 23 Dec 2026)
- **Amiri**: Arabic display only (hero, section titles, fragrance names in Arabic, pull-quotes, the guarantee text). 400/700.
- **VR Sans** = IBM Plex Sans Arabic + IBM Plex Sans: all UI and small text (nav, buttons, prices, cart, forms, labels, footer, body ≤16 px, PDP specs). 400/500.
- **Cormorant Garamond**: the Latin wordmark and Latin display (fragrance names) only. 300/400/500.
Scale (px): 13 · 15 · 16 · 20 · 26 · 32–46 (section) · 36–80 (hero) · 50–112 (chapter name). Arabic display line-height 1.45–1.95; UI 1.7–1.9.
Tracked capitals only where the real label uses them (VÉRITÉ, fragrance names).

## Spacing
Gutter `clamp(20px, 5vw, 72px)`, max width 1360 px. Section rhythm `clamp(64px, 8–14vw, 112–180px)`. Inner steps 4/8/12/16/24/32/48.

## Shape and depth
Radius 0 everywhere. No shadows. Depth comes from black vs ivory and from photography.

## Components
- Primary button: ink fill, ivory text, 54 px high. Ghost button: 1 px current-colour border. Text link: 1 px underline that withdraws on hover; min target 44 px.
- Label frame (`.vr-frame`): outer 1 px rule + inner 45% rule. Used for the Golden Guarantee only.
- Product tile: 4:5 paper stage; PNG cut-outs are contained whole, photographs fill the frame.
- Header: black, 64/76 px, wordmark centred, three links, language, search, account, cart.
- Footer: black, four columns, verified-store line (certificate number only), legal line.

## Imagery
Real product photography from Zid only, plus the house's existing real images (NOIR film, label macro, NOIR on marble, the five-bottle strip). No generated bottles.

## Motion
Slow but bounded: reveals 900 ms ease-out, hero lines 1100 ms with 120 ms stagger, hover 900 ms on images only. All motion off under `prefers-reduced-motion`; the hero film pauses and has a visible pause control.
