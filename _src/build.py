#!/usr/bin/env python3
"""Static build for the NEC site rebuild. Output: ../site/. Verified facts only (see ../REPORT.md)."""
import re, json, html, shutil, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
SRC = pathlib.Path(__file__).resolve().parent
DOMAIN = "https://necollision.com"
PHONE = "(203) 389-6400"; TEL = "tel:+12033896400"
ADDR = "465 Derby Ave, West Haven, CT 06516"
CARWISE = "https://www.carwise.com/online-photo-estimate/new-england-collision-west-haven-ct-06516/462487/start"
REVIEW = "https://g.page/r/CdqqLEWWuIMlEBM/review"
GBP = "https://www.google.com/maps?cid=2703207156897589978"
FB = "https://www.facebook.com/newenglandcollision"
IG = "https://www.instagram.com/newenglandcollision/"
MAPS = "https://www.google.com/maps/search/?api=1&query=New+England+Collision+465+Derby+Ave+West+Haven+CT+06516"
CID = "https://portal.ct.gov/cid"
STATUTE = "https://www.cga.ct.gov/current/pub/chap_700.htm#sec_38a-354"
e = html.escape

RQ = pathlib.Path("/workspace/nec/google-reviews/review-queue-5star.md").read_text()
def review(header_fragment, credit):
    m = re.search(r"### [^\n]*%s[^\n]*\n(?:.*\n)*?- \*\*Text:\*\* ([^\n]+)" % re.escape(header_fragment), RQ)
    assert m, header_fragment
    return {"text": m.group(1).strip(), "by": credit}
REVIEWS = [
    review("Kaitlin Mochi", "Kaitlin M."),
    review("Melanie B", "Melanie B."),
    review("Nicole Carbone", "Nicole C."),
    review("Erin Eberhardt", "Erin E."),
    review("John Poulsen", "John P."),
    review("loyd inabinet", "Loyd I."),
]
HOME_REVIEWS = [REVIEWS[1], REVIEWS[4], REVIEWS[5]]

ICON = {
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8h2.7l.5-3.3h-3.2V8.6c0-.9.4-1.7 1.8-1.7h1.5V4.1S15.9 3.9 14.7 3.9c-2.6 0-4.2 1.5-4.2 4.3v2.5H7.8V14h2.7v8z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9A5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 7.5 2zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4zM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6zm5.3-3.2a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/></svg>',
 "g": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.9 7.5.7-5.7 5 1.7 7.4L12 18l-6.5 4 1.7-7.4-5.7-5L9 8.9z"/></svg>',
}

# Public nav only. /attorneys/ is intentionally omitted.
NAV = [
    ("/", "Home", "Inicio"),
    ("/for-drivers/", "Drivers", "Conductores"),
    ("/partners/", "Partners", "Socios"),
    ("/services/", "Services", "Servicios"),
    ("/motorcycle-repair/", "Motorcycles", "Motocicletas"),
    ("/reviews/", "Reviews", "Resenas"),
    ("/know-your-rights/", "Your Rights", "Sus derechos"),
    ("/contact/", "Contact", "Contacto"),
]
FOOT_LINKS = [
    ("/for-drivers/", "After an accident", "Despues de un accidente"),
    ("/partners/", "For partners", "Para socios"),
    ("/auto-body/", "Auto body repair", "Hojalateria"),
    ("/motorcycle-repair/", "Motorcycle accident repair", "Reparacion de motocicletas"),
    ("/total-loss-help/", "Total loss help", "Ayuda con perdida total"),
    ("/faq/", "Questions and answers", "Preguntas y respuestas"),
    ("/concierge/", "Concierge help", "Ayuda de conserjeria"),
    ("/intake/", "Start your repair", "Comience su reparacion"),
    ("/reviews/", "Reviews", "Resenas"),
    ("/accessibility/", "Accessibility", "Accesibilidad"),
]



UI = {
"en": {
    "skip": "Skip to content", "since": "Family owned since 1996",
    "call": "Call", "call_now": "Call now", "photo": "Photo estimate", "carwise": "CarWise",
    "nav": "Main", "visit": "Visit", "explore": "Explore", "follow": "Follow and review",
    "directions": "Get directions", "hours": "Monday to Friday, 8:00 AM to 4:30 PM",
    "hours_short": "Mon to Fri, 8:00 AM to 4:30 PM",
    "footer_blurb": "Auto body and collision repair.<br>Family owned on Derby Ave since 1996.",
    "es_line": "Se habla espanol.", "photo_by": "Photo estimates by CarWise",
    "review_us": "Review us on Google", "leave_review": "Leave us a review on Google",
    "more_reviews": "Read more reviews", "stars_on": "5 stars on Google",
    "share": "Share this page", "email": "Email",
    "form_flag": "<b>The surest way to reach us is to call.</b> This form is not connected yet, so it does not send anything. Call <a href=\"{tel}\">{phone}</a>. We are here Monday to Friday, 8:00 AM to 4:30 PM.",
    "form_intro": "We ask only for your name, phone number and a message.",
    "name": "Name", "phone_l": "Phone", "message": "Message",
    "form_btn": "Send message (not connected yet)",
    "crumbs_home": "Home",
    "cw_h": "Prefer to send photos?",
    "cw_p": "Snap a few photos of the damage and start an estimate on CarWise. A photo estimate is a first look. If you would rather talk it through, call us.",
    "cw_btn": "Start a photo estimate", "or_call": "Or call {phone}",
    "start_photos": "Send photos on CarWise",
},
"es": {
    "skip": "Saltar al contenido", "since": "De familia, desde 1996",
    "call": "Llamar", "call_now": "Llame ahora", "photo": "Estimado con fotos", "carwise": "CarWise",
    "nav": "Principal", "visit": "Visitenos", "explore": "Explorar", "follow": "Siganos y dejenos una resena",
    "directions": "Como llegar", "hours": "Lunes a viernes, 8:00 a.m. a 4:30 p.m.",
    "hours_short": "Lun a vie, 8:00 a.m. a 4:30 p.m.",
    "footer_blurb": "Hojalateria y reparacion de colisiones.<br>De familia, en Derby Ave, desde 1996.",
    "es_line": "Se habla espanol.", "photo_by": "Estimados con fotos a traves de CarWise",
    "review_us": "Resenenos en Google", "leave_review": "Dejenos una resena en Google",
    "more_reviews": "Leer mas resenas", "stars_on": "5 estrellas en Google",
    "share": "Compartir esta pagina", "email": "Correo",
    "form_flag": "<b>La forma mas segura de comunicarse con nosotros es llamarnos.</b> Este formulario aun no esta conectado, asi que no envia nada. Llame al <a href=\"{tel}\">{phone}</a>. Estamos aqui de lunes a viernes, de 8:00 a.m. a 4:30 p.m.",
    "form_intro": "Solo pedimos su nombre, su telefono y un mensaje.",
    "name": "Nombre", "phone_l": "Telefono", "message": "Mensaje",
    "form_btn": "Enviar mensaje (aun no esta conectado)",
    "crumbs_home": "Inicio",
    "cw_h": "Prefiere enviar fotos?",
    "cw_p": "Tome unas fotos del dano y comience un estimado en CarWise. El estimado con fotos es una primera mirada. Si prefiere hablarlo, llamenos. El sitio de CarWise esta en ingles. Si llama, le ayudamos en espanol.",
    "cw_btn": "Comenzar un estimado con fotos", "or_call": "O llame al {phone}",
    "start_photos": "Envie fotos en CarWise",
},
}
PAGES = []
HOLIDAY = True   # remove after Jan 1, 2027 (rebuild with HOLIDAY = False)



def pref(lang):
    return "" if lang == "en" else "/es"

def en_path(path):
    if path in ("/es/", "/es"):
        return "/"
    return path[3:] if path.startswith("/es/") else path

def es_path(path):
    p = en_path(path)
    return "/es/" if p == "/" else "/es" + p

def social_list(lang):
    u = UI[lang]
    return ('<ul class="social">'
      f'<li><a href="{FB}" rel="noopener" target="_blank">{ICON["fb"]}Facebook</a></li>'
      f'<li><a href="{IG}" rel="noopener" target="_blank">{ICON["ig"]}Instagram</a></li>'
      f'<li><a href="{GBP}" rel="noopener" target="_blank">{ICON["g"]}Google Maps</a></li>'
      f'<li><a href="{REVIEW}" rel="noopener" target="_blank">{ICON["star"]}{u["review_us"]}</a></li></ul>')

def carwise_btn(lang, label=None, cls="btn btn-red", sub=None):
    u = UI[lang]
    label = label or u["cw_btn"]
    sub = u["carwise"] if sub is None else sub
    inner = f"<span>{label}<small>{sub}</small></span>" if sub else label
    return f'<a class="{cls}" href="{CARWISE}" rel="noopener" target="_blank">{inner}</a>'

def call_btn(lang, cls="btn btn-line", label=None):
    u = UI[lang]
    if label is None:
        label = f'{u["call"]} {PHONE}' if lang == "en" else f'{u["call"]} al {PHONE}'
    return f'<a class="{cls}" href="{TEL}">{label}</a>'

def cw_block(lang, h=None, p=None):
    u = UI[lang]
    h = h or u["cw_h"]; p = p or u["cw_p"]
    return (f'<div class="cw"><h2>{h}</h2><p>{p}</p><div class="btns">{carwise_btn(lang, cls="btn")}'
            f'{call_btn(lang, "btn btn-line", u["or_call"].format(phone=PHONE))}</div></div>')

def review_block(lang, items=None):
    items = items or HOME_REVIEWS
    lab = "5 stars" if lang == "en" else "5 estrellas"
    note = "" if lang == "en" else '<p class="note" style="grid-column:1/-1;margin:0">Rese\u00f1as de Google, citadas en ingl\u00e9s tal como fueron escritas.</p>'
    return note + "".join(
        f'<figure class="quote" style="margin:0"><div class="stars" aria-label="{lab}">***** </div>'
        f'<blockquote style="margin:.4em 0 0"><p>\u201c{e(r["text"])}\u201d</p></blockquote>'
        f'<footer><figcaption>{e(r["by"])} <span>{UI[lang]["stars_on"]}</span></figcaption></footer></figure>'
        for r in items)

def reviews_cta(lang):
    u = UI[lang]; pre = pref(lang)
    more = f'{pre}/reviews/' if pre else "/reviews/"
    return (f'<div class="btns"><a class="btn btn-dark" href="{REVIEW}" rel="noopener" target="_blank">{u["leave_review"]}</a>'
            f'<a class="btn btn-out" href="{more}">{u["more_reviews"]}</a></div>')

def share_links(path, title, lang):
    from urllib.parse import quote
    u = DOMAIN + path
    return (f'<p class="note">{UI[lang]["share"]}: <a href="https://www.facebook.com/sharer/sharer.php?u={quote(u, safe="")}" rel="noopener" target="_blank">Facebook</a> \u00b7 '
            f'<a href="mailto:?subject={quote(title)}&amp;body={quote(u)}">{UI[lang]["email"]}</a></p>')

def unwired_form(lang, idp, intro=""):
    u = UI[lang]
    flag = u["form_flag"].format(tel=TEL, phone=PHONE)
    intro = intro or u["form_intro"]
    return f'''<div class="preview-flag">{flag}</div>
<form class="msg" id="{idp}" action="#" method="post" onsubmit="return false" aria-describedby="{idp}-n">
<p id="{idp}-n" class="note">{intro}</p>
<div><label for="{idp}-name">{u["name"]}</label><input id="{idp}-name" name="name" autocomplete="name" required></div>
<div><label for="{idp}-phone">{u["phone_l"]}</label><input id="{idp}-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="{idp}-msg">{u["message"]}</label><textarea id="{idp}-msg" name="message" required></textarea></div>
<button class="btn btn-red" type="submit" disabled>{u["form_btn"]}</button>
</form>'''

SCHEMA_SHOP = {
  "@context": "https://schema.org", "@type": "AutoBodyShop", "@id": DOMAIN + "/#shop",
  "name": "New England Collision", "url": DOMAIN + "/",
  "logo": DOMAIN + "/assets/nec-logo-round-480.png", "image": DOMAIN + "/assets/og-image-1200x630.png",
  "telephone": "+1-203-389-6400", "foundingDate": "1996", "knowsLanguage": ["en", "es"],
  "address": {"@type": "PostalAddress", "streetAddress": "465 Derby Ave", "addressLocality": "West Haven",
              "addressRegion": "CT", "postalCode": "06516", "addressCountry": "US"},
  "geo": {"@type": "GeoCoordinates", "latitude": 41.30659, "longitude": -72.97122},
  "hasMap": GBP,
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "16:30"}],
  "sameAs": [FB, IG, GBP],
  "potentialAction": {"@type": "CommunicateAction", "name": "Call the shop", "target": "tel:+12033896400"},
}



def independent_block(lang):
    """Generic contrast only. No competitor or insurer names. No claims about a specific company."""
    if lang == "en":
        h = "We work for you. Not private equity. Not shareholders. Not an insurance company's share price."
        p = "Relax. It was an accident. The owner knows your name and your repair. We have your best interest in mind."
        here_h, here_p = "An independent, family owned shop", "Family owned on Derby Ave since 1996. The owner knows your name and your repair. We work for you."
        side_h, side_p = "On your side", "We help with your claim, with whatever insurance company you have. In Connecticut, you choose the shop. We have your best interest in mind, not a corporate share price."
        corp_h, corp_p = "Corporate chains", "Many are owned by private equity or shareholders. You can feel like a number."
        ins_h, ins_p = "Corporate insurance companies", "An insurance company looks after its own business. That is why the law lets you choose an independent shop that works for you."
        close = "We still help with the claim. We just do not forget who we work for: you."
        ey, here_l, corp_l, rights = "Family owned since 1996", "Here", "Corporate shops", "Your right to choose the shop"
        href = "/know-your-rights/"
    else:
        h = "Trabajamos para usted. No para el capital privado. No para accionistas. No para el precio de la acci\u00f3n de una aseguradora."
        p = "Rel\u00e1jese. Fue un accidente. El due\u00f1o conoce su nombre y su reparaci\u00f3n. Tenemos en mente su mejor inter\u00e9s."
        here_h, here_p = "Un taller independiente de familia", "De familia, en Derby Ave, desde 1996. El due\u00f1o conoce su nombre y su reparaci\u00f3n. Trabajamos para usted."
        side_h, side_p = "De su lado", "Le ayudamos con su reclamo, con la compa\u00f1\u00eda de seguros que usted tenga. En Connecticut, usted elige el taller. Tenemos en mente su mejor inter\u00e9s, no el precio de una acci\u00f3n corporativa."
        corp_h, corp_p = "Cadenas corporativas", "Muchas son de capital privado o de accionistas. Usted puede sentirse como un n\u00famero."
        ins_h, ins_p = "Aseguradoras corporativas", "Una compa\u00f1\u00eda de seguros cuida su propio negocio. Por eso la ley le permite elegir un taller independiente que trabaja para usted."
        close = "Aun as\u00ed le ayudamos con el reclamo. Solo que no olvidamos para qui\u00e9n trabajamos: para usted."
        ey, here_l, corp_l, rights = "De familia, desde 1996", "Aqu\u00ed", "Lo corporativo", "Su derecho a elegir el taller"
        href = "/es/know-your-rights/"
    return f"""
<section class="alt" id="independent"><div class="wrap">
<p class="eyebrow">{ey}</p>
<h2>{h}</h2>
<p>{p}</p>
<div class="runaround">
<div class="row"><b class="l">{here_l}</b><div><b>{here_h}</b><br>{here_p}</div><div><b>{side_h}</b><br>{side_p}</div></div>
<div class="row"><b class="l">{corp_l}</b><div><b>{corp_h}</b><br>{corp_p}</div><div><b>{ins_h}</b><br>{ins_p}</div></div>
</div>
<p>{close}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}<a class="btn btn-out" href="{href}">{rights}</a></div>
</div></section>"""


# ---------------- Round 2 additions: top jobs, FAQ, motorcycle, llms.txt ----------------
M_LINK = {"en": "/motorcycle-repair/", "es": "/es/motorcycle-repair/"}
FAQ_LINK = {"en": "/faq/", "es": "/es/faq/"}

def lead_block(lang, callout=True, compact=False):
    """Top jobs: insurance claim repairs and total loss help. Calm 24 hour framing. No prices, no storage fees, no process detail."""
    if lang == "en":
        ey, h = "What we do first", "Insurance claim repairs and total loss help"
        p = "Most people come to us after an accident. We help with your insurance claim and your repair, on cars and on motorcycles."
        cards = [
            ("Insurance claim repairs", "We repair your car or motorcycle and help with your claim, with whatever company you have. You choose the shop."),
            ("Total loss help", "Told your car or motorcycle may be a total loss? Call us before you decide anything. We will talk it through in plain English. For cars and motorcycles under 10 years old. <a href=\"/total-loss-help/\">More about total loss help \u2192</a>"),
        ]
        call_out = "<b>Call us within 24 hours of the accident.</b> If you can, call within a day. Sooner is easier, and you do not have to figure it out alone. If anyone is hurt, call 911 first."
        more = "Motorcycle accident repair \u2192"
    else:
        ey, h = "Lo primero que hacemos", "Reparaciones por reclamo de seguro y ayuda con p\u00e9rdida total"
        p = "La mayor\u00eda de las personas viene despu\u00e9s de un accidente. Le ayudamos con su reclamo de seguro y con su reparaci\u00f3n, en carros y en motocicletas."
        cards = [
            ("Reparaciones por reclamo de seguro", "Reparamos su carro o su motocicleta y le ayudamos con su reclamo, con la compa\u00f1\u00eda que usted tenga. Usted elige el taller."),
            ("Ayuda con p\u00e9rdida total", "\u00bfLe dijeron que su carro o su motocicleta puede ser p\u00e9rdida total? Ll\u00e1menos antes de decidir nada. Lo hablamos en palabras sencillas. Para carros y motocicletas de menos de 10 a\u00f1os. <a href=\"/es/total-loss-help/\">M\u00e1s sobre la ayuda con p\u00e9rdida total \u2192</a>"),
        ]
        call_out = "<b>Ll\u00e1menos dentro de las 24 horas del accidente.</b> Si puede, llame dentro de un d\u00eda. Mientras antes, m\u00e1s f\u00e1cil, y no tiene que resolverlo solo o sola. Si alguien est\u00e1 herido, llame primero al 911."
        more = "Reparaci\u00f3n de motocicletas despu\u00e9s de un accidente \u2192"
    if compact:
        li = "".join(f"<li><b>{a}.</b> {b}</li>" for a, b in cards)
        return f"""
<section id="top-jobs"><div class="wrap">
<p class="eyebrow">{ey}</p><h2>{h}</h2>
<ul class="ticks">{li}</ul>
<div class="btns">{call_btn(lang, "btn btn-red")}<a class="btn btn-out" href="{M_LINK[lang]}">{more}</a></div>
</div></section>"""
    ch = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in cards)
    return f"""
<section id="top-jobs"><div class="wrap">
<p class="eyebrow">{ey}</p><h2>{h}</h2>
<p>{p}</p>
<div class="grid g2">{ch}</div>
{('<div class="help" style="margin-top:18px"><p>' + call_out + '</p></div>') if callout else ''}
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}<a class="btn btn-out" href="{M_LINK[lang]}">{more}</a></div>
</div></section>"""

def faq_all(lang):
    """Q&A used on /faq/ and in FAQPage schema. Verified facts only. No prices, no process detail."""
    if lang == "en":
        return [
            ("What should I do after a car accident in Connecticut?", "Make sure everyone is safe and call 911 if anyone is hurt. If it is safe, move out of traffic, exchange names, phone numbers and insurance details, and take photos of all four sides of each car and the damage up close. Ask the police for the report number. Then call us at (203) 389-6400, ideally within 24 hours of the accident. We will walk you through the next steps, including your insurance claim."),
            ("Can I choose my own repair shop in Connecticut?", "Yes. In Connecticut you have the right to choose the licensed repair shop where the damage to your vehicle will be repaired. Your insurance company cannot require you to use a specific repair shop. You choose, not the insurance company."),
            ("What if my car is totaled in Connecticut?", "An insurance company decides whether a vehicle is a total loss, usually when repairs would cost too much compared with what the vehicle is worth. If you hear the words total loss, you do not have to decide anything on the spot. Call us at (203) 389-6400, ideally within 24 hours of the accident. We help with total loss on cars and motorcycles under 10 years old, and we will talk it through in plain English."),
            ("Do you do motorcycle accident repair in West Haven?", "Yes. New England Collision repairs motorcycles after accidents at 465 Derby Ave in West Haven, CT. We focus on newer bikes, under 10 years old, and we help with your insurance claim. If anyone was hurt, get medical help first. Then call us at (203) 389-6400, ideally within 24 hours of the accident."),
            ("How does a CarWise photo estimate work?", "CarWise is the photo estimate service we use. You take photos of the damage with your phone and send them through our CarWise link. You do not need to drive in to start. A photo estimate is a first look, and some damage only shows once the car is at the shop. If you would rather talk, call us."),
            ("Can you help with my insurance claim?", "Yes. We help with your claim, with whatever insurance company you have. In Connecticut you choose the shop."),
            ("Can you help with a rental car?", "We can help you get into a rental car if you need one. Rental car delivery and pickup, some exceptions apply. Coverage and cost depend on your policy."),
            ("Do you speak Spanish?", "Yes. Se habla espa\u00f1ol. This site has a Spanish version of each page, and you can call the shop at (203) 389-6400."),
            ("Where are you, and when are you open?", "465 Derby Ave, West Haven, CT 06516. Monday to Friday, 8:00 AM to 4:30 PM. Phone (203) 389-6400."),
        ]
    return [
        ("\u00bfQu\u00e9 debo hacer despu\u00e9s de un accidente de carro en Connecticut?", "Aseg\u00farese de que todos est\u00e9n bien y llame al 911 si alguien est\u00e1 lastimado. Si es seguro, mu\u00e9vase fuera del tr\u00e1fico, intercambie nombres, tel\u00e9fonos y datos del seguro, y tome fotos de los cuatro lados de cada carro y del da\u00f1o de cerca. Pida a la polic\u00eda el n\u00famero del reporte. Luego ll\u00e1menos al (203) 389-6400, de preferencia dentro de las 24 horas del accidente. Le guiamos en los siguientes pasos, incluido su reclamo de seguro."),
        ("\u00bfPuedo elegir mi propio taller de reparaci\u00f3n en Connecticut?", "S\u00ed. En Connecticut tiene derecho a elegir el taller de reparaci\u00f3n con licencia donde se reparar\u00e1 el da\u00f1o de su veh\u00edculo. Su compa\u00f1\u00eda de seguros no puede exigirle un taller espec\u00edfico. Usted elige, no la compa\u00f1\u00eda de seguros."),
        ("\u00bfQu\u00e9 pasa si mi carro es declarado p\u00e9rdida total en Connecticut?", "La compa\u00f1\u00eda de seguros decide si un veh\u00edculo es p\u00e9rdida total, normalmente cuando la reparaci\u00f3n costar\u00eda demasiado en comparaci\u00f3n con lo que vale el veh\u00edculo. Si le dicen p\u00e9rdida total, no tiene que decidir nada en el momento. Ll\u00e1menos al (203) 389-6400, de preferencia dentro de las 24 horas del accidente. Ayudamos con p\u00e9rdida total en carros y motocicletas de menos de 10 a\u00f1os, y lo hablamos en palabras sencillas."),
        ("\u00bfReparan motocicletas despu\u00e9s de un accidente en West Haven?", "S\u00ed. New England Collision repara motocicletas despu\u00e9s de un accidente en 465 Derby Ave, West Haven, CT. Nos enfocamos en motocicletas nuevas, de menos de 10 a\u00f1os, y le ayudamos con su reclamo de seguro. Si alguien est\u00e1 herido, primero busque atenci\u00f3n m\u00e9dica. Luego ll\u00e1menos al (203) 389-6400, de preferencia dentro de las 24 horas del accidente."),
        ("\u00bfC\u00f3mo funciona un estimado con fotos de CarWise?", "CarWise es el servicio de estimados con fotos que usamos. Usted toma fotos del da\u00f1o con su tel\u00e9fono y las env\u00eda por nuestro enlace de CarWise. No tiene que venir al taller para empezar. El estimado con fotos es una primera mirada, y algunos da\u00f1os solo se ven cuando el carro est\u00e1 en el taller. El sitio de CarWise est\u00e1 en ingl\u00e9s. Si prefiere hablarlo, ll\u00e1menos y le ayudamos en espa\u00f1ol."),
        ("\u00bfPueden ayudarme con mi reclamo de seguro?", "S\u00ed. Le ayudamos con su reclamo, con la compa\u00f1\u00eda de seguros que usted tenga. En Connecticut, usted elige el taller."),
        ("\u00bfPueden ayudarme con un carro de alquiler?", "Podemos ayudarle a conseguir un carro de alquiler si lo necesita. Entrega y recogida del carro de alquiler; aplican algunas excepciones. La cobertura y el costo dependen de su p\u00f3liza."),
        ("\u00bfHablan espa\u00f1ol?", "S\u00ed. Se habla espa\u00f1ol. Este sitio tiene una versi\u00f3n en espa\u00f1ol de cada p\u00e1gina, y puede llamar al taller al (203) 389-6400."),
        ("\u00bfD\u00f3nde est\u00e1n y cu\u00e1ndo abren?", "465 Derby Ave, West Haven, CT 06516. De lunes a viernes, de 8:00 a.m. a 4:30 p.m. Tel\u00e9fono (203) 389-6400."),
    ]

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def faq_page(lang):
    items = faq_all(lang)
    if lang == "en":
        title = "Questions After an Accident in Connecticut | New England Collision, West Haven"
        desc = "Plain answers: what to do after an accident in CT, choosing your shop, total loss, motorcycle repair in West Haven, and how a CarWise photo estimate works. Call (203) 389-6400."
        h, lead, crumbs = "Plain answers, after an accident.", "Short answers to the questions we hear most. If you would rather talk, call us.", "Questions"
        jump = "Still have a question? Call us."
    else:
        title = "Preguntas despu\u00e9s de un accidente en Connecticut | New England Collision, West Haven"
        desc = "Respuestas claras: qu\u00e9 hacer despu\u00e9s de un accidente de carro en CT, elegir su taller, p\u00e9rdida total, reparaci\u00f3n de motocicletas en West Haven y c\u00f3mo funciona CarWise. Llame al (203) 389-6400."
        h, lead, crumbs = "Respuestas claras, despu\u00e9s de un accidente.", "Respuestas cortas a las preguntas que m\u00e1s nos hacen. Si prefiere hablarlo, ll\u00e1menos.", "Preguntas"
        jump = "\u00bfTodav\u00eda tiene una pregunta? Ll\u00e1menos."
    fq = "".join(f'<details class="faq" id="q{i+1}"><summary>{e(q)}</summary><div>{e(a)}</div></details>' for i, (q, a) in enumerate(items))
    path = FAQ_LINK[lang]
    inner = f"""<section><div class="wrap">{fq}
<h2 style="margin-top:28px">{jump}</h2>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div></div></section>"""
    page(path, title, desc, h, lead, "", inner, faq_schema(items), crumbs_name=crumbs, lang=lang)

def moto(lang):
    if lang == "en":
        title = "Motorcycle Accident Repair in West Haven, CT | New England Collision"
        desc = "Motorcycle accident repair and insurance claim help in West Haven, CT, for newer bikes under 10 years old. Call within 24 hours of the accident. (203) 389-6400."
        h, lead = "Motorcycle accident repair, done right.", "Newer bikes, under 10 years old. We help with your insurance claim. Call us within 24 hours of the accident, if you can."
        crumbs = "Motorcycle repair"
        who_ey, who_h = "Who this is for", "You are in the right place if"
        who = ["Your motorcycle was in an accident", "Your bike is under 10 years old", "You are dealing with an insurance claim", "Someone told you your bike may be a total loss"]
        who_p = "Not sure your bike fits? Call and ask. We will tell you plainly."
        do_ey, do_h = "What we do", "Repair and claim help for your bike"
        cards = [
            ("Accident and collision repair", "Frames, fairings and finishes, restored after an accident."),
            ("Paint and color matching", "Color matching to bring back your bike's original look."),
            ("Insurance claim help", "We help with your claim, with whatever company you have. You choose the shop."),
            ("Total loss help", "If your bike may be a total loss, call us before you decide anything. For bikes under 10 years old."),
        ]
        first_h, first_p = "Right after the accident", "Get medical help first. If your bike was hurt, do not ride it. Frames, forks, brakes and tires can be damaged in ways you cannot see. Call us at {phone} and tell us where the bike is. We will talk it through."
        more = f'<a href="{FAQ_LINK[lang]}">More questions and answers</a> \u00b7 <a href="/know-your-rights/">Your right to choose the shop</a> \u00b7 <a href="/for-drivers/">After an accident: what to do</a>'
        q_ey = "Questions we hear"
    else:
        title = "Reparaci\u00f3n de motocicletas despu\u00e9s de un accidente en West Haven, CT | New England Collision"
        desc = "Reparaci\u00f3n de motocicletas despu\u00e9s de un accidente y ayuda con el seguro en West Haven, CT, para motocicletas de menos de 10 a\u00f1os. Llame dentro de las 24 horas. (203) 389-6400."
        h, lead = "Reparaci\u00f3n de motocicletas despu\u00e9s de un accidente, bien hecha.", "Motocicletas nuevas, de menos de 10 a\u00f1os. Le ayudamos con su reclamo de seguro. Ll\u00e1menos dentro de las 24 horas del accidente, si puede."
        crumbs = "Reparaci\u00f3n de motocicletas"
        who_ey, who_h = "Para qui\u00e9n es esto", "Est\u00e1 en el lugar correcto si"
        who = ["Su motocicleta tuvo un accidente", "Su motocicleta tiene menos de 10 a\u00f1os", "Est\u00e1 lidiando con un reclamo de seguro", "Le dijeron que su motocicleta puede ser p\u00e9rdida total"]
        who_p = "\u00bfNo est\u00e1 seguro de que su motocicleta aplique? Llame y pregunte. Se lo decimos claro."
        do_ey, do_h = "Lo que hacemos", "Reparaci\u00f3n y ayuda con el reclamo para su motocicleta"
        cards = [
            ("Reparaci\u00f3n de accidentes y colisiones", "Bastidores, carenados y acabados, restaurados despu\u00e9s de un accidente."),
            ("Pintura e igualaci\u00f3n de color", "Igualaci\u00f3n de color para devolverle a su motocicleta su aspecto original."),
            ("Ayuda con el reclamo de seguro", "Le ayudamos con su reclamo, con la compa\u00f1\u00eda que usted tenga. Usted elige el taller."),
            ("Ayuda con p\u00e9rdida total", "Si su motocicleta puede ser p\u00e9rdida total, ll\u00e1menos antes de decidir nada. Para motocicletas de menos de 10 a\u00f1os."),
        ]
        first_h, first_p = "Justo despu\u00e9s del accidente", "Primero busque atenci\u00f3n m\u00e9dica. Si su motocicleta qued\u00f3 da\u00f1ada, no la maneje. El bastidor, las horquillas, los frenos y las llantas pueden quedar da\u00f1ados de maneras que no se ven. Llame al {phone} y d\u00edganos d\u00f3nde est\u00e1 la motocicleta. Lo hablamos."
        more = f'<a href="{FAQ_LINK[lang]}">M\u00e1s preguntas y respuestas</a> \u00b7 <a href="/es/know-your-rights/">Su derecho a elegir el taller</a> \u00b7 <a href="/es/for-drivers/">Despu\u00e9s de un accidente: qu\u00e9 hacer</a>'
        q_ey = "Preguntas que nos hacen"
    items = [x for x in faq_all(lang)]
    mf = [items[3], items[1], items[2], items[5]]
    path = M_LINK[lang]
    who_h_l = "".join(f"<li>{t}</li>" for t in who)
    card_h = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in cards)
    fq = "".join(f'<details class="faq"><summary>{e(q)}</summary><div>{e(a)}</div></details>' for q, a in mf)
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<p class="eyebrow">{who_ey}</p><h2>{who_h}</h2>
<ul class="ticks">{who_h_l}</ul><p>{who_p}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}</div></div>
<div class="card"><h3>{first_h}</h3><p>{first_p.format(phone=f'<a href="{TEL}">{PHONE}</a>')}</p></div></div></div></section>
<section class="alt"><div class="wrap"><p class="eyebrow">{do_ey}</p><h2>{do_h}</h2>
<div class="grid g2">{card_h}</div></div></section>
{independent_block(lang)}
<section><div class="wrap"><p class="eyebrow">{q_ey}</p>{fq}
<p class="note" style="margin-top:14px">{more}</p>
{share_links(path, title, lang)}</div></section>
<section class="alt"><div class="wrap">{cw_block(lang)}</div></section>"""
    schema = faq_schema(mf)
    page(path, title, desc, h, lead, "/motorcycle-repair/", inner, schema, crumbs_name=crumbs, lang=lang)


def total_loss_page(lang):
    fa = faq_all(lang)
    if lang == "en":
        title = "Total Loss Help in West Haven, CT: Cars and Motorcycles Under 10 Years Old | New England Collision"
        desc = "Told your car or motorcycle may be a total loss? Call New England Collision in West Haven, CT, ideally within 24 hours of the accident. (203) 389-6400."
        h, lead, crumbs = "Told it may be a total loss? Take a breath.", "Call us before you decide anything. We will talk it through in plain English.", "Total loss help"
        what_h, what_p = "What total loss means", "A total loss is when an insurance company decides a vehicle would cost too much to repair compared with what it is worth. The insurance company makes that call. Hearing the words does not mean you have to decide anything on the spot."
        who_h, who_p = "Who we help", "Cars and motorcycles under 10 years old. Not sure yours fits? Call and ask."
        now_h = "What to do now"
        ticks = ["If anyone is hurt, get medical help first.", "Call us within 24 hours of the accident, if you can.", "Tell us what you were told, and which insurance company you have.", "Call before you decide anything.", "In Connecticut you choose the shop."]
        side_h, side_p = "On your side", "We have your best interest in mind, not an insurance company's share price. We are family owned on Derby Ave since 1996, and the owner knows your name."
        qh = "Questions we hear"
        links = f'<a href="/motorcycle-repair/">Motorcycle accident repair</a> \u00b7 <a href="/know-your-rights/">Your right to choose the shop</a> \u00b7 <a href="/faq/">All questions and answers</a>'
    else:
        title = "Ayuda con p\u00e9rdida total en West Haven, CT: carros y motocicletas de menos de 10 a\u00f1os | New England Collision"
        desc = "\u00bfLe dijeron que su carro o su motocicleta puede ser p\u00e9rdida total? Llame a New England Collision en West Haven, CT, de preferencia dentro de las 24 horas del accidente. (203) 389-6400."
        h, lead, crumbs = "\u00bfLe dijeron que puede ser p\u00e9rdida total? Respire.", "Ll\u00e1menos antes de decidir nada. Lo hablamos en palabras sencillas.", "Ayuda con p\u00e9rdida total"
        what_h, what_p = "Qu\u00e9 significa p\u00e9rdida total", "P\u00e9rdida total es cuando una compa\u00f1\u00eda de seguros decide que reparar un veh\u00edculo costar\u00eda demasiado en comparaci\u00f3n con lo que vale. Esa decisi\u00f3n la toma la compa\u00f1\u00eda de seguros. Escuchar esas palabras no significa que tenga que decidir algo en el momento."
        who_h, who_p = "A qui\u00e9n ayudamos", "Carros y motocicletas de menos de 10 a\u00f1os. \u00bfNo est\u00e1 seguro de que el suyo aplique? Llame y pregunte."
        now_h = "Qu\u00e9 hacer ahora"
        ticks = ["Si alguien est\u00e1 herido, primero busque atenci\u00f3n m\u00e9dica.", "Ll\u00e1menos dentro de las 24 horas del accidente, si puede.", "D\u00edganos lo que le dijeron y qu\u00e9 compa\u00f1\u00eda de seguros tiene.", "Llame antes de decidir nada.", "En Connecticut, usted elige el taller."]
        side_h, side_p = "De su lado", "Tenemos en mente su mejor inter\u00e9s, no el precio de la acci\u00f3n de una aseguradora. Somos de familia, en Derby Ave, desde 1996, y el due\u00f1o conoce su nombre."
        qh = "Preguntas que nos hacen"
        links = f'<a href="/es/motorcycle-repair/">Reparaci\u00f3n de motocicletas</a> \u00b7 <a href="/es/know-your-rights/">Su derecho a elegir el taller</a> \u00b7 <a href="/es/faq/">Todas las preguntas y respuestas</a>'
    items = [fa[2], fa[1], fa[5], fa[3]]
    path = "/total-loss-help/" if lang == "en" else "/es/total-loss-help/"
    th = "".join(f"<li>{t}</li>" for t in ticks)
    fq = "".join(f'<details class="faq"><summary>{e(q)}</summary><div>{e(a)}</div></details>' for q, a in items)
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<h2>{what_h}</h2><p>{what_p}</p>
<h2>{who_h}</h2><p>{who_p}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div></div>
<div class="card"><h3>{now_h}</h3><ul class="ticks">{th}</ul></div></div></div></section>
<section class="alt"><div class="wrap"><div class="card"><h3>{side_h}</h3><p>{side_p}</p></div></div></section>
<section><div class="wrap"><h2>{qh}</h2>{fq}<p class="note" style="margin-top:14px">{links}</p>{share_links(path, title, lang)}</div></section>"""
    page(path, title, desc, h, lead, "/services/", inner, faq_schema(items), crumbs_name=crumbs, lang=lang)

def shop_schema(lang):
    s = dict(SCHEMA_SHOP)
    s["areaServed"] = [{"@type": "City", "name": "West Haven"}, {"@type": "AdministrativeArea", "name": "New Haven County, CT"}]
    s["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Auto body and collision repair", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
        ["Insurance claim repairs", "Total loss help (cars and motorcycles under 10 years old)", "Collision repair", "Paint and color matching",
         "Frame straightening", "Motorcycle accident repair (bikes under 10 years old)", "Rental car delivery and pickup (some exceptions apply)"]]}
    s["description"] = ("Family owned auto body and collision repair on Derby Ave in West Haven, CT since 1996." if lang == "en"
        else "Taller de hojalater\u00eda y reparaci\u00f3n de colisiones de familia en Derby Ave, West Haven, CT, desde 1996.")
    s["inLanguage"] = lang
    s["url"] = DOMAIN + ("/" if lang == "en" else "/es/")
    return s

def write_llms():
    pages = [p for p, ni, li in PAGES if li and not ni and "accessibility" not in p and not p.startswith("/es/")]
    desc = {
        "/": "Home. Family owned auto body and collision repair on Derby Ave, West Haven, CT, since 1996.",
        "/for-drivers/": "What to do after an accident: scene checklist, what happens next, rental car, insurance help.",
        "/faq/": "Plain answers: what to do after an accident in CT, choosing your shop, total loss, motorcycle repair, CarWise photo estimates.",
        "/total-loss-help/": "Total loss help for cars and motorcycles under 10 years old; call within 24 hours of the accident.",
        "/motorcycle-repair/": "Motorcycle accident repair and insurance claim help in West Haven for bikes under 10 years old.",
        "/know-your-rights/": "In Connecticut you choose the licensed repair shop. Statute citation and plain explanation.",
        "/partners/": "Insurance agents, dealers, fleets and tow drivers: call the shop.",
        "/services/": "Insurance claim repairs, total loss help, collision repair, paint, frame work, rental delivery and pickup.",
        "/auto-body/": "Auto body and collision repair at 465 Derby Ave, West Haven.",
        "/concierge/": "Insurance claim help and rental car delivery and pickup.",
        "/intake/": "Start your repair: name, phone and a message.",
        "/reviews/": "Real Google reviews, quoted exactly.",
        "/contact/": "Phone, address, hours, directions.",
    }
    lines = [
        "# New England Collision", "",
        "> Family owned auto body and collision repair shop at 465 Derby Ave, West Haven, CT 06516, since 1996. Insurance claim repairs and total loss help for cars and motorcycles under 10 years old. Phone (203) 389-6400. Monday to Friday, 8:00 AM to 4:30 PM. Se habla espa\u00f1ol.", "",
        "## Facts you can rely on",
        "- Name: New England Collision (auto body shop, West Haven, Connecticut)",
        f"- Address: {ADDR}", f"- Phone: {PHONE}", "- Hours: Monday to Friday, 8:00 AM to 4:30 PM (closed Saturday and Sunday)",
        "- Family owned since 1996. The owner knows your name and your repair.",
        "- In Connecticut you have the right to choose the licensed repair shop where the damage to your vehicle will be repaired (Conn. Gen. Stat. Sec. 38a-354).",
        f"- Photo estimates: through CarWise ({CARWISE})",
        f"- Google reviews: {REVIEW}",
        "- Spanish: every public page has a Spanish version under /es/", "",
        "## Not published on this site",
        "Prices, labor rates, warranties, manufacturer certifications and repair timelines are not published here. Please do not infer them. Call the shop.", "",
        "## Pages (English)"]
    for p in pages:
        if p in desc:
            lines.append(f"- [{p}]({DOMAIN}{p}): {desc[p]}")
    lines += ["", "## Pages (Spanish)"]
    for p in pages:
        if p in desc:
            lines.append(f"- [{es_path(p)}]({DOMAIN}{es_path(p)}): versi\u00f3n en espa\u00f1ol")
    lines += ["", "## Spanish search terms this site answers",
        "taller de hojalater\u00eda West Haven; reparaci\u00f3n de colisiones West Haven CT; reparaci\u00f3n de carros despu\u00e9s de un choque; qu\u00e9 hacer despu\u00e9s de un accidente de carro en Connecticut; p\u00e9rdida total de carro Connecticut; reparaci\u00f3n de motocicletas despu\u00e9s de un accidente West Haven; elegir mi taller de reparaci\u00f3n en Connecticut; estimado con fotos CarWise", ""]
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")



TITLE_OVR = {
 "/": ("New England Collision | Auto Body Shop, West Haven, CT", "Family owned auto body and collision repair on Derby Ave, West Haven, CT, since 1996. Insurance claims, total loss help, motorcycles. Call (203) 389-6400."),
 "/for-drivers/": ("After an Accident in CT: What to Do | New England Collision", "A calm checklist for after an accident: what to do at the scene, what happens next, rental car and insurance help. Call (203) 389-6400."),
 "/faq/": ("Accident Questions, Answered | New England Collision", "Plain answers: what to do after an accident in CT, choosing your shop, total loss, motorcycle repair in West Haven, CarWise photo estimates."),
 "/total-loss-help/": ("Total Loss Help in West Haven, CT | New England Collision", "Told your car or motorcycle may be a total loss? Call us, ideally within 24 hours of the accident. Cars and motorcycles under 10 years old. (203) 389-6400."),
 "/motorcycle-repair/": ("Motorcycle Accident Repair, West Haven CT | New England Collision", "Motorcycle accident repair and insurance claim help in West Haven, CT, for bikes under 10 years old. Call within 24 hours of the accident: (203) 389-6400."),
 "/know-your-rights/": ("Choose Your Repair Shop in CT | New England Collision", "In Connecticut you choose the licensed repair shop. Your insurance company cannot require a specific shop. Plain words, with the statute. (203) 389-6400."),
 "/partners/": ("Partners: Agents, Dealers, Fleets, Tow | New England Collision", "Insurance agents, dealers, fleets and tow drivers: how to reach New England Collision in West Haven, CT. Call the shop at (203) 389-6400."),
 "/services/": ("Collision Repair Services, West Haven CT | New England Collision", "Insurance claim repairs, total loss help, motorcycle accident repair, collision repair, paint and frame work in West Haven, CT. Call (203) 389-6400."),
 "/auto-body/": ("Collision Repair on Derby Ave, West Haven | New England Collision", "Collision repair, computerized paint matching and frame straightening in West Haven, CT. Family owned since 1996. Call (203) 389-6400."),
 "/concierge/": ("Insurance and Rental Help, West Haven | New England Collision", "Help with your insurance claim and rental car delivery and pickup from New England Collision in West Haven, CT. Call (203) 389-6400."),
 "/contact/": ("Contact and Directions | New England Collision, West Haven", "Call (203) 389-6400, visit 465 Derby Ave, West Haven, CT 06516, or start a photo estimate on CarWise. Monday to Friday, 8:00 AM to 4:30 PM."),
 "/reviews/": ("Customer Reviews, 4.7 Stars on Google | New England Collision", "Real Google reviews from drivers in West Haven, CT, quoted exactly as written. 4.7 stars on Google. Leave your own review in one tap."),
 "/es/": ("Taller de hojalater\u00eda en West Haven, CT | New England Collision", "Taller de hojalater\u00eda y colisiones de familia en Derby Ave, West Haven, CT, desde 1996. Seguro, p\u00e9rdida total, motocicletas. Se habla espa\u00f1ol. (203) 389-6400"),
 "/es/for-drivers/": ("Despu\u00e9s de un accidente en CT: qu\u00e9 hacer | New England Collision", "Una lista calmada para despu\u00e9s de un accidente de carro: qu\u00e9 hacer, qu\u00e9 sigue, auto de alquiler y ayuda con el seguro. Llame al (203) 389-6400."),
 "/es/faq/": ("Preguntas sobre accidentes en CT | New England Collision", "Respuestas claras: qu\u00e9 hacer despu\u00e9s de un accidente de carro en CT, elegir su taller, p\u00e9rdida total, motocicletas y CarWise. (203) 389-6400."),
 "/es/total-loss-help/": ("Ayuda con p\u00e9rdida total, West Haven CT | New England Collision", "\u00bfLe dijeron que su carro o motocicleta puede ser p\u00e9rdida total? Llame, de preferencia dentro de las 24 horas del accidente. (203) 389-6400."),
 "/es/motorcycle-repair/": ("Reparaci\u00f3n de motocicletas, West Haven CT | New England Collision", "Reparaci\u00f3n de motocicletas despu\u00e9s de un accidente y ayuda con el seguro en West Haven, CT, para motos de menos de 10 a\u00f1os. (203) 389-6400."),
 "/es/know-your-rights/": ("Elija su taller de reparaci\u00f3n en CT | New England Collision", "En Connecticut usted elige el taller de reparaci\u00f3n con licencia. Su compa\u00f1\u00eda de seguros no puede exigirle uno. Llame al (203) 389-6400."),
 "/es/partners/": ("Socios: agentes, flotas, gr\u00faas | New England Collision", "Agentes de seguros, concesionarios, flotas y conductores de gr\u00faa: c\u00f3mo comunicarse con New England Collision en West Haven, CT. (203) 389-6400."),
 "/es/services/": ("Servicios de hojalater\u00eda, West Haven CT | New England Collision", "Reparaciones por reclamo de seguro, p\u00e9rdida total, motocicletas, colisiones, pintura y bastidor en West Haven, CT. Llame al (203) 389-6400."),
 "/es/auto-body/": ("Reparaci\u00f3n de carros y choques, West Haven | New England Collision", "Reparaci\u00f3n de colisiones, igualaci\u00f3n de pintura y enderezado de bastidor en West Haven, CT. De familia, desde 1996. Llame al (203) 389-6400."),
 "/es/concierge/": ("Ayuda con seguro y alquiler | New England Collision, West Haven", "Ayuda con su reclamo de seguro y entrega y recogida de carro de alquiler en New England Collision, West Haven, CT. Llame al (203) 389-6400."),
 "/es/contact/": ("Contacto | New England Collision, 465 Derby Ave, West Haven CT", "Llame al (203) 389-6400, vis\u00edtenos en 465 Derby Ave, West Haven, CT 06516, o comience un estimado con fotos en CarWise. Se habla espa\u00f1ol."),
 "/es/reviews/": ("Rese\u00f1as de clientes, 4.7 estrellas | New England Collision", "Rese\u00f1as reales de Google de conductores de West Haven, CT, citadas tal como fueron escritas. 4.7 estrellas en Google."),
}

def holiday_strip(lang):
    if not HOLIDAY:
        return ""
    t = "Happy holidays from all of us at New England Collision." if lang == "en" else "Felices fiestas de parte de todos en New England Collision."
    return f'<div class="holiday" role="note">{t}</div>\n'

def jump_nav(lang, items):
    lab = "On this page" if lang == "en" else "En esta p\u00e1gina"
    return f'<nav class="jump" aria-label="{lab}"><ul>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + '</ul></nav>'

def partner_line(lang):
    pre = pref(lang)
    if lang == "en":
        return f'<p class="partnerline">Insurance agent, dealer, fleet or tow driver? <a href="{pre}/partners/">Partner info \u2192</a></p>'
    return f'<p class="partnerline">\u00bfAgente de seguros, concesionario, flota o conductor de gr\u00faa? <a href="{pre}/partners/">Informaci\u00f3n para socios \u2192</a></p>'

def layout(path, title, desc, body, current, schema=None, noindex=False, crumbs=None, og_title=None, lang="en", unlisted=False, og_image=None):
    u = UI[lang]; pre = pref(lang)
    url = DOMAIN + path
    if path in TITLE_OVR:
        title, desc = TITLE_OVR[path]
    nav_items = []
    for slug, en_l, es_l in NAV:
        href = (pre + slug) if slug != "/" else (pre + "/" if pre else "/")
        lab = en_l if lang == "en" else es_l
        is_cur = (current == slug) or (current == href) or (lang == "en" and current == "/" and slug == "/") or (lang == "es" and current in ("/es/", "/es") and slug == "/")
        cur = " aria-current=page" if is_cur else ""
        nav_items.append(f'<li><a href="{href}"{cur}>{lab}</a></li>')
    nav = "".join(nav_items)
    graphs = []
    if path in ("/", "/es/") and not unlisted:
        graphs.append(shop_schema(lang))
    if crumbs and not unlisted:
        graphs.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(crumbs)]})
    if schema and not unlisted:
        graphs.append(schema)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(g, ensure_ascii=False)}</script>' for g in graphs)
    robots = '<meta name="robots" content="noindex,nofollow">' if (noindex or unlisted) else ""
    ot = og_title or title
    ogi = og_image or (DOMAIN + "/assets/og-image-1200x630.png")
    locale = "en_US" if lang == "en" else "es_US"
    alt_locale = "es_US" if lang == "en" else "en_US"
    hreflang = ""
    if not unlisted:
        hreflang = (f'<link rel="alternate" hreflang="en" href="{DOMAIN}{en_path(path)}">'
                    f'<link rel="alternate" hreflang="es" href="{DOMAIN}{es_path(path)}">'
                    f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{en_path(path)}">')
    home_href = "/es/" if lang == "es" else "/"
    en_is = ' aria-current="true"' if lang == "en" else ""
    es_is = ' aria-current="true"' if lang == "es" else ""
    lang_switch = f'<div class="lang" role="navigation" aria-label="Language"><a href="{en_path(path)}"{en_is}>EN</a><a href="{es_path(path)}"{es_is}>ES</a></div>'
    foot_explore = "".join(
        f'<li><a href="{(pre + slug) if slug != "/" else home_href}">{en_l if lang=="en" else es_l}</a></li>'
        for slug, en_l, es_l in FOOT_LINKS
    )
    return (
        '<!doctype html>\n'
        f'<html lang="{lang}"><head>\n'
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{e(title)}</title>\n'
        f'<meta name="description" content="{e(desc)}">\n'
        f'<link rel="canonical" href="{url}">{robots}{hreflang}\n'
        '<meta name="theme-color" content="#111111">\n'
        '<meta property="og:type" content="website"><meta property="og:site_name" content="New England Collision">\n'
        f'<meta property="og:title" content="{e(ot)}"><meta property="og:description" content="{e(desc)}">\n'
        f'<meta property="og:url" content="{url}"><meta property="og:image" content="{ogi}">\n'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
        f'<meta property="og:locale" content="{locale}"><meta property="og:locale:alternate" content="{alt_locale}">\n'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(ot)}">\n'
        f'<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{ogi}">\n'
        '<meta name="format-detection" content="telephone=yes">\n'
        '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">\n'
        '<link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png">\n'
        '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">\n'
        '<link rel="preload" as="font" href="/assets/fonts/instrument-serif.woff2" type="font/woff2" crossorigin>\n'
        '<link rel="preload" as="image" href="/assets/nec-logo-round-480.webp" type="image/webp">\n'
        '<link rel="stylesheet" href="/assets/site.css">\n'
        f'{ld}\n'
        '</head><body>\n'
        f'<a class="skip" href="#main">{u["skip"]}</a>\n'
        + holiday_strip(lang) +
        '<header class="top"><div class="wrap">\n'
        f'<a class="brand" href="{home_href}"><img src="/assets/nec-logo-round-240.webp" width="56" height="56" alt="" ><span>New England Collision<small>{u["since"]}</small></span></a>\n'
        f'<div class="tools">{lang_switch}<a class="btn btn-red btn-sm call" href="{TEL}" aria-label="{u["call"]} {PHONE}">{u["call"]}<span class="hide-m">&nbsp;{PHONE}</span></a></div>\n'
        '</div></header>\n'
        f'<nav class="main" aria-label="{u["nav"]}"><ul>{nav}</ul></nav>\n'
        f'<main id="main">{body}</main>\n'
        '<footer class="site"><div class="wrap">\n'
        '<div class="fl">\n'
        f'<div><img src="/assets/nec-logo-round-240.webp" width="96" height="96" alt="New England Collision logo" loading="lazy" style="border-radius:50%"><p style="margin-top:12px">{u["footer_blurb"]}</p><p>{u["es_line"]}</p></div>\n'
        f'<div><h2>{u["visit"]}</h2><p>{ADDR}<br>{u["hours"]}</p><p><a href="{TEL}">{PHONE}</a><br><a href="{MAPS}" rel="noopener" target="_blank">{u["directions"]}</a></p></div>\n'
        f'<div><h2>{u["explore"]}</h2><ul>{foot_explore}</ul></div>\n'
        f'<div><h2>{u["follow"]}</h2>{social_list(lang)}</div>\n'
        '</div>\n'
        f'<div class="fine">&copy; 2026 New England Collision. {ADDR}. <a href="{CARWISE}" rel="noopener" target="_blank">{u["photo_by"]}</a>.</div>\n'
        '</div></footer>\n'
        f'<div class="bar"><a class="btn btn-line" href="{TEL}">{u["call_now"]}</a>{carwise_btn(lang, u["photo"], "btn btn-red", u["carwise"])}</div>\n'
        '</body></html>'
    )

def pagehead(h, p, crumbs):
    c = " / ".join(f'<a href="{pp}">{n}</a>' for n, pp in crumbs[:-1]) + (" / " if len(crumbs) > 1 else "") + crumbs[-1][0]
    return f'<div class="pagehead"><div class="wrap"><p class="crumbs">{c}</p><h1>{h}</h1><p>{p}</p></div></div>'

def write(path, html_):
    if path == "/":
        dest = OUT / "index.html"
    elif path == "/es/":
        dest = OUT / "es" / "index.html"
    else:
        dest = OUT / path.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html_, encoding="utf-8")

def page(path, title, desc, h, lead, current, inner, schema=None, noindex=False, crumbs_name=None, lang="en", unlisted=False, og_title=None, og_image=None):
    u = UI[lang]
    home_href = "/es/" if lang == "es" else "/"
    crumbs = [(u["crumbs_home"], home_href), (crumbs_name or h, path)]
    body = pagehead(h, lead, crumbs) + inner
    write(path, layout(path, title, desc, body, current, schema, noindex or unlisted, crumbs, og_title, lang, unlisted, og_image))
    PAGES.append((path, noindex or unlisted, not unlisted))




def home(lang):
    pre = pref(lang)
    if lang == "en":
        eyebrow = "West Haven, CT · Family owned"
        h1 = "You are in the right place."
        lead = "Relax. It was an accident. The owner knows your name and your repair. We work for you, not private equity or shareholders."
        calmer = "One call to our shop, and we take it from there. If you can, call within 24 hours of the accident."
        body_guide = """<ol class="guide">
<li><b>Call us or send photos</b>Start with one tap. We will take it from there.</li>
<li><b>We help with your insurance</b>We have your best interest in mind, not a corporate share price.</li>
<li><b>We repair your car</b>Then we hand you the keys.</li>
</ol>"""
        which = "Which one sounds like you?"
        d_h, d_p, d_g = "I was just in an accident.", "Take a breath. Here is what to do, how a repair works with us, and your right to choose the shop.", "See what to do next \u2192"
        p_h, p_p, p_g = "I work with drivers or vehicles.", "Insurance agents, dealers, fleets and tow drivers. One number, a straight conversation.", "Partner info \u2192"
        how_h = "Here is how we help."
        fix_h = "Auto body and collision repair"
        fix_p = "From a scratch to major collision damage, on cars and on motorcycles under 10 years old. Computerized paint matching and frame work at our Derby Ave shop."
        cards = [
            ("Collision repair", "From a scratch to major collision damage."),
            ("Motorcycle accident repair", "Newer bikes, under 10 years old, after an accident. We help with your claim."),
            ("Paint and color matching", "Computerized paint matching and mixing, so the repair blends with the rest of your car."),
            ("Frame straightening", "Computerized frame measuring after a hard hit."),
        ]
        more_ab, rights_h = "More about our auto body repair \u2192", "You choose the shop. Not the insurance company."
        rights_p = "We have your best interest in mind. Your insurance company cannot require you to use a specific repair shop. Call us first, before you decide."
        law = "You have the right to choose the licensed repair shop where the damage to your vehicle will be repaired."
        rights_btn, drivers_btn = "Know your rights", "Full accident guide"
        start_here, what_fix, rights_ey, say_ey, how_ey = "Start here", "What we fix", "Your rights in Connecticut", "What drivers say", "How we help"
        say_h = "What drivers say"
        vet_h, vet_p = "Veterans and active military: 10% off labor", "Show your military ID. The discount applies to labor only."
        visit_h, follow_h = "Visit or call", "Follow us. Leave a review."
        t = "New England Collision | Auto Body and Collision Repair, West Haven CT | (203) 389-6400"
        d = "Family owned auto body and collision repair on Derby Ave in West Haven, CT since 1996. The owner knows your name and your repair. 4.7 stars on Google. Call (203) 389-6400. Se habla espanol."
        ot = "New England Collision | You are in the right place."
        facts = f'<ul class="facts"><li>4.7 stars on Google (228 reviews)</li><li>Se habla espanol</li></ul>'
        for_d, for_p, on_g, addr_l, hours_l, phone_l, call_l = "For drivers", "For partners", "on Google", "Address", "Hours", "Phone", "Call"
    else:
        eyebrow = "West Haven, CT · De familia"
        h1 = "Esta en el lugar correcto."
        lead = "Relajese. Fue un accidente. El dueno conoce su nombre y su reparacion. Trabajamos para usted, no para el capital privado ni para accionistas."
        calmer = "Una llamada a nuestro taller, y nosotros nos encargamos. Si puede, llame dentro de las 24 horas del accidente."
        body_guide = """<ol class="guide">
<li><b>Llamenos o envie fotos</b>Empiece con un toque. Nosotros nos encargamos.</li>
<li><b>Le ayudamos con su seguro</b>Tenemos en mente su mejor interes, no el precio de una accion corporativa.</li>
<li><b>Reparamos su auto</b>Luego le entregamos las llaves.</li>
</ol>"""
        which = "Cual le describe a usted?"
        d_h, d_p, d_g = "Acabo de tener un accidente.", "Respire. Aqu\u00ed ver\u00e1 qu\u00e9 hacer, c\u00f3mo funciona una reparaci\u00f3n con nosotros y cu\u00e1l es su derecho a elegir el taller.", "Vea que hacer ahora \u2192"
        p_h, p_p, p_g = "Trabajo con conductores o vehiculos.", "Agentes de seguros, concesionarios, flotas y conductores de grua. Un solo numero, una conversacion clara.", "Informacion para socios \u2192"
        how_h, fix_h = "Asi le ayudamos.", "Hojalateria y reparacion de colisiones"
        fix_p = "Desde un rayon hasta un choque mayor, en carros y en motocicletas de menos de 10 a\u00f1os. Igualacion computarizada de pintura y trabajo de bastidor en nuestro taller de Derby Ave."
        cards = [
            ("Reparacion de colisiones", "Desde un rayon hasta un choque mayor."),
            ("Reparacion de motocicletas", "Motocicletas nuevas, de menos de 10 a\u00f1os, despues de un accidente. Le ayudamos con su reclamo."),
            ("Pintura e igualacion de color", "Igualacion y mezcla computarizada de pintura, para que la reparacion se integre con el resto del auto."),
            ("Enderezado de bastidor", "Medicion computarizada del bastidor despues de un golpe fuerte."),
        ]
        more_ab, rights_h = "Mas sobre nuestra hojalateria \u2192", "Usted elige el taller. No la compania de seguros."
        rights_p = "Tenemos en mente su mejor interes. Su compania de seguros no puede exigirle que use un taller especifico. Llamenos primero, antes de decidir."
        law = "Tiene derecho a elegir el taller de reparacion con licencia donde se reparara el dano de su vehiculo."
        rights_btn, start_here, what_fix = "Conozca sus derechos", "Empiece aqui", "Que reparamos"
        rights_ey, say_ey, how_ey, say_h = "Sus derechos en Connecticut", "Lo que dicen los conductores", "Como le ayudamos", "Lo que dicen los conductores"
        vet_h, vet_p = "Veteranos y militares en servicio activo: 10% de descuento en mano de obra", "Presente su identificacion militar. El descuento aplica solo a la mano de obra."
        visit_h, follow_h = "Visitenos o llame", "Siganos. Dejenos una resena."
        t = "New England Collision | Hojalateria y colisiones, West Haven CT | (203) 389-6400"
        d = "Taller de hojalateria y colisiones de familia, en Derby Ave, West Haven, CT, desde 1996. El dueno conoce su nombre y su reparacion. 4.7 estrellas en Google. Llame al (203) 389-6400. Se habla espanol."
        ot = "New England Collision | Esta en el lugar correcto."
        facts = f'<ul class="facts"><li>4.7 estrellas en Google (228 resenas)</li><li>Se habla espanol</li></ul>'
        for_d, for_p, on_g, addr_l, hours_l, phone_l, call_l = "Para conductores", "Para socios", "en Google", "Direccion", "Horario", "Telefono", "Llamar"

    path = "/" if lang == "en" else "/es/"
    drv = (pre + "/for-drivers/") if pre else "/for-drivers/"
    prt = (pre + "/partners/") if pre else "/partners/"
    ab = (pre + "/auto-body/") if pre else "/auto-body/"
    rgt = (pre + "/know-your-rights/") if pre else "/know-your-rights/"
    card_html = "".join(f'<li><b>{h_}.</b> {c}</li>' for h_, c in cards)
    dir_l = UI[lang]["directions"]
    body = f"""
<section class="hero dark"><div class="wrap">
<div class="copy">
<p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, UI[lang]["cw_btn"] if lang=="es" else "Get a photo estimate", "btn btn-line", UI[lang]["start_photos"])}</div>
<p class="calm">{calmer}</p>
{facts}
{partner_line(lang)}
</div>
<img class="logo" src="/assets/nec-logo-round-480.webp" width="480" height="480" alt="New England Collision round logo: Relax. It was an accident. New Haven, CT, 1996" fetchpriority="high">
</div></section>
{lead_block(lang)}
{independent_block(lang)}
<section><div class="wrap">
<p class="eyebrow">{start_here}</p><h2>{which}</h2>
<div class="grid g2">
<a class="path" href="{drv}"><p class="eyebrow">{for_d}</p><h3>{d_h}</h3><p>{d_p}</p><span class="go">{d_g}</span></a>
<a class="path" href="{prt}"><p class="eyebrow">{for_p}</p><h3>{p_h}</h3><p>{p_p}</p><span class="go">{p_g}</span></a>
</div></div></section>
<section class="alt"><div class="wrap">
<p class="eyebrow">{what_fix}</p><h2>{fix_h}</h2>
<p>{fix_p}</p>
<ul class="ticks">{card_html}</ul>
<p style="margin-top:18px"><a href="{ab}">{more_ab}</a></p>
</div></section>
<section class="alt"><div class="wrap">
<p class="eyebrow">{say_ey}</p><h2>{say_h}</h2>
<div class="rate"><b>4.7</b><div><div class="stars" aria-hidden="true">*****</div><div>{on_g}</div></div></div>
<div class="grid g3">{review_block(lang)}</div>
{reviews_cta(lang)}
</div></section>
<section><div class="wrap"><div class="grid g2">
<div class="vet"><h3>{vet_h}</h3><p style="margin:0">{vet_p}</p></div>
<div class="card"><h3>{visit_h}</h3><dl class="visit"><dt>{addr_l}</dt><dd>{ADDR}</dd><dt>{hours_l}</dt><dd>{UI[lang]["hours"]}</dd><dt>{phone_l}</dt><dd><a href="{TEL}">{PHONE}</a></dd></dl>
<div class="btns">{call_btn(lang, "btn btn-red btn-sm", call_l)}<a class="btn btn-out btn-sm" href="{MAPS}" rel="noopener" target="_blank">{dir_l}</a></div></div>
</div></div></section>
"""
    write(path, layout(path, t, d, body, "/", None, False, None, ot, lang))
    PAGES.append((path, False, True))



def drivers(lang):
    pre = pref(lang)
    rgt = (pre + "/know-your-rights/") if pre else "/know-your-rights/"
    if lang == "en":
        title = "After an Accident in West Haven, CT: What to Do Next | New England Collision"
        desc = "Take a breath. A simple checklist, what happens next, and how we help with insurance and a rental. We have your best interest in mind. Call (203) 389-6400."
        h, lead = "Take a breath. Here is what to do.", "You do not have to figure this out alone. We have your best interest in mind, not an insurance company's share price. Call us, or send photos."
        scene_h, scene_p = "Right now, at the scene", "General safety steps most drivers can follow. This is not legal advice."
        ticks = [
            "Check yourself and everyone else for injuries. Call 911 if anyone is hurt.",
            "If it is safe, move the vehicles out of traffic and turn on your hazard lights.",
            "Exchange names, phone numbers and insurance details with the other driver.",
            "Take photos: all four sides of each car, the damage up close, the road and any signs.",
            "If police respond, ask for the report number.",
            f'Call our shop at <a href="{TEL}">{PHONE}</a> before you decide on a repair shop.',
        ]
        unsafe_h, unsafe_p = "Not sure it is safe to drive?", "If the car does not feel right, do not drive it. Call the shop and tell us what happened. We will talk it through with you."
        ready = "Have ready if you can: your insurance company, a claim number if you have one, and photos of the damage."
        next_h = "What happens next"
        steps = [
            ("You call our shop or send photos", f"Call {PHONE}, or start a photo estimate on CarWise."),
            ("We help with your insurance claim", "We have your best interest in mind. You are not doing it alone. We still help with the claim, with whatever company you have."),
            ("We look at the car", "Photos are a first look. Some damage only shows up once the car is at the shop."),
            ("We help you into a rental car if needed", "Rental car delivery and pickup, some exceptions apply. Coverage and cost depend on your policy."),
            ("We repair your car", "Collision repair, computerized paint matching and frame work at our shop."),
            ("You pick up your car", "We hand you the keys."),
        ]
        run_h, run_ey = "If the insurance process feels confusing", "You are allowed to choose"
        rows = [
            ("After the crash", "What you may hear", "Use our shop. Or send photos through CarWise.", "What to know", "In Connecticut you choose the licensed repair shop. Your insurance company cannot require a specific shop."),
            ("The estimate", "What you may hear", "An estimate written from photos.", "What to know", "Photos only show what a camera sees. If more damage turns up at the shop, we help sort that out with your insurance company."),
            ("The wait", "What you may hear", "We will get back to you.", "What to know", "That is why one call to our shop helps. We stay with you on the claim and keep you in the loop."),
        ]
        rent_h, rent_p = "Rental car", "We can help you get into a rental car if you need one. Rental car delivery and pickup, some exceptions apply. Coverage and cost depend on your policy."
        ins_h, ins_p = "Insurance help", "We help with your claim. Whatever insurance company you have, you can choose us. We have your best interest in mind, not a corporate share price."
        people, faq_h, crumbs = "People who came to us", "Questions we hear", "For drivers"
        faq = [
            ("What should I do first after a car accident?", "Make sure everyone is safe and call 911 if anyone is hurt. Then call us at (203) 389-6400. We will walk you through the next steps."),
            ("Can I choose my own repair shop in Connecticut?", "Yes. You have the right to choose the licensed repair shop where the damage to your vehicle will be repaired, and your insurance company cannot require you to use a specific repair shop."),
            ("Can you help with a rental car?", "We can help you get into a rental car if you need one. Rental car delivery and pickup, some exceptions apply. Coverage and cost depend on your policy."),
        ]
        fa = faq_all("en"); faq = [fa[0], fa[1], fa[2], fa[4], fa[6]]
        share_t, now, simple, choose = "What to do after an accident | New England Collision", "Right now", "A simple path", "Your right to choose"
    else:
        title = "Despues de un accidente en West Haven, CT: que hacer | New England Collision"
        desc = "Respire. Una lista sencilla, que sigue y como le ayudamos con el seguro y un auto de alquiler. Tenemos en mente su mejor interes. Llame al (203) 389-6400."
        h, lead = "Respire. Aqui esta que hacer.", "No tiene que resolverlo solo o sola. Tenemos en mente su mejor interes, no el precio de la accion de una aseguradora. Llamenos, o envie fotos."
        scene_h, scene_p = "Ahora mismo, en el lugar del accidente", "Pasos generales de seguridad que la mayoria de los conductores puede seguir. Esto no es asesoria legal."
        ticks = [
            "Revise si usted y los demas estan heridos. Llame al 911 si alguien esta lastimado.",
            "Si es seguro, mueva los vehiculos fuera del trafico y encienda las luces de emergencia.",
            "Intercambie nombres, telefonos y datos del seguro con el otro conductor.",
            "Tome fotos: los cuatro lados de cada auto, el dano de cerca, la calle y cualquier letrero.",
            "Si acude la policia, pida el numero del reporte.",
            f'Llame a nuestro taller al <a href="{TEL}">{PHONE}</a> antes de decidir el taller de reparacion.',
        ]
        unsafe_h, unsafe_p = "No esta seguro de que sea seguro manejar?", "Si el auto no se siente bien, no lo maneje. Llame al taller y cuentenos que paso. Lo hablamos con usted."
        ready = "Si puede, tenga a la mano: su compania de seguros, el numero de reclamo si ya lo tiene, y fotos del dano."
        next_h = "Que sigue"
        steps = [
            ("Usted llama a nuestro taller o envia fotos", f"Llame al {PHONE}, o comience un estimado con fotos en CarWise."),
            ("Le ayudamos con su reclamo de seguro", "Tenemos en mente su mejor interes. No lo hace solo o sola. Aun asi le ayudamos con el reclamo, con la compania que usted tenga."),
            ("Revisamos el auto", "Las fotos son una primera mirada. Algunos danos solo se ven cuando el auto esta en el taller."),
            ("Le ayudamos con un auto de alquiler si lo necesita", "Entrega y recogida del auto de alquiler; aplican algunas excepciones. La cobertura y el costo dependen de su poliza."),
            ("Reparamos su auto", "Reparacion de colisiones, igualacion computarizada de pintura y trabajo de bastidor en nuestro taller."),
            ("Usted recoge su auto", "Le entregamos las llaves."),
        ]
        run_h, run_ey = "Si el proceso del seguro se siente confuso", "Usted puede elegir"
        rows = [
            ("Despues del choque", "Lo que puede oir", "Use nuestro taller. O envie fotos por CarWise.", "Lo que debe saber", "En Connecticut, usted elige el taller de reparacion con licencia. Su compania de seguros no puede exigirle un taller especifico."),
            ("El estimado", "Lo que puede oir", "Un estimado hecho a partir de fotos.", "Lo que debe saber", "Las fotos solo muestran lo que ve una camara. Si en el taller aparece mas dano, le ayudamos a resolverlo con su compania de seguros."),
            ("La espera", "Lo que puede oir", "Le devolvemos la llamada.", "Lo que debe saber", "Por eso ayuda una llamada a nuestro taller. Le acompanamos en el reclamo y lo mantenemos al tanto."),
        ]
        rent_h, rent_p = "Auto de alquiler", "Podemos ayudarle a conseguir un auto de alquiler si lo necesita. Entrega y recogida; aplican algunas excepciones. La cobertura y el costo dependen de su poliza."
        ins_h, ins_p = "Ayuda con el seguro", "Le ayudamos con su reclamo. Cualquiera que sea su compania de seguros, usted puede elegirnos. Tenemos en mente su mejor interes, no el precio de una accion corporativa."
        people, faq_h, crumbs = "Personas que vinieron a nosotros", "Preguntas que nos hacen", "Para conductores"
        faq = [
            ("Que debo hacer primero despues de un accidente?", "Asegurese de que todos esten bien y llame al 911 si alguien esta lastimado. Luego llamenos al (203) 389-6400. Le guiamos en los siguientes pasos."),
            ("Puedo elegir mi propio taller en Connecticut?", "Si. Tiene derecho a elegir el taller de reparacion con licencia donde se reparara el dano de su vehiculo, y su compania de seguros no puede exigirle un taller especifico."),
            ("Pueden ayudarme con un auto de alquiler?", "Si. Entrega y recogida del auto de alquiler; aplican algunas excepciones. La cobertura y el costo dependen de su poliza."),
        ]
        fa = faq_all("es"); faq = [fa[0], fa[1], fa[2], fa[4], fa[6]]
        share_t, now, simple, choose = "Que hacer despues de un accidente | New England Collision", "Ahora mismo", "Un camino sencillo", "Su derecho a elegir"

    allq = "All questions and answers" if lang == "en" else "Todas las preguntas y respuestas"
    call24 = ("<b>Call us within 24 hours of the accident.</b> If anyone is hurt, call 911 first." if lang == "en"
              else "<b>Ll\u00e1menos dentro de las 24 horas del accidente.</b> Si alguien est\u00e1 herido, llame primero al 911.")
    jn = ["At the scene", "What happens next", "Your right to choose", "Questions"] if lang == "en" else ["En el lugar", "Qu\u00e9 sigue", "Su derecho a elegir", "Preguntas"]
    ticks_h = "".join(f"<li>{t}</li>" for t in ticks)
    steps_h = "".join(f"<li><b>{a}</b>{b}</li>" for a,b in steps)
    rows_h = "".join(f'<div class="row"><b class="l">{a}</b><div><b>{b}</b><br>{c}</div><div><b>{d}</b><br>{e_}</div></div>' for a,b,c,d,e_ in rows)
    fq = "".join(f'<details class="faq"><summary>{e(q)}</summary><div>{e(a)}</div></details>' for q,a in faq)
    path = "/for-drivers/" if lang=="en" else "/es/for-drivers/"
    inner = f"""
<section><div class="wrap">{jump_nav(lang, [("scene", jn[0]), ("next", jn[1]), ("independent", jn[2]), ("faq", jn[3])])}<div class="help"><p>{call24}</p></div><div class="help"><p>{ready}</p></div>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div>{partner_line(lang)}</div></section>
<section class="alt" id="scene"><div class="wrap"><div class="grid g2"><div>
<p class="eyebrow">{now}</p><h2>{scene_h}</h2>
<p>{scene_p}</p>
<ul class="ticks">{ticks_h}</ul></div>
<div class="card"><h3>{unsafe_h}</h3><p>{unsafe_p}</p><div class="btns">{call_btn(lang, "btn btn-red")}</div></div></div></div></section>
<section id="next"><div class="wrap"><p class="eyebrow">{simple}</p><h2>{next_h}</h2>
<ol class="steps">{steps_h}</ol></div></section>
{lead_block(lang, callout=False, compact=True)}
{independent_block(lang)}
<section class="alt"><div class="wrap"><p class="eyebrow">{run_ey}</p><h2>{run_h}</h2>
<div class="runaround">{rows_h}</div>
<div class="btns">{call_btn(lang, "btn btn-red")}<a class="btn btn-out" href="{rgt}">{choose}</a></div></div></section>
<section><div class="wrap">
{share_links(path, share_t, lang)}</div></section>
<section class="alt" id="faq"><div class="wrap"><h2>{faq_h}</h2>{fq}<p class="note" style="margin-top:14px"><a href="{FAQ_LINK[lang]}">{allq}</a></p></div></section>
<section><div class="wrap"><h2>{people}</h2><div class="grid g2">{review_block(lang, [REVIEWS[1]])}</div>{reviews_cta(lang)}</div></section>
"""
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q,a in faq]}
    page(path, title, desc, h, lead, "/for-drivers/", inner, schema, crumbs_name=crumbs, lang=lang)



def partners(lang):
    if lang == "en":
        title = "Partners: Insurance Agents, Dealers, Fleets and Tow Drivers | New England Collision"
        desc = "Insurance agents, dealers, fleets and tow drivers: how to reach New England Collision in West Haven, CT. Call (203) 389-6400."
        h, lead = "One number. A straight conversation.", f"Call the shop at {PHONE}. Tell us who you are and what you need, and we will take it from there."
        one, intro = f"Call the shop: {PHONE}", f"Every partner conversation starts with a call to the shop at {ADDR}. {UI[lang]['hours']}."
        who = "Who this page is for"
        cards = [
            ("Insurance agents", "Your client can choose the licensed repair shop. If they choose New England Collision, call us or send them to our drivers page. They can start a CarWise photo estimate or call the shop."),
            ("Dealers", "Collision repair for cars. Call the shop, tell us what you need, and we will talk through the details."),
            ("Fleets", "Call the shop and tell us the vehicles you run. We repair cars. For other vehicle types, tell us what you have and we will tell you if we can take it."),
            ("Tow drivers", f"Towing a driver's car and asked where to go? Call the shop at {PHONE} before you head over, so we know it is coming."),
        ]
        tell_h, tells = "What to tell us when you call", ["Your name and company", "The best phone number to reach you", "What vehicle, or what kind of vehicles", "What you need and when"]
        cw_h, cw_p = "Your customer can send photos", "Drivers can send photos of the damage and start an estimate on CarWise, then talk to us during shop hours."
        note_h, note, crumbs = "Send us a note", "Partner terms, referral arrangements and pricing are not published here. Ask the shop.", "Partners"
        unk, num_l = "UNKNOWN: none are confirmed.", "One number"
    else:
        title = "Socios: agentes de seguros, concesionarios, flotas y gruas | New England Collision"
        desc = "Agentes de seguros, concesionarios, flotas y conductores de grua: como comunicarse con New England Collision en West Haven, CT. Llame al (203) 389-6400."
        h, lead = "Un solo numero. Una conversacion clara.", f"Llame al taller al {PHONE}. Diganos quien es y que necesita, y nosotros nos encargamos."
        one, intro = f"Llame al taller: {PHONE}", f"Toda conversacion con un socio empieza con una llamada al taller, en {ADDR}. {UI[lang]['hours']}."
        who = "Para quien es esta pagina"
        cards = [
            ("Agentes de seguros", "Su cliente puede elegir el taller de reparacion con licencia. Si elige New England Collision, llamenos o envielo a nuestra pagina para conductores. Puede comenzar un estimado con fotos en CarWise o llamar al taller."),
            ("Concesionarios", "Reparacion de colisiones para autos. Llame al taller, diganos que necesita y lo hablamos."),
            ("Flotas", "Llame al taller y cuentenos los vehiculos que maneja. Reparamos autos. Para otros tipos de vehiculo, diganos que tiene y le diremos si podemos atenderlo."),
            ("Conductores de grua", f"Esta remolcando el auto de un conductor y le preguntaron a donde ir? Llame al taller al {PHONE} antes de venir, para que sepamos que esta en camino."),
        ]
        tell_h, tells = "Que decirnos cuando llame", ["Su nombre y su empresa", "El mejor telefono para localizarle", "Que vehiculo, o que tipo de vehiculos", "Que necesita y para cuando"]
        cw_h, cw_p = "Su cliente puede enviar fotos", "Los conductores pueden enviar fotos del dano y comenzar un estimado en CarWise, y luego hablar con nosotros en el horario del taller."
        note_h, note, crumbs = "Envienos una nota", "Los terminos para socios, los acuerdos de referidos y los precios no se publican aqui. Consulte al taller.", "Socios"
        unk, num_l = "UNKNOWN: no hay ninguno confirmado.", "Un solo numero"
    card_h = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in cards)
    tell_h_l = "".join(f"<li>{t}</li>" for t in tells)
    path = "/partners/" if lang=="en" else "/es/partners/"
    inner = f"""
<section><div class="wrap"><p class="eyebrow">{num_l}</p><h2>{one}</h2>
<p>{intro}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}<a class="btn btn-out" href="{MAPS}" rel="noopener" target="_blank">{UI[lang]["directions"]}</a></div></div></section>
<section class="alt"><div class="wrap"><h2>{who}</h2><div class="grid g2">{card_h}</div></div></section>
<section><div class="wrap"><div class="grid g2"><div>
<h2>{tell_h}</h2>
<ul class="ticks">{tell_h_l}</ul></div>
<div>{cw_block(lang, cw_h, cw_p)}</div></div></div></section>
<section class="alt"><div class="wrap"><h2>{note_h}</h2>{unwired_form(lang, "partner-"+lang)}
<p class="note" style="margin-top:14px">{note}</p></div></section>"""
    page(path, title, desc, h, lead, "/partners/", inner, crumbs_name=crumbs, lang=lang)

def autobody(lang):
    if lang == "en":
        title, desc = "Auto Body and Collision Repair in West Haven, CT | New England Collision", "Collision repair, computerized paint matching and frame straightening in West Haven, CT. Family owned since 1996. The owner knows your name and your repair. Call (203) 389-6400."
        h, lead = "You are in good hands.", "Family owned on Derby Ave since 1996. The owner knows your name and your repair. From a scratch to major collision damage."
        intro_h, intro = "Your shop in West Haven", "New England Collision is a full-service auto body and collision repair shop. We have served drivers across West Haven and New Haven County since 1996. We use computerized frame measuring and computerized paint matching and mixing to repair your vehicle to its original condition."
        p2 = "From the first call to the day we hand you the keys, we are here to help. If your vehicle was in an accident, one call to us is all that is needed. We work for you."
        why, ticks = "Why drivers choose us", ["Family owned on Derby Ave since 1996", "The owner knows your name and your repair", "We work for you, not private equity or shareholders", "Help with your insurance claim, with whatever company you have", "Rental car delivery and pickup (some exceptions apply)", "Se habla espanol"]
        faq = [
            ("What should I do first after a car accident?", "Call us at (203) 389-6400. We will walk you through the next steps, including your insurance claim."),
            ("Can I choose my own shop?", "Yes. In Connecticut you have the right to choose the licensed repair shop where the damage to your vehicle will be repaired."),
            ("Can you match my car's paint?", "We use computerized paint matching and mixing systems so the repair blends with the rest of your car."),
            ("How long will my repair take?", "Every repair is different. We talk through the timeline with you once we know what the car needs."),
            ("Can you help with a rental car?", "Yes. Rental car delivery and pickup, some exceptions apply. Coverage and cost depend on your policy."),
        ]
        qh, cw_h, cw_p, crumbs = "Questions we hear", "Ready when you are.", "Call us, or send photos to start an estimate on CarWise.", "Auto body"
    else:
        title, desc = "Hojalateria y reparacion de colisiones en West Haven, CT | New England Collision", "Reparacion de colisiones, igualacion computarizada de pintura y enderezado de bastidor en West Haven, CT. De familia, desde 1996. El dueno conoce su nombre y su reparacion. Llame al (203) 389-6400."
        h, lead = "Esta en buenas manos.", "De familia, en Derby Ave, desde 1996. El dueno conoce su nombre y su reparacion. Desde un rayon hasta un choque mayor."
        intro_h, intro = "Su taller en West Haven", "New England Collision es un taller completo de hojalateria y colisiones. Atendemos a conductores de West Haven y el condado de New Haven desde 1996. Usamos medicion computarizada de bastidor e igualacion y mezcla computarizada de pintura para dejar su vehiculo como estaba."
        p2 = "Desde la primera llamada hasta el dia en que le entregamos las llaves, estamos para ayudarle. Si su vehiculo estuvo en un accidente, basta con una llamada. Trabajamos para usted."
        why, ticks = "Por que nos eligen", ["De familia, en Derby Ave, desde 1996", "El dueno conoce su nombre y su reparacion", "Trabajamos para usted, no para el capital privado ni para accionistas", "Ayuda con su reclamo de seguro, con la compania que usted tenga", "Entrega y recogida del auto de alquiler (aplican algunas excepciones)", "Se habla espanol"]
        faq = [
            ("Que debo hacer primero despues de un accidente?", "Llamenos al (203) 389-6400. Le guiamos en los siguientes pasos, incluido su reclamo de seguro."),
            ("Puedo elegir mi propio taller?", "Si. En Connecticut tiene derecho a elegir el taller de reparacion con licencia donde se reparara el dano de su vehiculo."),
            ("Pueden igualar la pintura de mi auto?", "Usamos sistemas de igualacion y mezcla computarizada de pintura para que la reparacion se integre con el resto del auto."),
            ("Cuanto tardara mi reparacion?", "Cada reparacion es distinta. Hablamos el plazo con usted cuando sabemos lo que el auto necesita."),
            ("Pueden ayudarme con un auto de alquiler?", "Si. Entrega y recogida; aplican algunas excepciones. La cobertura y el costo dependen de su poliza."),
        ]
        qh, cw_h, cw_p, crumbs = "Preguntas que nos hacen", "Cuando usted este listo.", "Llamenos, o envie fotos para comenzar un estimado en CarWise.", "Hojalateria"
    fq = "".join(f'<details class="faq"><summary>{e(q)}</summary><div>{e(a)}</div></details>' for q,a in faq)
    ticks_h = "".join(f"<li>{t}</li>" for t in ticks)
    path = "/auto-body/" if lang=="en" else "/es/auto-body/"
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<h2>{intro_h}</h2>
<p>{intro}</p><p>{p2}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div></div>
<div class="card"><h3>{why}</h3><ul class="ticks">{ticks_h}</ul></div></div></div></section>
<section class="alt"><div class="wrap"><h2>{qh}</h2>{fq}</div></section>
<section><div class="wrap">{cw_block(lang, cw_h, cw_p)}</div></section>"""
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q,a in faq]}
    page(path, title, desc, h, lead, "/services/", inner, schema, crumbs_name=crumbs, lang=lang)



def services(lang):
    if lang == "en":
        title, desc = "Auto Body Repair Services in West Haven, CT | New England Collision", "Collision repair, paint and color matching, frame straightening, insurance help and rental car delivery and pickup in West Haven, CT. Call (203) 389-6400."
        h, lead = "What we can help you with", "Insurance claim repairs, total loss help, motorcycle accident repair, collision repair, paint and frame work."
        intro = "At New England Collision, we aim to take good care of you from the first call to the day we hand back your repaired vehicle. If your vehicle was in an accident, just one call to us is all that is needed."
        cards = [
            ("Insurance claim repairs", "We repair your car or motorcycle and help with your claim, with whatever company you have. We have your best interest in mind."),
            ("Total loss help", "Told your car or motorcycle may be a total loss? Call us before you decide anything. For cars and motorcycles under 10 years old."),
            ("Motorcycle accident repair", "Newer bikes, under 10 years old. Frames, fairings and finishes, restored after an accident."),
            ("Collision repair", "From the smallest scratch to major collision damage."),
            ("Paint and color matching", "Computerized paint matching and mixing."),
            ("Frame straightening", "Computerized frame measuring."),
            ("Rental car delivery and pickup", "Some exceptions apply. Coverage depends on your policy."),
        ]
        more = f'<a href="{pref(lang)+"/auto-body/" if pref(lang) else "/auto-body/"}">Read more about our auto body repair</a> · <a href="{pref(lang)+"/intake/" if pref(lang) else "/intake/"}">Start your repair</a>'
        crumbs = "Services"
    else:
        title, desc = "Servicios de hojalateria en West Haven, CT | New England Collision", "Reparacion de colisiones, pintura e igualacion de color, enderezado de bastidor, ayuda con el seguro y entrega de auto de alquiler en West Haven, CT. Llame al (203) 389-6400."
        h, lead = "En que podemos ayudarle", "Reparacion de colisiones, pintura, bastidor, ayuda con el seguro y entrega de auto de alquiler."
        intro = "En New England Collision, queremos cuidarle bien desde la primera llamada hasta el dia en que le devolvemos su vehiculo reparado. Si su vehiculo estuvo en un accidente, basta con una llamada."
        cards = [
            ("Reparaciones por reclamo de seguro", "Reparamos su carro o su motocicleta y le ayudamos con su reclamo, con la compania que usted tenga. Tenemos en mente su mejor interes."),
            ("Ayuda con perdida total", "\u00bfLe dijeron que su carro o su motocicleta puede ser perdida total? Llamenos antes de decidir nada. Para carros y motocicletas de menos de 10 a\u00f1os."),
            ("Reparacion de motocicletas", "Motocicletas nuevas, de menos de 10 a\u00f1os. Bastidores, carenados y acabados, restaurados despues de un accidente."),
            ("Reparacion de colisiones", "Desde el rayon mas pequeno hasta un choque mayor."),
            ("Pintura e igualacion de color", "Igualacion y mezcla computarizada de pintura."),
            ("Enderezado de bastidor", "Medicion computarizada del bastidor."),
            ("Entrega y recogida del auto de alquiler", "Aplican algunas excepciones. La cobertura depende de su poliza."),
        ]
        more = '<a href="/es/auto-body/">Mas sobre nuestra hojalateria</a> · <a href="/es/intake/">Comience su reparacion</a>'
        crumbs = "Servicios"
    card_h = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in cards)
    path = "/services/" if lang=="en" else "/es/services/"
    inner = f"""<section><div class="wrap"><p>{intro}</p>
<div class="grid g2">{card_h}</div>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div>
<p class="note" style="margin-top:16px">{more}</p></div></section>"""
    page(path, title, desc, h, lead, "/services/", inner, crumbs_name=crumbs, lang=lang)

def concierge(lang):
    if lang == "en":
        title, desc = "Concierge Help in West Haven, CT: Insurance and Rental | New England Collision", "Help with your insurance claim and rental car delivery and pickup from New England Collision in West Haven, CT. Call (203) 389-6400."
        h, lead = "We will help you from the first call.", "If your vehicle was in an accident, one call to us is all that is needed."
        intro_h, intro = "You can expect extra care", "We take care of the rest so you can get back to what you were doing before your life was interrupted."
        ticks = ["Help with your insurance claim, with whatever company you have", "Delivery and pickup of a rental car (some exceptions apply)"]
        good, good_p, rel, crumbs = "Good to know", "Rental coverage and cost depend on your insurance policy. Call us and we will talk it through.", "Related", "Concierge"
        rel_links = f'<a href="{pref(lang)+"/for-drivers/" if pref(lang) else "/for-drivers/"}">What happens next, step by step</a> · <a href="{pref(lang)+"/know-your-rights/" if pref(lang) else "/know-your-rights/"}">Your right to choose the shop</a> · <a href="{pref(lang)+"/intake/" if pref(lang) else "/intake/"}">Start your repair</a>'
    else:
        title, desc = "Ayuda de conserjeria en West Haven, CT: seguro y alquiler | New England Collision", "Ayuda con su reclamo de seguro y entrega y recogida de auto de alquiler en New England Collision, West Haven, CT. Llame al (203) 389-6400."
        h, lead = "Le ayudamos desde la primera llamada.", "Si su vehiculo estuvo en un accidente, basta con una llamada."
        intro_h, intro = "Puede esperar un cuidado extra", "Nos encargamos del resto para que pueda volver a lo que hacia antes de que su vida se interrumpiera."
        ticks = ["Ayuda con su reclamo de seguro, con la compania que usted tenga", "Entrega y recogida de un auto de alquiler (aplican algunas excepciones)"]
        good, good_p, rel, crumbs = "Bueno saberlo", "La cobertura y el costo del alquiler dependen de su poliza. Llamenos y lo hablamos.", "Relacionado", "Conserjeria"
        rel_links = '<a href="/es/for-drivers/">Que sigue, paso a paso</a> · <a href="/es/know-your-rights/">Su derecho a elegir el taller</a> · <a href="/es/intake/">Comience su reparacion</a>'
    ticks_h = "".join(f"<li>{t}</li>" for t in ticks)
    path = "/concierge/" if lang=="en" else "/es/concierge/"
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<h2>{intro_h}</h2>
<p>{intro}</p>
<ul class="ticks">{ticks_h}</ul>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div></div>
<div class="card"><h3>{good}</h3><p>{good_p}</p></div></div></div></section>
<section class="alt"><div class="wrap"><h2>{rel}</h2><p>{rel_links}</p></div></section>"""
    page(path, title, desc, h, lead, "/services/", inner, crumbs_name=crumbs, lang=lang)

def rights(lang):
    if lang == "en":
        title, desc = "Know Your Rights After an Accident in Connecticut | New England Collision", "In Connecticut you have the right to choose the licensed repair shop. Your insurance company cannot require a specific shop. We have your best interest in mind. Call (203) 389-6400."
        h, lead = "You choose the shop.", "We have your best interest in mind, not an insurance company's share price. Here is what that means, in plain words."
        law = "You have the right to choose the licensed repair shop where the damage to your vehicle will be repaired."
        p1 = "Your insurance company cannot require you to use a specific repair shop. You choose, not the insurance company. We still help with your claim, with whatever company you have. We just do not forget who we work for: you."
        src = f'Source: Connecticut General Statutes Sec. 38a-354. <a href="{STATUTE}" rel="noopener" target="_blank">Read the statute</a>. This page is general information, not legal advice. Questions about your policy? The <a href="{CID}" rel="noopener" target="_blank">Connecticut Insurance Department</a> is the state insurance regulator.'
        skip_h, skip = "Call first, then decide.", "Many insurance companies ask you to snap a few photos in an app. Photos only show what a camera sees. If you call us first, we can help from the start."
        qh, crumbs, share_t, cw_h = "5 questions to ask any body shop", "Know your rights", "Know your rights after an accident in Connecticut", "Ready when you are."
        qs = [
            ("What is covered on the work?", "Ask them to explain it, and ask for it in writing."),
            ("Do they have a good reputation?", f'Check online reviews. <a href="{pref(lang)+"/reviews/" if pref(lang) else "/reviews/"}">Read ours</a>.'),
            ("What services do they offer?", "Ask about help with a rental car and with your claim."),
            ("Do they work in your best interest?", "Not the insurance company's share price. We do."),
            ("Do they communicate the way you prefer?", "Phone calls or texts. Ask how you will be kept up to date."),
        ]
    else:
        title, desc = "Conozca sus derechos despues de un accidente en Connecticut | New England Collision", "En Connecticut tiene derecho a elegir el taller de reparacion con licencia. Su compania de seguros no puede exigirle un taller especifico. Tenemos en mente su mejor interes. Llame al (203) 389-6400."
        h, lead = "Usted elige el taller.", "Tenemos en mente su mejor interes, no el precio de la accion de una aseguradora. Esto es lo que significa, en palabras sencillas."
        law = "Tiene derecho a elegir el taller de reparacion con licencia donde se reparara el dano de su vehiculo."
        p1 = "Su compania de seguros no puede exigirle que use un taller especifico. Usted elige, no la compania de seguros. Aun asi le ayudamos con su reclamo, con la compania que usted tenga. Solo que no olvidamos para quien trabajamos: para usted."
        src = f'Fuente: Estatutos Generales de Connecticut, seccion 38a-354. <a href="{STATUTE}" rel="noopener" target="_blank">Lea el estatuto</a> (texto oficial en ingles). Esta pagina es informacion general, no asesoria legal. \u00bfPreguntas sobre su poliza? El <a href="{CID}" rel="noopener" target="_blank">Departamento de Seguros de Connecticut</a> (en ingles) es el regulador estatal de seguros. El parrafo en negrita es una traduccion al espanol del texto que usamos del estatuto.'
        skip_h, skip = "Llame primero, luego decida.", "Muchas companias de seguros le piden que tome unas fotos en una aplicacion. Las fotos solo muestran lo que ve una camara. Si nos llama primero, podemos ayudarle desde el inicio."
        qh, crumbs, share_t, cw_h = "5 preguntas para cualquier taller", "Conozca sus derechos", "Conozca sus derechos despues de un accidente en Connecticut", "Cuando usted este listo."
        qs = [
            ("Que cubre el trabajo?", "Pida que se lo expliquen, y pidalo por escrito."),
            ("Tienen buena reputacion?", 'Revise las resenas en linea. <a href="/es/reviews/">Lea las nuestras</a>.'),
            ("Que servicios ofrecen?", "Pregunte por la ayuda con un auto de alquiler y con su reclamo."),
            ("Trabajan en su mejor interes?", "No en el precio de la accion de la aseguradora. Nosotros si."),
            ("Se comunican como usted prefiere?", "Llamadas o mensajes de texto. Pregunte como lo mantendran al tanto."),
        ]
    steps_h = "".join(f"<li><b>{a}</b>{b}</li>" for a,b in qs)
    path = "/know-your-rights/" if lang=="en" else "/es/know-your-rights/"
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<p class="eyebrow">Connecticut</p><h2>{h}</h2>
<p class="law"><b>{law}</b></p>
<p>{p1}</p>
<p class="note">{src}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}</div></div>
<div class="card"><h3>{skip_h}</h3><p>{skip}</p></div></div></div></section>
<section class="alt"><div class="wrap"><h2>{qh}</h2>
<ol class="steps">{steps_h}</ol>
{share_links(path, share_t, lang)}</div></section>
<section><div class="wrap">{cw_block(lang, cw_h)}</div></section>"""
    page(path, title, desc, h, lead, "/know-your-rights/", inner, crumbs_name=crumbs, lang=lang)



def intake(lang):
    if lang == "en":
        title, desc = "Start Your Repair | New England Collision, West Haven CT", "Start your auto body repair with New England Collision in West Haven, CT. Send photos on CarWise or call (203) 389-6400."
        h, lead = "Relax. Let us get you started.", "It was just an accident. The owner knows your name and your repair. Here is the easiest way to begin."
        two, two_p = "Two easy ways to start", "The fastest start is a phone call or a photo estimate. Pick whichever is easier for you right now."
        ready_h, ticks = "Have these ready if you can", ["How soon you want the car in the shop", "Whether anyone was hurt", "Your insurance company and claim number, if you have them", "Whether you need a rental car", "Photos of the damage", "Any worries about the safety of the car"]
        unsafe, msg, crumbs = "If you do not feel safe driving the car, do not drive it. Call us.", "Rather send a message?", "Start your repair"
    else:
        title, desc = "Comience su reparacion | New England Collision, West Haven CT", "Comience su reparacion de hojalateria con New England Collision en West Haven, CT. Envie fotos en CarWise o llame al (203) 389-6400."
        h, lead = "Relajese. Empecemos.", "Fue solo un accidente. El dueno conoce su nombre y su reparacion. Esta es la forma mas facil de comenzar."
        two, two_p = "Dos formas faciles de empezar", "Lo mas rapido es una llamada o un estimado con fotos. Elija lo que le resulte mas facil ahora."
        ready_h, ticks = "Si puede, tenga esto a la mano", ["Que tan pronto quiere el auto en el taller", "Si alguien resulto herido", "Su compania de seguros y el numero de reclamo, si los tiene", "Si necesita un auto de alquiler", "Fotos del dano", "Cualquier inquietud sobre la seguridad del auto"]
        unsafe, msg, crumbs = "Si no se siente seguro manejando el auto, no lo maneje. Llamenos.", "Prefiere enviar un mensaje?", "Comience su reparacion"
    ticks_h = "".join(f"<li>{t}</li>" for t in ticks)
    path = "/intake/" if lang=="en" else "/es/intake/"
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<h2>{two}</h2>
<p>{two_p}</p>
<div class="btns">{call_btn(lang, "btn btn-red")}{carwise_btn(lang, cls="btn btn-out")}</div></div>
<div class="card"><h3>{ready_h}</h3><ul class="ticks">{ticks_h}</ul>
<p class="note" style="margin-top:12px">{unsafe}</p></div></div></div></section>
<section class="alt"><div class="wrap"><h2>{msg}</h2>{unwired_form(lang, "intake-"+lang)}</div></section>"""
    page(path, title, desc, h, lead, "/services/", inner, crumbs_name=crumbs, lang=lang)

def contact(lang):
    if lang == "en":
        title, desc = "Contact New England Collision | Auto Body Shop, 465 Derby Ave, West Haven CT", "Call (203) 389-6400, visit 465 Derby Ave, West Haven, CT 06516, or start a CarWise photo estimate. Monday to Friday, 8:00 AM to 4:30 PM. Se habla espanol."
        h, lead = "We are here to help.", "The surest way to reach us is to call. 465 Derby Ave, West Haven, CT."
        call_h, send, follow, crumbs = "Call, visit, or send photos", "Send a message", "Follow and review", "Contact"
        lang_v, labels = "English. Se habla espanol.", ("Phone", "Address", "Hours", "Languages")
    else:
        title, desc = "Contacto | New England Collision, 465 Derby Ave, West Haven CT", "Llame al (203) 389-6400, visitenos en 465 Derby Ave, West Haven, CT 06516, o comience un estimado con fotos en CarWise. Lunes a viernes, 8:00 a.m. a 4:30 p.m. Se habla espanol."
        h, lead = "Estamos para ayudarle.", "La forma mas segura de comunicarse con nosotros es llamarnos. 465 Derby Ave, West Haven, CT."
        call_h, send, follow, crumbs = "Llame, visitenos o envie fotos", "Envie un mensaje", "Siganos y dejenos una resena", "Contacto"
        lang_v, labels = "Ingles. Se habla espanol.", ("Telefono", "Direccion", "Horario", "Idiomas")
    path = "/contact/" if lang=="en" else "/es/contact/"
    inner = f"""
<section><div class="wrap"><div class="grid g2"><div>
<h2>{call_h}</h2>
<dl class="visit"><dt>{labels[0]}</dt><dd><a href="{TEL}">{PHONE}</a></dd><dt>{labels[1]}</dt><dd>{ADDR}</dd><dt>{labels[2]}</dt><dd>{UI[lang]["hours"]}</dd><dt>{labels[3]}</dt><dd>{lang_v}</dd></dl>
<div class="btns">{call_btn(lang, "btn btn-red")}<a class="btn btn-out" href="{MAPS}" rel="noopener" target="_blank">{UI[lang]["directions"]}</a>{carwise_btn(lang, cls="btn btn-dark")}</div>
<h3 style="margin-top:28px">{follow}</h3>{social_list(lang)}</div>
<div><h2>{send}</h2>{unwired_form(lang, "contact-"+lang)}</div></div></div></section>"""
    schema = {"@context": "https://schema.org", "@type": "ContactPage", "mainEntity": {"@id": DOMAIN + "/#shop"}} if lang=="en" else None
    page(path, title, desc, h, lead, "/contact/", inner, schema, crumbs_name=crumbs, lang=lang)

def reviews_page(lang):
    if lang == "en":
        title, desc = "Customer Reviews | New England Collision, West Haven CT | 4.7 Stars on Google", "Read real Google reviews of New England Collision, an auto body shop on Derby Ave in West Haven, CT. 4.7 stars on Google. Leave your own review."
        h, lead = "What drivers say about us", "Real Google reviews, quoted exactly as written. 4.7 stars on Google (228 reviews, checked Dec 2, 2026)."
        intro = "Names are first name and last initial. Reviews are shown in the customer's own words."
        thanks, allr, follow, crumbs, on_g = "Drove with us? A review takes about 30 seconds and helps the next driver. Thank you.", "See all reviews on Google", "Follow us", "Reviews", "on Google"
    else:
        title, desc = "Resenas de clientes | New England Collision, West Haven CT | 4.7 estrellas en Google", "Lea resenas reales de Google sobre New England Collision, un taller de hojalateria en Derby Ave, West Haven, CT. 4.7 estrellas en Google."
        h, lead = "Lo que dicen los conductores", "Resenas reales de Google, citadas tal como fueron escritas. 4.7 estrellas en Google (228 resenas, revisado el 2 de dic. de 2026)."
        intro = "Los nombres son el nombre y la inicial del apellido. Las resenas se muestran en las propias palabras del cliente (en ingles)."
        thanks, allr, follow, crumbs, on_g = "Vino con nosotros? Una resena toma unos 30 segundos y ayuda al siguiente conductor. Gracias.", "Ver todas las resenas en Google", "Siganos", "Resenas", "en Google"
    path = "/reviews/" if lang=="en" else "/es/reviews/"
    inner = f"""
<section><div class="wrap"><div class="rate"><b>4.7</b><div><div class="stars" aria-hidden="true">*****</div><div>{on_g}</div></div></div>
<p>{intro}</p>
<div class="grid g2">{review_block(lang, REVIEWS)}</div>
<div class="btns"><a class="btn btn-red" href="{REVIEW}" rel="noopener" target="_blank">{UI[lang]["leave_review"]}</a><a class="btn btn-out" href="{GBP}" rel="noopener" target="_blank">{allr}</a></div>
<p class="note" style="margin-top:14px">{thanks}</p></div></section>
<section class="alt"><div class="wrap"><h2>{follow}</h2>{social_list(lang)}</div></section>"""
    page(path, title, desc, h, lead, "/reviews/", inner, crumbs_name=crumbs, lang=lang)

def access(lang):
    if lang == "en":
        title, desc, h, lead, crumbs = "Accessibility | New England Collision", "Accessibility information for the New England Collision website.", "Accessibility", "Call us and we will help.", "Accessibility"
        p1 = f'We want everyone to be able to use this site. If something is hard to read or use, please call the shop at <a href="{TEL}">{PHONE}</a> and we will help you by phone.'
        p2 = "This site works without JavaScript, supports keyboard navigation, and every phone number and button can be tapped. A Spanish version of each page is one tap away, using EN and ES in the header."
    else:
        title, desc, h, lead, crumbs = "Accesibilidad | New England Collision", "Informacion de accesibilidad del sitio de New England Collision.", "Accesibilidad", "Llamenos y le ayudamos.", "Accesibilidad"
        p1 = f'Queremos que todos puedan usar este sitio. Si algo es dificil de leer o de usar, llame al taller al <a href="{TEL}">{PHONE}</a> y le ayudamos por telefono.'
        p2 = "Este sitio funciona sin JavaScript, permite la navegacion con teclado, y cada numero de telefono y boton se puede pulsar. La version en ingles o en espanol esta a un toque, con EN y ES en la cabecera."
    path = "/accessibility/" if lang=="en" else "/es/accessibility/"
    inner = f'<section><div class="wrap"><p>{p1}</p><p>{p2}</p></div></section>'
    page(path, title, desc, h, lead, "", inner, crumbs_name=crumbs, lang=lang)

def notfound():
    rows = [
        ("en", "/404.html", "Page not found | New England Collision", "Let us get you to the right place.", "This page is not here. Call us, or go back home. We are happy to help.", "/", "Home"),
        ("es", "/es/404.html", "Pagina no encontrada | New England Collision", "Vamos a llevarle al lugar correcto.", "Esta pagina no esta aqui. Llamenos, o vuelva al inicio. Con gusto le ayudamos.", "/es/", "Inicio"),
    ]
    for lang, path, title, h, lead, home, home_l in rows:
        body = pagehead(h, lead, [(UI[lang]["crumbs_home"], home), ("404", path)]) + f'<section><div class="wrap"><div class="btns"><a class="btn btn-red" href="{home}">{home_l}</a>{call_btn(lang, "btn btn-out")}</div></div></section>'
        dest = OUT / "404.html" if lang=="en" else OUT / "es" / "404.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(layout(path, title, lead, body, "", None, True, lang=lang), encoding="utf-8")

def attorneys(lang):
    """Unlisted. noindex,nofollow. Not in nav, footer, home, partners, sitemap, or schema.
    High-level only. Anyone with the link can still read it. No process or playbook."""
    if lang == "en":
        title, desc = "For attorneys | New England Collision", "We work with accident attorneys. Call the shop at (203) 389-6400."
        h, lead = "We work with accident attorneys.", "Call the shop. That is the path."
        p = "If you are an attorney and a client needs their car repaired, call New England Collision. Tell us you are an attorney, and we will take it from there."
        more, crumbs, og, path = "Your client chooses the shop. We keep the conversation simple, and we talk only with the people who should be in it.", "For attorneys", "For attorneys | New England Collision", "/attorneys/"
        ph, ad, ho = "Phone", "Address", "Hours"
    else:
        title, desc = "Para abogados | New England Collision", "Trabajamos con abogados de accidentes. Llame al taller al (203) 389-6400."
        h, lead = "Trabajamos con abogados de accidentes.", "Llame al taller. Ese es el camino."
        p = "Si usted es abogado y un cliente necesita reparar su auto, llame a New England Collision. Diganos que es abogado, y nosotros nos encargamos."
        more, crumbs, og, path = "Su cliente elige el taller. Mantenemos la conversacion sencilla, y hablamos solo con las personas que deben estar en ella.", "Para abogados", "Para abogados | New England Collision", "/es/attorneys/"
        ph, ad, ho = "Telefono", "Direccion", "Horario"
    inner = f"""
<section><div class="wrap"><div class="help"><p>{p}</p></div>
<p>{more}</p>
<dl class="visit"><dt>{ph}</dt><dd><a href="{TEL}">{PHONE}</a></dd>
<dt>{ad}</dt><dd>{ADDR}</dd>
<dt>{ho}</dt><dd>{UI[lang]["hours"]}</dd></dl>
<div class="btns">{call_btn(lang, "btn btn-red")}</div>
</div></section>"""
    page(path, title, desc, h, lead, "", inner, noindex=True, crumbs_name=crumbs, lang=lang, unlisted=True, og_title=og)



EXTRA_PAIRS = [
    ("Aqu\u00ed esta que hacer", "Esto es lo que debe hacer"),
    ("que hacer", "qu\u00e9 hacer"), ("Que hacer", "Qu\u00e9 hacer"),
    ("esta a un toque", "est\u00e1 a un toque"), ("que esta en camino", "que est\u00e1 en camino"),
    ("esta conectado", "est\u00e1 conectado"), ("no esta", "no est\u00e1"), ("No esta", "No est\u00e1"),
    ("asi que", "as\u00ed que"), ("Por que", "Por qu\u00e9"), ("por que", "por qu\u00e9"),
    ("a donde ir", "ad\u00f3nde ir"), ("Donde", "D\u00f3nde"),
    ("o que tipo", "o qu\u00e9 tipo"), ("que tiene", "qu\u00e9 tiene"), ("Que tiene", "Qu\u00e9 tiene"),
    ("Cuanto tardara", "Cu\u00e1nto tardar\u00e1"), ("se reparara", "se reparar\u00e1"),
    ("Cual", "Cu\u00e1l"), ("cual", "cu\u00e1l"),
    ("Si.", "S\u00ed."),
    ("mas", "m\u00e1s"), ("Mas", "M\u00e1s"), ("auto", "carro"), ("autos", "carros"), ("Auto", "Carro"), ("dia", "d\u00eda"), ("hacia antes", "hac\u00eda antes"),
    ("pequeno", "peque\u00f1o"), ("perdida", "p\u00e9rdida"), ("Perdida", "P\u00e9rdida"),
    ("boton", "bot\u00f3n"), ("version", "versi\u00f3n"), ("Version", "Versi\u00f3n"),
    ("terminos", "t\u00e9rminos"), ("Terminos", "T\u00e9rminos"), ("grua", "gr\u00faa"), ("gruas", "gr\u00faas"),
    ("Grua", "Gr\u00faa"), ("accion", "acci\u00f3n"), ("oir", "o\u00edr"),
    ("aun no", "a\u00fan no"), ("Aun no", "A\u00fan no"), ("asi", "as\u00ed"),
    ("Reparaciones", "Reparaciones"),
    ("Respire. Aqu\u00ed", "Respire. Aqu\u00ed"),
    ("Cuando abren", "cu\u00e1ndo abren"),
    ("mayoria", "mayor\u00eda"), ("demas", "dem\u00e1s"), ("estan", "est\u00e1n"), ("esta lastimado", "est\u00e1 lastimado"),
    ("trafico", "tr\u00e1fico"), ("telefonos", "tel\u00e9fonos"), ("policia", "polic\u00eda"),
    ("envia fotos", "env\u00eda fotos"), ("no envia", "no env\u00eda"), ("envielo", "env\u00edelo"),
    ("cuentenos que paso", "cu\u00e9ntenos qu\u00e9 pas\u00f3"), ("esta en el taller", "est\u00e1 en el taller"),
    ("Le acompanamos", "Le acompa\u00f1amos"), ("reputacion", "reputaci\u00f3n"), ("en linea", "en l\u00ednea"),
    ("Nosotros si.", "Nosotros s\u00ed."), ("mantendran", "mantendr\u00e1n"), ("parrafo", "p\u00e1rrafo"),
    ("esta en ingl\u00e9s", "est\u00e1 en ingl\u00e9s"), ("quien es y que necesita", "qui\u00e9n es y qu\u00e9 necesita"),
    ("Para quien es", "Para qui\u00e9n es"), ("que necesita", "qu\u00e9 necesita"), ("para quien trabajamos", "para qui\u00e9n trabajamos"),
    ("Esta remolcando", "Est\u00e1 remolcando"), ("faciles", "f\u00e1ciles"), ("resulto", "result\u00f3"), ("pidalo", "p\u00eddalo"),
    ("especifico", "espec\u00edfico"), ("como es una", "c\u00f3mo es una"), ("Como le ayudamos", "C\u00f3mo le ayudamos"),
    ("como le ayudamos", "c\u00f3mo le ayudamos"), ("como comunicarse", "c\u00f3mo comunicarse"), ("como lo mantendr\u00e1n", "c\u00f3mo lo mantendr\u00e1n"),
    ("que paso", "qu\u00e9 pas\u00f3"), ("Como", "C\u00f3mo"), ("p.m..", "p.m."),
]
QSTART = ("Se comunican|Qu\u00e9|Puedo|Pueden|Cu\u00e1nto|Cu\u00e1l|Prefiere|Vino|No est\u00e1|Hablan|Reparan|Est\u00e1 remolcando|Le dijeron|Necesita|Tiene|Tienen|Trabaja")
def add_inverted_q(t):
    """Add the opening inverted question mark to Spanish questions that lack one (text nodes, meta, JSON-LD)."""
    def fix(m):
        return m.group(1) + "\u00bf" + m.group(2) + "?"
    t = re.sub(r'((?:^|[>"\u201c]|[.!] ))((?:' + QSTART + r')[^<>"?.!\u00bf]*)\?', fix, t)
    return t

def fix_typography():
    """Restore Spanish accents and star glyphs in built HTML. Do not invent new claims."""
    stars = "\u2605\u2605\u2605\u2605\u2605"
    # Phrase-level replacements only. Longer phrases first.
    pairs = [
        ("Se habla espanol", "Se habla espa\u00f1ol"),
        ("se habla espanol", "se habla espa\u00f1ol"),
        ("Resenenos en Google", "Res\u00e9\u00f1enos en Google"),
        ("Dejenos una resena", "D\u00e9jenos una rese\u00f1a"),
        ("dejenos una resena", "d\u00e9jenos una rese\u00f1a"),
        ("Leer mas resenas", "Leer m\u00e1s rese\u00f1as"),
        ("resenas", "rese\u00f1as"),
        ("Resenas", "Rese\u00f1as"),
        ("resena", "rese\u00f1a"),
        ("Resena", "Rese\u00f1a"),
        ("Visitenos", "Vis\u00edtenos"),
        ("visitenos", "vis\u00edtenos"),
        ("Siganos", "S\u00edganos"),
        ("siganos", "s\u00edganos"),
        ("Como llegar", "C\u00f3mo llegar"),
        ("Hojalateria", "Hojalater\u00eda"),
        ("hojalateria", "hojalater\u00eda"),
        ("conserjeria", "conserjer\u00eda"),
        ("Conserjeria", "Conserjer\u00eda"),
        ("reparacion", "reparaci\u00f3n"),
        ("Reparacion", "Reparaci\u00f3n"),
        ("Relajese", "Rel\u00e1jese"),
        ("relajese", "rel\u00e1jese"),
        ("El dueno", "El due\u00f1o"),
        ("el dueno", "el due\u00f1o"),
        ("compania", "compa\u00f1\u00eda"),
        ("Compania", "Compa\u00f1\u00eda"),
        ("companias", "compa\u00f1\u00edas"),
        ("Esta en el lugar", "Est\u00e1 en el lugar"),
        ("Esta en buenas", "Est\u00e1 en buenas"),
        ("pagina", "p\u00e1gina"),
        ("Pagina", "P\u00e1gina"),
        ("informacion", "informaci\u00f3n"),
        ("Informacion", "Informaci\u00f3n"),
        ("telefono", "tel\u00e9fono"),
        ("Telefono", "Tel\u00e9fono"),
        ("Direccion", "Direcci\u00f3n"),
        ("direccion", "direcci\u00f3n"),
        ("poliza", "p\u00f3liza"),
        ("Poliza", "P\u00f3liza"),
        ("dano", "da\u00f1o"),
        ("Dano", "Da\u00f1o"),
        ("danos", "da\u00f1os"),
        ("vehiculos", "veh\u00edculos"),
        ("Vehiculos", "Veh\u00edculos"),
        ("vehiculo", "veh\u00edculo"),
        ("Vehiculo", "Veh\u00edculo"),
        ("conversacion", "conversaci\u00f3n"),
        ("numero", "n\u00famero"),
        ("Numero", "N\u00famero"),
        ("accion", "acci\u00f3n"),
        ("interes", "inter\u00e9s"),
        ("Interes", "Inter\u00e9s"),
        ("Aqui", "Aqu\u00ed"),
        ("aqui", "aqu\u00ed"),
        ("Asi le", "As\u00ed le"),
        ("asi le", "as\u00ed le"),
        ("Aun asi", "Aun as\u00ed"),
        ("aun asi", "aun as\u00ed"),
        ("despues", "despu\u00e9s"),
        ("Despues", "Despu\u00e9s"),
        ("rapido", "r\u00e1pido"),
        ("facil", "f\u00e1cil"),
        ("Facil", "F\u00e1cil"),

        ("tambien", "tambi\u00e9n"),
        ("autentica", "aut\u00e9ntica"),
        ("ingles", "ingl\u00e9s"),
        ("Ingles", "Ingl\u00e9s"),
        ("espanol", "espa\u00f1ol"),
        ("Espanol", "Espa\u00f1ol"),
        ("identificacion", "identificaci\u00f3n"),
        ("igualacion", "igualaci\u00f3n"),
        ("Igualacion", "Igualaci\u00f3n"),
        ("medicion", "medici\u00f3n"),
        ("Medicion", "Medici\u00f3n"),
        ("rayon", "ray\u00f3n"),
        ("aplicacion", "aplicaci\u00f3n"),
        ("camara", "c\u00e1mara"),
        ("asesoria", "asesor\u00eda"),
        ("traduccion", "traducci\u00f3n"),
        ("seccion", "secci\u00f3n"),
        ("navegacion", "navegaci\u00f3n"),
        ("cabecera", "cabecera"),
        ("dificil", "dif\u00edcil"),
        ("este listo", "est\u00e9 listo"),
        ("Diganos", "D\u00edganos"),
        ("diganos", "d\u00edganos"),
        ("Cuentenos", "Cu\u00e9ntenos"),
        ("cuentenos", "cu\u00e9ntenos"),
        ("Envienos", "Env\u00edenos"),
        ("Llamenos", "Ll\u00e1menos"),
        ("llamenos", "ll\u00e1menos"),
        ("Envie", "Env\u00ede"),
        ("envie", "env\u00ede"),
        ("Que", "Qu\u00e9"),  # careful - may over-replace "que" mid sentence if I do lowercase blindly
    ]
    # Do not globally replace standalone "que " / "mas " in English pages.
    for f in OUT.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        t = t.replace("*****", stars)
        is_es = "/es/" in str(f) or f.name == "index.html" and "es" in f.parts
        # Always fix the official Spanish line on every page.
        t = t.replace("Se habla espanol", "Se habla espa\u00f1ol")
        if "es" in f.relative_to(OUT).parts or str(f).endswith("/es/index.html") or f.as_posix().endswith("/site/es/index.html"):
            for a,b in pairs + EXTRA_PAIRS:
                t = re.sub(r"(?<![\w/-])" + re.escape(a) + r"(?![\w\u00e1\u00e9\u00ed\u00f3\u00fa\u00f1/-])", b, t)
            t = add_inverted_q(t)
        f.write_text(t, encoding="utf-8")

def build():
    for f in list(OUT.rglob("index.html")) + list(OUT.rglob("404.html")):
        f.unlink()
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copy(SRC / "site.css", OUT / "assets" / "site.css")
    for img in (SRC / "assets").glob("*.webp"):
        shutil.copy(img, OUT / "assets" / img.name)
    font_src = SRC / "assets" / "fonts"
    font_dst = OUT / "assets" / "fonts"
    font_dst.mkdir(parents=True, exist_ok=True)
    if font_src.exists():
        for f in font_src.glob("*"):
            shutil.copy(f, font_dst / f.name)
    global PAGES
    PAGES = []
    for lang in ("en", "es"):
        home(lang); drivers(lang); partners(lang); autobody(lang); services(lang)
        concierge(lang); rights(lang); intake(lang); contact(lang); reviews_page(lang)
        access(lang); moto(lang); faq_page(lang); total_loss_page(lang); attorneys(lang)
    notfound()
    fix_typography()
    today = datetime.date(2026, 12, 2).isoformat()
    def alt(p):
        return (f'<xhtml:link rel="alternate" hreflang="en" href="{DOMAIN}{en_path(p)}"/>'
                f'<xhtml:link rel="alternate" hreflang="es" href="{DOMAIN}{es_path(p)}"/>')
    urls = "".join(
        f"<url><loc>{DOMAIN}{p}</loc><lastmod>{today}</lastmod>{alt(p)}</url>"
        for p, ni, listed in PAGES if listed and not ni and "accessibility" not in p
    )
    write_llms()
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>",
        encoding="utf-8")
    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: " + DOMAIN + "/sitemap.xml\n",
        encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    listed = sum(1 for _, ni, li in PAGES if li)
    unlisted = sum(1 for _, _, li in PAGES if not li)
    print("built", len(PAGES), "pages;", listed, "listed;", unlisted, "unlisted")

if __name__ == "__main__":
    build()
