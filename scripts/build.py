#!/usr/bin/env python3
"""Generates the Greenkart static pages. Run: python3 scripts/build.py"""
import json,html
E=html.escape
SITE='https://www.greenkartz.com'
WA='https://wa.me/94757071829?text=Hi%20Greenkart%2C%20I%27d%20like%20to%20order%20or%20ask%20about%20Heenbovitiya.'
MAIL='mailto:hello@greenkartz.com?subject=Greenkart%20inquiry'
NAV=[('index.html','Home'),('heenbovitiya.html','Heenbovitiya'),('ordering-and-shipping.html','Ordering and shipping'),('about.html','About'),('contact.html','Contact')]
ORG={"@context":"https://schema.org","@type":"Organization","@id":SITE+"/#organization","name":"Greenkart Pvt Ltd","alternateName":"Greenkart","url":SITE+"/","logo":SITE+"/assets/logo.png","image":SITE+"/assets/og-image.jpg","description":"Greenkart Pvt Ltd sells organic Sri Lankan herbal supplements, starting with Heenbovitiya (Phyllanthus niruri) capsules and powder, with worldwide delivery.","email":"hello@greenkartz.com","telephone":"+94757071829","address":{"@type":"PostalAddress","addressCountry":"LK"},"areaServed":"Worldwide","contactPoint":{"@type":"ContactPoint","telephone":"+94757071829","email":"hello@greenkartz.com","contactType":"customer service","availableLanguage":["English","Sinhala"]}}
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
def crumbs(items):
    return ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+"/"+u} for i,(n,u) in enumerate(items)]})
def page(fn,title,desc,body,extra='',og=SITE+'/assets/og-image.jpg',h=''):
    nav=''.join(f'<a href="{u}"{" aria-current=\"page\"" if u==fn else ""}>{t}</a>' for u,t in NAV)
    url=SITE+'/'+('' if fn=='index.html' else fn)
    s=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<link rel="canonical" href="{url}" />
<meta name="theme-color" content="#143d2b" />
<link rel="icon" type="image/png" href="assets/favicon.png" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Greenkart" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{og}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500..700&family=DM+Sans:opsz,wght@9..40,400..700&display=swap" />
<link rel="stylesheet" href="styles.css" />
{ld(ORG)}
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="44" height="44" /><span>Greenkart</span></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
<nav id="nav" class="nav" aria-label="Main">{nav}</nav>
<a class="btn btn-sm" href="{WA}" target="_blank" rel="noopener">Order on WhatsApp</a>
</div></header>
<main id="main">
{body}
</main>
<footer class="ft"><div class="wrap ft-grid">
<div><div class="brand brand-ft"><img src="assets/logo.png" alt="" width="40" height="40" /><span>Greenkart Pvt Ltd</span></div><p>Organic Sri Lankan herbal supplements with worldwide delivery.</p></div>
<div><h4>Pages</h4><ul>{''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in NAV)}</ul></div>
<div><h4>Contact</h4><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +94 75 707 1829</a></li><li><a href="{MAIL}">hello@greenkartz.com</a></li><li>Sri Lanka</li></ul></div>
</div>
<div class="wrap ft-note"><p>Food supplement. Not intended to diagnose, treat, cure or prevent any disease. Speak to your doctor before use, especially if you are pregnant, breastfeeding or taking medicine.</p><p>© <span id="y">2026</span> Greenkart Pvt Ltd. All rights reserved.</p></div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Order on WhatsApp"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M12 3a9 9 0 0 0-7.7 13.6L3 21l4.5-1.2A9 9 0 1 0 12 3zm0 1.7a7.3 7.3 0 1 1-3.7 13.6l-.3-.2-2.4.6.6-2.3-.2-.3A7.3 7.3 0 0 1 12 4.7zm-2.6 3.6c-.2 0-.5.1-.7.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.2 2.4.9 2.9.7 3.4.7s1.7-.7 1.9-1.4c.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3l-1.9-.9c-.3-.1-.5-.1-.7.1l-.9 1.100c-.2.2-.3.2-.6.1-.3-.1-1.2-.4-2.3-1.4-.8-.7-1.4-1.7-1.6-2-.2-.3 0-.4.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.1c-.2-.5-.4-.5-.6-.5z"/></svg></a>
<script src="site.js" defer></script>
</body>
</html>
'''
    open(fn,'w',encoding='utf-8').write(s)
def faq_html(qs): return ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in qs)
def faq_ld(qs): return ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]})
FAQ=[
("What is Heenbovitiya?","Heenbovitiya is the Sinhala name for Phyllanthus niruri, a small herb that grows in Sri Lanka and other tropical regions. It has a long history in traditional Sri Lankan herbal use. Greenkart sells it as capsules and as powder."),
("Is Greenkart Heenbovitiya organic?","Greenkart sells organic herbal products sourced from Sri Lankan growers. Message us on WhatsApp or email for batch and ingredient details."),
("Do you deliver outside Sri Lanka?","Yes. Greenkart delivers worldwide. Send us your country on WhatsApp or email and we will confirm delivery options and timing."),
("How do I order?","Message us on WhatsApp at +94 75 707 1829 or email hello@greenkartz.com with the product, form (capsules or powder), quantity and delivery country. We confirm the price and delivery before you pay."),
("Do you sell wholesale?","Yes. We supply retailers, wellness brands and clinics in bulk. Email hello@greenkartz.com with the quantity you need."),
("Is it safe to take Heenbovitiya?","Herbal products are not right for everyone. Speak to your doctor or pharmacist before use, especially if you are pregnant, breastfeeding, have a medical condition or take medicine. Greenkart products are food supplements and are not medicine."),
]
CTA=f'<section class="cta"><div class="wrap cta-in"><div><h2>Ready to order?</h2><p>Tell us the product, quantity and your country. We reply on WhatsApp and email, usually within a few hours.</p></div><div class="cta-a"><a class="btn btn-light" href="{WA}" target="_blank" rel="noopener">WhatsApp +94 75 707 1829</a><a class="btn btn-line" href="{MAIL}">Email us</a></div></div></section>'
def bc(name): return f'<nav class="crumb" aria-label="Breadcrumb"><div class="wrap"><a href="index.html">Home</a><span>/</span>{name}</div></nav>'

# ---- HOME ----
prod=ld({"@context":"https://schema.org","@type":"Product","name":"Heenbovitiya capsules and powder","alternateName":"Phyllanthus niruri","image":SITE+"/assets/product-heenbovitiya.webp","description":"Organic Heenbovitiya (Phyllanthus niruri) herbal supplement from Sri Lanka, in capsule and powder form.","brand":{"@type":"Brand","name":"Greenkart"},"url":SITE+"/heenbovitiya.html","category":"Herbal supplement"})
web=ld({"@context":"https://schema.org","@type":"WebSite","name":"Greenkart","url":SITE+"/","publisher":{"@id":SITE+"/#organization"}})
body=f'''<section class="hero"><div class="wrap hero-in">
<div class="hero-t"><h1>Organic Heenbovitiya from Sri Lanka, delivered worldwide</h1>
<p class="lead">Greenkart Pvt Ltd prepares Sri Lankan herbal supplements in capsules and powder. Order on WhatsApp or email and we confirm price and delivery before you pay.</p>
<div class="hero-a"><a class="btn" href="{WA}" target="_blank" rel="noopener">Order on WhatsApp</a><a class="btn btn-ghost" href="heenbovitiya.html">See Heenbovitiya</a></div>
<ul class="ticks"><li>Organic herbs from Sri Lankan growers</li><li>Capsules and powder</li><li>Worldwide delivery</li><li>Wholesale for retailers and clinics</li></ul></div>
<div class="hero-i"><picture><img src="assets/hero-herbal.webp" alt="Herbal capsules, powder and dried herbs on a white surface" width="1536" height="1024" fetchpriority="high" /></picture></div>
</div></section>
<section class="sec"><div class="wrap feat">
<a class="feat-img" href="heenbovitiya.html"><img src="assets/product-heenbovitiya.webp" alt="Greenkart Heenbovitiya capsule bottle with purple Phyllanthus flowers" width="800" height="800" loading="lazy" /></a>
<div><p class="kicker">Our product</p><h2>Heenbovitiya capsules and powder</h2><p class="latin">Phyllanthus niruri</p>
<p>A small herb with a long place in Sri Lankan traditional use. Greenkart sources it from Sri Lankan growers and prepares it as capsules and as powder.</p>
<p><a class="btn" href="heenbovitiya.html">View details</a> <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">Ask a question</a></p></div></div></section>
<section class="sec alt"><div class="wrap"><h2>How ordering works</h2><ol class="steps">
<li><h3>Message us</h3><p>WhatsApp or email the product, form, quantity and your country.</p></li>
<li><h3>We confirm</h3><p>We reply with the price, delivery options and timing. Nothing is charged yet.</p></li>
<li><h3>Pay and receive</h3><p>You pay as agreed, we pack and ship, and send you the tracking details.</p></li></ol>
<p><a href="ordering-and-shipping.html">Ordering and shipping details</a></p></div></section>
<section class="sec"><div class="wrap two"><div><h2>From Sri Lanka, for people everywhere</h2><p>Greenkart is a Sri Lankan company. We work with local growers and ship worldwide to customers, retailers, wellness brands and clinics.</p><p><a href="about.html">About Greenkart</a></p></div>
<div><h2>Wholesale</h2><p>Need bulk supply? Email <a href="{MAIL}">hello@greenkartz.com</a> with the quantity and your country and we will reply with terms.</p></div></div></section>
<section class="sec alt"><div class="wrap narrow"><h2>Questions</h2><div class="faq">{faq_html(FAQ)}</div></div></section>
{CTA}'''
page('index.html','Greenkart | Organic Heenbovitiya Capsules from Sri Lanka','Buy organic Heenbovitiya (Phyllanthus niruri) capsules and powder from Greenkart, Sri Lanka. Worldwide delivery. Order on WhatsApp or email.',body,web+prod+faq_ld(FAQ))

# ---- PRODUCT ----
PF=[("What is in it?","Heenbovitiya (Phyllanthus niruri) from Sri Lankan growers. Ask us for the ingredient list for the batch you are buying."),("Capsules or powder?","Both are available. Tell us which you want when you order."),("How do I take it?","Follow the directions on the pack and the advice of your doctor or pharmacist. We do not give medical advice.")]
body=f'''{bc('Heenbovitiya')}
<section class="sec"><div class="wrap feat">
<div class="feat-img"><img src="assets/product-heenbovitiya.webp" alt="Greenkart Heenbovitiya capsule bottle with purple Phyllanthus flowers" width="800" height="800" fetchpriority="high" /></div>
<div><h1>Heenbovitiya capsules and powder</h1><p class="latin">Phyllanthus niruri</p>
<p>Organic Heenbovitiya from Sri Lankan growers, prepared by Greenkart as capsules and as powder.</p>
<ul class="ticks"><li>Organic herb from Sri Lanka</li><li>Capsules or powder</li><li>Delivered worldwide</li><li>Wholesale available</li></ul>
<p><a class="btn" href="{WA}" target="_blank" rel="noopener">Order on WhatsApp</a> <a class="btn btn-ghost" href="{MAIL}">Order by email</a></p>
<p class="small">Price and delivery are confirmed with you before you pay.</p></div></div></section>
<section class="sec alt"><div class="wrap narrow"><h2>About the herb</h2>
<p>Heenbovitiya is the Sinhala name for <em>Phyllanthus niruri</em>, a small plant of tropical regions. It has a long history in Sri Lankan traditional herbal use, and is also known in other countries as stonebreaker or chanca piedra.</p>
<p>Greenkart does not claim that this product treats any condition. It is sold as a food supplement. Read the pack, and speak to your doctor or pharmacist before use, especially if you are pregnant, breastfeeding, have a medical condition or take medicine.</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>Product questions</h2><div class="faq">{faq_html(PF)}</div></div></section>
{CTA}'''
page('heenbovitiya.html','Heenbovitiya Capsules & Powder, Organic | Greenkart','Organic Heenbovitiya (Phyllanthus niruri) capsules and powder from Sri Lanka. Delivered worldwide. Order on WhatsApp or email Greenkart.',body,prod+faq_ld(PF)+crumbs([('Home',''),('Heenbovitiya','heenbovitiya.html')]),og=SITE+'/assets/og-image.jpg')

# ---- ORDERING ----
OF=[FAQ[3],FAQ[2],FAQ[4]]
body=f'''{bc('Ordering and shipping')}
<section class="page-hd"><div class="wrap"><h1>Ordering and shipping</h1><p class="lead">Order by WhatsApp or email. We confirm the price, delivery method and timing with you before you pay.</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>What to send us</h2><ul class="ticks"><li>The product and form: Heenbovitiya capsules or powder</li><li>How many you want</li><li>Your delivery country and address</li><li>Your name and phone number</li></ul>
<h2>Delivery</h2><p>Greenkart delivers worldwide from Sri Lanka. Delivery options, cost and time depend on your country, so we confirm them in your order message. Customs duties or import taxes in your country are paid by the buyer unless we agree otherwise.</p>
<h2>Wholesale</h2><p>We supply retailers, wellness brands and clinics. Email <a href="{MAIL}">hello@greenkartz.com</a> with your quantity and country.</p>
<h2>Questions</h2><div class="faq">{faq_html(OF)}</div></div></section>{CTA}'''
page('ordering-and-shipping.html','How to Order & Worldwide Shipping | Greenkart','Order Greenkart Heenbovitiya from Sri Lanka by WhatsApp or email. Worldwide delivery, price confirmed before you pay, wholesale available.',body,faq_ld(OF)+crumbs([('Home',''),('Ordering and shipping','ordering-and-shipping.html')]))

# ---- ABOUT ----
body=f'''{bc('About')}
<section class="page-hd"><div class="wrap"><h1>About Greenkart</h1><p class="lead">A Sri Lankan company bringing local herbs to customers around the world.</p></div></section>
<section class="sec"><div class="wrap feat"><div class="feat-img"><img src="assets/herbs-flatlay.webp" alt="Herbal dropper bottle resting among green tropical leaves" width="800" height="800" loading="lazy" /></div><div><p>Greenkart Pvt Ltd is a private limited company in Sri Lanka. We prepare herbal supplements from Sri Lankan botanicals, beginning with Heenbovitiya, and sell them to customers, retailers and clinics worldwide.</p>
<h2>What we stand for</h2><ul class="ticks"><li>Organic herbs from Sri Lankan growers</li><li>Plain, honest product information with no medical claims</li><li>Clear price and delivery before you pay</li><li>Fast replies on WhatsApp and email</li></ul>
<p><a class="btn" href="heenbovitiya.html">See our product</a></p></div></div></section>{CTA}'''
page('about.html','About Greenkart Pvt Ltd | Sri Lankan Herbal Supplements','Greenkart Pvt Ltd is a Sri Lankan company selling organic herbal supplements, starting with Heenbovitiya, to customers and wholesale buyers worldwide.',body,crumbs([('Home',''),('About','about.html')]))

# ---- CONTACT ----
body=f'''{bc('Contact')}
<section class="page-hd"><div class="wrap"><h1>Contact Greenkart</h1><p class="lead">Questions, orders and wholesale. We reply on WhatsApp and email, usually within a few hours.</p></div></section>
<section class="sec"><div class="wrap narrow"><div class="cards">
<a class="card" href="{WA}" target="_blank" rel="noopener"><h3>WhatsApp</h3><p>+94 75 707 1829</p><span>Chat now</span></a>
<a class="card" href="{MAIL}"><h3>Email</h3><p>hello@greenkartz.com</p><span>Write to us</span></a>
<a class="card" href="tel:+94757071829"><h3>Phone</h3><p>+94 75 707 1829</p><span>Call</span></a></div>
<p>Greenkart Pvt Ltd, Sri Lanka.</p></div></section>'''
page('contact.html','Contact Greenkart | WhatsApp, Email, Wholesale','Contact Greenkart Pvt Ltd in Sri Lanka by WhatsApp +94 75 707 1829 or email hello@greenkartz.com for orders, questions and wholesale.',body,ld({"@context":"https://schema.org","@type":"ContactPage","name":"Contact Greenkart","url":SITE+"/contact.html"})+crumbs([('Home',''),('Contact','contact.html')]))

# ---- 404 ----
page('404.html','Page not found | Greenkart','This page does not exist. Go back to the Greenkart home page.','<section class="page-hd"><div class="wrap"><h1>Page not found</h1><p class="lead">That page does not exist. <a href="index.html">Go to the home page</a> or <a href="heenbovitiya.html">see Heenbovitiya</a>.</p></div></section>')

# ---- sitemap, robots, llms ----
pages=['','heenbovitiya.html','ordering-and-shipping.html','about.html','contact.html']
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-23</lastmod></url>\n' for p in pages)+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
open('llms.txt','w').write(f'''# Greenkart

> Greenkart Pvt Ltd is a Sri Lankan company selling organic herbal supplements, starting with Heenbovitiya (Phyllanthus niruri) capsules and powder, with worldwide delivery. Orders are taken by WhatsApp and email, and price and delivery are confirmed before payment.

## Pages
- [Home]({SITE}/): overview, how ordering works, FAQ.
- [Heenbovitiya capsules and powder]({SITE}/heenbovitiya.html): the product, the herb and product questions.
- [Ordering and shipping]({SITE}/ordering-and-shipping.html): what to send, worldwide delivery, wholesale.
- [About]({SITE}/about.html): who Greenkart is.
- [Contact]({SITE}/contact.html): WhatsApp +94 75 707 1829, hello@greenkartz.com.

## Notes
- Food supplements. No medical claims are made. Customers should speak to a doctor or pharmacist before use.
''')
print('ok')
