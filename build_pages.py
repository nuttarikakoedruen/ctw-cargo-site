#!/usr/bin/env python3
"""Static page generator for CTW CARGO.
Assembles the shared shell (topbar/header/footer/modals) + per-page <main>.
Run:  python3 build_pages.py
"""
import os, pathlib

OUT = pathlib.Path(__file__).parent

def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="stylesheet" href="css/style.css" />
</head>
<body>"""

def topbar():
    return """
  <div class="topbar">
    <div class="container topbar__inner">
      <span class="topbar__label">Leader in freight forwarding services from China to Thailand</span>
      <div class="topbar__right">
        <div class="topbar__social" aria-label="Social media">
          <a href="#" data-modal-open="modal-line" class="social--line" aria-label="Line">L</a>
          <a href="#" class="social--wa" aria-label="WhatsApp">W</a>
          <a href="#" class="social--fb" aria-label="Facebook">f</a>
        </div>
        <div class="topbar__auth"><a href="#">Log in</a><span aria-hidden="true">|</span><a href="#">Register</a></div>
        <nav class="lang" aria-label="Language"><a href="#" class="is-active">EN</a><a href="#">TH</a><a href="#">CN</a></nav>
      </div>
    </div>
  </div>"""

def header():
    return """
  <header class="site-header">
    <div class="container site-header__inner">
      <a class="brand" href="index.html"><span class="brand__logo">CTW</span><span>CTW&nbsp;CARGO</span></a>
      <button class="nav-toggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="primary-nav"><span></span></button>
      <nav class="main-nav" id="primary-nav" aria-label="Primary">
        <ul class="main-nav__list">
          <li class="main-nav__item"><a class="main-nav__link" href="index.html">Home page</a></li>
          <li class="main-nav__item"><a class="main-nav__link" href="about.html">About us</a></li>
          <li class="main-nav__item has-dropdown">
            <a class="main-nav__link" href="services.html">Our Services <i class="caret"></i></a>
            <div class="dropdown">
              <a href="service-freight-forwarding.html">Freight Forwarding</a>
              <a href="service-customs-broker.html">Customs Broker</a>
              <a href="service-trucking.html">Trucking Service</a>
              <a href="how-to-order.html">How to order</a>
            </div>
          </li>
          <li class="main-nav__item"><a class="main-nav__link" href="gallery.html">Wholesale Market</a></li>
          <li class="main-nav__item"><a class="main-nav__link" href="#news">News / Article</a></li>
          <li class="main-nav__item"><a class="main-nav__link" href="contact.html">Contact Us</a></li>
        </ul>
      </nav>
    </div>
  </header>"""

def footer():
    return """
  <footer class="site-footer">
    <div class="container footer__main">
      <div class="footer__row1">
        <a class="brand" href="index.html"><span class="brand__logo">CTW</span><span>CTW&nbsp;CARGO</span></a>
        <div class="footer__qrs">
          <div class="footer__qr"><div class="img-ph" data-label="Logistics"></div>Logistics</div>
          <div class="footer__qr"><a href="#" data-modal-open="modal-line"><div class="img-ph" data-label="LINE"></div></a>LINE</div>
          <div class="footer__qr"><a href="#" data-modal-open="modal-wechat"><div class="img-ph" data-label="WeChat"></div></a>WeChat</div>
        </div>
        <div class="footer__apps"><span class="app-badge">&#9658; Google Play</span><span class="app-badge">&#63743; App Store</span></div>
      </div>
      <div class="footer__row2">
        <div class="footer__row2-left">
          <nav class="footer__bottom-menu" aria-label="Footer">
            <a href="#">Terms and Conditions</a><a href="how-to-order.html">How to order</a>
            <a href="gallery.html">Chinese Wholesale Markets</a><a href="#">Cost Calculation</a>
            <a href="#">Product Types</a><a href="#">FAQ</a><a href="contact.html">Contact Us</a>
          </nav>
          <div class="footer__social" aria-label="Social media">
            <a href="#" data-modal-open="modal-line" aria-label="Line">L</a>
            <a href="#" aria-label="Facebook">f</a>
            <a href="#" aria-label="Instagram">&#9678;</a>
            <a href="#" aria-label="YouTube">&#9658;</a>
            <a href="#" aria-label="TikTok">&#9834;</a>
          </div>
        </div>
        <div class="footer__row2-right">
          <div>Tell. 02-114-3402</div>
          <div>Monday - Saturday, 8:30 AM - 5:30 PM</div>
        </div>
      </div>
    </div>
    <div class="footer__copybar">&copy; 2021 Copyright, CTW Cargo | All rights reserved.</div>
  </footer>"""

def modals():
    return """
  <div class="modal" id="modal-line" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="modal-line-title">
    <div class="modal__overlay" data-modal-close></div>
    <div class="modal__dialog">
      <button class="modal__close" data-modal-close aria-label="Close">&times;</button>
      <div class="modal__qr"><div class="img-ph" data-label="LINE QR"></div></div>
      <h3 class="modal__title" id="modal-line-title">Scan the QR code to add as a friend on Line</h3>
      <p class="modal__text">Open your Line app and use the in-app QR code reader.</p>
    </div>
  </div>
  <div class="modal" id="modal-wechat" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="modal-wechat-title">
    <div class="modal__overlay" data-modal-close></div>
    <div class="modal__dialog">
      <button class="modal__close" data-modal-close aria-label="Close">&times;</button>
      <div class="modal__qr"><div class="img-ph" data-label="WeChat QR"></div></div>
      <h3 class="modal__title" id="modal-wechat-title">Scan the QR code to add as a friend on WeChat</h3>
      <p class="modal__text">Open your WeChat app and use the in-app QR code reader.</p>
    </div>
  </div>
  <div class="floating">
    <button data-modal-open="modal-line" aria-label="Chat on Line">L</button>
    <button class="to-top" aria-label="Back to top">&uarr;</button>
  </div>
  <script src="js/script.js"></script>
</body>
</html>"""

def page_hero(title, crumbs, tabs_html=""):
    """Standard interior page hero with breadcrumb."""
    crumb_items = "".join(
        f'<li><a href="{href}">{label}</a></li>' if href else f'<li><span aria-current="page">{label}</span></li>'
        for label, href in crumbs
    )
    return f"""
    <section class="hero hero--page">
      <div class="hero__media"><div class="img-ph" data-label="{title}"></div></div>
      <div class="container hero__inner">
        <nav aria-label="Breadcrumb"><ul class="breadcrumb breadcrumb--on-dark">{crumb_items}</ul></nav>
        <h1 class="hero__title">{title}</h1>
        {tabs_html}
      </div>
    </section>"""

def write(name, title, desc, main_html):
    html = head(title, desc) + topbar() + header() + "\n  <main>" + main_html + "\n  </main>" + footer() + modals()
    (OUT / name).write_text(html, encoding="utf-8")
    print("wrote", name)

# --------------------------------------------------------------------------
# PAGE CONTENT
# --------------------------------------------------------------------------

CTA = """
    <section class="section">
      <div class="container">
        <div class="cta">
          <h2 class="cta__title">Ready to ship from China to Thailand?</h2>
          <p class="cta__text">Talk to our logistics specialists today and get a tailored quotation for your cargo.</p>
          <div class="cta__actions">
            <a href="contact.html" class="btn btn--accent btn--lg">Contact Us</a>
            <a href="how-to-order.html" class="btn btn--ghost btn--lg">How to order</a>
          </div>
        </div>
      </div>
    </section>"""

# ---- ABOUT (no dedicated Figma design supplied) ----
about_main = page_hero("About Us", [("Home","index.html"),("About Us",None)]) + """
    <!-- TODO: No dedicated "About us" frame was provided in the 11 Figma nodes.
         This page is assembled from the shared design system + known brand copy.
         Replace with real About content / imagery when the design is available. -->
    <section class="section">
      <div class="container">
        <div class="media-row">
          <div class="media-row__media"><div class="img-ph" data-label="About CTW Cargo"></div></div>
          <div>
            <span class="eyebrow">Who we are</span>
            <h2 class="section__title" style="text-align:left">A leader in comprehensive shipping services from China to Thailand</h2>
            <p>CTW CARGO provides premium, end-to-end shipping services from China to Thailand, managed by experienced executives and a professional team experienced in China–Thailand logistics.</p>
            <p>From freight forwarding and customs clearance to nationwide trucking, we handle every step so your cargo moves efficiently, safely, and on schedule.</p>
            <a href="services.html" class="btn btn--primary">Explore our services</a>
          </div>
        </div>
      </div>
    </section>
    <section class="section section--primary">
      <div class="container">
        <div class="stats">
          <div><div class="stat__num">10+</div><div class="stat__label">Years of experience <!-- TODO: confirm figure --></div></div>
          <div><div class="stat__num">4–18</div><div class="stat__label">Days transit (EK / SEA)</div></div>
          <div><div class="stat__num">24/7</div><div class="stat__label">Shipment tracking</div></div>
          <div><div class="stat__num">100%</div><div class="stat__label">Customs compliance</div></div>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Why choose us</h2></div>
        <div class="grid grid-3">
          <div class="feature"><div class="feature__icon">🚛</div><h3 class="feature__title">Expert in transportation</h3><p class="card__text">Specialists in China–Thailand routes by road and sea.</p></div>
          <div class="feature"><div class="feature__icon">⏱️</div><h3 class="feature__title">Fast and on time</h3><p class="card__text">Reliable schedules with proactive status updates.</p></div>
          <div class="feature"><div class="feature__icon">🔒</div><h3 class="feature__title">Safe and secure</h3><p class="card__text">Careful handling and full documentation at every stage.</p></div>
        </div>
      </div>
    </section>""" + CTA

# ---- SERVICES OVERVIEW ----
services_main = page_hero("Our Services", [("Home","index.html"),("Our Services",None)]) + """
    <section class="section">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title">Logistics Services</h2>
          <p class="section__subtitle">End-to-end logistics solutions from origin to destination.</p>
        </div>
        <div class="grid grid-3">
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Freight Forwarding"></div></div>
            <div class="card__body"><h3 class="card__title">Freight Forwarding</h3>
            <p class="card__text">Comprehensive freight forwarding by sea or air, including transportation planning, documentation, and customs procedures.</p>
            <div class="card__footer"><a href="service-freight-forwarding.html" class="btn btn--outline btn--sm">Read more</a></div></div></article>
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Customs Broker"></div></div>
            <div class="card__body"><h3 class="card__title">Customs Broker</h3>
            <p class="card__text">Complete customs clearance for import and export, handled by experienced customs specialists.</p>
            <div class="card__footer"><a href="service-customs-broker.html" class="btn btn--outline btn--sm">Read more</a></div></div></article>
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Trucking"></div></div>
            <div class="card__body"><h3 class="card__title">Trucking Service</h3>
            <p class="card__text">Professional trucking and container haulage nationwide with real-time tracking.</p>
            <div class="card__footer"><a href="service-trucking.html" class="btn btn--outline btn--sm">Read more</a></div></div></article>
        </div>
      </div>
    </section>
    <section class="section section--tint">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Additional services</h2></div>
        <div class="grid grid-2">
          <article class="card"><div class="card__body"><h3 class="card__title">Negotiating with suppliers in China</h3><p class="card__text">Assistance negotiating lower product costs in the Guangzhou, Yiwu, and Foshan wholesale markets, plus ordering services.</p></div></article>
          <article class="card"><div class="card__body"><h3 class="card__title">Ordering from Chinese websites</h3><p class="card__text">Order from Taobao, 1688, and Tmall. Easy ordering and fast delivery directly to your hands.</p></div></article>
          <article class="card"><div class="card__body"><h3 class="card__title">Guided wholesale market tours (Go to China)</h3><p class="card__text">Select products in person in Guangzhou, Yiwu, and Foshan, with hotel booking and airport transfer.</p></div></article>
          <article class="card"><div class="card__body"><h3 class="card__title">Product payment deposit service</h3><p class="card__text">Make payments directly to Chinese suppliers without intermediaries.</p></div></article>
        </div>
      </div>
    </section>""" + CTA

# ---- SERVICE: FREIGHT FORWARDING (rich content from node 1403-3302) ----
incoterms_rows = [
    ("1. EXW (Ex Works)","Makes the goods available at the factory.","Is responsible for all subsequent procedures.","Buyer bears the highest level of risk."),
    ("2. FCA (Free Carrier)","Delivers the goods to the carrier.","Assumes responsibility thereafter.","Applicable to all modes of transport."),
    ("3. FAS (Free Alongside Ship)","Places the goods alongside the vessel.","Assumes responsibility thereafter.","—"),
    ("4. FOB (Free On Board)","Responsible until the goods are loaded on board the vessel.","Assumes responsibility thereafter.","Widely used in international exports."),
    ("5. CPT (Carriage Paid To)","Pays transportation costs to the destination.","Assumes risk once goods are handed to the carrier.","Seller pays freight, but risk is borne by the buyer."),
    ("6. CIP (Carriage and Insurance Paid To)","Pays transportation and insurance costs.","Assumes risk after delivery to the carrier.","Similar to CPT, but includes insurance coverage."),
    ("7. CFR (Cost and Freight)","Pays sea freight to the destination port.","Assumes risk once goods are loaded on board.","—"),
    ("8. CIF (Cost, Insurance and Freight)","Pays freight and insurance costs.","Handles responsibilities at the destination.","Commonly used in import business."),
    ("9. DAP (Delivered at Place)","Delivers the goods to the named destination.","Pays import duties and taxes.","Widely used in e-commerce transactions."),
]
incoterms_html = "".join(
    f"<tr><td><strong>{t}</strong></td><td>{s}</td><td>{b}</td><td>{n}</td></tr>" for (t,s,b,n) in incoterms_rows
)

freight_main = page_hero("Freight Forwarding", [("Home","index.html"),("Our Services","services.html"),("Freight Forwarding",None)]) + f"""
    <section class="section">
      <div class="container">
        <div class="media-row">
          <div class="media-row__media"><div class="img-ph" data-label="Freight Forwarding"></div></div>
          <div>
            <span class="eyebrow">International Freight Forwarding Services Provider</span>
            <h2 class="section__title" style="text-align:left">End-to-end freight forwarding, worldwide</h2>
            <p>We are a professional freight forwarding service provider, managing your cargo transportation from origin to destination worldwide. Whether by sea freight, air freight, or cross-border transportation, we provide end-to-end logistics solutions, including comprehensive documentation handling and customs clearance services, ensuring your shipments are delivered efficiently, safely, and on time.</p>
            <ul class="checklist">
              <li>Reduce the complexity of transportation management</li>
              <li>Save time and operational costs</li>
              <li>Minimize documentation and regulatory risks</li>
              <li>Supported by logistics experts at every stage</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--tint">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title">International Commercial Terms (Incoterms)</h2>
          <p class="section__subtitle">Responsibilities of seller and buyer under each Incoterm.</p>
        </div>
        <div class="table-wrap">
          <table class="table">
            <thead><tr><th>Incoterm</th><th>Seller</th><th>Buyer</th><th>Note</th></tr></thead>
            <tbody>{incoterms_html}</tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Services</h2>
          <p class="section__subtitle">Transportation route and mode planning (Sea / Air / Truck). We analyze and select the most suitable routes and transportation modes to ensure your cargo reaches its destination quickly, cost-effectively, and safely.</p>
        </div>
        <div class="grid grid-2">
          <article class="card"><div class="card__body">
            <h3 class="card__title">Sea Freight</h3>
            <ul class="checklist">
              <li>Suitable for large-volume cargo (Container / Bulk Cargo).</li>
              <li>Low cost per unit.</li>
              <li>Connected to global trade routes.</li>
            </ul>
            <p class="card__text"><strong>Major Ports in Thailand:</strong> Laem Chabang (principal deep-sea port), Bangkok Port / Khlong Toei (THBKK / PAT), and Map Ta Phut (THMAT).</p>
          </div></article>
          <article class="card"><div class="card__body">
            <h3 class="card__title">Air Freight</h3>
            <ul class="checklist">
              <li>Fastest transit time.</li>
              <li>Global route coverage.</li>
              <li>Ideal for high-value and urgent cargo.</li>
              <li>High security with reduced risk of loss.</li>
              <li>Real-time shipment tracking available.</li>
            </ul>
            <p class="card__text"><strong>Major Airports in Thailand:</strong> Suvarnabhumi Airport and Don Mueang Airport.</p>
          </div></article>
          <article class="card"><div class="card__body">
            <h3 class="card__title">Cargo Space Booking</h3>
            <p class="card__text">Reservation services for cargo space with shipping lines, airlines, or road transport providers.</p>
            <ul class="checklist">
              <li>Ensure sufficient cargo space availability.</li>
              <li>Better control over shipping schedules.</li>
              <li>Optimize transportation costs and transit times.</li>
              <li>Reduce the risk of missing vessel or flight schedules.</li>
            </ul>
          </div></article>
          <article class="card"><div class="card__body">
            <h3 class="card__title">Document Preparation &amp; Verification</h3>
            <p class="card__text">Prepare and verify international shipping documents (Invoice, Packing List, B/L, AWB) to ensure accuracy, completeness, and consistency.</p>
            <ul class="checklist">
              <li>Minimize customs clearance issues.</li>
              <li>Reduce shipping delays.</li>
              <li>Enhance business credibility.</li>
              <li>Speed up customs clearance.</li>
            </ul>
          </div></article>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Important Documents Required from Customers</h2></div>
        <div class="grid grid-2">
          <article class="card"><div class="card__body">
            <h3 class="card__title">Import Documents</h3>
            <p class="card__text">Customers should prepare the following documents for import procedures.</p>
            <p class="card__text"><strong>Commercial:</strong> Commercial Invoice, Packing List, Purchase Order (if applicable), Sales Contract (if applicable).</p>
            <p class="card__text"><strong>Shipping:</strong> Bill of Lading (B/L), Air Waybill (AWB), Delivery Order (D/O) (if applicable).</p>
            <p class="card__text"><strong>Licenses &amp; Certificates:</strong> Import License, Certificate of Origin (CO), FTA Certificates (Form E, D, AK, AJ, AI, RCEP, etc.), Phytosanitary Certificate, Health Certificate, MSDS.</p>
            <p class="card__text"><strong>Financial:</strong> Letter of Credit (L/C) (if applicable), Proof of Payment (if applicable).</p>
          </div></article>
          <article class="card"><div class="card__body">
            <h3 class="card__title">Export Documents</h3>
            <p class="card__text">Customers should prepare the following documents for export procedures.</p>
            <p class="card__text"><strong>Commercial:</strong> Commercial Invoice, Packing List, Sales Contract (if applicable).</p>
            <p class="card__text"><strong>Shipping:</strong> Shipping Instruction (SI), Bill of Lading (B/L), Air Waybill (AWB), Booking Confirmation.</p>
            <p class="card__text"><strong>Licenses &amp; Certificates:</strong> Export License, Certificate of Origin (CO), FTA Certificates, Phytosanitary Certificate, Health Certificate, other certificates required by destination countries.</p>
            <p class="card__text"><strong>Financial:</strong> Letter of Credit (L/C) (if applicable).</p>
          </div></article>
        </div>
        <p class="text-center" style="margin-top:24px;color:var(--color-primary);font-weight:700;font-size:var(--fs-title-2)">Accurate Documents, Faster Shipments, Hassle-Free Delivery.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="grid grid-3">
          <article class="card"><div class="card__body"><h3 class="card__title">Coordination with Shipping Lines &amp; Airlines</h3>
            <p class="card__text">We coordinate with all parties involved in cargo transportation, ensuring smooth, timely, and efficient operations.</p>
            <ul class="checklist"><li>Simplify communication with multiple parties.</li><li>Control schedules and minimize delays.</li><li>Continuous shipment status updates.</li></ul></div></article>
          <article class="card"><div class="card__body"><h3 class="card__title">Shipment Tracking</h3>
            <p class="card__text">Monitor the movement of your shipments throughout the entire transportation process, from origin pickup to final delivery.</p>
            <ul class="checklist"><li>Improve inventory management and delivery planning.</li><li>Reduce communication errors.</li><li>Enhance your business credibility.</li></ul></div></article>
          <article class="card"><div class="card__body"><h3 class="card__title">Customs Clearance</h3>
            <p class="card__text">Comprehensive customs clearance with experienced import and export specialists who simplify documentation and minimize risk.</p>
            <ul class="checklist"><li>HS Code &amp; tariff classification.</li><li>Import duty &amp; cost assessment.</li><li>FTA tax benefits consultation.</li></ul></div></article>
        </div>
      </div>
    </section>""" + CTA

# ---- SERVICE: CUSTOMS BROKER (node 1403-3745) ----
customs_main = page_hero("Customs Broker", [("Home","index.html"),("Our Services","services.html"),("Customs Broker",None)]) + """
    <section class="section">
      <div class="container">
        <div class="media-row">
          <div class="media-row__media"><div class="img-ph" data-label="Customs Broker"></div></div>
          <div>
            <span class="eyebrow">Customs Clearance Services</span>
            <h2 class="section__title" style="text-align:left">Comprehensive customs clearance, import &amp; export</h2>
            <p>We provide comprehensive customs clearance services for both import and export shipments. Our customs clearance professionals and documentation specialists facilitate customs procedures, simplify documentation, minimize risks caused by errors, and ensure your cargo is cleared efficiently, accurately, and in full compliance with all applicable customs regulations and legal requirements.</p>
          </div>
        </div>
      </div>
    </section>
    <section class="section section--tint">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Customs Clearance Services</h2></div>
        <div class="grid grid-4">
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Import Clearance"></div></div><div class="card__body"><h3 class="card__title">Import &amp; Export Clearance</h3><p class="card__text">Review of import &amp; export clearance documents.</p></div></article>
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Customs &amp; Duty"></div></div><div class="card__body"><h3 class="card__title">Customs &amp; Duty Audit</h3><p class="card__text">Customs and duty audit consulting.</p></div></article>
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Import / Export"></div></div><div class="card__body"><h3 class="card__title">Import / Export Analysis</h3><p class="card__text">Import &amp; export analysis and advisory.</p></div></article>
          <article class="card"><div class="card__media"><div class="img-ph" data-label="Tax Benefits"></div></div><div class="card__body"><h3 class="card__title">Tax Benefits</h3><p class="card__text">Assessment of customs tax benefits.</p></div></article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="media-row media-row--rev">
          <div class="media-row__media"><div class="img-ph" data-label="Benefits"></div></div>
          <div>
            <h2 class="section__title" style="text-align:left">Benefits</h2>
            <ul class="checklist">
              <li>Minimize customs clearance delays.</li>
              <li>Reduce legal risks and penalties.</li>
              <li>Ensure accurate and complete undertakings.</li>
              <li>Speed up cargo release and delivery.</li>
            </ul>
            <a href="contact.html" class="btn btn--primary" style="margin-top:8px">Talk to a customs specialist</a>
          </div>
        </div>
      </div>
    </section>""" + CTA

# ---- SERVICE: TRUCKING (node 1403-3860) ----
trucks = [
    ("Pickup Truck","Suitable for small parcels and light cargo, ideal for last-mile delivery within the city."),
    ("6-Wheel Truck","For medium loads, flexible access to most delivery destinations."),
    ("10-Wheel Truck","For heavier cargo and longer distances across the country."),
    ("Trailer / Container Truck","For full-container loads and oversized or heavy industrial cargo."),
    ("Refrigerated Truck","Temperature-controlled transport for perishable and sensitive goods."),
]
truck_cards = "".join(
    f"""<div class="media-row" style="margin-bottom:24px">
          <div class="media-row__media"><div class="img-ph" data-label="{name}"></div></div>
          <div><h3 class="card__title">{name}</h3><p>{desc}</p></div>
        </div>""" for (name,desc) in trucks
)
trucking_main = page_hero("Trucking Service", [("Home","index.html"),("Our Services","services.html"),("Trucking Service",None)]) + f"""
    <section class="section">
      <div class="container">
        <div class="media-row">
          <div class="media-row__media"><div class="img-ph" data-label="Trucking Service"></div></div>
          <div>
            <span class="eyebrow">Domestic Logistics Haulage Provider</span>
            <h2 class="section__title" style="text-align:left">Professional trucking &amp; container haulage nationwide</h2>
            <p>We provide professional trucking and container haulage services covering destinations nationwide. Our services are fast, reliable, and secure, supporting the transportation of all types of cargo. With real-time tracking systems, customers can monitor shipment status throughout the delivery process.</p>
            <ul class="checklist">
              <li>Accurate transit-time estimates.</li>
              <li>Nationwide coverage with flexible scheduling.</li>
              <li>Real-time shipment tracking.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
    <section class="section section--tint">
      <div class="container">
        <div class="section__head"><h2 class="section__title">Vehicle Types Available</h2>
          <p class="section__subtitle">Choose the right vehicle for your cargo size and route.</p></div>
        {truck_cards}
      </div>
    </section>""" + CTA

# ---- HOW TO ORDER (node 1403-4204) ----
how_tabs = """<div class="hero-tabs" data-tabs data-tabs-scope="#how-panels" role="tablist">
          <button data-tab="ctw" class="is-active" role="tab" aria-selected="true">How to order CTW CARGO</button>
          <button data-tab="logistics" role="tab" aria-selected="false">How to order Logistics Service</button>
        </div>"""
how_steps_ctw = [
    ("Register &amp; receive your customer code","Sign up with CTW CARGO to receive your unique customer code used to mark and track every shipment."),
    ("Create a shipping mark","Mark your goods with your customer code so the China warehouse can identify your parcels on arrival."),
    ("Order &amp; ship to the China warehouse","Place your order with the supplier and ship goods to our Guangzhou warehouse."),
    ("Goods arrive at the China warehouse","We check in your parcels and update the status in your account."),
    ("Transport from China to Thailand","Your cargo is shipped by EK road (4–6 days) or SEA freight (12–18 days)."),
    ("Goods arrive at the Thailand warehouse","We notify you and prepare your shipment for the final delivery step."),
    ("Last-mile delivery &amp; sign-off","Receive your goods at your address and confirm receipt."),
]
def steps_html(steps):
    return "".join(
        f"""<div class="step"><div class="step__num">{i}</div><div><h3 class="step__title">{t}</h3><p class="card__text">{d}</p></div></div>"""
        for i,(t,d) in enumerate(steps,1)
    )
how_main = page_hero("How to order", [("Home","index.html"),("How to order",None)], how_tabs) + f"""
    <section class="section" id="how-panels">
      <div class="container">
        <!-- TODO: The detailed step copy in the Figma "How to order" frame (node 1403-4204)
             is rendered as Thai text inside images and was not exposed as text variables.
             The step structure below mirrors the design's numbered-step layout; verify the
             exact wording against the Figma file. -->
        <div data-tab-panel="ctw" class="tab-panel is-active">
          <div class="grid" style="gap:18px">{steps_html(how_steps_ctw)}</div>
        </div>
        <div data-tab-panel="logistics" class="tab-panel">
          <div class="grid" style="gap:18px">{steps_html([
            ("Request a quotation","Contact our logistics team with your cargo details, origin, and destination."),
            ("Confirm route &amp; mode","We plan the optimal route and mode (sea / air / truck) and confirm the schedule."),
            ("Prepare documents","We prepare and verify shipping documents (Invoice, Packing List, B/L, AWB)."),
            ("Booking &amp; customs","We book cargo space and handle customs clearance at origin and destination."),
            ("Track your shipment","Monitor your shipment in real time until final delivery."),
          ])}</div>
        </div>
      </div>
    </section>""" + CTA

# ---- GALLERY / WHOLESALE MARKET (node 1403-4275) ----
gallery_main = page_hero("Chinese Wholesale Markets", [("Home","index.html"),("Wholesale Market",None)]) + """
    <section class="section">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title">Guided wholesale market tours in China</h2>
          <p class="section__subtitle">Explore the major sourcing hubs of Guangzhou, Yiwu, and Foshan. Filter the gallery to preview each market.</p>
        </div>
        <!-- Filter tabs -->
        <div class="hero-tabs" data-tabs data-tabs-scope="#gallery-grid" role="tablist" style="background:var(--color-primary-100);margin:0 auto 28px;">
          <button data-tab="all" class="is-active" role="tab" aria-selected="true" style="color:var(--color-primary)">All markets</button>
          <button data-tab="gz" role="tab" aria-selected="false" style="color:var(--color-primary)">Guangzhou</button>
          <button data-tab="yw" role="tab" aria-selected="false" style="color:var(--color-primary)">Yiwu</button>
          <button data-tab="fs" role="tab" aria-selected="false" style="color:var(--color-primary)">Foshan</button>
        </div>
        <div id="gallery-grid">
          <!-- TODO: replace placeholders with exported market photos from Figma (assets blocked here). -->
          <div data-tab-panel="all" class="tab-panel is-active">
            <div class="grid grid-3">
              <div class="card"><div class="card__media"><div class="img-ph" data-label="Guangzhou"></div></div><div class="card__body"><h3 class="card__title">Guangzhou Market</h3><p class="card__text">Apparel, accessories, and general merchandise wholesale.</p></div></div>
              <div class="card"><div class="card__media"><div class="img-ph" data-label="Yiwu"></div></div><div class="card__body"><h3 class="card__title">Yiwu Market</h3><p class="card__text">World's largest small-commodities wholesale market.</p></div></div>
              <div class="card"><div class="card__media"><div class="img-ph" data-label="Foshan"></div></div><div class="card__body"><h3 class="card__title">Foshan Market</h3><p class="card__text">Furniture, lighting, and home-decor sourcing hub.</p></div></div>
            </div>
          </div>
          <div data-tab-panel="gz" class="tab-panel"><div class="grid grid-3">
            <div class="card"><div class="card__media"><div class="img-ph" data-label="Guangzhou"></div></div><div class="card__body"><h3 class="card__title">Guangzhou Market</h3><p class="card__text">Apparel, accessories, and general merchandise wholesale.</p></div></div>
          </div></div>
          <div data-tab-panel="yw" class="tab-panel"><div class="grid grid-3">
            <div class="card"><div class="card__media"><div class="img-ph" data-label="Yiwu"></div></div><div class="card__body"><h3 class="card__title">Yiwu Market</h3><p class="card__text">World's largest small-commodities wholesale market.</p></div></div>
          </div></div>
          <div data-tab-panel="fs" class="tab-panel"><div class="grid grid-3">
            <div class="card"><div class="card__media"><div class="img-ph" data-label="Foshan"></div></div><div class="card__body"><h3 class="card__title">Foshan Market</h3><p class="card__text">Furniture, lighting, and home-decor sourcing hub.</p></div></div>
          </div></div>
        </div>
      </div>
    </section>""" + CTA

# ---- CONTACT (node 1403-4346) ----
contact_tabs = """<div class="hero-tabs" data-tabs data-tabs-scope="#contact-panels" role="tablist">
          <button data-tab="th" class="is-active" role="tab" aria-selected="true">Thailand Office</button>
          <button data-tab="cn" role="tab" aria-selected="false">Office in China</button>
          <button data-tab="work" role="tab" aria-selected="false">Work with us</button>
        </div>"""
contact_main = page_hero("Contact Us", [("Home","index.html"),("Contact Us",None)], contact_tabs) + """
    <section class="section" id="contact-panels">
      <div class="container">
        <!-- Thailand Office -->
        <div data-tab-panel="th" class="tab-panel is-active">
          <div class="media-row" style="align-items:flex-start">
            <div>
              <h2 class="section__title" style="text-align:left">Thailand Office</h2>
              <p>To inquire about our services and create a shipping mark, contact the relevant department below.</p>
              <div class="table-wrap" style="box-shadow:none">
                <table class="table">
                  <tbody>
                    <tr><td><strong>Customer Service Department</strong></td><td>02-114-3402</td></tr>
                    <tr><td><strong>Warehouse Department</strong></td><td>02-114-3088 <!-- TODO: confirm number from Figma --></td></tr>
                    <tr><td><strong>Logistics Customer Services</strong></td><td>099-xxx-xxxx <!-- TODO: confirm number from Figma --></td></tr>
                    <tr><td><strong>Human Resource</strong></td><td>081-379-2701 <!-- TODO: confirm number from Figma --></td></tr>
                  </tbody>
                </table>
              </div>
              <p class="footer__contact" style="margin-top:16px"><strong>Opening hours:</strong> Monday - Saturday, 8:30 AM - 5:30 PM</p>
            </div>
            <!-- Contact form -->
            <div class="card"><div class="card__body" style="padding:32px">
              <h3 class="card__title">Send us a message</h3>
              <form class="form" data-contact-form novalidate>
                <div class="form-row">
                  <div class="field"><label for="c-name">Name <span class="req">*</span></label>
                    <input class="input" id="c-name" name="name" required placeholder="Your name" />
                    <span class="field__error">Please enter your name.</span></div>
                  <div class="field"><label for="c-phone">Phone</label>
                    <input class="input" id="c-phone" name="phone" placeholder="Your phone number" /></div>
                </div>
                <div class="field"><label for="c-email">Email <span class="req">*</span></label>
                  <input class="input" type="email" id="c-email" name="email" required placeholder="you@example.com" />
                  <span class="field__error">Please enter a valid email address.</span></div>
                <div class="field"><label for="c-subject">Subject</label>
                  <select class="select" id="c-subject" name="subject">
                    <option>General enquiry</option><option>Freight Forwarding</option>
                    <option>Customs Broker</option><option>Trucking Service</option><option>Work with us</option>
                  </select></div>
                <div class="field"><label for="c-msg">Message <span class="req">*</span></label>
                  <textarea class="textarea" id="c-msg" name="message" required placeholder="How can we help?"></textarea>
                  <span class="field__error">Please enter a message.</span></div>
                <label class="checkbox"><input type="checkbox" required /> I agree to be contacted regarding my enquiry.</label>
                <button type="submit" class="btn btn--accent btn--lg btn--block">Send message</button>
                <p data-form-note hidden style="color:var(--color-success);font-weight:600;margin:0"></p>
              </form>
            </div></div>
          </div>
          <div class="img-ph" data-label="Map — Thailand Office" style="height:320px;margin-top:40px"></div>
        </div>
        <!-- Office in China -->
        <div data-tab-panel="cn" class="tab-panel">
          <h2 class="section__title" style="text-align:left">Office in China</h2>
          <p>Our China-based team supports sourcing, warehousing in Guangzhou, and outbound transport to Thailand.</p>
          <!-- TODO: China office address & phone numbers were not provided as Figma text variables. -->
          <div class="grid grid-3">
            <div class="card"><div class="card__body"><h3 class="card__title">Guangzhou Warehouse</h3><p class="card__text">TODO: address &amp; contact details.</p></div></div>
            <div class="card"><div class="card__body"><h3 class="card__title">Sourcing Support</h3><p class="card__text">TODO: address &amp; contact details.</p></div></div>
            <div class="card"><div class="card__body"><h3 class="card__title">WeChat</h3><p class="card__text">Add us on WeChat.</p><a class="btn btn--outline btn--sm" href="#" data-modal-open="modal-wechat">Show QR</a></div></div>
          </div>
        </div>
        <!-- Work with us -->
        <div data-tab-panel="work" class="tab-panel">
          <h2 class="section__title" style="text-align:left">Work with us</h2>
          <p>Interested in joining CTW CARGO or partnering with us? Send your details and our HR team will be in touch.</p>
          <!-- TODO: open positions / partner info not provided in Figma variables. -->
          <div class="grid grid-2">
            <div class="card"><div class="card__body"><h3 class="card__title">Careers</h3><p class="card__text">TODO: list open positions.</p><a class="btn btn--primary btn--sm" href="#contact-panels">Apply now</a></div></div>
            <div class="card"><div class="card__body"><h3 class="card__title">Become a partner</h3><p class="card__text">TODO: partnership details.</p><a class="btn btn--outline btn--sm" href="#contact-panels">Get in touch</a></div></div>
          </div>
        </div>
      </div>
    </section>"""

PAGES = [
    ("about.html", "About Us — CTW CARGO", "A leader in comprehensive shipping services from China to Thailand.", about_main),
    ("services.html", "Our Services — CTW CARGO", "Freight forwarding, customs broker, and trucking services from China to Thailand.", services_main),
    ("service-freight-forwarding.html", "Freight Forwarding — CTW CARGO", "International freight forwarding services provider — sea, air, and cross-border.", freight_main),
    ("service-customs-broker.html", "Customs Broker — CTW CARGO", "Comprehensive import and export customs clearance services.", customs_main),
    ("service-trucking.html", "Trucking Service — CTW CARGO", "Professional trucking and container haulage services nationwide.", trucking_main),
    ("how-to-order.html", "How to order — CTW CARGO", "Step-by-step guide to ordering with CTW CARGO and our logistics service.", how_main),
    ("gallery.html", "Chinese Wholesale Markets — CTW CARGO", "Guided wholesale market tours in Guangzhou, Yiwu, and Foshan.", gallery_main),
    ("contact.html", "Contact Us — CTW CARGO", "Contact CTW CARGO — Thailand office, China office, and careers.", contact_main),
]

for name, title, desc, main in PAGES:
    write(name, title, desc, main)

print("Done.")
