# I&D Projects website (id-projects.com)

A static site in Hebrew (`/`) and English (`/en/`). No cookies, trackers or outside requests.

- `content.py`: all the wording, in both languages, and the contact addresses. Edit it, then run `python3 build.py`.
- `build.py`: the page templates.
- `public/style.css`: the look. Brand colours are the variables at the top.
- `public/logo.svg`: the logo mark (logo 22 of the brand kit). `favicon.svg` is the same mark with larger letters.
- `public/site.js`: the working examples, the contact form (it opens the visitor's own email program) and the side contents list.
- `public/`: the finished site, ready to publish as is.

Every push to `main` publishes `public/` through GitHub Pages (`.github/workflows/deploy.yml`).

- Domain: set `id-projects.com` under Settings, Pages, Custom domain in this repository only.
- DNS at the registrar: four `A` records on `@` (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153) and `CNAME` `www` to `dannygelman95.github.io`. Leave mail records (`MX`, `TXT`) alone.
