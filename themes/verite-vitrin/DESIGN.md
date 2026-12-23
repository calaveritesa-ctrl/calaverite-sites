# VÉRITÉ — DESIGN.md (theme v2 «المعرض / Gallery»)

Approved by Sultan, 23 Dec 2026 («كمل»). Replaces v1 «The Label».

**Direction.** A light gallery. The page is off-white, the campaign light lives inside full-bleed images, and the products stand on light stone. Black is used once: «أضف إلى السلة». Light and inviting, never gloomy, never crowded.

## Tokens (`assets/css/verite.css`)
| Token | Value | Role |
|---|---|---|
| `--vr-paper` | #FBFBF9 | page |
| `--vr-stone` | #F1F0EC | product stages, guarantee band, cart summary |
| `--vr-ink` | #161615 | text and the one strong button |
| `--vr-mute` | #6B6963 | secondary text (5.4:1 on paper, 5.0:1 on stone) |
| `--vr-line` | #E2E0DA | hairlines |
| `--vr-gold` | #9A8A62 | guarantee mark only, decorative |

## Type
- Amiri: Arabic display (hero line, section titles, mood lines, PDP lede).
- IBM Plex Sans Arabic + IBM Plex Sans ("VR Sans"): all UI and small text.
- Cormorant Garamond 500: Latin wordmark and fragrance names only.

## Rules built into the templates
- Grids are data-driven: every product chosen in the editor or in the category is shown. No fixed count, and the copy never says «الخمسة».
- The line under each name is the **mood line**: the first sentence of the product's Zid short description (e.g. «يقظةٌ ليمونية»). Scent-family labels are not shown anywhere (Sultan, 23 Dec 2026).
- Notes appear only on the product page, read from the Zid description lines «الافتتاحية / القلب / القاعدة».
- Product images sit on stone with `mix-blend-mode: multiply`, so transparent PNGs and white-background JPGs both blend into the stone.
- The cart is «السلة» everywhere.
- Golden Guarantee wording is verbatim in `components/verite/guarantee.jinja`, the PDP and the cart.
- Motion: one 2.4 s image settle on the hero. `prefers-reduced-motion` removes all motion.
