# eldritchplans.com

Website for Eldritch Plans LLC, served by GitHub Pages from the `main` branch.

Plain static files, no build step:

| Path | What |
| --- | --- |
| `index.html` | Home page: the company, its games, contact |
| `privacy.html` | The privacy policy, at <https://eldritchplans.com/privacy> (linked from store listings and from the games) |
| `404.html` | Page not found |
| `assets/style.css` | The company look: paper `#E4E6E1`, ink `#1A1A1A`, green `#2E6B4F` |
| `assets/fonts/` | IM Fell English SC (Igino Marini, SIL Open Font License; see `OFL.txt`), hosted here so the site loads nothing from other sites |

The privacy policy says the site has no cookies, analytics or third-party requests. Keep it true: don't add
hosted fonts, embeds or scripts from other sites without updating the policy.

Preview locally: `uv run python tools/preview.py`, then open <http://127.0.0.1:8765/>. It serves clean URLs
(`/privacy`) and the 404 page the way GitHub Pages does.
