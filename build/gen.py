#!/usr/bin/env python3
"""Generates the site's HTML pages from shared partials.

Run from the repo root:  python3 build/gen.py
Edit products/brands in js/data.js (no regeneration needed for those).
Edit page copy, header or footer here, then re-run this script and commit the output.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BRANDS = [  # id, page, name, segment, hero image, accent colour
    ("agri", "glow-agri.html", "Glow-Agri", "Agriculture Piping", "img/hero-agri.jpg", "#0f7d74"),
    ("drain", "glow-drain.html", "Glow Drain", "SWR Drainage Pipe Solutions", "img/hero-drain.jpg", "#2b3990"),
    ("aqua", "glow-aqua.html", "Glow-Aqua", "CPVC Plumbing Pipes Solutions", "img/hero-aqua.jpg", "#1b8fd2"),
    ("well", "glow-well.html", "Glow-Well", "U-PVC Casing Pipes for Borewell", "img/casing-pipes.jpg", "#5b2c83"),
    ("plumb", "upvc-plumbing.html", "U-PVC Plumbing", "U-PVC Plumbing Pipes", "img/upvc-plumbing.jpg", "#e8641b"),
]

WA = '<svg class="wa-ico"><use href="#wa"/></svg>'


FB_URL = "https://www.facebook.com/profile.php?id=61556512206858"
IG_URL = "https://www.instagram.com/glonexplast/"
FB_ICO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.5c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.3v2.4H7.4v3.2h2.8V22h3.3Z"/></svg>'
IG_ICO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4Zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6Zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0ZM21.1 8.2c-.1-1.5-.4-2.8-1.5-3.8-1-1.1-2.4-1.4-3.8-1.5-1.5-.1-6-.1-7.6 0-1.5.1-2.8.4-3.8 1.5S3 6.7 2.9 8.2c-.1 1.5-.1 6 0 7.6.1 1.5.4 2.8 1.5 3.8 1.1 1.1 2.4 1.4 3.8 1.5 1.5.1 6 .1 7.6 0 1.5-.1 2.8-.4 3.8-1.5 1.1-1 1.4-2.4 1.5-3.8.1-1.5.1-6 0-7.6Zm-2 9.3c-.3.8-.9 1.4-1.7 1.7-1.2.5-3.9.4-5.4.4s-4.2.1-5.4-.4a3 3 0 0 1-1.7-1.7c-.5-1.2-.4-3.9-.4-5.4s-.1-4.2.4-5.4c.3-.8.9-1.4 1.7-1.7 1.2-.5 3.9-.4 5.4-.4s4.2-.1 5.4.4c.8.3 1.4.9 1.7 1.7.5 1.2.4 3.9.4 5.4s.1 4.2-.4 5.4Z"/></svg>'
SOCIAL = (f'<div class="social"><a href="{FB_URL}" target="_blank" rel="noopener" aria-label="Glonex Plast on Facebook" class="s-fb">{FB_ICO}</a>'
          f'<a href="{IG_URL}" target="_blank" rel="noopener" aria-label="Glonex Plast on Instagram" class="s-ig">{IG_ICO}</a></div>')

FAQS = [
 ("What makes Glonex Plast a reliable choice for piping solutions?",
  "<p>Glonex Plast combines precision manufacturing, quality-focused production and continuous innovation to deliver dependable polymer piping solutions. Our commitment to durability, consistent performance and customer satisfaction makes us a reliable choice for agricultural, residential, commercial and industrial applications.</p>"),
 ("What types of pipes and fittings does Glonex Plast manufacture?",
  '<p>Glonex Plast offers a comprehensive portfolio of piping solutions, including:</p><ul>'
  '<li><a href="glow-agri.html"><b>Glow-Agri</b></a> – Agricultural R-PVC and uPVC Piping Systems</li>'
  '<li><a href="glow-aqua.html"><b>Glow-Aqua</b></a> – CPVC Plumbing Pipes &amp; Fittings</li>'
  '<li><a href="glow-drain.html"><b>Glow Drain</b></a> – SWR Drainage Pipes &amp; Fittings</li>'
  '<li><a href="glow-well.html"><b>Glow-Well</b></a> – uPVC Borewell Casing Pipes</li>'
  '<li><a href="upvc-plumbing.html"><b>uPVC Plumbing Pipes</b></a></li>'
  '<li><a href="products.html"><b>Pipe Fittings &amp; Ball Valves</b></a></li></ul>'),
 ("Are Glonex Plast products manufactured according to Indian quality standards?",
  "<p>Our product portfolio follows applicable Indian quality standards, including IS 4985 for agricultural uPVC pipes, IS 13592 for SWR drainage pipes, IS 15778 for CPVC plumbing pipes and IS 12818 for borewell casing pipes. Glonex Plast also maintains an ISO-certified quality management system.</p>"),
 ("What is the difference between Glonex Plast's CPVC and uPVC plumbing pipes?",
  "<p>Our Glow-Aqua CPVC piping range is designed for plumbing applications involving hot and cold water distribution, while uPVC plumbing pipes are generally suitable for cold-water supply systems. Product selection should consider operating temperature, pressure requirements and installation conditions.</p>"),
 ("Why choose Glow-Agri pipes for agricultural applications?",
  "<p>Glow-Agri piping solutions are developed to support dependable water distribution across agricultural applications. With a focus on durability, consistent quality and efficient water management, they provide practical piping solutions for modern farming requirements.</p>"),
 ("What are the applications of Glow Drain SWR piping systems?",
  "<p>Glow Drain SWR (Soil, Waste and Rainwater) piping systems are designed for drainage and wastewater management in residential and commercial buildings. The range includes ring-fit drainage pipes and compatible fittings.</p>"),
 ("What are Glow-Well borewell casing pipes used for?",
  "<p>Glow-Well uPVC casing pipes are designed for borewell applications. They help maintain borewell stability and support groundwater extraction systems. The appropriate casing pipe should be selected according to borewell depth and site-specific requirements.</p>"),
 ("How does Glonex Plast maintain consistent product quality?",
  "<p>Our manufacturing facility in Ahmedabad incorporates modern extrusion technology, in-house quality inspections and organised production processes. Products undergo quality checks for consistency and precision before packing and dispatch.</p>"),
 ("How can I become an authorised Glonex Plast dealer or distributor?",
  '<p>Businesses interested in partnering with Glonex Plast can connect directly with our team. We welcome dealership and distribution enquiries as we continue to expand our distribution network across diverse markets. Contact us to discuss partnership opportunities and commercial requirements.</p>'
  '<a href="#" class="btn btn-wa sm" data-wa="Dealership / distributorship enquiry"><svg class="wa-ico"><use href="#wa"/></svg>Enquire about dealership</a>'),
 ("How can I request a product catalogue, quotation or bulk order?",
  '<p>Customers, dealers, distributors and project professionals can contact Glonex Plast directly for product information, availability, quotations and bulk purchase enquiries. Share your required product category, size and quantity with our team for further assistance.</p>'
  '<a href="#" class="btn btn-wa sm" data-wa="Catalogue / quotation / bulk order">' + '<svg class="wa-ico"><use href="#wa"/></svg>Request a quote on WhatsApp</a>'),
]


def faq_list(items, start=1):
    return '<div class="faq">' + "".join(
        f'<details{" open" if i == start and start == 1 else ""}><summary><span class="fq-n">{i:02d}</span>{q}<span class="fq-i"></span></summary><div class="fq-a">{a}</div></details>'
        for i, (q, a) in enumerate(items, start)) + "</div>"


def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#e8641b">
<link rel="icon" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
</head>
"""


def header(active):
    def link(href, label, key):
        cls = ' class="on" aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cls}>{label}</a>'
    sub = "".join(f'<a href="{p}"><i style="background:{c}"></i>{n}<small>{s}</small></a>' for _, p, n, s, _, c in BRANDS)
    prod_on = ' on' if active in ("products",) + tuple(b[0] for b in BRANDS) else ""
    return f"""<header class="nav">
  <div class="wrap nav-in">
    <a href="index.html" class="brand"><img src="img/logo.jpg" alt="Glonex Plast - Entrust Quality"></a>
    <nav class="links" id="links">
      {link("index.html", "Home", "home")}
      {link("about.html", "About Us", "about")}
      <div class="dd">
        <a href="products.html" class="dd-btn{prod_on}">Products <span class="caret">▾</span></a>
        <div class="dd-menu"><a href="products.html" class="all"><b>All products</b></a>{sub}</div>
      </div>
      {link("manufacturing.html", "Manufacturing", "plant")}
      {link("faq.html", "FAQs", "faq")}
      {link("contact.html", "Contact", "contact")}
    </nav>
    <a class="btn btn-wa sm nav-cta" data-wa="General enquiry" href="#">{WA}WhatsApp</a>
    <button class="burger" id="burger" aria-label="Menu"><span></span><span></span><span></span></button>
  </div>
</header>
"""


def page_hero(eyebrow, title, text, img=None, color=None, crumbs=None):
    style = f' style="--c:{color}"' if color else ""
    bg = f'<img class="ph-bg" src="{img}" alt="">' if img else ""
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs">' + " / ".join(f'<a href="{h}">{t}</a>' if h else f"<span>{t}</span>" for t, h in crumbs) + "</nav>"
    return f"""<section class="page-hero{' has-img' if img else ''}"{style}>
  {bg}
  <div class="wrap ph-in">
    {cr}
    <p class="eyebrow">{eyebrow}</p>
    <h1>{title}</h1>
    <p class="lead">{text}</p>
  </div>
</section>
"""


CTA_BAND = f"""<section class="cta-band">
  <div class="wrap cta-in">
    <div><h2>Need a quote or a dealer near you?</h2><p>Message our team on WhatsApp with the product and size, and we will get back to you with price and availability.</p></div>
    <a href="#" class="btn btn-white lg" data-wa="Price and availability enquiry">{WA}Enquire on WhatsApp</a>
  </div>
</section>
"""


FOOTER = f"""<footer class="footer">
  <div class="wrap foot-in">
    <div>
      <img src="img/logo.jpg" alt="Glonex Plast" class="foot-logo">
      <p class="muted">Manufacturer of Agriculture R-PVC pipes, U-PVC pipes, pipe fittings &amp; ball valves, SWR ring-fit drainage pipes &amp; fittings, C-PVC plumbing pipes &amp; fittings, U-PVC casing pipes for borewell and U-PVC plumbing pipes.</p>
      <div class="follow"><span>Follow us</span>{SOCIAL}</div>
      <div class="foot-links">
        <div><h4>Company</h4><a href="index.html">Home</a><a href="about.html">About Us</a><a href="manufacturing.html">Manufacturing</a><a href="faq.html">FAQs</a><a href="contact.html">Contact</a></div>
        <div><h4>Products</h4>{"".join(f'<a href="{p}">{n}</a>' for _, p, n, *_ in BRANDS)}<a href="products.html">All products</a></div>
      </div>
    </div>
    <div class="contact-card">
      <h3>Contact us</h3>
      <p><b>Glonex Plast (India) Private Limited</b><br>Plot No.45, Swapnil Industrial Park 2,<br>Indore Ahmedabad Highway, Kuha,<br>Ahmedabad - 382433, Gujarat, India</p>
      <p>Phone: <a href="tel:+919887992005">+91 98879 92005</a><br>Email: <a href="mailto:glonexplast2509@gmail.com">glonexplast2509@gmail.com</a><br>Web: <a href="https://www.glonexplastindia.com" rel="noopener">www.glonexplastindia.com</a></p>
      <a href="#" class="btn btn-wa lg" data-wa="General enquiry">{WA}Chat with us on WhatsApp</a>
    </div>
  </div>
  <div class="wrap foot-bot"><span>© <span class="yr"></span> Glonex Plast (India) Pvt Ltd. All rights reserved.</span><span>Entrust Quality</span></div>
</footer>

<a href="#" class="fab" data-wa="General enquiry" aria-label="Enquire on WhatsApp">{WA}</a>

<dialog id="modal" class="modal">
  <button class="x" id="mClose" aria-label="Close">×</button>
  <div class="m-in">
    <div class="m-img"><img id="mImg" alt=""></div>
    <div class="m-body">
      <span class="tag" id="mTag"></span>
      <h3 id="mTitle"></h3>
      <p id="mDesc"></p>
      <dl class="spec" id="mSpec"></dl>
      <a href="#" class="btn btn-wa lg" id="mWa">{WA}Enquire on WhatsApp</a>
    </div>
  </div>
</dialog>

<svg width="0" height="0" style="position:absolute"><symbol id="wa" viewBox="0 0 32 32"><path fill="currentColor" d="M16.04 3C9 3 3.3 8.7 3.3 15.73c0 2.25.6 4.45 1.72 6.38L3.2 28.8l6.86-1.8a12.7 12.7 0 0 0 5.98 1.52h.01c7.03 0 12.74-5.7 12.74-12.74A12.66 12.66 0 0 0 16.04 3Zm0 23.3h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.07 1.07 1.09-3.97-.25-.4a10.53 10.53 0 0 1-1.62-5.6c0-5.84 4.75-10.6 10.6-10.6a10.6 10.6 0 0 1 10.6 10.6c0 5.85-4.76 10.6-10.55 10.6Zm5.81-7.94c-.32-.16-1.88-.93-2.17-1.03-.3-.11-.5-.16-.72.16-.21.32-.82 1.03-1 1.24-.19.21-.37.24-.69.08-.32-.16-1.34-.5-2.56-1.58a9.6 9.6 0 0 1-1.77-2.2c-.18-.32-.02-.5.14-.65.14-.14.32-.37.48-.56.16-.18.21-.32.32-.53.1-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.3.32-1.12 1.09-1.12 2.66s1.15 3.09 1.3 3.3c.17.21 2.26 3.45 5.47 4.84.77.33 1.36.53 1.83.68.77.24 1.47.21 2.02.13.62-.09 1.88-.77 2.15-1.51.26-.74.26-1.38.18-1.51-.08-.13-.29-.21-.61-.37Z"/></symbol></svg>

<script src="js/data.js"></script>
<script src="js/app.js"></script>
</body>
</html>
"""


def page(fname, key, title, desc, body, body_attr=""):
    html = head(title, desc) + f"<body{body_attr}>\n" + header(key) + "<main>\n" + body + "</main>\n" + FOOTER
    with open(os.path.join(ROOT, fname), "w") as f:
        f.write(html)
    print("wrote", fname)


# ---------------- HOME ----------------
home = f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Polymer piping manufacturer · Ahmedabad, Gujarat</p>
      <h1>Pipes, fittings &amp; valves that move water <span class="hl">from factory to farm, home and city.</span></h1>
      <p class="lead">Glonex Plast (India) Pvt Ltd manufactures Agriculture R-PVC &amp; uPVC pipes, SWR drainage systems, CPVC plumbing pipes, borewell casing pipes, fittings and ball valves in Ahmedabad, Gujarat.</p>
      <div class="hero-cta">
        <a href="products.html" class="btn btn-primary">Explore products</a>
        <a href="#" class="btn btn-wa" data-wa="Product catalogue / price enquiry">{WA}Enquire on WhatsApp</a>
      </div>
      <ul class="certs"><li>IS 4985</li><li>IS 13592</li><li>IS 15778</li><li>IS 12818</li><li>ISO certified</li><li>Make in India</li></ul>
    </div>
    <div class="reel" id="reel" aria-label="What Glonex Plast does">
      <div class="reel-frames" id="reelFrames"></div>
      <div class="reel-cap"><span class="reel-step" id="reelStep">01</span><span id="reelText">Extrusion</span></div>
      <div class="reel-bar"><i id="reelBar"></i></div>
      <ol class="reel-dots" id="reelDots"></ol>
    </div>
  </div>
  <div class="flow" aria-hidden="true">
    <svg viewBox="0 0 1200 70" preserveAspectRatio="none">
      <rect x="0" y="22" width="1200" height="26" rx="13" class="pipe"/>
      <path d="M0 35 H1200" class="water"/>
      <g class="joints"><rect x="290" y="16" width="26" height="38" rx="5"/><rect x="590" y="16" width="26" height="38" rx="5"/><rect x="890" y="16" width="26" height="38" rx="5"/></g>
    </svg>
    <div class="flow-labels wrap"><span>Raw material</span><span>Extrusion</span><span>Testing</span><span>Dispatch</span><span>Your site</span></div>
  </div>
</section>

<div class="strip" aria-hidden="true"><div class="strip-track" id="strip"></div></div>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Our brands</p><h2>One manufacturer, five product families</h2></div>
    <div class="brand-grid" id="brandGrid"></div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="sec-head row"><div><p class="eyebrow">Featured products</p><h2>Popular across our ranges</h2></div>
      <a href="products.html" class="btn btn-outline">View all products →</a></div>
    <div class="grid" id="grid" data-mode="featured"></div>
  </div>
</section>

<section class="section">
  <div class="wrap about">
    <div class="about-img">
      <img src="img/factory-building.jpg" alt="Glonex Plast factory, Ahmedabad" loading="lazy">
      <div class="badge-card"><b>Gujarat, India</b><span>Kuha, Ahmedabad</span></div>
    </div>
    <div>
      <p class="eyebrow">About us</p>
      <h2>Entrust Quality</h2>
      <p><b>Glonexplast (India) Private Limited</b> is a manufacturer of high-quality polymer piping solutions, committed to delivering reliable, durable, and performance-driven products for a wide range of applications.</p>
      <p>Our comprehensive product portfolio includes uPVC, CPVC, SWR, Agricultural, Drainage, and Plumbing piping systems, along with a wide range of fittings and accessories.</p>
      <div class="hero-cta"><a href="about.html" class="btn btn-outline">More about us →</a><a href="manufacturing.html" class="btn btn-outline">See our plant →</a></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap faq-wrap">
    <div class="sec-head"><p class="eyebrow">Frequently asked questions</p><h2>Everything you need to know</h2>
      <p class="muted">About Glonex Plast &amp; our piping solutions.</p>
      <a href="faq.html" class="btn btn-outline">See all FAQs →</a></div>
    """ + faq_list(FAQS[:4]) + """
  </div>
</section>
""" + CTA_BAND

page("index.html", "home", "Glonex Plast | PVC, uPVC, CPVC & SWR Pipes and Fittings",
     "Glonex Plast (India) Pvt Ltd, Ahmedabad, Gujarat: manufacturer of Agriculture R-PVC & uPVC pipes, SWR drainage pipes, CPVC plumbing pipes, borewell casing pipes, fittings and ball valves.",
     home)

# ---------------- ABOUT ----------------
about = page_hero("About us", "Entrust Quality",
                  "A Gujarat-based manufacturer of polymer piping systems for agriculture, plumbing, drainage and borewells.",
                  "img/factory-building.jpg", crumbs=[("Home", "index.html"), ("About Us", None)]) + """
<section class="section">
  <div class="wrap about">
    <div class="about-img">
      <img src="img/factory-building.jpg" alt="Glonex Plast factory, Ahmedabad" loading="lazy">
      <div class="badge-card"><b>Gujarat, India</b><span>Kuha, Ahmedabad</span></div>
    </div>
    <div>
      <p class="eyebrow">Who we are</p>
      <h2>Glonexplast (India) Private Limited</h2>
      <p><b>Glonexplast (India) Private Limited</b> is a manufacturer of high-quality polymer piping solutions, committed to delivering reliable, durable, and performance-driven products for a wide range of applications.</p>
      <p>Our comprehensive product portfolio includes uPVC, CPVC, SWR, Agricultural, Drainage, and Plumbing piping systems, along with a wide range of fittings and accessories. We serve the evolving requirements of residential, commercial, agricultural, and industrial sectors with solutions designed for dependable performance and long-term value.</p>
      <p>Driven by quality, innovation, and customer satisfaction, we focus on maintaining consistency and precision across our manufacturing processes. Our commitment to continuous improvement enables us to develop products that meet changing market requirements while maintaining high standards of reliability and performance.</p>
      <p>Based in Gujarat, India, Glonexplast is building a strong and dependable distribution network to serve customers across diverse markets. With a customer-first approach, we aim to create lasting relationships through quality products, responsive service, and reliable supply.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="vm big">
      <div><h3>Our Vision</h3><p>To become a trusted and recognized name in the polymer piping industry by delivering innovative, sustainable, and high-performance solutions that support efficient water management, stronger infrastructure, and a better future. We envision building a brand known for quality, reliability, and continuous innovation across diverse markets.</p></div>
      <div><h3>Our Mission</h3><p>Our mission is to manufacture and deliver high-quality piping systems and fittings that combine durability, performance, and value. Through consistent quality, advanced manufacturing practices, continuous product development, and customer-focused service.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Certifications</p><h2>Made to Indian Standards</h2></div>
    <div class="cert-grid">
      <div><b>IS 4985</b><span>Agriculture U-PVC pipes (Glow-Agri) · CML 7200347710</span></div>
      <div><b>IS 13592 : 2013</b><span>SWR drainage pipes (Glow Drain) · CML 7200347811</span></div>
      <div><b>IS 15778 : 2013</b><span>CPVC plumbing pipes (Glow-Aqua)</span></div>
      <div><b>IS 12818</b><span>U-PVC casing pipes for borewell</span></div>
      <div><b>ISO certified</b><span>Quality management</span></div>
      <div><b>Make in India</b><span>Manufactured in Ahmedabad, Gujarat</span></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Our brands</p><h2>Five product families</h2></div>
    <div class="brand-grid" id="brandGrid"></div>
  </div>
</section>
""" + CTA_BAND
page("about.html", "about", "About Us | Glonex Plast", "About Glonex Plast (India) Pvt Ltd: vision, mission, certifications and brands.", about)

# ---------------- MANUFACTURING ----------------
plant = page_hero("Manufacturing", "Built with precision in our Ahmedabad plant",
                  "Modern extrusion lines, in-house testing and organised dispatch keep every batch consistent.",
                  "img/plant-3.jpg", crumbs=[("Home", "index.html"), ("Manufacturing", None)]) + """
<section class="section dark">
  <div class="wrap">
    <div class="plant-grid">
      <figure><img src="img/plant-1.jpg" alt="Extrusion line" loading="lazy"><figcaption>Extrusion lines</figcaption></figure>
      <figure><img src="img/plant-2.jpg" alt="Quality inspection" loading="lazy"><figcaption>Quality inspection</figcaption></figure>
      <figure><img src="img/plant-3.jpg" alt="Production floor" loading="lazy"><figcaption>Production floor</figcaption></figure>
      <figure><img src="img/plant-4.jpg" alt="Packed fittings ready for dispatch" loading="lazy"><figcaption>Packing &amp; dispatch</figcaption></figure>
      <figure class="wide"><img src="img/team.jpg" alt="Glonex Plast leadership team" loading="lazy"><figcaption>Our team</figcaption></figure>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap steps">
    <div><span>01</span><h3>Extrusion</h3><p>Pipes are extruded on our production lines in a range of sizes and pressure classes.</p></div>
    <div><span>02</span><h3>Quality checks</h3><p>Products are inspected for consistency and precision before they leave the line.</p></div>
    <div><span>03</span><h3>Packing</h3><p>Fittings and valves are boxed by size and pack quantity, ready for dealers.</p></div>
    <div><span>04</span><h3>Dispatch</h3><p>Orders go out through our growing distribution network across markets.</p></div>
  </div>
</section>
""" + CTA_BAND
page("manufacturing.html", "plant", "Manufacturing | Glonex Plast", "The Glonex Plast manufacturing plant in Kuha, Ahmedabad, Gujarat.", plant)

# ---------------- ALL PRODUCTS ----------------
prods = page_hero("Product range", "All products",
                  "Pipes, fittings, valves and accessories across our five ranges. Tap any product for sizes and details, or enquire on WhatsApp.",
                  crumbs=[("Home", "index.html"), ("Products", None)]) + """
<section class="section tight">
  <div class="wrap">
    <div class="brand-grid compact" id="brandGrid"></div>
    <div class="toolbar">
      <div class="tabs" id="tabs" role="tablist"></div>
      <input type="search" id="search" placeholder="Search products, e.g. elbow, ball valve" aria-label="Search products">
    </div>
    <div class="chips" id="chips"></div>
    <div class="grid" id="grid"></div>
    <p class="empty" id="empty" hidden>No products match your search.</p>
  </div>
</section>
""" + CTA_BAND
page("products.html", "products", "Products | Glonex Plast", "All Glonex Plast pipes, fittings, ball valves and accessories.", prods)

# ---------------- BRAND PAGES ----------------
for bid, fname, name, seg, img, color in BRANDS:
    body = f"""<section class="page-hero has-img brand-hero" style="--c:{color}">
  <img class="ph-bg" src="{img}" alt="">
  <div class="wrap ph-in">
    <nav class="crumbs"><a href="index.html">Home</a> / <a href="products.html">Products</a> / <span>{name}</span></nav>
    <span class="cert" id="bCert"></span>
    <h1>{name}</h1>
    <p class="lead">{seg}</p>
    <p class="slogan" id="bSlogan"></p>
    <a href="#" class="btn btn-wa" data-wa="{name} – {seg}">{WA}Enquire about {name}</a>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <div class="brand-intro" id="brandIntro"></div>
    <div class="toolbar">
      <div class="chips" id="chips"></div>
      <input type="search" id="search" placeholder="Search {name} products" aria-label="Search products">
    </div>
    <div class="grid" id="grid"></div>
    <p class="empty" id="empty" hidden>No products match your search.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Other ranges</p><h2>Explore more from Glonex Plast</h2></div>
    <div class="brand-grid compact" id="brandGrid" data-exclude="{bid}"></div>
  </div>
</section>
""" + CTA_BAND
    page(fname, bid, f"{name} – {seg} | Glonex Plast", f"{name} by Glonex Plast: {seg}. Sizes, specifications and WhatsApp enquiry.", body, f' data-brand="{bid}"')

# ---------------- CONTACT ----------------
contact = page_hero("Contact", "Talk to our team",
                    "For prices, dealership or bulk orders, reach us on WhatsApp, phone or email.",
                    crumbs=[("Home", "index.html"), ("Contact", None)]) + f"""
<section class="section tight">
  <div class="wrap contact-grid">
    <div class="c-cards">
      <a class="c-card wa" href="#" data-wa="General enquiry">{WA}<div><b>WhatsApp</b><span>+91 98879 92005</span></div></a>
      <a class="c-card" href="tel:+919887992005"><span class="ic">☎</span><div><b>Call us</b><span>+91 98879 92005</span></div></a>
      <a class="c-card" href="mailto:glonexplast2509@gmail.com"><span class="ic">✉</span><div><b>Email</b><span>glonexplast2509@gmail.com</span></div></a>
      <div class="c-card"><span class="ic">⌂</span><div><b>Factory</b><span>Plot No.45, Swapnil Industrial Park 2, Indore Ahmedabad Highway, Kuha, Ahmedabad - 382433, Gujarat, India</span></div></div>
      <div class="c-card"><span class="ic">★</span><div><b>Follow us</b><span>Facebook &amp; Instagram</span></div>{SOCIAL}</div>
    </div>
    <form class="enq" id="enqForm">
      <h2>Send an enquiry on WhatsApp</h2>
      <p class="muted">Fill this in and tap send. WhatsApp opens with your message ready to go.</p>
      <label>Your name<input name="name" required placeholder="Full name"></label>
      <label>City / Town<input name="city" placeholder="e.g. Ahmedabad"></label>
      <label>Product range
        <select name="range"><option>Not sure / multiple</option>{"".join(f"<option>{n} – {s}</option>" for _, _, n, s, _, _ in BRANDS)}</select></label>
      <label>I am a
        <select name="who"><option>Dealer / Distributor</option><option>Contractor / Plumber</option><option>Farmer</option><option>Builder</option><option>Other</option></select></label>
      <label>Message<textarea name="msg" rows="4" placeholder="Products, sizes and quantity you need"></textarea></label>
      <button class="btn btn-wa lg block" type="submit">{WA}Send on WhatsApp</button>
    </form>
  </div>
</section>
<section class="map-wrap">
  <iframe title="Glonex Plast location" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://www.google.com/maps?q=Swapnil+Industrial+Park+2,+Kuha,+Ahmedabad,+Gujarat+382433&output=embed"></iframe>
</section>
"""
page("contact.html", "contact", "Contact | Glonex Plast", "Contact Glonex Plast (India) Pvt Ltd, Kuha, Ahmedabad. WhatsApp +91 98879 92005.", contact)

# ---------------- FAQ ----------------
faq = page_hero("FAQs", "Frequently Asked Questions",
                "Everything you need to know about Glonex Plast &amp; our piping solutions.",
                crumbs=[("Home", "index.html"), ("FAQs", None)]) + f"""
<section class="section tight">
  <div class="wrap faq-page">
    {faq_list(FAQS)}
    <aside class="faq-side">
      <h3>Still have a question?</h3>
      <p class="muted">Message our team with the product, size and quantity you need.</p>
      <a href="#" class="btn btn-wa block" data-wa="Question about Glonex Plast products">{WA}Ask on WhatsApp</a>
      <a href="contact.html" class="btn btn-outline block">Contact page</a>
      <div class="follow dark"><span>Follow us</span>{SOCIAL}</div>
    </aside>
  </div>
</section>
""" + CTA_BAND
page("faq.html", "faq", "FAQs | Glonex Plast", "Frequently asked questions about Glonex Plast pipes, fittings, standards, dealership and bulk orders.", faq)
