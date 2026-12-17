# Glonex Plast website

Static multi-page product website for Glonex Plast (India) Pvt Ltd. Content and images come from the company catalogue (23-10-26).

## Pages
- `index.html` – Home (animated hero, brands, featured products, FAQ preview)
- `faq.html` – Frequently asked questions (FAQ text lives in `build/gen.py`, `FAQS`)
- `about.html`, `manufacturing.html`, `contact.html`
- `products.html` – all products with filters (`products.html?brand=agri` preselects a range)
- `glow-agri.html`, `glow-drain.html`, `glow-aqua.html`, `glow-well.html`, `upvc-plumbing.html` – one page per range

## Editing
- Products, brands and company details: `js/data.js` (no rebuild needed).
- Page copy, header and footer: edit `build/gen.py`, then run `python3 build/gen.py` and commit the regenerated HTML.
- Behaviour (hero animation, filters, WhatsApp links, contact form): `js/app.js`. Styles: `css/styles.css`.
- Images: `img/` (cropped from the catalogue).

No build step on Netlify; the publish directory is the repo root.
