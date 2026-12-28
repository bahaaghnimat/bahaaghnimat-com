# bahaaghnimat.com — personal site

Static site (no framework, no build dependencies at runtime). Independent from the Omega platform repo.

- `python3 build.py` regenerates all pages (edit CONFIG at the top: socials, email, certificates).
- `python3 serve.py 8080` local preview with clean URLs.
- URLs mirror the old site: `/`, `/math291`, `/math291/midterm-subject`, `/math291/final-subject`, `/math291/review`, `/math291/test-bank`, plus `/omega`.
- Add event photos: drop images in `assets/events/` and re-run build. Add certificates: put images in `assets/certs/` and set `"img"` in CERTS.
- Deploy: any static host (Cloudflare Pages / GitHub Pages / Netlify). Output dir = repo root.
