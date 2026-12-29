#!/usr/bin/env python3
"""Builds index.html (English) and fr/index.html (French) from one content table.
Run: python3 build.py   — no dependencies. Edit the text in T below, then rebuild."""
from pathlib import Path

ROOT = Path(__file__).parent


from cabin import cabin_svg  # illustrative layout drawing


T = {
    "en": {
        "lang": "en", "other_href": "fr/", "other_label": "FR", "css": "assets/styles.css", "assets": "assets/", "home": "./",
        "title": "Polytech Aero Support | Aircraft modification design and STC certification",
        "desc": "Transport Canada Design Approval Organization (DAO 08-Q-02) in Montréal. Cabin, seat and IFE retrofit engineering from concept to Supplemental Type Certificate.",
        "skip": "Skip to content",
        "nav": [("#services", "Services"), ("#process", "How we certify"), ("#programs", "Programs"), ("#weighing", "Weighing"), ("#contact", "Contact")],
        "h1": "From cabin concept to Supplemental Type Certificate",
        "lede": "Polytech Aero Support designs, substantiates and certifies aircraft modifications for airlines, lessors and equipment manufacturers. We hold a full delegation of authority from Transport Canada, so the engineering and the approval come from one team.",
        "cta1": "Request a proposal", "cta2": "See recent programs",
        "img_hero": "Engineers reviewing a drawing in a wide-body cabin during a seat retrofit, with new business class pods partly installed",
        "img_ife": "Technician fitting a seatback screen into an economy seat",
        "img_office": "Engineer marking up a cabin layout drawing, with a seat stress analysis and a monument model on screen",
        "img_pod": "Technician torquing a seat track fitting on a new business class pod with its wiring exposed",
        "gal_h": "Cabins we engineer and certify",
        "gal": [("business-suite", "Business class suite with a privacy door, seen from the aisle", "Business class suites"),
                ("lie-flat-bed", "Business class seat converted to a fully flat bed", "Lie-flat beds"),
                ("vip-cabin", "VIP airliner lounge with club seats, a divan and a cabin control panel", "VIP and head-of-state cabins")],
        "img_hangar": "Narrow-body aircraft in a hangar with its seats removed and an engineer checking a layout drawing",
        "img_weigh": "Aircraft main landing gear resting on low-profile platform scales, with a technician reading the indicator",
        "plan_title": "Illustrative twin-aisle cabin plan showing business, premium economy and economy zones, monuments and class dividers",
        "plan_note": "Illustrative layout. Every seat, monument and divider in a reconfigured cabin needs approved data.",
        "key": [("#b9c52f", "Zone A, business"), ("#6fa8e6", "Zone B, premium economy"), ("#dfe6ec", "Zone C, economy")],
        "about_h": "An airline engineering office with its own approval authority",
        "about_p": [
            "Our core team came from airline technical departments, and we have supported operators since 1990. We know what a modification has to survive after the certificate is issued: a heavy check schedule, a line mechanic at 3 a.m., and a records audit ten years later.",
            "As a Transport Canada Design Approval Organization, we make findings of compliance in house. Packages are prepared to support validation by the FAA and EASA when the aircraft or the operator requires it.",
        ],
        "tb": [("Approval", "Transport Canada DAO 08-Q-02"), ("Serving airlines since", "1990"),
               ("Deliverable", "STC, with FAA and EASA validation support"), ("Base", "Montréal (Saint-Laurent), Québec")],
        "tb_wide": ("Scope", "Design, analysis, test, manuals and certification for transport category aircraft modifications"),
        "cert_h": "Delegated by the Minister of Transport since 2008",
        "cert_p": ["Transport Canada issued Design Approval Organization delegation DAO 08-Q-02 to Polytech Aero Support Inc. on August 1, 2008, after finding that the company complied with Airworthiness Manual Chapter 505, Subchapter E.",
                   "The delegation is exercised under our approved Design Approval Procedures Manual and is subject to Transport Canada oversight, including periodic process inspections."],
        "cert_alt": "Transport Canada certificate: Design Approval Organization, Delegation of Authority, number DAO 08-Q-02, issued to Polytech Aero Support Inc., effective August 1, 2008",
        "cert_note": "Displayed for reference. A certified copy is available to customers and authorities on request.",
        "svc_h": "What we take off your desk",
        "svc_intro": "One contract can cover the whole modification or only the part your team does not have capacity for.",
        "svc": [
            ("Turnkey modification and STC packages", "Certification plan, engineering design, structural and electrical substantiation, test plans and reports, manual and MMEL supplements, through to STC issuance."),
            ("Cabin and IFE retrofit engineering", "Lie-flat pods and suites, premium economy and economy seats, layout changes, seatback entertainment, in-seat power and Wi-Fi connectivity, class dividers, lighting, floor coverings and lavatory systems."),
            ("Integration for seat and IFE suppliers", "We review supplier certification data against the airframer's installation requirements and the regulations, close the gaps, and carry the installation approval."),
            ("Airline technical and engineering services", "Maintenance and flight operations engineering support, sized for operators that do not carry a full engineering department."),
            ("Performance and fuel monitoring", "Engine and aircraft performance and health monitoring, and fuel conservation monitoring."),
            ("Kits and production support", "Through manufacturing partners: sheet metal, wire harnesses, mechanical and electrical assemblies, supplied as complete kits with release certification."),
        ],
        "proc_h": "How a modification becomes an approved design",
        "proc_intro": "The same four phases apply to a carpet change and to a full cabin. What changes is the depth of substantiation.",
        "proc": [
            ("Establish the certification basis", "We identify the type certificate basis and the amendment levels the change must meet, and brief Transport Canada early on novel or higher-risk items."),
            ("Agree the means of compliance", "Each affected requirement gets a method: analysis, test, design review or similarity. This is the certification plan."),
            ("Demonstrate compliance", "Stress and electrical load analysis, flammability and qualification testing, ground and flight tests, and instructions for continued airworthiness."),
            ("Certify the design", "Our delegates make the findings, the statement of compliance is issued, and the STC is released with its supporting data."),
        ],
        "prog_h": "Recent and representative programs",
        "prog_caption": "A selection. Customer names and details are shared under NDA on request.",
        "sup_label": "Equipment suppliers we have integrated", "sup": ["Optimares", "RAVE", "Honeywell"],
        "prog_cols": ("Aircraft", "Scope", "Supplier"),
        "prog": [
            ("A330-200/-300, A321", "Multi-class cabin renewal for a North American airline, in progress: lie-flat business pods and suites, premium economy and economy seats, with installation approval by STC", ""),
            ("A330, A321", "Seatback IFE, in-seat power and onboard Wi-Fi internet connectivity, in progress", ""),
            ("A330-200/-300", "Complete cabin reconfiguration for a Canadian airline, in service today", ""),
            ("A330, A321", "Partitions and class dividers", ""),
            ("A330-200/-300", "Floor covering replacement with a lighter material", ""),
            ("B767-300ER", "VIP cabin reconfiguration, including cabin management system, water and waste system changes and flight testing", "Honeywell"),
            ("Various", "Electronic flight bag provisions, ACARS and satcom antenna installations, flight attendant seats, lavatory vacuum system retrofit, mood lighting", ""),
        ],
        "types_label": "Types we have worked on",
        "types": ["Airbus A330-200/-300", "Airbus A321", "Boeing 767-300ER"],
        "w_h": "Aircraft weighing without jacks",
        "w_p": ["We weigh on low-profile platform scales that the aircraft rolls onto. There is no jacking, which removes the main risk of a weighing and shortens the time the aircraft is out of service.",
                "The service covers everything from light aircraft to the B767 and A330, at your base or ours, with the weight and balance report."],
        "w_stat": "60,000 lb", "w_stat_note": "capacity of each platform",
        "c_h": "Tell us about the modification",
        "c_intro": "Send the aircraft type, the change you have in mind and your target date. You will get a scoped proposal with hours, deliverables and a certification schedule.",
        "c_btn": "Email the engineering team",
        "c_cols": [("Engineering and proposals", '<a href="mailto:info@polytechaerosupport.com">info@polytechaerosupport.com</a><br>+1 514 337-1482'),
                   ("Office", "970 Montée de Liesse, Suite 209<br>Saint-Laurent, Québec H4T 1W7<br>Canada"),
                   ("Careers", '<a href="mailto:careers@polytechaerosupport.com">careers@polytechaerosupport.com</a>')],
        "foot": "Polytech Aero Support Inc. Transport Canada Design Approval Organization DAO 08-Q-02.",
        "subject": "Modification%20enquiry",
    },
    "fr": {
        "lang": "fr", "other_href": "../", "other_label": "EN", "css": "../assets/styles.css", "assets": "../assets/", "home": "./",
        "title": "Polytech Aero Support | Conception de modifications d'aéronefs et certification CTS",
        "desc": "Organisme d'approbation de conception de Transports Canada (DAO 08-Q-02) à Montréal. Ingénierie de réaménagement de cabine, de sièges et d'IFE, du concept au certificat de type supplémentaire.",
        "skip": "Aller au contenu",
        "nav": [("#services", "Services"), ("#process", "Notre démarche"), ("#programs", "Programmes"), ("#weighing", "Pesée"), ("#contact", "Contact")],
        "h1": "Du concept de cabine au certificat de type supplémentaire",
        "lede": "Polytech Aero Support conçoit, justifie et certifie des modifications d'aéronefs pour les transporteurs, les locateurs et les équipementiers. Nous détenons une pleine délégation de pouvoirs de Transports Canada : l'ingénierie et l'approbation viennent de la même équipe.",
        "cta1": "Demander une proposition", "cta2": "Voir les programmes récents",
        "img_hero": "Ingénieurs consultant un plan dans une cabine de gros-porteur pendant un réaménagement, avec de nouveaux sièges affaires partiellement installés",
        "img_ife": "Technicien installant un écran dans le dossier d'un siège de classe économie",
        "img_office": "Ingénieur annotant un plan d'aménagement de cabine, avec une analyse de contraintes de siège et un modèle de monument à l'écran",
        "img_pod": "Technicien serrant au couple une fixation de rail sur un nouveau siège affaires dont le câblage est apparent",
        "gal_h": "Les cabines que nous concevons et certifions",
        "gal": [("business-suite", "Suite de classe affaires avec porte, vue depuis le couloir", "Suites de classe affaires"),
                ("lie-flat-bed", "Siège affaires converti en lit entièrement plat", "Sièges-lits"),
                ("vip-cabin", "Salon d'un avion de ligne VIP avec fauteuils club, divan et panneau de commande de cabine", "Cabines VIP et gouvernementales")],
        "img_hangar": "Avion monocouloir dans un hangar, sièges déposés, et ingénieur vérifiant un plan d'aménagement",
        "img_weigh": "Train principal d'un aéronef posé sur des plateformes de pesée surbaissées, avec un technicien lisant l'indicateur",
        "plan_title": "Plan illustratif d'une cabine à deux couloirs : zones affaires, économie privilège et économie, monuments et cloisons de classe",
        "plan_note": "Aménagement illustratif. Chaque siège, monument et cloison d'une cabine réaménagée exige des données approuvées.",
        "key": [("#b9c52f", "Zone A, affaires"), ("#6fa8e6", "Zone B, économie privilège"), ("#dfe6ec", "Zone C, économie")],
        "about_h": "Un bureau d'ingénierie de transporteur doté de son propre pouvoir d'approbation",
        "about_p": [
            "Notre équipe vient des services techniques des transporteurs aériens et nous soutenons les exploitants depuis 1990. Nous savons ce qu'une modification doit traverser après la délivrance du certificat : un calendrier de visites lourdes, un technicien de ligne à 3 h du matin et une vérification des dossiers dix ans plus tard.",
            "À titre d'organisme d'approbation de conception de Transports Canada, nous établissons les constats de conformité à l'interne. Les dossiers sont préparés pour appuyer la validation par la FAA et l'AESA lorsque l'aéronef ou l'exploitant l'exige.",
        ],
        "tb": [("Agrément", "Transports Canada DAO 08-Q-02"), ("Au service des transporteurs depuis", "1990"),
               ("Livrable", "CTS, avec soutien à la validation FAA et AESA"), ("Base", "Montréal (Saint-Laurent), Québec")],
        "tb_wide": ("Portée", "Conception, analyse, essais, manuels et certification de modifications d'aéronefs de la catégorie transport"),
        "cert_h": "Délégué par le ministre des Transports depuis 2008",
        "cert_p": ["Transports Canada a délivré la délégation d'organisme d'approbation de conception DAO 08-Q-02 à Polytech Aero Support Inc. le 1er août 2008, après avoir constaté que l'entreprise satisfaisait au chapitre 505, sous-chapitre E, du Manuel de navigabilité.",
                   "La délégation s'exerce conformément à notre Manuel de procédures d'approbation de conception approuvé et sous la surveillance de Transports Canada, y compris des inspections périodiques des processus."],
        "cert_alt": "Certificat de Transports Canada : organisme d'approbation de conception, délégation de pouvoirs, numéro DAO 08-Q-02, délivré à Polytech Aero Support Inc., en vigueur le 1er août 2008",
        "cert_note": "Affiché à titre de référence. Une copie certifiée est remise aux clients et aux autorités sur demande.",
        "svc_h": "Ce que nous prenons en charge",
        "svc_intro": "Un même contrat peut couvrir toute la modification ou seulement la partie pour laquelle votre équipe manque de capacité.",
        "svc": [
            ("Modifications clés en main et dossiers de CTS", "Plan de certification, conception, justification structurale et électrique, plans et rapports d'essais, suppléments aux manuels et à la LMER, jusqu'à la délivrance du CTS."),
            ("Ingénierie de réaménagement de cabine et d'IFE", "Sièges-lits et suites, sièges d'économie privilège et d'économie, changements d'aménagement, divertissement aux sièges, alimentation aux sièges et connectivité Wi-Fi, cloisons de classe, éclairage, revêtements de plancher et systèmes de toilettes."),
            ("Intégration pour les fournisseurs de sièges et d'IFE", "Nous examinons les données de certification du fournisseur au regard des exigences d'installation de l'avionneur et de la réglementation, comblons les écarts et portons l'approbation de l'installation."),
            ("Services techniques et d'ingénierie pour transporteurs", "Soutien en ingénierie de maintenance et d'exploitation, à la mesure des exploitants qui n'ont pas de service d'ingénierie complet."),
            ("Suivi des performances et du carburant", "Suivi des performances et de l'état des moteurs et des aéronefs, et suivi de l'économie de carburant."),
            ("Trousses et soutien à la production", "Par l'entremise de partenaires manufacturiers : tôlerie, faisceaux électriques, assemblages mécaniques et électriques, livrés en trousses complètes avec certification de conformité."),
        ],
        "proc_h": "Comment une modification devient une conception approuvée",
        "proc_intro": "Les quatre mêmes phases s'appliquent à un changement de tapis comme à une cabine complète. Seule la profondeur de la justification change.",
        "proc": [
            ("Établir la base de certification", "Nous déterminons la base du certificat de type et les niveaux de modification applicables, et nous informons Transports Canada tôt des éléments nouveaux ou à risque plus élevé."),
            ("Convenir des moyens de conformité", "Chaque exigence touchée reçoit une méthode : analyse, essai, revue de conception ou similitude. C'est le plan de certification."),
            ("Démontrer la conformité", "Analyses de contraintes et de charges électriques, essais d'inflammabilité et de qualification, essais au sol et en vol, et instructions pour le maintien de la navigabilité."),
            ("Certifier la conception", "Nos délégués établissent les constats, la déclaration de conformité est émise et le CTS est délivré avec ses données à l'appui."),
        ],
        "prog_h": "Programmes récents et représentatifs",
        "prog_caption": "Une sélection. Les noms des clients et les détails sont communiqués sur demande, sous entente de confidentialité.",
        "sup_label": "Équipementiers dont nous avons intégré les produits", "sup": ["Optimares", "RAVE", "Honeywell"],
        "prog_cols": ("Aéronef", "Portée", "Fournisseur"),
        "prog": [
            ("A330-200/-300, A321", "Renouvellement de cabine multiclasse pour un transporteur nord-américain, en cours : sièges-lits et suites en classe affaires, sièges d'économie privilège et d'économie, avec approbation de l'installation par CTS", ""),
            ("A330, A321", "IFE aux dossiers de sièges, alimentation aux sièges et connectivité Internet Wi-Fi à bord, en cours", ""),
            ("A330-200/-300", "Reconfiguration complète de cabine pour un transporteur canadien, en service aujourd'hui", ""),
            ("A330, A321", "Cloisons et séparateurs de classe", ""),
            ("A330-200/-300", "Remplacement du revêtement de plancher par un matériau plus léger", ""),
            ("B767-300ER", "Réaménagement de cabine VIP, y compris le système de gestion de cabine, les modifications des circuits d'eau et d'eaux usées et les essais en vol", "Honeywell"),
            ("Divers", "Dispositions pour sacoche de vol électronique, installations ACARS et d'antenne satcom, sièges d'agents de bord, système de toilettes à dépression, éclairage d'ambiance", ""),
        ],
        "types_label": "Types sur lesquels nous avons travaillé",
        "types": ["Airbus A330-200/-300", "Airbus A321", "Boeing 767-300ER"],
        "w_h": "La pesée d'aéronefs sans vérins",
        "w_p": ["Nous pesons sur des plateformes surbaissées sur lesquelles l'aéronef roule. Aucun levage sur vérins : le principal risque d'une pesée disparaît et l'immobilisation est plus courte.",
                "Le service couvre tout, de l'avion léger au B767 et à l'A330, à votre base ou à la nôtre, avec le rapport de masse et centrage."],
        "w_stat": "60 000 lb", "w_stat_note": "capacité de chaque plateforme",
        "c_h": "Parlez-nous de votre modification",
        "c_intro": "Indiquez le type d'aéronef, le changement envisagé et votre échéance. Vous recevrez une proposition détaillée : heures, livrables et calendrier de certification.",
        "c_btn": "Écrire à l'équipe d'ingénierie",
        "c_cols": [("Ingénierie et propositions", '<a href="mailto:info@polytechaerosupport.com">info@polytechaerosupport.com</a><br>514 337-1482'),
                   ("Bureau", "970, montée de Liesse, bureau 209<br>Saint-Laurent (Québec) H4T 1W7<br>Canada"),
                   ("Carrières", '<a href="mailto:careers@polytechaerosupport.com">careers@polytechaerosupport.com</a>')],
        "foot": "Polytech Aero Support Inc. Organisme d'approbation de conception de Transports Canada, DAO 08-Q-02.",
        "subject": "Demande%20de%20modification",
    },
}


def page(t):
    nav = "".join(f'<a class="hide-s" href="{h}">{l}</a>' for h, l in t["nav"][:-1])
    nav += f'<a href="{t["nav"][-1][0]}">{t["nav"][-1][1]}</a>'
    key = "".join(f'<li style="--swatch:{c}">{l}</li>' for c, l in t["key"])
    tb = "".join(f'<div><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in t["tb"])
    tb += f'<div class="wide"><span class="k">{t["tb_wide"][0]}</span><span class="v">{t["tb_wide"][1]}</span></div>'
    svc = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["svc"])
    proc = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["proc"])
    prog = "".join(f'<tr><th scope="row">{a}</th><td>{s}</td><td>{p}</td></tr>' for a, s, p in t["prog"])
    types = "".join(f"<li>{x}</li>" for x in t["types"])
    gal = "".join(f'<figure><img src="{t["assets"]}img/{n}.jpg" alt="{a}" width="1800" height="1012" loading="lazy"><figcaption>{c}</figcaption></figure>' for n, a, c in t["gal"])
    sup = "".join(f"<li>{x}</li>" for x in t["sup"])
    cols = "".join(f"<div><h3>{h}</h3><p>{b}</p></div>" for h, b in t["c_cols"])
    about = "".join(f"<p>{p}</p>" for p in t["about_p"])
    certp = "".join(f"<p>{p}</p>" for p in t["cert_p"])
    wp = "".join(f"<p>{p}</p>" for p in t["w_p"])
    c1, c2, c3 = t["prog_cols"]
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="{t['assets']}logo-mark.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{t['assets']}favicon-32.png">
<link rel="apple-touch-icon" href="{t['assets']}apple-touch-icon.png">
<link rel="stylesheet" href="{t['css']}">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="{t['home']}"><img src="{t['assets']}logo-mark.svg" alt="" width="106" height="54">Polytech <span>Aero Support</span></a>
    <nav class="nav" aria-label="Main">{nav}<a class="lang" href="{t['other_href']}" hreflang="{t['other_label'].lower()}">{t['other_label']}</a></nav>
  </div>
</header>
<main id="main">
  <section class="hero">
    <div class="wrap">
      <h1>{t['h1']}</h1>
      <p class="hero-lede">{t['lede']}</p>
      <div class="hero-actions">
        <a class="button primary" href="#contact">{t['cta1']}</a>
        <a class="button" href="#programs">{t['cta2']}</a>
      </div>
    </div>
    <div class="hero-photo"><img src="{t['assets']}img/cabin-retrofit.jpg" alt="{t['img_hero']}" width="1800" height="1012"></div>
  </section>

  <section class="band">
    <div class="wrap split">
      <div><h2>{t['about_h']}</h2>{about}</div>
      <div><div class="titleblock">{tb}</div>
        <img class="photo about-photo" src="{t['assets']}img/engineering-office.jpg" alt="{t['img_office']}" width="1800" height="1012" loading="lazy"></div>
    </div>
  </section>

  <section class="band cert-band" id="approval">
    <div class="wrap split">
      <figure class="cert">
        <div class="cert-view" role="img" aria-label="{t['cert_alt']}" style="background-image:url('{t['assets']}approval-08q02.jpg')"><span class="cert-shield" aria-hidden="true"></span></div>
        <figcaption>{t['cert_note']}</figcaption>
      </figure>
      <div><h2>{t['cert_h']}</h2>{certp}</div>
    </div>
  </section>

  <section class="band fog" id="services">
    <div class="wrap">
      <h2>{t['svc_h']}</h2>
      <p class="intro">{t['svc_intro']}</p>
      <h3 class="gal-h">{t['gal_h']}</h3>
      <div class="gallery">{gal}</div>
      <div class="svc-layout">
        <img class="photo" src="{t['assets']}img/ife-install.jpg" alt="{t['img_ife']}" width="1100" height="1467" loading="lazy">
        <ul class="services">{svc}</ul>
      </div>
    </div>
  </section>

  <section class="band" id="process">
    <div class="wrap">
      <h2>{t['proc_h']}</h2>
      <p class="intro">{t['proc_intro']}</p>
      <ol class="phases">{proc}</ol>
    </div>
    <div class="plan">
      <div class="wrap">
        {cabin_svg(t['plan_title'])}
        <div class="plan-caption"><ul class="plan-key">{key}</ul><span>{t['plan_note']}</span></div>
      </div>
    </div>
  </section>

  <section class="band fog" id="programs">
    <div class="wrap">
      <h2>{t['prog_h']}</h2>
      <table class="programs">
        <caption>{t['prog_caption']}</caption>
        <thead><tr><th scope="col">{c1}</th><th scope="col">{c2}</th><th scope="col">{c3}</th></tr></thead>
        <tbody>{prog}</tbody>
      </table>
      <div class="taggroups">
        <div><p class="taglabel">{t['types_label']}</p><ul class="tags">{types}</ul></div>
        <div><p class="taglabel">{t['sup_label']}</p><ul class="tags">{sup}</ul></div>
      </div>
    </div>
  </section>

  <section class="band" id="weighing">
    <div class="wrap split">
      <img class="photo" src="{t['assets']}img/weighing.jpg" alt="{t['img_weigh']}" width="1800" height="1012" loading="lazy">
      <div><h2>{t['w_h']}</h2>{wp}<p class="figure-stat">{t['w_stat']}<small>{t['w_stat_note']}</small></p></div>
    </div>
  </section>

  <div class="hero-photo band-photo"><img src="{t['assets']}img/pod-install.jpg" alt="{t['img_pod']}" width="1800" height="1012" loading="lazy"></div>

  <section class="band contact" id="contact">
    <div class="wrap">
      <h2>{t['c_h']}</h2>
      <p class="intro">{t['c_intro']}</p>
      <p><a class="button primary" href="mailto:info@polytechaerosupport.com?subject={t['subject']}">{t['c_btn']}</a></p>
      <div class="contact-grid">{cols}</div>
    </div>
  </section>
</main>
<footer><div class="wrap"><span>&copy; 2026 {t['foot']}</span><span>polytechaerosupport.com</span></div></footer>
<script>
/* Deterrent only: blocks the context menu and dragging on the certificate. */
document.querySelectorAll('.cert-view').forEach(function (el) {{
  ['contextmenu', 'dragstart', 'selectstart'].forEach(function (ev) {{
    el.addEventListener(ev, function (e) {{ e.preventDefault(); }});
  }});
}});
</script>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "index.html").write_text(page(T["en"]), encoding="utf-8")
    (ROOT / "fr").mkdir(exist_ok=True)
    (ROOT / "fr" / "index.html").write_text(page(T["fr"]), encoding="utf-8")
    print("built index.html and fr/index.html")
