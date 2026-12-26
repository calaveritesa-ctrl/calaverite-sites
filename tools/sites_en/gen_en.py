# -*- coding: utf-8 -*-
"""English home + sector pages in the new design, mirrored from the live Arabic pages in src/home/<x>/index.html.
Writes src/home/en/<x>/index.html. CSS is taken from the Arabic page and only patched for LTR, so the two stay in step.
(approvals/sites-en-sectors-rebuild-20261218; Sultan 18/12)"""
import os, re, json, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import icons  # SVG hairline icons — no text arrows/emoji (Sultan 24/12)
EXT, FWD, COPY = icons.ext('en'), icons.svg('e'), icons.copyright('en')
HOME = os.path.join(ROOT, 'src', 'home')

ADDR = 'Othman Bin Affan Road, Al Narjis, Riyadh'
FORM = 'https://forms.zoho.com/sultancalav1/form/Untitled/formperma/wwh3JuNwXO-XubRnVViKw6kSsGOtlzAgW2nFTNuw7OY?sector='
LAT700 = '@font-face{font-family:Plex;font-weight:700;font-display:swap;src:url(/fonts/plex-arabic-latin-700.woff2) format("woff2");unicode-range:U+0000-024F,U+2000-206F,U+2190-21FF}\n'
PRE700 = '<link rel="preload" href="/fonts/plex-arabic-latin-700.woff2" as="font" type="font/woff2" crossorigin>'
# English-only tuning shared by every page: tighter leading/tracking for Latin display type
EN_CSS = 'body{line-height:1.7}h1,h2,.state p,.end h2,.big,.rows b{letter-spacing:-.015em}.ar{font-family:Plex,Tahoma,sans-serif}'

HOLD_ORG = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Calaverite Holding Company", "alternateName": "شركة كالافيريت القابضة", "url": "https://calaverite.sa/en/", "logo": "https://calaverite.sa/img/icon.png", "legalName": "شركة كالافيريت القابضة", "email": "info@calaverite.sa", "vatID": "313093608700003", "identifier": {"@type": "PropertyValue", "propertyID": "Unified CR No.", "value": "7050541080"}, "address": {"@type": "PostalAddress", "streetAddress": "Othman Bin Affan Road, Al Narjis", "addressLocality": "Riyadh", "postalCode": "13324", "addressCountry": "SA"}, "subOrganization": [{"@type": "Organization", "name": "Management Consulting", "url": "https://consulting.calaverite.sa/en/"}, {"@type": "Organization", "name": "Retail & Commerce", "url": "https://retail.calaverite.sa/en/"}, {"@type": "Organization", "name": "Real Estate", "url": "https://calaverite.sa/en/sectors/real-estate"}, {"@type": "Organization", "name": "Contracting & Construction", "url": "https://calaverite.sa/en/sectors/construction"}, {"@type": "Organization", "name": "Events & Experiences", "url": "https://calaverite.sa/en/sectors/events"}, {"@type": "Organization", "name": "Culture & Creative Industries", "url": "https://calaverite.sa/en/sectors/culture"}]}, ensure_ascii=False)


def rd(p):
    return open(os.path.join(HOME, p, 'index.html'), encoding='utf-8').read()


def styles(src):
    """All <style> blocks of the Arabic page, verbatim."""
    return ''.join(re.findall(r'<style>.*?</style>', src, flags=re.S))


def script(src):
    return src[src.index('<script>\n'):src.rindex('</body>')]


def head(title, desc, url, alt_ar, og_img, og_alt, theme, icons, ld, extra='', xdef=None):
    x = '<link rel="alternate" hreflang="x-default" href="%s">' % xdef if xdef else ''
    return ('<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">\n'
            f'<link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="en" href="{url}">{x}\n'
            f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{og_alt}"><meta property="og:locale" content="en_GB"><meta property="og:locale:alternate" content="ar_SA"><meta property="og:site_name" content="Calaverite"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og_img}"><meta name="theme-color" content="{theme}">\n'
            f'{icons}<script type="application/ld+json">{ld}</script>\n{extra}{PRE700}\n')


def sector_css(src):
    css = styles(src)
    css = css.replace('/*CORM*/', '')
    css = css.replace('linear-gradient(to left,', 'linear-gradient(to right,')
    css = css.replace('.c .go::after{' + icons.after_arrow('ar') + '}', '.c .go::after{' + icons.after_arrow('en') + '}')
    css = css.replace('inset:auto -4vw 18% auto;', 'inset:auto auto 18% -4vw;')
    css = css.replace('@keyframes drift{from{transform:translateX(0)}to{transform:translateX(-6vw)}}', '@keyframes drift{from{transform:translateX(0)}to{transform:translateX(6vw)}}')
    css = css.replace('background:var(--ac);transform-origin:right}', 'background:var(--ac);transform-origin:left}')
    css = css.replace('</style>', EN_CSS + '</style>', 1)
    for a, b in ((icons.after_arrow('ar'), 0), ('translateX(-6vw)', 0), ('to left', 0)):
        assert a not in css, a
    return css


def sector_footer(key, label, mail, name, ar_href, home='https://calaverite.sa/en/', legal=None):
    legal = legal or ('<a href="https://calaverite.sa/en/privacy">Privacy</a><a href="https://calaverite.sa/en/governance">Governance</a><a href="https://calaverite.sa/en/about">About</a>')
    return f'''<footer class="gut" id="contact">
  <div class="in">
    <div class="top">
      <div class="rv">
        <a class="brand" href="{home}" aria-label="{name}"><img class="em" src="/i/em/e-{key}-w.svg" alt="" width="30" height="30"><span class="wm"><img src="/i/logo-w.svg" alt="Calaverite" width="720" height="68" loading="lazy"><span>{label}</span></span></a>
        <a class="mail" href="mailto:{mail}">{mail}</a>
      </div>
      <div class="rv" style="--d:2"><address>{ADDR}</address><a class="hold" href="https://calaverite.sa/en/">{name} is a sector of Calaverite Holding Company {EXT}</a></div>
    </div>
    <div class="low">
      <div><span>Calaverite Holding Company</span><span>CR No. 7050541080</span><span>VAT No. 313093608700003</span></div>
      <div>{legal}<a class="ar" href="{ar_href}" lang="ar" hreflang="ar">العربية</a><span>{COPY} 2026</span></div>
    </div>
  </div>
</footer>
'''


def sector_header(key, label, name, nav, home='https://calaverite.sa/en/'):
    return f'''</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header id="hd"><div class="in gut">
  <a class="brand" href="{home}" aria-label="{name} — home"><img class="em" src="/i/em/e-{key}-w.svg" alt="" width="30" height="30"><span class="wm"><img src="/i/logo-w.svg" alt="Calaverite" width="720" height="68"><span>{label}</span></span></a>
  <nav aria-label="Main">{nav}</nav>
</div></header>
'''


def holding_sector_page(slug, key, label, name, title_desc, theme, main, nav, extra=''):
    src = rd({'real-estate': 'realestate'}.get(slug, slug))
    url = f'https://calaverite.sa/en/sectors/{slug}'
    ar = f'/sectors/{slug}'
    icons = f'<link rel="icon" href="/i/em/fav/{key}.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/i/em/fav/{key}.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/i/em/fav/{key}-180.png">'
    h = head(f'{name} — Calaverite Holding', title_desc, url, 'https://calaverite.sa' + ar, 'https://calaverite.sa/img/og.png', 'Calaverite Holding Company', theme, icons, HOLD_ORG, extra)
    nav = nav + f'<a class="hm" href="https://calaverite.sa/en/">Holding {EXT}</a><a class="ar" href="{ar}" lang="ar" hreflang="ar">العربية</a>'
    return h + sector_css(src) + '\n' + sector_header(key, label, name, nav) + '<main id="main">\n' + main + '\n</main>\n' + sector_footer(key, label, *MAILS[slug], name, ar) + script(src) + '</body>\n</html>\n'


MAILS = {'real-estate': ('info@calaverite.sa',), 'construction': ('contracting@calaverite.sa',), 'events': ('info@calaverite.sa',), 'culture': ('info@calaverite.sa',)}

pages = {}

# ---------------- Real estate ----------------
pages['realestate'] = holding_sector_page(
    'real-estate', 'realestate', 'REAL ESTATE', 'Calaverite Real Estate',
    'Calaverite Real Estate, a sector of Calaverite Holding. Assessing real estate development and partnership opportunities; we do not provide brokerage or property marketing. Who we work with: landowners, developers and licensed real estate brokers.',
    '#1d1d1f',
    '''<section class="hero split" aria-label="Real Estate">
  <div class="ph"><picture><img class="bg" src="/i/s-re-1800.webp" srcset="/i/s-re-900.webp 900w, /i/s-re-1800.webp 1800w" sizes="(max-width:860px) 100vw, 50vw" alt="" width="1800" height="2242" fetchpriority="high"></picture></div>
  <div class="txt gut">
    <span class="kick">Real Estate</span>
    <h1 data-split><span class="l">Considered decisions</span> <span class="l">in real estate.</span></h1>
    <p class="sub">Real estate development and investment, in partnership with landowners and investors.</p>
    <div class="cta"><a class="btn" href="#request"><span>Submit an opportunity</span></a><a class="btn o" href="#scope"><span>Areas of work</span></a></div>
  </div>
</section><section class="sec g gut" id="scope"><div class="in"><h2 class="rv">Areas of work</h2><div class="cards"><div class="c rv" style="--d:0"><h3>Land development</h3><p>Residential projects, from study to handover.</p></div><div class="c rv" style="--d:1"><h3>Commercial investment</h3><p>Commercial assets chosen for their long-term return.</p></div><div class="c rv" style="--d:2"><h3>Partnering with owners</h3><p>Joint development of land held by owners and investors.</p></div></div></div></section><section class="state gut" id="approach"><div class="in solo"><h2 class="rv" style="color:#fff">Approach</h2>
<ol class="steps rv" style="--d:1"><li><b>Study</b><span>Site, demand and feasibility before any commitment.</span></li><li><b>Structure</b><span>Partnership and governance for every project.</span></li><li><b>Deliver</b><span>With classified contractors, under the holding company’s oversight.</span></li></ol></div></section><section class="sec w gut lt" id="request"><div class="in"><h2 class="rv">Have a real estate opportunity?</h2><p class="lede rv" style="--d:1">We receive land offers and partnership and investment requests.</p>
<div class="cta rv" style="--d:2"><a class="btn" href="mailto:info@calaverite.sa?subject=Real%20estate%20opportunity">Send the opportunity</a></div>
<p class="fine rv" style="--d:3">We do not provide brokerage or property marketing.</p></div></section>''',
    '<a class="hm" href="#scope">Areas of work</a><a class="hm" href="#approach">Approach</a><a href="#request">Contact</a>',
    '<link rel="preload" as="image" href="/i/s-re-1800.webp" imagesrcset="/i/s-re-900.webp 900w, /i/s-re-1800.webp 1800w" imagesizes="(max-width:860px) 100vw, 50vw">\n')

# ---------------- Construction ----------------
pages['construction'] = holding_sector_page(
    'construction', 'construction', 'CONSTRUCTION', 'Calaverite Contracting &amp; Construction',
    'Calaverite Contracting &amp; Construction, a sector of Calaverite Holding. We receive requests for infrastructure, urban and residential development projects, and assign their delivery to classified contractors and licensed engineering offices, following it through. Who we work with: project owners and developers in the public and private sectors.',
    '#1d1d1f',
    f'''<section class="hero split" aria-label="Contracting &amp; Construction">
  <div class="ph"><picture><img class="bg" src="/i/s-con-1800.webp" srcset="/i/s-con-900.webp 900w, /i/s-con-1800.webp 1800w" sizes="(max-width:860px) 100vw, 50vw" alt="" width="1800" height="2242" fetchpriority="high"></picture></div>
  <div class="txt gut">
    <span class="kick">Contracting &amp; Construction</span>
    <h1 data-split><span class="l">Managing</span> <span class="l">construction projects.</span></h1>
    <p class="sub">Infrastructure, urban and residential development, on behalf of owners and developers.</p>
    <div class="cta"><a class="btn" href="{FORM}construction" rel="noopener"><span>Send a project request</span></a><a class="btn o" href="#scope"><span>Scope</span></a></div>
  </div>
</section><section class="sec g gut" id="scope"><div class="in"><h2 class="rv">Scope</h2><div class="cards"><div class="c rv" style="--d:0"><h3>Project coordination</h3><p>Scope, schedule and cost on the owner’s behalf, with regular reporting.</p></div><div class="c rv" style="--d:1"><h3>Delivery through classified contractors</h3><p>Prequalifying and selecting contractors, and following the construction contracts through.</p></div><div class="c rv" style="--d:2"><h3>Handover follow-through</h3><p>Delivery and handover through licensed engineering supervision offices.</p></div></div><p class="fine rv">Engineering and contracting works are carried out by entities holding the required licences and statutory classification.</p></div></section><section class="end gut" id="request"><div class="in"><h2 class="rv">Have a project?</h2><p class="rv lede" style="--d:1">Send the project type, its location and an indicative budget, and we reply within two business days.</p><div class="cta rv" style="--d:2"><a class="btn" href="{FORM}construction" rel="noopener"><span>Send a project request</span></a><a class="btn o" href="mailto:contracting@calaverite.sa"><span>contracting@calaverite.sa</span></a></div></div></section>''',
    '<a class="hm" href="#scope">Scope</a><a href="#request">Contact</a>',
    '<link rel="preload" as="image" href="/i/s-con-1800.webp" imagesrcset="/i/s-con-900.webp 900w, /i/s-con-1800.webp 1800w" imagesizes="(max-width:860px) 100vw, 50vw">\n')

# ---------------- Events ----------------
pages['events'] = holding_sector_page(
    'events', 'events', 'EVENTS', 'Calaverite Events & Experiences',
    'Calaverite Events & Experiences, a sector of Calaverite Holding. Corporate events and brand activations, produced with licensed partners. Who we work with: companies, brands and public entities.',
    '#1d1d1f',
    f'''<section class="hero type" aria-label="Events &amp; Experiences">
  <span class="ghost" aria-hidden="true">Presence</span>
  <div class="txt gut"><div class="in">
    <span class="kick">Events &amp; Experiences</span>
    <h1 data-split><span class="l">We create presence.</span></h1>
    <p class="sub">Corporate events and brand activations, produced with licensed partners.</p>
    <div class="cta"><a class="btn" href="{FORM}events" rel="noopener"><span>Send an event request</span></a><a class="btn o" href="#scope"><span>Scope</span></a></div>
  </div></div>
  <span class="rule" aria-hidden="true"></span>
</section><section class="sec g gut" id="scope"><div class="in"><h2 class="rv">Scope</h2><div class="cards"><div class="c rv" style="--d:0"><h3>Corporate events</h3><p>Forums, conferences and corporate occasions, from concept to the day itself.</p></div><div class="c rv" style="--d:1"><h3>Brand activations</h3><p>Launches and field activations.</p></div><div class="c rv" style="--d:2"><h3>Cultural programmes</h3><p>Programmes and content for a defined audience.</p></div></div><p class="fine rv">Every event is delivered once the required licences and permits have been obtained from the competent authorities.</p></div></section><section class="end gut" id="request"><div class="in"><h2 class="rv">Have an event?</h2><p class="rv lede" style="--d:1">Send its type, date, city and expected attendance, and we reply within two business days.</p><div class="cta rv" style="--d:2"><a class="btn" href="{FORM}events" rel="noopener"><span>Send an event request</span></a><a class="btn o" href="mailto:info@calaverite.sa?subject=Event"><span>info@calaverite.sa</span></a></div></div></section>''',
    '<a class="hm" href="#scope">Scope</a><a href="#request">Contact</a>')

# ---------------- Culture ----------------
pages['culture'] = holding_sector_page(
    'culture', 'culture', 'CULTURE', 'Calaverite Culture & Creative Industries',
    'Calaverite Culture & Creative Industries, a sector of Calaverite Holding. Partnerships in content, the arts and the creative industries with organisations that share our long-term view. Who we work with: cultural institutions, creators and sponsors.',
    '#1d1d1f',
    f'''<section class="hero type" aria-label="Culture &amp; Creative Industries">
  <span class="ghost" aria-hidden="true">Art</span>
  <div class="txt gut"><div class="in">
    <span class="kick">Culture &amp; Creative Industries</span>
    <h1 data-split><span class="l">Culture is an asset.</span></h1>
    <p class="sub">Partnerships in content, the arts and the creative industries.</p>
    <div class="cta"><a class="btn" href="{FORM}culture" rel="noopener"><span>Send a partnership request</span></a><a class="btn o" href="#scope"><span>Scope</span></a></div>
  </div></div>
  <span class="rule" aria-hidden="true"></span>
</section><section class="sec g gut" id="scope"><div class="in"><h2 class="rv">Scope</h2><div class="cards"><div class="c rv" style="--d:0"><h3>Content &amp; media</h3><p>Content partnerships with a Saudi identity.</p></div><div class="c rv" style="--d:1"><h3>The arts</h3><p>Programmes and projects with artists and cultural institutions.</p></div><div class="c rv" style="--d:2"><h3>Talent &amp; creators</h3><p>Developing creative talent into sustainable careers.</p></div></div></div></section><section class="end gut" id="request"><div class="in"><h2 class="rv">A cultural partnership?</h2><p class="rv lede" style="--d:1">Send your organisation type, the subject of the partnership and its scope, and we reply within two business days.</p><div class="cta rv" style="--d:2"><a class="btn" href="{FORM}culture" rel="noopener"><span>Send a partnership request</span></a><a class="btn o" href="mailto:info@calaverite.sa?subject=Cultural%20partnership"><span>info@calaverite.sa</span></a></div></div></section>''',
    '<a class="hm" href="#scope">Scope</a><a href="#request">Contact</a>')

# ---------------- Consulting (consulting.calaverite.sa/en/) ----------------
src = rd('consulting')
cons_desc = 'Calaverite Consulting helps business owners and growing companies make clearer decisions on profitability, operations and governance. Based in Riyadh, serving businesses across Saudi Arabia. Start with the advisory session.'
cons_ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "@id": "https://consulting.calaverite.sa/#org", "name": "Calaverite Consulting", "alternateName": "كالافيريت للاستشارات الإدارية", "url": "https://consulting.calaverite.sa/en/", "logo": "https://consulting.calaverite.sa/img/icon.png", "email": "consulting@calaverite.sa", "inLanguage": "en", "description": "Calaverite Consulting, a sector of Calaverite Holding, helps business owners and growing companies make clearer decisions on profitability, operations and governance. Based in Riyadh, serving businesses across Saudi Arabia.", "address": {"@type": "PostalAddress", "streetAddress": "Othman Bin Affan Road, Al Narjis", "addressLocality": "Riyadh", "postalCode": "13324", "addressCountry": "SA"}, "areaServed": {"@type": "Country", "name": "Saudi Arabia"}, "sameAs": ["https://x.com/calaverite_sa"], "parentOrganization": {"@type": "Organization", "name": "Calaverite Holding Company", "url": "https://calaverite.sa/en/", "vatID": "313093608700003"}}, ensure_ascii=False)
h = head('Calaverite Consulting — management consulting firm in Riyadh', cons_desc, 'https://consulting.calaverite.sa/en/', 'https://consulting.calaverite.sa/',
         'https://consulting.calaverite.sa/img/og.png', 'Calaverite Consulting', '#12283F',
         '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/icon.png">', cons_ld,
         '<link rel="preload" as="image" href="/i/s-consult-2400.webp" imagesrcset="/i/s-consult-1400.webp 1400w, /i/s-consult-2400.webp 2400w" imagesizes="100vw" media="(min-width:701px)">\n<link rel="preload" as="image" href="/i/s-consult-m-900.webp" media="(max-width:700px)">\n',
         xdef='https://consulting.calaverite.sa/')
nav = '<a class="hm" href="#ways">Ways to work</a><a class="hm" href="#method">Method</a><a class="hm" href="#insights">Insights</a><a href="/en/advisory#book">Book</a><a class="hm" href="https://calaverite.sa/en/">Holding ' + EXT + '</a><a class="ar" href="/" lang="ar" hreflang="ar">العربية</a>'
main = '''<section class="hero" style="--dim:.72" aria-label="Calaverite Consulting">
  <picture>
    <source media="(max-width:700px)" srcset="/i/s-consult-m-900.webp">
    <img class="bg" src="/i/s-consult-2400.webp" srcset="/i/s-consult-1400.webp 1400w, /i/s-consult-2400.webp 2400w" sizes="100vw" alt="" width="2400" height="1350" fetchpriority="high">
  </picture>
  <div class="txt gut"><div class="in">
    <span class="kick">Calaverite Consulting</span>
    <h1 data-split><span class="l">One clear decision,</span> <span class="l">in writing within 48 hours.</span></h1>
    <p class="sub">For decision-makers in mid-sized and large businesses.</p>
    <div class="cta"><a class="btn" href="/en/advisory#book"><span>Book the advisory session</span></a><a class="btn o" href="#ways"><span>Ways to work</span></a></div>
  </div></div>
  <div class="cue" aria-hidden="true"></div>
</section><section class="state gut"><div class="in"><div class="num rv">48<small>hours</small><i></i></div><p class="rv" style="--d:2">From the session to a written decision memo.</p></div></section><section class="sec g gut" id="ways"><div class="in"><h2 class="rv">Three ways to work with us.</h2><div class="cards"><a class="c rv tall" style="--d:0" href="/en/advisory"><h3>Advisory Session</h3><div class="pr">SAR 7,500<small>excl. VAT · SAR 8,625 incl. VAT</small></div><p>75 minutes on one decision, and a decision memo within 48 hours.</p><span class="go">Book the session</span></a><a class="c rv tall" style="--d:1" href="/en/diagnostic"><h3>Diagnostic &amp; Assessment</h3><div class="pr">From SAR 120,000<small>excl. VAT</small></div><p>Your business across six areas, with a report and a roadmap.</p><span class="go">Request the diagnostic</span></a><a class="c rv tall" style="--d:2" href="/en/membership"><h3>Annual Membership</h3><div class="pr">From SAR 180,000<small>a year, excl. VAT</small></div><p>A monthly steering committee, with part of the fee linked to results.</p><span class="go">Membership</span></a></div></div></section><section class="sec w gut" id="axes"><div class="in"><h2 class="rv">Six areas, measured on evidence.</h2><div class="words rv" style="--d:1">
<div>Strategy</div><div>Finance &amp; liquidity</div><div>Sales &amp; customers</div><div>Operations</div><div>Organisation &amp; people</div><div>Governance &amp; risk</div></div></div></section><section class="state gut" id="method"><div class="in solo"><h2 class="rv" style="color:#fff">Every stage ends in a written output.</h2>
<ol class="steps rv" style="--d:1"><li><b>We read the decision</b><span>Decision memo</span></li><li><b>We diagnose the business</b><span>Assessment report and roadmap</span></li><li><b>We follow implementation</b><span>Monthly report</span></li></ol></div></section><section class="sec g gut" id="insights"><div class="in"><h2 class="rv">Insights</h2><div class="cards"><a class="c rv" style="--d:0" href="/insights/liquidity-before-financing" hreflang="ar"><h3>How to check liquidity before you seek financing</h3><p>Article · in Arabic</p><span class="go">Read the article</span></a><a class="c rv" style="--d:1" href="/insights/owner-guide" hreflang="ar"><h3>The business owner’s guide</h3><p>Guide · in Arabic</p><span class="go">Read the guide</span></a></div><p class="fine rv">Our services are management consulting. We do not advise on securities or corporate finance, arrange offerings or financing, introduce clients to financiers, or take commission from any financier. We do not issue valuation reports on businesses or shareholdings, and we do not provide accounting, audit or tax advisory services. Anything that requires these is referred to a licensed provider.</p></div></section><section class="end gut" id="book"><div class="in"><h2 class="rv">Start with one session.</h2><p class="rv lede" style="--d:1">Five short questions in the request form, and we reply within one business day.</p><div class="cta rv" style="--d:2"><a class="btn" href="/en/advisory#book"><span>Request the session</span></a><a class="btn o" href="mailto:consulting@calaverite.sa"><span>consulting@calaverite.sa</span></a></div></div></section>'''
pages['consulting'] = (h + sector_css(src) + '\n' + sector_header('consulting', 'CONSULTING', 'Calaverite Consulting', nav, '/en/') + '<main id="main">\n' + main + '\n</main>\n'
                       + sector_footer('consulting', 'CONSULTING', 'consulting@calaverite.sa', 'Calaverite Consulting', '/', '/en/', '<a href="/en/terms">Terms</a><a href="/en/privacy">Privacy</a><a href="/en/about">About</a>')
                       + script(src).replace("location.replace('/advisory#book')", "location.replace('/en/advisory#book')") + '</body>\n</html>\n')

# ---------------- Retail (retail.calaverite.sa/en/) ----------------
src = rd('retail')
ret_desc = 'Calaverite Retail &amp; Commerce builds and operates consumer brands, from product development to digital commerce and distribution.'
ret_ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Calaverite Retail & Commerce", "alternateName": "كالافيريت — التجزئة والتجارة", "url": "https://retail.calaverite.sa/en/", "logo": "https://retail.calaverite.sa/img/icon.png", "parentOrganization": {"@type": "Organization", "name": "Calaverite Holding Company", "url": "https://calaverite.sa/en/", "vatID": "313093608700003"}}, ensure_ascii=False)
h = head('Calaverite Retail &amp; Commerce', ret_desc, 'https://retail.calaverite.sa/en/', 'https://retail.calaverite.sa/', 'https://retail.calaverite.sa/img/og.png', 'Calaverite Retail &amp; Commerce', '#1d1d1f',
         '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/icon.png">', ret_ld,
         '<link rel="preload" as="image" href="/i/s-retail-2400.webp" imagesrcset="/i/s-retail-1400.webp 1400w, /i/s-retail-2400.webp 2400w" imagesizes="100vw" media="(min-width:701px)">\n<link rel="preload" as="image" href="/i/s-retail-m-900.webp" media="(max-width:700px)">\n')
nav = '<a class="hm" href="#verite" lang="fr">VÉRITÉ</a><a class="hm" href="#trade">For retailers</a><a href="#contact">Contact</a><a class="hm" href="https://calaverite.sa/en/">Holding ' + EXT + '</a><a class="ar" href="/" lang="ar" hreflang="ar">العربية</a>'
main = '''<section class="hero" style="--dim:.42" aria-label="Calaverite Retail &amp; Commerce">
  <picture>
    <source media="(max-width:700px)" srcset="/i/s-retail-m-900.webp">
    <img class="bg" src="/i/s-retail-2400.webp" srcset="/i/s-retail-1400.webp 1400w, /i/s-retail-2400.webp 2400w" sizes="100vw" alt="Close-up of the VÉRITÉ NOIR label" width="2400" height="1350" fetchpriority="high">
  </picture>
  <div class="txt gut"><div class="in">
    <span class="kick">Calaverite Retail &amp; Commerce</span>
    <h1 data-split><span class="l">We build the brands</span> <span class="l">we own.</span></h1>
    <p class="sub">The first is <span lang="fr">VÉRITÉ</span>, a private perfume house.</p>
    <div class="cta"><a class="btn" href="#trade"><span>For retailers</span></a></div>
  </div></div>
  <div class="cue" aria-hidden="true"></div>
</section><section class="state gut" id="verite"><div class="in two">
<div><p class="rv" lang="fr" style="font-family:Corm,serif;font-weight:600;font-size:clamp(56px,8vw,120px);letter-spacing:.08em;line-height:1">VÉRITÉ</p>
<p class="rv" style="--d:1;margin-top:28px">Five fragrances, one collection.</p>
<p class="rv" style="--d:2;font-family:Plex,sans-serif;font-weight:400;font-size:15px;letter-spacing:.24em;color:#c7c7cc;margin-top:22px;line-height:2;max-width:none">SIGNATURE · EMBER · ONYX · AURUM · NOIR</p>
</div>
<picture class="rv" style="--d:2;max-width:520px;width:100%;justify-self:center"><source media="(max-width:860px)" srcset="/i/verite-five-800.webp"><img src="/i/verite-five-1500.webp" alt="The five VÉRITÉ fragrances: EMBER, AURUM, ONYX, NOIR and SIGNATURE" width="1500" height="1500" loading="lazy" decoding="async"></picture>
</div></section><section class="sec w gut lt" id="trade"><div class="in two">
<h2 class="rv" style="margin:0">For specialist retailers</h2>
<div class="rv" style="--d:1"><p class="lede"><span lang="fr">VÉRITÉ</span> is available to specialist perfume retailers by direct agreement.</p>
<div class="cta"><a class="btn" href="mailto:retail@calaverite.sa?subject=VERITE%20-%20Supply">Request supply</a></div></div>
</div></section>'''
pages['retail'] = (h + sector_css(src) + '\n' + sector_header('retail', 'RETAIL', 'Calaverite Retail &amp; Commerce', nav, '/en/') + '<main id="main">\n' + main + '\n</main>\n'
                   + sector_footer('retail', 'RETAIL', 'retail@calaverite.sa', 'Calaverite Retail &amp; Commerce', '/', '/en/') + script(src) + '</body>\n</html>\n')

# ---------------- Holding home (calaverite.sa/en/) ----------------
src = rd('holding')
css = styles(src)
css = css.replace('<style>\n', '<style>\n' + LAT700, 1)
css = css.replace('.card:hover .nm i{transform:translateX(-6px)}', '.card:hover .nm i{transform:translateX(6px)}')
css = css.replace('font-size:24cqi;', 'font-size:17cqi;')
css = css.replace('.close .ring{width:auto;height:auto;display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;direction:rtl;text-align:right}',
                  '.close .ring{width:auto;height:auto;display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;direction:ltr;text-align:left}')
css = css.replace('.close .nw::before{display:inline-block;margin:0 0 0 10px}', '.close .nw::before{display:inline-block;margin:0 10px 0 0}')
# English headline: three lines cross-fade in one grid cell; Latin lines are longer, so they wrap (balanced) at a smaller size
css = css.replace('</style>', EN_CSS + 'h1{font-size:clamp(38px,6.6vw,112px);line-height:1.06}.rot span{white-space:normal;text-wrap:balance;max-width:13ch;margin-inline:auto}.state p{max-width:20ch}</style>', 1)
for a in ('translateX(-6px)', 'direction:rtl', 'margin:0 0 0 10px}@'):
    pass
h = head('Calaverite Holding', 'Calaverite Holding is a Saudi group based in Riyadh, running sectors in consulting, retail, real estate, events, culture, and contracting &amp; construction.',
         'https://calaverite.sa/en/', 'https://calaverite.sa/', 'https://calaverite.sa/img/og.png', 'Calaverite Holding Company', '#1d1d1f',
         '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/icon.png">', HOLD_ORG,
         '<link rel="preload" as="image" href="/h/hero-2400.webp" imagesrcset="/h/hero-1400.webp 1400w, /h/hero-2400.webp 2400w" imagesizes="100vw" media="(min-width:701px)">\n<link rel="preload" as="image" href="/h/hero-m-900.webp" media="(max-width:700px)">\n')
body = '''</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header id="hd"><div class="in gut">
  <a href="/en/" aria-label="Calaverite Holding"><img class="logo lk" src="/i/em/l-mono-w.svg" alt="Calaverite" width="906" height="128"></a>
  <nav aria-label="Main">
    <a class="hm" href="#sectors">Sectors</a>
    <a class="hm" href="#gov">Governance</a>
    <a href="/en/leadership">Leadership</a>
    <a href="#contact">Contact</a>
    <a class="ar" href="/" lang="ar" hreflang="ar">العربية</a>
  </nav>
</div></header>

<main id="main">
<section class="hero" aria-label="Calaverite Holding">
  <picture>
    <source media="(max-width:700px)" srcset="/h/hero-m-900.webp">
    <img class="bg" src="/h/hero-2400.webp" srcset="/h/hero-1400.webp 1400w, /h/hero-2400.webp 2400w" sizes="100vw" alt="" width="2400" height="1355" fetchpriority="high">
  </picture>
  <div class="txt gut">
    <img class="emh" src="/i/em/e-mono-w-full.svg" alt="" width="72" height="72"><img class="mark" src="/h/logo-white.svg" alt="" width="720" height="68">
    <h1 class="rot" aria-label="We build what lasts"><span>We build what lasts</span><span aria-hidden="true">We lay foundations for what follows</span><span aria-hidden="true">Value is built</span></h1>
    <p class="sub">Calaverite Holding Company · Riyadh</p>
  </div>
  <div class="cue" aria-hidden="true"></div>
</section>

<section class="state gut" aria-label="The holding company">
  <div class="in">
    <div class="num rv"><span id="count">6</span><small>sectors</small></div>
    <p class="rv" style="--d:2">We found companies and build them until they stand on their own.</p>
  </div>
</section>

<section class="sect gut" id="sectors">
  <div class="in">
    <h2 class="rv">Sectors</h2>
    <div class="grid">
      <a class="card rv" style="--acc:#1B3A5C" href="https://consulting.calaverite.sa/en/"><img src="/h/consulting-900.webp" srcset="/h/consulting-600.webp 600w, /h/consulting-900.webp 900w" sizes="(max-width:600px) 100vw, (max-width:980px) 50vw, 410px" alt="" width="900" height="1125" loading="lazy" decoding="async"><span class="nm">Management Consulting<i aria-hidden="true">''' + FWD + '''</i></span></a>
      <div class="card rv" style="--d:1;--acc:#8A6A3D"><img src="/h/retail-900.webp" srcset="/h/retail-600.webp 600w, /h/retail-900.webp 900w" sizes="(max-width:600px) 100vw, (max-width:980px) 50vw, 410px" alt="" width="900" height="1125" loading="lazy" decoding="async"><a class="nm stretch" href="https://retail.calaverite.sa/en/">Retail &amp; Commerce<i aria-hidden="true">''' + FWD + '''</i></a></div>
      <a class="card rv" style="--d:2;--acc:#2F5D50" href="/en/sectors/real-estate"><img src="/h/realestate-900.webp" srcset="/h/realestate-600.webp 600w, /h/realestate-900.webp 900w" sizes="(max-width:600px) 100vw, (max-width:980px) 50vw, 410px" alt="" width="900" height="1125" loading="lazy" decoding="async"><span class="nm">Real Estate<i aria-hidden="true">''' + FWD + '''</i></span></a>
      <a class="card rv" style="--acc:#9C4A26" href="/en/sectors/construction"><img src="/h/construction-900.webp" srcset="/h/construction-600.webp 600w, /h/construction-900.webp 900w" sizes="(max-width:600px) 100vw, (max-width:980px) 50vw, 410px" alt="" width="900" height="1125" loading="lazy" decoding="async"><span class="nm">Contracting &amp; Construction<i aria-hidden="true">''' + FWD + '''</i></span></a>
      <a class="card type light rv" style="--d:1;--acc:#4A3A8C" href="/en/sectors/events"><b aria-hidden="true">Presence</b><span class="nm">Events &amp; Experiences<i aria-hidden="true">''' + FWD + '''</i></span></a>
      <a class="card type dark rv" style="--d:2;--acc:#7A2335" href="/en/sectors/culture"><b aria-hidden="true">Art</b><span class="nm">Culture &amp; Creative Industries<i aria-hidden="true">''' + FWD + '''</i></span></a>
    </div>
  </div>
</section>

<section class="gov gut" id="gov">
  <div class="in">
    <div>
      <h2 class="rv">One governance for every sector.</h2>
      <ul class="rv" style="--d:2">
        <li>A written governance charter</li>
        <li>A delegation-of-authority matrix</li>
        <li>A conflict-of-interest policy</li>
      </ul>
      <a class="more" href="/en/governance">Governance framework ''' + FWD + '''</a>
    </div>
    <svg class="hub draw" id="hub" viewBox="0 0 400 400" role="img" aria-label="Six sectors linked to one centre"></svg>
  </div>
</section>
</main>

<section class="close gut" aria-label="Calaverite Holding and its sectors">
  <div class="in rv">
    <div class="ring">
      <img class="emx" src="/i/em/e-color.svg" alt="The Calaverite emblem: the holding company at the centre of its six sectors" width="180" height="180" loading="lazy">
      <a class="p ne" style="--c:#1B3A5C" href="https://consulting.calaverite.sa/en/">Management Consulting</a>
      <a class="p e" style="--c:#2F5D50" href="/en/sectors/real-estate">Real Estate</a>
      <a class="p se" style="--c:#9C4A26" href="/en/sectors/construction">Contracting &amp; Construction</a>
      <a class="p sw" style="--c:#4A3A8C" href="/en/sectors/events">Events &amp; Experiences</a>
      <a class="p w" style="--c:#7A2335" href="/en/sectors/culture">Culture &amp; Creative Industries</a>
      <a class="p nw" style="--c:#8A6A3D" href="https://retail.calaverite.sa/en/">Retail &amp; Commerce</a>
    </div>
    <img class="wmk" src="/i/em/wordmark.svg" alt="CALAVERITE" width="720" height="68" loading="lazy">
    <p class="cap">Calaverite Holding Company</p>
  </div>
</section>

<footer class="gut" id="contact">
  <div class="in">
    <div class="top">
      <div class="rv">
        <img class="flk" src="/i/em/l-mono-w.svg" alt="Calaverite" width="906" height="128" loading="lazy"><p class="big">Contact the holding company</p>
        <a class="mail" href="mailto:info@calaverite.sa">info@calaverite.sa</a>
      </div>
      <address class="rv" style="--d:2">''' + ADDR + '''</address>
    </div>
    <div class="low">
      <div>
        <span>Calaverite Holding Company</span>
        <span>CR No. 7050541080</span>
        <span>VAT No. 313093608700003</span>
      </div>
      <div>
        <a href="/en/privacy">Privacy</a>
        <a href="/en/governance">Governance</a>
        <a href="/en/leadership">Leadership</a>
        <a href="/en/about">About</a>
        <a class="ar" href="/" lang="ar" hreflang="ar">العربية</a>
        <span>''' + COPY + ''' 2026</span>
      </div>
    </div>
  </div>
</footer>


'''
pages['holding'] = h + css + '\n' + body + src[src.index('<script>\n'):]

# ---------------- Leadership (calaverite.sa/en/leadership) ----------------
src = rd('leadership')
css = styles(src).replace('<style>\n', '<style>\n' + LAT700, 1).replace('</style>', EN_CSS + '</style>', 1)
person = json.dumps({"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": "en", "url": "https://calaverite.sa/en/leadership", "mainEntity": {"@type": "Person", "@id": "https://calaverite.sa/leadership#person", "name": "Sultan Ayed Aldalbahi", "alternateName": "سلطان عايد الدلبحي", "jobTitle": "Co-Founder and Chief Executive Officer", "worksFor": {"@type": "Organization", "name": "Calaverite Holding Company", "url": "https://calaverite.sa/en/"}, "image": "https://calaverite.sa/img/sultan-aldalbahi.jpg", "url": "https://calaverite.sa/en/leadership"}}, ensure_ascii=False)
ltitle = 'Sultan Ayed Aldalbahi — Chief Executive Officer, Calaverite Holding'
ldesc = 'Sultan Ayed Aldalbahi, co-founder and Chief Executive Officer of Calaverite Holding. His career record since 2014 and his memberships.'
h = head(ltitle, ldesc, 'https://calaverite.sa/en/leadership', 'https://calaverite.sa/leadership', 'https://calaverite.sa/img/og.png', 'Calaverite Holding Company', '#1d1d1f',
         '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/icon.png">', HOLD_ORG + '</script><script type="application/ld+json">' + person)
body = '''</head>
<body>
<header><div class="in gut">
  <a href="/en/" aria-label="Calaverite Holding"><img class="logo lk" src="/i/em/l-mono-w.svg" alt="Calaverite" width="906" height="128"></a>
  <nav aria-label="Main">
    <a class="hm" href="/en/#sectors">Sectors</a>
    <a class="hm" href="/en/#gov">Governance</a>
    <a href="/en/leadership" aria-current="page">Leadership</a>
    <a href="/en/#contact">Contact</a>
    <a class="ar" href="/leadership" lang="ar" hreflang="ar">العربية</a>
  </nav>
</div></header>

<main>
<section class="top gut">
  <div class="in">
    <img class="rv" src="/h/ceo-674.webp" alt="Sultan Ayed Aldalbahi" width="674" height="843" fetchpriority="high">
    <div class="rv" style="--d:2">
      <p class="kicker">Leadership</p>
      <h1>Sultan Ayed Aldalbahi</h1>
      <p class="role">Founder and Chief Executive Officer — Calaverite Holding Company</p>
      <p class="lede">He has led companies in real estate, contracting and services, and today leads Calaverite Holding and its six sectors under one governance framework.</p>
    </div>
  </div>
</section>

<section class="band light gut" aria-labelledby="career">
  <div class="in">
    <h2 id="career" class="rv">Career</h2>
    <ul class="rows">
      <li class="rv"><b>Majdoul Real Estate</b><span class="r">Chief Executive Officer</span><span class="y">2020–2022<span class="tag">Former</span></span></li>
      <li class="rv"><b>Othoob United Group</b><span class="r">Co-Founder and Chief Executive Officer<small>Led a field operations team</small></span><span class="y">2016–2020<span class="tag">Former</span></span></li>
      <li class="rv"><b>Azoum United Contracting</b><span class="r">Partner and Vice President, Business Development — Led client relationships and project origination</span><span class="y">2022–2025<span class="tag">Former</span></span></li>
    </ul>
  </div>
</section>

<section class="band dark gut" aria-labelledby="now">
  <div class="in">
    <h2 id="now" class="rv">Current positions</h2>
    <ul class="rows">
      <li class="rv"><b>Calaverite Holding Company</b><span class="r">Co-Founder and Chief Executive Officer</span><span class="y"><span class="tag now">Current</span></span></li>
      <li class="rv"><b>Arabian Management Company</b><span class="r">Board Member</span><span class="y"><span class="tag now">Current</span></span></li>
      <li class="rv"><b>Saudi-Cambodian Business Council</b><span class="r">Member<small>Federation of Saudi Chambers</small></span><span class="y"><span class="tag now">Current</span></span></li>
    </ul>
  </div>
</section>
</main>

<footer class="gut"><div class="in"><div style="flex:0 0 100%"><img class="flk" src="/i/em/l-mono-w.svg" alt="Calaverite" width="906" height="128" loading="lazy" style="width:185px;margin:0 0 8px"></div>
  <div><span>Calaverite Holding Company</span><span>CR No. 7050541080</span><span>VAT No. 313093608700003</span></div>
  <div><a href="/en/">Home</a><a href="/en/privacy">Privacy</a><a class="ar" href="/leadership" lang="ar" hreflang="ar">العربية</a><span>''' + COPY + ''' 2026</span></div>
</div></footer>

'''
pages['leadership'] = h + css + '\n' + body + src[src.index('<script>\n'):]

for k, v in pages.items():
    d = os.path.join(HOME, 'en', k)
    os.makedirs(d, exist_ok=True)
    assert 'dir="rtl"' not in v and 'ic-w' not in v and 'ic-nw' not in v, k
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(v)
    print('wrote', k, len(v))
