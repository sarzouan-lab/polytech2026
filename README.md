# Polytech Aero Support website

Static bilingual site (English at `/`, French at `/fr/`). No build tools or dependencies.

## Edit
All text lives in the `T` table in `build.py`. Change it, then run:

    python3 build.py

This regenerates `index.html` and `fr/index.html`. Styles are in `assets/styles.css`.

## Publish with GitHub Pages
1. Repo Settings > Pages > Source: deploy from branch `main`, folder `/ (root)`.
2. To use polytechaerosupport.com, add the custom domain in the same screen and point the DNS records at GitHub Pages.

## To do before going live
- Confirm with each customer and supplier that they may be named publicly.
