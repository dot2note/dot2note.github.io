# Dot2Note showcase site

**Live site:** https://dot2note.github.io

Promo-only site. Contains no paid product files.

## Add a product
1. Make a folder `assets/<slug>/` and put the product's images and videos in it.
2. Add an entry to `products.json` (copy the existing one): slug, name, tagline, cover, etsy, gumroad, price, pills, videos, images.
3. Commit. The home page and a `product.html?p=<slug>` page appear automatically.

Only list products that are live and for sale.

## Live demos
Each demo is a cut-down copy of one product tool in its own folder, listed in the product's `demos` field in `products.json` (shown on its product page).

| Demo | Folder | Demo limits |
| --- | --- | --- |
| Learning Journal | `kids-journal/` | May and June only (other months' content removed), DEMO watermark on PDFs |
| CrayonTalk | `crayontalk/` | 29 of 136 drawings (the rest removed, shown as locked), downloads locked |
| CrayonTalk Printables | `printables/` | DEMO watermark on pages, PDF and print |
| Sprout Math | `sprout-math/` | 2 skills per grade, 18 of 50 (the others' problem code removed) |
| Welcome Book, Sign Maker, Menu Maker | `welcome-book/`, `sign-maker/`, `menu-maker/` | DEMO watermark on preview, PNG, PDF and print |
| Booking Tracker | `booking-tracker/` | 5 bookings + 5 expenses, CSV locked, watermarked print |
| Food Cost Calculator | `food-cost/` | 3 dishes, CSV locked, watermarked print |
| Tip-Out Calculator | `tip-out/` | 3 people, CSV locked, watermarked print |

Never upload a full product file here.
