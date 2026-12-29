# Polytech Aero Support Inc. website

Static bilingual site (English at `/`, French at `/fr/`), 30 pages, no build tools or dependencies.

## Edit
- All text is in `content.py` (services, programs, page copy, both languages).
- Layout is in `build.py`; styles in `assets/styles.css`; photos in `assets/img/`.
- After any change run `python3 build.py`. It regenerates every page plus `sitemap.xml` and `robots.txt`.

## Publish
GitHub Pages serves the `main` branch from the root folder.
To use polytechaerosupport.com, add the custom domain under Settings > Pages and point DNS at GitHub Pages.
`BASE` in `content.py` is the public address used for canonical links, hreflang and the sitemap.

## Notes
- The contact form opens the visitor's email program with the request filled in. To collect submissions directly, connect a form service and change the form handler in `build.py`.
- Customer names are intentionally omitted from programs until release is approved.
