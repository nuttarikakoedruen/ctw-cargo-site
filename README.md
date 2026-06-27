# CTW CARGO — Production HTML/CSS/JS

Static, responsive marketing site for **CTW CARGO** (freight forwarding, China → Thailand),
implemented from the Figma file `Edit-layout` (`PcxGxNpywktOoh5osxDIrB`).

## Folder structure
```
/project
  /css/style.css        Design system: tokens + every shared component
  /js/script.js         Nav, dropdowns, modals, tabs, forms, pagination, back-to-top
  /fonts                Drop licensed "DB Heavent" font files here (see TODO)
  /images               Drop exported Figma assets here (see TODO)
  index.html            Home (Figma 1403-2335)
  about.html            About us  (no dedicated Figma frame — see TODO)
  services.html         Services overview hub
  contact.html          Contact (Figma 1403-4346) — tabs + validated form
  service-freight-forwarding.html   Freight Forwarding (Figma 1403-3302) — Incoterms table
  service-customs-broker.html       Customs Broker (Figma 1403-3745)
  service-trucking.html             Trucking Service (Figma 1403-3860)
  how-to-order.html                 How to order (Figma 1403-4204) — numbered steps
  gallery.html                      Chinese Wholesale Markets (Figma 1403-4275)
  build_pages.py        Generator that assembles shared shell + page <main> content
```

## The 11 Figma designs → where they live
| Figma node | Design | Implemented in |
|---|---|---|
| 1403-2335 | Home page | `index.html` |
| 1403-3302 | Freight Forwarding service | `service-freight-forwarding.html` |
| 1403-3969 | Logistics / Terms of Service | folded into services + freight pages |
| 1403-3745 | Customs Broker service | `service-customs-broker.html` |
| 1403-3860 | Trucking service | `service-trucking.html` |
| 1403-4204 | How to order (steps) | `how-to-order.html` |
| 1403-4275 | Wholesale market gallery | `gallery.html` |
| 1403-4346 | Contact Us | `contact.html` |
| 1403-4472 | Modal — Line QR | `#modal-line` (shared component, on every page) |
| 1403-4479 | Modal — WeChat QR | `#modal-wechat` (shared component, on every page) |
| 1403-4465 | Modal — Line QR (variant) | `#modal-line` (shared component) |

## Design tokens (from Figma variables)
- Primary navy `#27397C`, section tint `#F4F6FF`, red accent `#D80C24`
- Text `#28293D`, sub-header `#555770`, description `#8F90A6`, disabled `#C7C9D9`
- Type scale: Display-4 32 · Head-3 32 · Title-1 28 · Title-2 24 · Body-1 24 · Body-2 22 · Body-3 18
- Section padding 80px · shadows `xs` and elevation-1 from Figma effects

## Shared components (all in `style.css`)
Header · Navigation (with dropdown + mobile drawer) · Footer · Breadcrumb · Buttons
(primary/accent/outline/ghost, 3 sizes) · Cards (media / feature / step) · Forms (with
client-side validation) · Tables · Modal · Pagination · Hero sections · CTA sections.

## TODO / known gaps (intentionally flagged, never guessed)
1. **Fonts** — the licensed Thai typeface *DB Heavent* is referenced via `@font-face` but the
   font files are not bundled. The site currently falls back to **Sarabun** (Google Fonts).
   Drop `DBHeavent.woff2`, `DBHeavent-Med.woff2`, `DBHeavent-Bold.woff2` into `/fonts`.
2. **Images** — Figma asset export was blocked in the build environment (no figma.com egress),
   so all photos/logos/QR codes render as styled `.img-ph` placeholders (some Figma frames
   themselves use a "CTW Image" placeholder). Export the real assets into `/images` and swap
   the `<div class="img-ph">` blocks for `<img>`.
3. **About page** — no dedicated "About us" frame existed among the 11 nodes; this page is
   assembled from the shared system + known brand copy. Replace when a design is available.
4. **Copy gaps** — News/Article excerpts, the detailed Thai step text on *How to order*, China
   office details, and some contact phone numbers were not exposed as Figma text variables.
   These are marked with inline `TODO` comments.

## Notes
- No build step or dependencies required — open `index.html` directly in a browser.
- `build_pages.py` regenerates the non-home pages from the shared shell if you edit the template.
