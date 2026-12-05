# Dot2Note showcase site

**Live site:** https://dot2note.github.io

Promo-only site. Contains no paid product files.

## Add a product
1. Make a folder `assets/<slug>/` and put the product's images and videos in it.
2. Add an entry to `products.json` (copy the existing one): slug, name, tagline, cover, etsy, gumroad, price, pills, videos, images.
3. Commit. The home page and a `product.html?p=<slug>` page appear automatically.

Only list products that are live and for sale.

## Live demos
Demo builds go in their own folder (e.g. `kids-journal/index.html`) and are linked with a `demo` field in `products.json`.
Demos are cut-down previews: a banner with the Etsy link, only 2 months unlocked, and a DEMO watermark on every PDF. Never upload the full product file.
