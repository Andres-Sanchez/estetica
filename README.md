# Kalm Moments — Premium Spa Website Concept

A complete, responsive static HTML/CSS/JavaScript demo based on an early portfolio project. No build tools or runtime dependencies.

![Kalm Moments social preview](assets/github-preview.png)

## Pages and features
- `index.html` — editorial landing page, storytelling, treatments, benefits, gallery and CTA.
- `services.html` — complete menu: 3 categories, 9 example treatments with prices/durations.
- `booking.html` — **local-only demo** to preview a selection, no HTTP submission, payment, customer account or reservation.
- `privacy.html` — transparent privacy/demo notice; `home.html` forwards older links to the new homepage.
- Responsive mobile navigation, accessible labels, keyboard focus, scroll reveals via IntersectionObserver with reduced-motion support.
- SEO title/description, Open Graph/Twitter previews, favicon, manifest, robots and sitemap, optional deployment domain configurator.

## Start
Open `index.html` or use `python -m http.server 8000` and visit `http://localhost:8000`. Upload all project files to Cloudflare Pages, GitHub Pages or any static host. Root index will be detected automatically.

## IMPORTANT: Configure your real domain before production
The uploaded project did not include a verified live domain. Run `python configure_site.py https://your-real-domain.example` **after you know the real HTTPS URL** to generate absolute canonical/OG/Twitter image URLs, `sitemap.xml` and `robots.txt`. The included robots.txt blocks crawling and sitemap.xml is intentionally empty until this step. Do not publish without configuring your real domain. If deploying to a subdirectory, use the complete base URL, e.g. `https://username.github.io/kalm-moments`. Re-run when the domain changes. `configure_site.py` uses standard Python only.

For the demo pages, `booking.html` is intentionally `noindex,follow`; other pages are indexable. Public release should be delayed until the photo rights are verified.

## Before using for a real spa
1. Replace demo pricing, brand details, privacy information, placeholder contact and photographs.
2. Verify legal rights to every photograph (see `ASSET-LICENSES.md`).
3. Connect a real scheduling service only with suitable privacy notices, consent and server-side validation. This template **never processes payments**.
4. Check generated metadata, sitemap URLs and site preview on the final domain.
5. Test touch, keyboard and accessibility plus Lighthouse before deployment.

## Design tokens
Warm ivory `#f6f3eb`; forest `#25372e`; muted olive `#52634f`; soft sage `#a9b5a0`; earthy clay `#ad8c73`. Native system sans plus Georgia editorial serif; no third-party fonts or tracking dependencies.

## License
Code MIT © 2026 Andres Sanchez. Excludes uploaded photos and third-party visuals. See `LICENSE` and `ASSET-LICENSES.md`.
