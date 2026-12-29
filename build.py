#!/usr/bin/env python3
"""Static site generator for Polytech Aero Support Inc. No dependencies.
Text lives in content.py. Run: python3 build.py"""
import json, shutil
from pathlib import Path
from html import escape as esc
from content import *
from cabin import cabin_svg, trend_svg
ART = {'drawing': cabin_svg, 'trend': trend_svg}

ROOT = Path(__file__).parent
ADDR = {"en": "970 Montée de Liesse, Suite 209<br>Saint-Laurent, Québec H4T 1W7<br>Canada",
        "fr": "970, montée de Liesse, bureau 209<br>Saint-Laurent (Québec) H4T 1W7<br>Canada"}
TOP = ["services", "programs", "approvals", "about", "contact"]


def url(lang, path):            # site path of a page, e.g. "fr/services/aircraft-weighing/"
    return ("fr/" if lang == "fr" else "") + path


def rel(frm, to):               # relative link between two site paths
    depth = frm.count("/")
    return "../" * depth + to if (depth or to) else "./"


def svc_img(s, P, cls="", alt=""):
    if s["img"] in ART:
        return f'<div class="imgbox drawing {cls}">{ART[s["img"]](alt)}</div>'
    return f'<img class="{cls}" src="{P}assets/img/{s["img"]}.jpg" alt="{esc(alt)}" style="object-position:{s["pos"]}" loading="lazy" width="1800" height="1012">'


def page(lang, path, title, desc, body, hero=None, schema=None, og="cabin-retrofit"):
    u = UI[lang]
    here = url(lang, path)
    P = "../" * here.count("/")
    L = lambda p: rel(here, url(lang, p))
    other = "en" if lang == "fr" else "fr"
    otherlink = rel(here, url(other, path))
    drop = "".join(f'<a href="{L("services/" + s["slug"] + "/")}">{esc(s[lang]["nav"])}</a>' for s in SERVICES)
    nav = (f'<div class="has-drop"><a href="{L("services/")}">{u["services"]}</a><div class="drop">{drop}</div></div>'
           + "".join(f'<a href="{L(k + "/")}">{u[k]}</a>' for k in TOP[1:4]))
    foot_s = "".join(f'<li><a href="{L("services/" + s["slug"] + "/")}">{esc(s[lang]["nav"])}</a></li>' for s in SERVICES)
    foot_c = "".join(f'<li><a href="{L(k + "/")}">{u[k]}</a></li>' for k in TOP)
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": COMPANY, "url": BASE + "/",
           "logo": BASE + "/assets/logo-full.svg", "image": BASE + "/assets/img/cabin-retrofit.jpg", "telephone": PHONE, "email": EMAIL,
           "address": {"@type": "PostalAddress", "streetAddress": "970 Montée de Liesse, Suite 209", "addressLocality": "Saint-Laurent",
                       "addressRegion": "QC", "postalCode": "H4T 1W7", "addressCountry": "CA"},
           "areaServed": "Worldwide", "foundingDate": "1990",
           "description": PAGES["en"]["home"]["desc"]}
    ld = [org] + (schema or [])
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    canon = BASE + "/" + here
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{BASE}/{url('en', path)}">
<link rel="alternate" hreflang="fr" href="{BASE}/{url('fr', path)}">
<link rel="alternate" hreflang="x-default" href="{BASE}/{url('en', path)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{COMPANY}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}/assets/img/{og}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{P}assets/logo-mark.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{P}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{P}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/styles.css">
{lds}
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<div class="utility"><div class="wrap">
  <span>{u['tagline']}</span>
  <span class="u-right"><a href="tel:{PHONE_HREF}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a><a class="lang" href="{otherlink}" hreflang="{other}" lang="{other}">{u['other']}</a></span>
</div></div>
<header class="masthead"><div class="wrap">
  <a class="logo" href="{L('')}" aria-label="{COMPANY}"><img src="{P}assets/logo-full.svg" alt="{COMPANY}, Transport Canada Design Approval Organization DAO 08-Q-02" width="145" height="106"></a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="{u['menu']}"><label for="navtoggle" class="burger"><span></span><span></span><span></span></label>
  <nav class="nav" aria-label="Main">{nav}<a class="btn btn-cta" href="{L('contact/')}">{u['cta']}</a></nav>
</div></header>
<main id="main">
{hero or ''}
{body}
<section class="cta-band"><div class="wrap">
  <div><h2>{u['band_h']}</h2><p>{u['band_p']}</p></div>
  <div class="cta-actions"><a class="btn btn-cta" href="{L('contact/')}">{u['cta']}</a><a class="btn btn-ghost" href="tel:{PHONE_HREF}">{u['call']} {PHONE}</a></div>
</div></section>
</main>
<footer class="footer"><div class="wrap">
  <div class="f-brand"><img src="{P}assets/logo-full-light.svg" alt="" width="150" height="110"><p><strong>{COMPANY}</strong></p><p>{u['footer_tag']}</p></div>
  <div><h3>{u['services']}</h3><ul>{foot_s}</ul></div>
  <div><h3>{COMPANY}</h3><ul>{foot_c}<li><a href="{L('about/')}#careers">{u['careers']}</a></li></ul></div>
  <div><h3>{u['office']}</h3><p>{ADDR[lang]}</p><p><a href="tel:{PHONE_HREF}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div><div class="wrap f-legal"><span>&copy; 2026 {COMPANY} {u['rights']}</span><span>DAO 08-Q-02</span></div></footer>
<script>
document.querySelectorAll('.cert-view').forEach(function (el) {{
  ['contextmenu', 'dragstart', 'selectstart'].forEach(function (ev) {{ el.addEventListener(ev, function (e) {{ e.preventDefault(); }}); }});
}});
var f = document.getElementById('rfp');
if (f) f.addEventListener('submit', function (e) {{
  e.preventDefault();
  var d = new FormData(f), lines = [];
  d.forEach(function (v, k) {{ if (v) lines.push(k + ': ' + v); }});
  location.href = 'mailto:{EMAIL}?subject=' + encodeURIComponent(f.dataset.subject + (d.get(f.dataset.co) ? ' - ' + d.get(f.dataset.co) : '')) + '&body=' + encodeURIComponent(lines.join('\\n'));
}});
</script>
</body>
</html>
"""


def crumbs(lang, here, trail):
    u = UI[lang]
    items = [(u["home"], rel(here, url(lang, "")))] + [(n, rel(here, url(lang, p)) if p is not None else None) for n, p in trail]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(f'<a href="{h}">{esc(n)}</a>' if h else f"<span>{esc(n)}</span>" for n, h in items) + "</nav>"


def sub_hero(lang, here, h1, lead, trail, img=None, pos="center"):
    P = "../" * here.count("/")
    bg = f' style="background-image:linear-gradient(90deg,rgba(23,15,85,.94) 0%,rgba(23,15,85,.82) 45%,rgba(23,15,85,.35) 100%),url({P}assets/img/{img}.jpg);background-position:{pos}"' if img else ""
    return f'<section class="subhero"{bg}><div class="wrap">{crumbs(lang, here, trail)}<h1>{esc(h1)}</h1><p>{esc(lead)}</p></div></section>'


def cards(lang, here, items=SERVICES):
    P = "../" * here.count("/")
    u = UI[lang]
    out = []
    for s in items:
        t = s[lang]
        link = rel(here, url(lang, "services/" + s["slug"] + "/"))
        out.append(f'<a class="card" href="{link}">{svc_img(s, P, "card-img", "")}<div class="card-body"><h3>{esc(t["nav"])}</h3><p>{esc(t["blurb"])}</p><span class="more">{u["learn"]}</span></div></a>')
    return '<div class="cards">' + "".join(out) + "</div>"


def write(lang, path, html):
    f = ROOT / url(lang, path) / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")


def build(lang):
    u, pg = UI[lang], PAGES[lang]
    made = []

    # ---- home
    here = url(lang, ""); P = "../" * here.count("/"); L = lambda p: rel(here, url(lang, p))
    h = pg["home"]
    hero = f"""<section class="hero" style="background-image:linear-gradient(90deg,rgba(23,15,85,.93) 0%,rgba(23,15,85,.78) 42%,rgba(23,15,85,.15) 100%),url({P}assets/img/cabin-retrofit.jpg)"><div class="wrap">
  <p class="hero-tag">Transport Canada DAO 08-Q-02</p>
  <h1>{esc(h['h1'])}</h1><p class="hero-lede">{esc(h['lead'])}</p>
  <div class="hero-actions"><a class="btn btn-cta" href="{L('contact/')}">{u['cta']}</a><a class="btn btn-ghost" href="{L('services/')}">{h['cta2']}</a></div>
</div></section>
<section class="stats"><div class="wrap">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in h['stats'])}</div></section>"""
    why = "".join(f"<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for a, b in h["why"])
    gal = "".join(f'<figure><img src="{P}assets/img/{n}.jpg" alt="{esc(a)}" loading="lazy" width="1800" height="1012"><figcaption>{c}</figcaption></figure>' for n, a, c in h["gal"])
    prog = "".join(f'<li><b>{a}</b><span>{esc(s)}</span></li>' for a, s in PROGRAMS[lang][:4])
    body = f"""
<section class="band"><div class="wrap">
  <div class="sec-head"><h2>{h['svc_h']}</h2><p>{h['svc_p']}</p></div>
  {cards(lang, here)}
</div></section>
<section class="band tint"><div class="wrap split">
  <div><h2>{h['why_h']}</h2><ul class="why">{why}</ul></div>
  <img class="photo tall" src="{P}assets/img/engineering-office.jpg" alt="" loading="lazy" width="1800" height="1012">
</div></section>
<section class="band"><div class="wrap">
  <div class="sec-head"><h2>{h['gal_h']}</h2></div>
  <div class="gallery">{gal}</div>
</div></section>
<section class="band dark"><div class="wrap split">
  <div><h2>{h['prog_h']}</h2><ul class="proglist">{prog}</ul><p><a class="btn btn-ghost" href="{L('programs/')}">{h['prog_link']}</a></p></div>
  <div class="apprbox"><div class="cert-view small" role="img" aria-label="DAO 08-Q-02" style="background-image:url('{P}assets/approval-08q02.jpg')"><span class="cert-shield"></span></div>
    <div><h3>{h['appr_h']}</h3><p>{h['appr_p']}</p><p><a href="{L('approvals/')}">{h['appr_link']}</a></p></div></div>
</div></section>"""
    write(lang, "", page(lang, "", h["title"], h["desc"], body, hero)); made.append("")

    # ---- services index
    s_ = pg["services"]; path = "services/"; here = url(lang, path)
    body = f'<section class="band"><div class="wrap">{cards(lang, here)}</div></section>'
    write(lang, path, page(lang, path, s_["title"], s_["desc"], body, sub_hero(lang, here, s_["h1"], s_["lead"], [(u["services"], None)], "cabin-retrofit", "center 60%"))); made.append(path)

    # ---- service pages
    for s in SERVICES:
        t = s[lang]; path = f"services/{s['slug']}/"; here = url(lang, path); P = "../" * here.count("/"); L = lambda p: rel(here, url(lang, p))
        groups = "".join(f'<div class="group"><h2>{esc(g)}</h2><ul class="ticks">{"".join(f"<li>{esc(b)}</li>" for b in bl)}</ul></div>' for g, bl in t["groups"])
        faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faqs"])
        others = "".join(f'<li><a href="{L("services/" + o["slug"] + "/")}">{esc(o[lang]["nav"])}</a></li>' for o in SERVICES if o is not s)
        extra = f'<div class="plan">{ART[s["img"]](t["h1"])}</div>' if s["img"] in ART else svc_img(s, P, "photo lead-img", t["h1"])
        body = f"""<section class="band"><div class="wrap svc-page">
  <article><p class="lead">{esc(t['lead'])}</p>{extra}{groups}
    <h2>{u['faq']}</h2><div class="faq">{faqs}</div></article>
  <aside><div class="sidecard"><h2>{u['side_h']}</h2><p>{u['side_p']}</p><a class="btn btn-cta" href="{L('contact/')}">{u['cta']}</a>
    <p class="side-contact"><a href="tel:{PHONE_HREF}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div class="sidelist"><h2>{u['also']}</h2><ul>{others}</ul></div></aside>
</div></section>"""
        schema = [{"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "description": t["desc"], "provider": {"@type": "Organization", "name": COMPANY}, "areaServed": "Worldwide"},
                  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]}]
        img = None if s["img"] in ART else s["img"]
        write(lang, path, page(lang, path, t["title"], t["desc"], body, sub_hero(lang, here, t["h1"], t["blurb"], [(u["services"], "services/"), (t["nav"], None)], img, s["pos"]), schema, og=img or "cabin-retrofit")); made.append(path)

    # ---- programs
    p_ = pg["programs"]; path = "programs/"; here = url(lang, path); P = "../" * here.count("/")
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{esc(sc)}</td></tr>' for a, sc in PROGRAMS[lang])
    fleet = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in (FLEET_FR if lang == "fr" else FLEET))
    body = f"""<section class="band"><div class="wrap">
  <table class="programs"><thead><tr><th scope="col">{p_['cols'][0]}</th><th scope="col">{p_['cols'][1]}</th></tr></thead><tbody>{rows}</tbody></table>
</div></section>
<section class="band tint"><div class="wrap split">
  <div><h2>{p_['fleet_h']}</h2><dl class="fleet">{fleet}</dl></div>
  <div><h2>{p_['sup_h']}</h2><ul class="tags">{''.join(f'<li>{x}</li>' for x in SUPPLIERS)}</ul><h2 class="mt">{p_['cust_h']}</h2><p>{p_['cust_p']}</p></div>
</div></section>"""
    write(lang, path, page(lang, path, p_["title"], p_["desc"], body, sub_hero(lang, here, p_["h1"], p_["lead"], [(u["programs"], None)], "pod-install", "center 55%"))); made.append(path)

    # ---- approvals
    a_ = pg["approvals"]; path = "approvals/"; here = url(lang, path); P = "../" * here.count("/")
    body = f"""<section class="band"><div class="wrap split">
  <figure class="cert"><div class="cert-view" role="img" aria-label="{esc(a_['cert_alt'])}" style="background-image:url('{P}assets/approval-08q02.jpg')"><span class="cert-shield" aria-hidden="true"></span></div><figcaption>{a_['cert_note']}</figcaption></figure>
  <div><h2>{a_['cert_h']}</h2>{''.join(f'<p>{x}</p>' for x in a_['cert_p'])}
    <h2 class="mt">{a_['auth_h']}</h2><dl class="fleet">{''.join(f'<div><dt>{x}</dt><dd>{y}</dd></div>' for x, y in a_['auth'])}</dl></div>
</div></section>
<section class="band tint"><div class="wrap narrow"><h2>{a_['q_h']}</h2><p>{a_['q_p']}</p><ul class="ticks">{''.join(f'<li>{x}</li>' for x in a_['q'])}</ul></div></section>"""
    write(lang, path, page(lang, path, a_["title"], a_["desc"], body, sub_hero(lang, here, a_["h1"], a_["lead"], [(u["approvals"], None)]))); made.append(path)

    # ---- about
    b_ = pg["about"]; path = "about/"; here = url(lang, path); P = "../" * here.count("/")
    body = f"""<section class="band"><div class="wrap split">
  <div>{''.join(f'<p>{x}</p>' for x in b_['p'])}</div>
  <img class="photo tall" src="{P}assets/img/engineering-office.jpg" alt="" loading="lazy" width="1800" height="1012">
</div></section>
<section class="band tint" id="careers"><div class="wrap narrow"><h2>{b_['car_h']}</h2><p>{b_['car_p']}</p><p><a class="btn btn-cta" href="mailto:{CAREERS}">{b_['car_btn']}</a> &nbsp; <a href="mailto:{CAREERS}">{CAREERS}</a></p></div></section>"""
    write(lang, path, page(lang, path, b_["title"], b_["desc"], body, sub_hero(lang, here, b_["h1"], b_["lead"], [(u["about"], None)], "hangar-transition", "center 60%"))); made.append(path)

    # ---- contact
    c_ = pg["contact"]; f = c_["f"]; path = "contact/"; here = url(lang, path)
    opts = "".join(f'<option>{esc(s[lang]["nav"])}</option>' for s in SERVICES)
    body = f"""<section class="band"><div class="wrap split">
  <form id="rfp" class="form" data-subject="{esc(c_['h1'])}" data-co="{esc(f['company'])}">
    <label>{f['name']}<input name="{esc(f['name'])}" required autocomplete="name"></label>
    <label>{f['company']}<input name="{esc(f['company'])}" autocomplete="organization"></label>
    <label>{f['email']}<input type="email" name="{esc(f['email'])}" required autocomplete="email"></label>
    <label>{f['phone']}<input type="tel" name="{esc(f['phone'])}" autocomplete="tel"></label>
    <label>{f['aircraft']}<input name="{esc(f['aircraft'])}"></label>
    <label>{f['service']}<select name="{esc(f['service'])}"><option value="">{f['choose']}</option>{opts}</select></label>
    <label class="full">{f['message']}<textarea name="{esc(f['message'])}" rows="5" required></textarea></label>
    <div class="full"><button class="btn btn-cta" type="submit">{f['send']}</button><p class="note">{f['note']}</p></div>
  </form>
  <div class="direct"><h2>{c_['direct']}</h2>
    <p><strong>{COMPANY}</strong><br>{ADDR[lang]}</p>
    <p>{u['call']}: <a href="tel:{PHONE_HREF}">{PHONE}</a><br>{u['email']}: <a href="mailto:{EMAIL}">{EMAIL}</a><br>{u['careers']}: <a href="mailto:{CAREERS}">{CAREERS}</a></p></div>
</div></section>"""
    write(lang, path, page(lang, path, c_["title"], c_["desc"], body, sub_hero(lang, here, c_["h1"], c_["lead"], [(u["contact"], None)]))); made.append(path)
    return made


def light_logo():
    s = (ROOT / "assets/logo-full.svg").read_text()
    for a in ("#2f2663", "#170f55", "#4a3fb5"):
        s = s.replace(a, "#ffffff")
    s = s.replace('fill="#ffffff" stroke="#ffffff"', 'fill="#170f55" stroke="#ffffff"')   # keep letter faces readable
    (ROOT / "assets/logo-full-light.svg").write_text(s)


if __name__ == "__main__":
    for old in ("fr", "services", "programs", "approvals", "about", "contact"):
        shutil.rmtree(ROOT / old, ignore_errors=True)
    light_logo()
    paths = build("en")
    build("fr")
    urls = "".join(f"<url><loc>{BASE}/{url(l, p)}</loc></url>" for l in ("en", "fr") for p in paths)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(paths) * 2} pages")
