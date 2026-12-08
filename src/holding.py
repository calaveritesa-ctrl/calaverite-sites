import core
from core import t, logo, page, finish, phero, zoho_form
from data import SECTORS
SITE=dict(key='holding',url='https://calaverite.sa/',sub='HOLDING COMPANY',ac='#1d1d1f',ac2='#000',acs='#f5f5f7',
  images=['riyadh-kingdom.jpg','sultan-aldalbahi.jpg']+[s['img'] for s in SECTORS],
  legal_links=[('privacy.html',None)],
  redirects='/advisory https://consulting.calaverite.sa/advisory 301\n/en/advisory https://consulting.calaverite.sa/en/advisory 301\n/advisory.html https://consulting.calaverite.sa/advisory 301\n/terms https://consulting.calaverite.sa/terms 301\n/en/terms https://consulting.calaverite.sa/en/terms 301\n/terms.html https://consulting.calaverite.sa/terms 301\n')
def nav(): return [('about.html',t('About','من نحن')),('sectors.html',t('Sectors','القطاعات')),('governance.html',t('Methodology & governance','المنهجية والحوكمة')),('leadership.html',t('Leadership','القيادة')),('contact.html',t('Contact','تواصل'))]
def img(n): return ('img/' if core.L=='ar' else '../img/')+n
def ext(s): return s['url']+('' if core.L=='ar' else 'en/')
def sector_block(s,full=True):
    vis=t('Visit website','زيارة الموقع')
    brand=''
    if s['key']=='retail': brand=f'<div class="brand"><b>VÉRITÉ</b>{t("Owned brand — a luxury fragrance house crafting refined, contemporary scents.","علامة مملوكة — دار عطور فاخرة تصنع روائح راقية ومعاصرة.")} <a href="https://verite-sa.com" target="_blank" rel="noopener">verite-sa.com ↗</a></div>'
    return f'''<article class="sector"><div class="img" style="background-image:url({img(s['img'])})" role="img" aria-label="{t(*s['name'])}"></div><div class="txt">
<div class="slogo" style="--ac:{s['ac']}">{logo("logo--md",s["sub"])}</div><div class="k">{t(*s['k'])}</div><h3>{t(*s['name'])}</h3><p>{t(*s['desc'])}</p>
<div class="btn-row"><a class="btn btn--line" href="{ext(s)}" style="border-color:{s['ac']};color:{s['ac']}">{vis} ↗</a></div>{brand}</div></article>'''
def index():
    secs="".join(sector_block(s) for s in SECTORS)
    marq="".join(f'<span>{t(*s["name"])}<i>·</i></span>' for s in SECTORS)*2
    body=f'''<section class="cine"><div class="bg" style="background-image:url({img('riyadh-kingdom.jpg')})"></div><div class="in-wrap">
<p class="eyebrow">{t("Saudi Holding Company · Riyadh","شركة قابضة سعودية · الرياض")}</p>
<h1 style="margin:18px 0 6px"><span class="visually-hidden">{t("CALAVERITE Holding","كالافيريت القابضة")}</span>{logo("logo--hero","HOLDING COMPANY")}</h1>
<p class="tag cine-letters">{t("Disciplined capital. Direct operation. Long-term value.","رأس مال منضبط. تشغيل مباشر. قيمة تدوم.")}</p>
<div class="btn-row"><a class="btn btn--ac" href="about.html" style="background:#fff;color:#1d1d1f">{t("Discover CALAVERITE","تعرّف على كالافيريت")}</a><a class="btn btn--line" href="sectors.html">{t("Our sectors","قطاعاتنا")}</a></div>
</div><span class="scroll-hint" aria-hidden="true"></span></section>
<div class="marquee" aria-hidden="true"><div class="track">{marq}</div></div>
<section class="black"><div class="wrap"><p class="words">{t("We invest with discipline, operate our businesses directly, and run every sector as an independent business unit accountable for its results.","نستثمر بانضباط، ونشغّل أعمالنا مباشرة، ونُدير كل قطاع وحدةَ أعمال مستقلة مسؤولة عن نتائجها.")}</p></div></section>
<section class="band"><div class="wrap"><div class="head center"><p class="eyebrow" style="color:var(--muted)">{t("Group sectors","قطاعات المجموعة")}</p><h2>{t("One identity. Six sectors.","هوية واحدة، وستة قطاعات.")}</h2></div>
<div class="lwall">{"".join(f'<a href="{ext(x)}" style="--ac:{x["ac"]}" aria-label="{t(*x["name"])}">{logo("logo--md",x["sub"])}<span>{t(*x["name"])}</span></a>' for x in SECTORS)}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>{t("Our sectors.","قطاعاتنا.")}</h2><p class="sub">{t("Six sectors, each with its own team, leadership and website.","ستة قطاعات، لكل منها فريقه وقيادته وموقعه.")}</p></div>{secs}</div></section>
<section class="band dark"><div class="wrap split"><div><p class="eyebrow" style="color:rgba(255,255,255,.7)">{t("CALAVERITE Management Consulting","كالافيريت للاستشارات الإدارية")}</p><p class="sub" style="margin-top:8px;font-size:20px;line-height:1.7">{t("Looking for advice for your business? Start with a first advisory session with Calaverite Consulting: 60 minutes, SAR 750 incl. VAT.","تبحث عن استشارة لمنشأتك؟ ابدأ بالجلسة الاستشارية الأولى مع كالافيريت للاستشارات الإدارية: 60 دقيقة، 750 ريالًا شاملة الضريبة.")}</p></div>
<div class="btn-row" style="align-self:center;justify-content:flex-end"><a class="btn btn--light" href="https://consulting.calaverite.sa/{'' if core.L=='ar' else 'en/'}#book">{t("Book your first session ›","اطلب الجلسة الأولى ›")}</a></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><h2>{t("In numbers.","بالأرقام.")}</h2></div>
<style>.stats.two{{grid-template-columns:repeat(2,1fr)}}@media(max-width:640px){{.stats.two{{grid-template-columns:1fr}}}}</style><div class="stats two"><div class="stat"><b data-count="6">6</b><span>{t("Sectors, each run as an independent business unit","قطاعات، يُدار كل منها وحدةَ أعمال مستقلة")}</span></div>
<div class="stat"><b data-count="12" data-pre="{t('','+')}" data-suf="{t('+','')}">{t("12+","+12")}</b><span>{t("Years of leadership experience in founding and growing companies","عامًا من الخبرة القيادية في تأسيس الشركات وتنميتها")}</span><small style="display:block;margin-top:8px;font-size:12.5px;color:var(--muted)">{t('Since 2014 — see the career record on the <a href="leadership.html">Leadership</a> page.','منذ 2014، وفق السيرة المهنية في صفحة <a href="leadership.html">القيادة</a>.')}</small></div>
</div></div></section>
<section class="band cta"><div class="wrap"><p class="eyebrow" style="color:var(--muted)">{t("Contact","تواصل")}</p><h2>{t("Partnership and investment enquiries","استفسارات الشراكة والاستثمار")}</h2><p class="sub">{t("We welcome conversations with investors, partners and institutions that share our long-term view.","نرحّب بالحوار مع المستثمرين والشركاء والمؤسسات التي تشاركنا الرؤية طويلة الأمد.")}</p><div class="btn-row"><a class="btn btn--ac" href="contact.html">{t("Contact us","تواصل معنا")}</a></div></div></section>'''
    page(SITE,'index.html',t('CALAVERITE — Saudi Diversified Holding Company','كالافيريت — شركة قابضة سعودية متنوعة'),t('CALAVERITE is a Saudi diversified holding company based in Riyadh.','كالافيريت شركة قابضة سعودية متنوعة مقرها الرياض.'),None,body,nav())
GMAP_CSS="""<style>
.gmap{margin:44px 0 0;display:flex;flex-direction:column;align-items:center}
.gm-top{background:#1d1d1f;color:#fff;border-radius:18px;padding:20px 34px 16px;text-align:center;box-shadow:0 24px 50px -30px rgba(0,0,0,.55);position:relative;z-index:1}
.gm-top .logo svg{fill:#fff}.gm-top .logo small{color:rgba(255,255,255,.72)}
.gm-top>small{display:block;margin-top:6px;font-size:13px;color:rgba(255,255,255,.7);letter-spacing:.04em}
.gm-stem{width:2px;height:40px;background:#1d1d1f;transform-origin:top;transition:transform .6s cubic-bezier(.16,1,.3,1) .2s}
.gm-kids{list-style:none;margin:0;padding:0;width:100%;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px;position:relative;padding-top:30px}
.gm-kids:before{content:"";position:absolute;top:0;left:calc((100% - 70px)/12);right:calc((100% - 70px)/12);height:2px;background:#1d1d1f;transition:transform 1s cubic-bezier(.16,1,.3,1) .7s}
.gm-kids li{position:relative;transition:opacity .7s ease,transform .7s cubic-bezier(.16,1,.3,1)}
.gm-kids li:before{content:"";position:absolute;top:-30px;left:50%;width:2px;height:30px;margin-left:-1px;background:#1d1d1f}
.gm-kids a{display:flex;flex-direction:column;height:100%;box-sizing:border-box;padding:18px 16px 16px;border:1px solid rgba(0,0,0,.14);border-radius:14px;background:#fff;text-decoration:none;color:#1d1d1f;transition:transform .3s,box-shadow .3s,border-color .3s}
.gm-kids a:hover,.gm-kids a:focus-visible{transform:translateY(-4px);border-color:#1d1d1f;box-shadow:0 22px 44px -28px rgba(0,0,0,.45)}
.gm-kids em{font-style:normal;font-size:12px;font-weight:600;letter-spacing:.08em;color:#6e6e73}
.gm-kids .gm-logo{margin:12px 0 14px;padding-bottom:12px;border-bottom:1px solid rgba(0,0,0,.08)}.gm-kids .gm-logo{display:flex;justify-content:flex-start}.gm-kids .gm-logo svg{width:112px;fill:var(--c)}.gm-kids .gm-logo small{font-size:7px;color:var(--c)}
.gm-kids b{font-size:16px;line-height:1.4;flex:1}
.gm-kids .gm-host{margin-top:12px;font-size:11.5px;letter-spacing:-.01em;color:#4a4a4f;text-align:start}.gm-kids .gm-host u{text-decoration:none;white-space:nowrap}
.gmap figcaption{margin-top:22px;font-size:14px;color:#4a4a4f}
.gmap.reveal:not(.in) .gm-stem{transform:scaleY(0)}.gmap.reveal:not(.in) .gm-kids:before{transform:scaleX(0)}.gmap.reveal:not(.in) .gm-kids li{opacity:0;transform:translateY(16px)}.gmap.in .gm-stem{transform:none}.gmap.in .gm-kids:before{transform:none}.gmap.in .gm-kids li{opacity:1;transform:none}
.gmap.in .gm-kids li:nth-child(1){transition-delay:1.0s}.gmap.in .gm-kids li:nth-child(2){transition-delay:1.1s}.gmap.in .gm-kids li:nth-child(3){transition-delay:1.2s}.gmap.in .gm-kids li:nth-child(4){transition-delay:1.3s}.gmap.in .gm-kids li:nth-child(5){transition-delay:1.4s}.gmap.in .gm-kids li:nth-child(6){transition-delay:1.5s}
@media(max-width:1000px){.gm-kids{grid-template-columns:1fr;gap:12px;padding-top:0;padding-inline-start:26px;margin-top:0}
 .gm-kids:before{top:0;bottom:0;left:auto;right:auto;inset-inline-start:0;width:2px;height:auto;transform-origin:top}
 .gm-kids li:before{top:50%;left:auto;inset-inline-start:-26px;width:26px;height:2px;margin:0}
 .gm-stem{align-self:flex-start;margin-inline-start:0;height:24px}.gm-kids a{flex-direction:row;flex-wrap:wrap;align-items:center;gap:4px 12px}.gm-kids .gm-logo{margin:0;padding:0;border:0;flex-basis:100%;order:-1}.gm-kids b{flex:1 1 60%}.gm-kids .gm-host{flex-basis:100%;margin-top:4px}.gmap{align-items:stretch}.gm-top{align-self:flex-start}}
@media (prefers-reduced-motion:reduce){.gm-stem,.gm-kids:before,.gm-kids li{transform:none!important;opacity:1!important;transition:none!important}}
</style>"""
def about():
    vals=[(t("Discipline","الانضباط"),t("We commit capital and effort only where the numbers and the plan are clear.","لا نلتزم برأس مال أو جهد إلا حين تتضح الأرقام والخطة.")),(t("Integrity","النزاهة"),t("We act transparently with partners, clients and regulators.","نتعامل بشفافية مع الشركاء والعملاء والجهات التنظيمية.")),(t("Innovation","الابتكار"),t("We adopt new tools and models where they create measurable value.","نتبنى الأدوات والنماذج الجديدة حيث تصنع قيمة قابلة للقياس.")),(t("Sustainability","الاستدامة"),t("We build for the long term, not for the next quarter.","نبني للمدى الطويل، لا للربع القادم.")),(t("Partnership","الشراكة"),t("We choose partners carefully and grow with them.","نختار شركاءنا بعناية وننمو معهم."))]
    gm="".join(f'<li style="--c:{x["ac"]};--ac:{x["ac"]}"><a href="{ext(x)}"><em>{i+1:02d}</em><span class="gm-logo" aria-hidden="true">{logo("logo--nav",x["sub"])}</span><b>{t(*x["name"])}</b><span class="gm-host" dir="ltr">{x["host"].replace(".",".<wbr>",1)}<u>&nbsp;↗</u></span></a></li>' for i,x in enumerate(SECTORS))
    org="".join(f'<a href="{ext(x)}" style="--c:{x["ac"]};--ac:{x["ac"]}">{logo("logo--nav",x["sub"])}<b>{t(*x["name"])}</b><span>{x["host"]}</span></a>' for x in SECTORS)
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('About','من نحن'))],t("About","من نحن"),t("A Saudi diversified holding company.","شركة قابضة سعودية متنوعة."),t("Riyadh · Kingdom of Saudi Arabia","الرياض · المملكة العربية السعودية"))}
<div class="zoomwrap"><div class="banner" style="background-image:url({img('riyadh-kingdom.jpg')});height:460px"></div></div>
<section class="band"><div class="wrap grid2">
<div><p class="eyebrow" style="color:var(--muted)">{t("Who we are","من نحن")}</p><h2>{t("We build, operate and grow businesses.","نؤسس الأعمال، ونشغّلها، وننمّيها.")}</h2></div>
<div><p class="sub" style="margin-top:0">{t("CALAVERITE is a Saudi diversified holding company headquartered in Riyadh. It establishes and operates its own businesses, managing each sector as an independent business unit with its own leadership, team and accounts.","كالافيريت شركة قابضة سعودية متنوعة، مقرها الرياض. تؤسس أعمالها وتشغّلها، وتدير كل قطاع وحدةَ أعمال مستقلة بقيادتها وفريقها وحساباتها.")}</p><p class="sub">{t("Our growth is deliberate: we start focused, measure results, and expand on the strength of the numbers.","نمونا مدروس: نبدأ بتركيز، ونقيس النتائج، ونتوسع استنادًا إلى الأرقام.")}</p></div>
</div></section>
<section class="band soft"><div class="wrap"><div class="grid2"><div class="card"><div class="k" style="color:var(--muted)">{t("Vision","الرؤية")}</div><h3>{t("To build Saudi businesses that grow with discipline and create lasting value.","بناء أعمال سعودية تنمو بانضباط وتصنع قيمة تدوم.")}</h3></div><div class="card"><div class="k" style="color:var(--muted)">{t("Mission","الرسالة")}</div><h3>{t("To identify, build and operate businesses across selected sectors, governed by a single disciplined methodology.","تحديد الأعمال وبناؤها وتشغيلها في قطاعات مختارة، وفق منهجية منضبطة واحدة.")}</h3></div></div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow" style="color:var(--muted)">{t("Group structure","هيكل المجموعة")}</p><h2>{t("One holding company. Six sectors.","شركة قابضة واحدة، وستة قطاعات.")}</h2></div>
{GMAP_CSS}<figure class="gmap" role="group" aria-label="{t("Group map: CALAVERITE Holding and its six sectors","خريطة المجموعة: كالافيريت القابضة وقطاعاتها الست")}"><div class="gm-top">{logo("logo--md","HOLDING COMPANY")}<small>calaverite.sa</small></div><div class="gm-stem" aria-hidden="true"></div><ol class="gm-kids">{gm}</ol><figcaption>{t("Select a sector to visit its website.","اختر أي قطاع لزيارة موقعه.")}</figcaption></figure></div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow" style="color:var(--muted)">{t("Values","القيم")}</p><h2>{t("What guides us.","ما يوجّهنا.")}</h2></div>
<div class="grid3">{"".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in vals)}</div></div></section>
<section class="band cta"><div class="wrap"><h2>{t("Methodology and governance","المنهجية والحوكمة")}</h2><p class="sub">{t("How we assess opportunities and how the Group is governed.","كيف نقيّم الفرص، وكيف تُحكم المجموعة.")}</p><div class="btn-row"><a class="btn btn--ac" href="governance.html">{t("Read more","اعرف المزيد")}</a></div></div></section>'''
    page(SITE,'about.html',t('About — CALAVERITE','من نحن — كالافيريت'),t('A Saudi diversified holding company based in Riyadh.','شركة قابضة سعودية متنوعة مقرها الرياض.'),'about.html',body,nav())
def governance():
    steps=[(t("Opportunity identification & analysis","تحديد الفرص وتحليلها"),t("Screening against strategic fit, market and return criteria.","الفحص وفق الملاءمة الاستراتيجية ومعايير السوق والعائد.")),(t("Due diligence","العناية الواجبة"),t("Verifying the commercial, financial, legal and operational facts.","التحقق من الجوانب التجارية والمالية والنظامية والتشغيلية.")),(t("Structuring & planning","الهيكلة والتخطيط"),t("Setting the legal structure, capital plan and accountabilities.","تحديد الهيكل النظامي وخطة رأس المال والمسؤوليات.")),(t("Execution & monitoring","التنفيذ والمتابعة"),t("Delivering against plan, with regular performance reporting.","التنفيذ وفق الخطة، مع تقارير أداء دورية.")),(t("Value management","إدارة القيمة"),t("Protecting and growing value over the long term.","حماية القيمة وتنميتها على المدى الطويل."))]
    gov=[(t("Transparency","الشفافية"),t("Clear reporting to shareholders and partners.","إفصاح واضح للمساهمين والشركاء.")),(t("Risk management","إدارة المخاطر"),t("Risks identified, owned and reviewed regularly.","مخاطر محددة، ولها مسؤول، وتُراجع دوريًا.")),(t("Compliance","الامتثال"),t("Full adherence to the regulations of the Kingdom.","التزام كامل بأنظمة المملكة.")),(t("Performance review","مراجعة الأداء"),t("Each sector measured against its own plan and indicators.","قياس كل قطاع وفق خطته ومؤشراته.")),(t("Delegation of authority","مصفوفة الصلاحيات"),t("Defined authorities at Group and sector level.","صلاحيات محددة على مستوى المجموعة والقطاع."))]
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Methodology & governance','المنهجية والحوكمة'))],t("Methodology & governance","المنهجية والحوكمة"),t("Discipline is our method.","الانضباط منهجنا."),t("CALAVERITE applies one structured methodology to every opportunity, and one governance framework to every sector.","تطبّق كالافيريت منهجية واحدة منظمة على كل فرصة، وإطار حوكمة واحدًا على كل قطاع."))}
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow" style="color:var(--muted)">{t("Investment methodology","منهجية الاستثمار")}</p><h2>{t("Five stages, from opportunity to value.","خمس مراحل، من الفرصة إلى القيمة.")}</h2></div>
<div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(steps,1))}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow" style="color:var(--muted)">{t("Governance framework","إطار الحوكمة")}</p><h2>{t("Clear authority. Independent accounts. Regular review.","صلاحيات واضحة. حسابات مستقلة. مراجعة دورية.")}</h2></div>
<div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(gov,1))}</div></div></section>
<section class="band cta soft"><div class="wrap"><h2>{t("Partnership and investment enquiries","استفسارات الشراكة والاستثمار")}</h2><div class="btn-row" style="margin-top:30px"><a class="btn btn--ac" href="contact.html">{t("Contact us","تواصل معنا")}</a></div></div></section>'''
    page(SITE,'governance.html',t('Methodology & governance — CALAVERITE','المنهجية والحوكمة — كالافيريت'),t('Investment methodology and governance framework of CALAVERITE Holding.','منهجية الاستثمار وإطار الحوكمة في كالافيريت القابضة.'),'governance.html',body,nav())
def sectors():
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Sectors','القطاعات'))],t("Our sectors","قطاعاتنا"),t("Six sectors. One standard.","ستة قطاعات، ومعيار واحد."),t("Each sector operates as an independent business unit with its own leadership and website.","يعمل كل قطاع وحدةَ أعمال مستقلة بقيادتها وموقعها."))}
<section class="band" style="padding-top:0"><div class="wrap">{"".join(sector_block(s) for s in SECTORS)}</div></section>'''
    page(SITE,'sectors.html',t('Sectors — CALAVERITE','القطاعات — كالافيريت'),t('CALAVERITE sectors.','قطاعات كالافيريت.'),'sectors.html',body,nav())
def leadership():
    tl=[("2014 – 2016","Al-Nawafil for Contracting",t("Sales Manager — Prefabricated Housing Sector","مدير المبيعات — قطاع المباني الجاهزة"),t("Led sales operations and business development in the contracting sector.","قاد عمليات المبيعات وتطوير الأعمال في قطاع المقاولات.")),
        ("2016 – 2020","Adhob United Group",t("Co-Founder & Chief Executive Officer","شريك مؤسس ورئيس تنفيذي"),t("Oversaw business expansion and development operations.","أشرف على التوسع في الأعمال وعمليات التطوير.")),
        ("2020 – 2022","Mjadoul Real Estate",t("Co-Founder & Chief Executive Officer","شريك مؤسس ورئيس تنفيذي"),t("Founded a real estate company specialising in development and investment.","أسّس شركة عقارية متخصصة في التطوير والاستثمار.")),
        ("2022 – 2025","Azoum United Construction",t("Partner & Vice President, Business Development","شريك ونائب الرئيس لتطوير الأعمال"),t("Led the company's transition and expansion of its investment portfolio.","قاد تحوّل الشركة والتوسع في محفظتها الاستثمارية.")),
        (t("2024 – Present","2024 – حتى الآن"),t("CALAVERITE Holding","كالافيريت القابضة"),t("Co-Founder & Chief Executive Officer","شريك مؤسس ورئيس تنفيذي"),t("Leads the founding of CALAVERITE Holding and its sectors.","يقود تأسيس كالافيريت القابضة وقطاعاتها."))]
    mem=[t("Member — Saudi-Cambodian Business Council, Federation of Saudi Chambers","عضو — مجلس الأعمال السعودي الكمبودي، اتحاد الغرف السعودية"),t("Board Member — Arabian Management Company","عضو مجلس إدارة — Arabian Management Company"),t("Board Member — Mjadoul Real Estate","عضو مجلس إدارة — Mjadoul Real Estate"),t("Board Member — Adhob United Group","عضو مجلس إدارة — Adhob United Group")]
    paras=[t("Sultan bin Ayed Aldalbahi is a Saudi entrepreneur and executive, and the Co-Founder & Chief Executive Officer of CALAVERITE Holding. He brings extensive experience in founding and developing businesses across management consulting, real estate, construction, commerce and business development.","سلطان بن عايد الدلبحي رائد أعمال وتنفيذي سعودي، والشريك المؤسس والرئيس التنفيذي لشركة كالافيريت القابضة. يمتلك خبرة واسعة في تأسيس الأعمال وتطويرها في مجالات الاستشارات الإدارية والعقارات والإنشاءات والتجارة وتطوير الأعمال."),
      t("Sultan's entrepreneurial career has been built around founding, developing and leading businesses, with a focus on transforming commercial opportunities into operating companies, establishing organizational structures, developing strategic partnerships, and leading business growth and expansion.","بُنيت مسيرته الريادية على تأسيس الأعمال وتطويرها وقيادتها، مع تركيز على تحويل الفرص التجارية إلى شركات قائمة، وبناء الهياكل التنظيمية، وتطوير الشراكات الاستراتيجية، وقيادة نمو الأعمال وتوسعها."),
      t("At CALAVERITE Holding, Sultan leads the development of the Group as a diversified holding platform, with a focus on business development, investments, strategic partnerships, and the development of companies and ventures with a long-term perspective.","في كالافيريت القابضة، يقود سلطان تطوير المجموعة بوصفها منصة قابضة متنوعة، مع تركيز على تطوير الأعمال والاستثمارات والشراكات الاستراتيجية وتطوير الشركات والمشاريع برؤية طويلة المدى."),
      t("His leadership approach combines strategic thinking with hands-on execution, with a focus on operational discipline, governance, capability building and turning opportunities into sustainable value.","يجمع أسلوبه القيادي بين التفكير الاستراتيجي والتنفيذ المباشر، مع التركيز على الانضباط التشغيلي والحوكمة وبناء القدرات وتحويل الفرص إلى قيمة مستدامة.")]
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Leadership','القيادة'))],t("Leadership","القيادة"),t("Leadership","القيادة"))}
<section class="band" style="padding-top:0"><div class="wrap person">
<div class="ph"><img src="{img('sultan-aldalbahi.jpg')}" alt="{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}" loading="lazy"></div>
<div><div class="role">{t("Co-Founder & Chief Executive Officer","الشريك المؤسس والرئيس التنفيذي")}</div><h2>{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}</h2><div class="org">{t("CALAVERITE Holding","كالافيريت القابضة")}</div>
{"".join(f"<p>{p}</p>" for p in paras)}
<h3 style="margin:34px 0 12px;font-size:20px">{t("Professional memberships","العضويات المهنية")}</h3><ul style="color:var(--ink2);padding-inline-start:20px">{"".join(f"<li>{m}</li>" for m in mem)}</ul>
<h3 style="margin:34px 0 16px;font-size:20px">{t("Founding record","سجل التأسيس")}</h3><div class="tl">{"".join(f'<div><small>{a}</small><b>{b}</b><span>{c}</span><span style="color:var(--muted)">{d}</span></div>' for a,b,c,d in tl)}</div>
</div></div></section>
<section class="band soft cta"><div class="wrap"><div style="display:flex;justify-content:center;margin-bottom:24px">{logo("logo--md","HOLDING COMPANY")}</div><p class="sub" style="margin-top:0">{t("CALAVERITE remains the central entity — guided by institutional vision and a disciplined methodology for long-term value creation.","تبقى كالافيريت الكيان المحوري، بتوجيه من رؤية مؤسسية ومنهجية منضبطة لخلق القيمة على المدى الطويل.")}</p></div></section>'''
    page(SITE,'leadership.html',t('Leadership — CALAVERITE','القيادة — كالافيريت'),t('CALAVERITE leadership.','قيادة كالافيريت.'),'leadership.html',body,nav())
def contact():
    secs="".join(f'<div><span>{t(*s["name"])}</span><b><a href="{ext(s)}" style="text-decoration:none">{s["host"]} ↗</a></b></div>' for s in SECTORS[:2])
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Contact','تواصل'))],t("Contact","تواصل"),t("Contact us.","تواصل معنا."),t("For partnership, investment and business development enquiries.","لاستفسارات الشراكة والاستثمار وتطوير الأعمال."))}
<section class="band" style="padding-top:0"><div class="wrap split">
<div class="kv"><div><span>{t("Head office","المقر الرئيسي")}</span><b>{t("Riyadh, Kingdom of Saudi Arabia","الرياض، المملكة العربية السعودية")}</b></div>
<div><span>{t("Email","البريد الإلكتروني")}</span><b><a href="mailto:info@calaverite.sa" style="text-decoration:none">info@calaverite.sa</a></b></div>
<div><span>{t("Office","المكتب")}</span><b>{t("Collabs Al Narjis, Othman bin Affan Rd, Al Narjis, Riyadh 13324","كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324")}</b></div>
<div><span>{t("Response time","مدة الرد")}</span><b>{t("Within two business days","خلال يومي عمل")}</b></div>
<div style="border-top:1px solid var(--line);padding-top:18px"><span>{t("Looking for a sector service?","تبحث عن خدمة قطاع؟")}</span><b><a href="sectors.html" style="text-decoration:none">{t("Visit our sector websites","زر مواقع قطاعاتنا")} ↗</a></b></div></div>
{zoho_form(sector='holding')}
</div></section>'''
    page(SITE,'contact.html',t('Contact — CALAVERITE','تواصل — كالافيريت'),t('Contact CALAVERITE Holding.','تواصل مع كالافيريت القابضة.'),'contact.html',body,nav())
# صفحة «انضم إلينا» (hr-20261206-careers، طلب سلطان 6 ديسمبر 2026).
# ضع رابط formperma لنموذج Zoho للسير الذاتية (إشعار إلى hr@) هنا بعد إنشائه؛ حتى ذلك يظهر مسار البريد.
CAREERS_FORM_URL="https://forms.zohopublic.com/sultancalav1/form/CalaveriteCareers/formperma/Q8DjNK3qWNZzOEWOeGilPZRqY6NjLZz4kw3WkyUyXlg"
HR_MAIL='hr@calaverite.sa'
def careers():
    fields=[t("Name","الاسم"),t("Email","البريد الإلكتروني"),t("Mobile","الجوال"),t("Field or sector of interest","المجال أو القطاع الذي يهمك"),t("Years of experience","سنوات الخبرة"),t("City","المدينة"),t("CV (PDF)","السيرة الذاتية (PDF)")]
    mail=f'<!--email_off--><a href="mailto:{HR_MAIL}" dir="ltr" style="text-decoration:none">{HR_MAIL}</a><!--/email_off-->'
    consent=t("By submitting your CV you agree that we keep and process it for recruitment purposes only, as described on this page.","بإرسال سيرتك توافق على حفظها ومعالجتها لأغراض التوظيف فقط، كما هو موضح في هذه الصفحة.")
    if CAREERS_FORM_URL:
        title=t("CV form — CALAVERITE","نموذج السيرة الذاتية — كالافيريت")
        form=f'''<div class="zf-wrap" style="border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff"><p style="color:var(--muted);font-size:14px;margin:0;padding:14px 16px 0">{consent}</p><iframe title="{title}" aria-label="{title}" src="{CAREERS_FORM_URL}" loading="lazy" style="width:100%;min-height:1100px;border:0;display:block"></iframe><p style="font-size:13px;color:var(--muted);padding:10px 16px;margin:0">{t("Form not loading?","النموذج لا يظهر؟")} <a href="{CAREERS_FORM_URL}" target="_blank" rel="noopener">{t("Open it in a new tab","افتحه في صفحة مستقلة")} ↗</a></p></div>'''
    else:
        form=f'''<div class="card"><div class="k" style="color:var(--muted)">{t("Send your CV","أرسل سيرتك")}</div><h3>{mail}</h3><p>{t("Attach your CV as a PDF and mention your field, years of experience and city in the email.","أرفق سيرتك بصيغة PDF، واذكر في الرسالة مجالك وسنوات خبرتك ومدينتك.")}</p><p style="font-size:14px;color:var(--muted)">{consent}</p></div>'''
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Join us','انضم إلينا'))],t("Join us","انضم إلينا"),t("We grow our team as our sectors grow.","نبني فريقنا مع نمو قطاعاتنا."),t("We are not advertising vacancies at the moment. Share your CV and we will contact you when we need your expertise.","لا نعلن عن وظائف شاغرة حاليًا. شاركنا سيرتك، ونتواصل معك حين نحتاج إلى تخصصك."))}
<section class="band" style="padding-top:10px"><div class="wrap split">
<div><p class="eyebrow" style="color:var(--muted)">{t("What we ask for","ما نطلبه")}</p><h2>{t("Seven fields. One file.","سبعة حقول، وملف واحد.")}</h2>
<ul class="chips" style="list-style:none;padding:0;margin:22px 0 0">{"".join(f"<li><span style=\"display:inline-block;border:1px solid var(--line2);border-radius:999px;padding:9px 18px;font-size:15px;background:#fff\">{f}</span></li>" for f in fields)}</ul>
<p class="eyebrow" style="color:var(--muted);margin-top:34px">{t("Sectors","القطاعات")}</p><p class="sub" style="margin-top:6px">{"، ".join(t(*x["name"]) for x in SECTORS) if core.L=="ar" else ", ".join(x["name"][0] for x in SECTORS)}</p></div>
{form}</div></section>
<section class="band soft"><div class="wrap legal"><h2 style="font-size:28px">{t("Your data","بياناتك")}</h2>
<p>{t("We keep your CV and contact details for 12 months from the date you send them, then delete them.","نحتفظ بسيرتك وبيانات تواصلك 12 شهرًا من تاريخ إرسالها، ثم نحذفها.")}</p>
<p>{t("We never ask for a national ID or iqama number, or for any sensitive data. Please do not include them in your CV.","لا نطلب رقم الهوية الوطنية أو الإقامة أو أي بيانات حساسة، ونرجو ألا تضمّنها سيرتك.")}</p>
<p>{t("Files are held with our forms and email provider (Zoho) and may be processed outside the Kingdom in line with the rules on transferring personal data abroad.","تُحفظ الملفات لدى مزود النماذج والبريد (Zoho)، وقد تُعالج خارج المملكة وفق الضوابط النظامية لنقل البيانات الشخصية خارج المملكة.")}</p>
<p>{t("You may ask us at any time to correct or delete your data: ","يحق لك أن تطلب تصحيح بياناتك أو حذفها في أي وقت عبر ")}{mail}{t(".","، ونرد خلال 30 يومًا.")}</p>
<p style="font-size:14px;color:var(--muted)">{t("Sending a CV does not create a job offer or an obligation to hire.","إرسال السيرة لا يُعد عرض عمل ولا التزامًا بالتوظيف.")}</p></div></section>'''
    page(SITE,'careers.html',t('Join us — CALAVERITE','انضم إلينا — كالافيريت'),t('Share your CV with CALAVERITE Holding for future opportunities.','شارك سيرتك مع كالافيريت القابضة للفرص القادمة.'),None,body,nav())
def privacy():
    body=f'''<section class="hero"><div class="wrap legal"><p class="eyebrow" style="color:var(--muted)">{t("Privacy","الخصوصية")}</p><h1 style="font-size:42px">{t("Privacy Notice","إشعار الخصوصية")}</h1></div></section>
<section class="band" style="padding-top:0"><div class="wrap legal" lang="ar" dir="rtl">{'' if core.L=='ar' else '<p class="legal-note" dir="ltr" lang="en">The Arabic text below is the governing version.</p>'}
<p class="meta">آخر تحديث: 7 ديسمبر 2026</p>
<p>يوضح هذا الإشعار كيف تتعامل شركة كالافيريت القابضة (الرقم الموحد للسجل التجاري 7050541080، الرياض) مع البيانات التي ترسلها عبر هذا الموقع.</p>
<p><b>ما الذي نجمعه:</b> لا نطلب منك أي بيانات عند تصفح الموقع، ولا نستخدم أدوات تتبع إعلانية؛ وقد يسجّل مزود الاستضافة بيانات تقنية (مثل عنوان IP) لتشغيل الموقع وحمايته. وإذا راسلتنا أو استخدمت نموذج التواصل، نتلقى ما تكتبه فقط (الاسم والبريد والجهة ونص الرسالة).</p>
<p><b>الأساس النظامي:</b> نعالج بيانات التواصل بناءً على طلبك، للرد على استفسارك ومتابعته.</p>
<p><b>لماذا نجمعها:</b> للرد على استفسارك ومتابعته فقط، ولا نستخدمها في التسويق.</p>
<p><b>مع من نشاركها:</b> لا نبيعها ولا نشاركها، إلا مع القطاع المعني باستفسارك داخل المجموعة، أو مع مزودي الخدمة بالقدر اللازم: نموذج التواصل والبريد (Zoho)، واستضافة الموقع (Cloudflare)؛ أو مع جهة رسمية إذا أوجب النظام ذلك.</p>
<p><b>أين تُحفظ:</b> قد تُعالج بعض البيانات أو تُحفظ خارج المملكة لدى مزودي الخدمة المذكورين، وفق الضوابط النظامية لنقل البيانات الشخصية خارج المملكة.</p>
<p><b>كم نحتفظ بها:</b> 12 شهرًا من آخر تواصل، ثم نحذفها.</p>
<p><b>حقوقك:</b> يحق لك طلب نسخة من بياناتك أو تصحيحها أو حذفها عبر info@calaverite.sa، ونرد خلال 30 يومًا، ويحق لك تقديم شكوى إلى الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا).</p>
<p><b>مواقع القطاعات:</b> لكل قطاع موقعه وإشعار خصوصيته الخاص بخدماته.</p>
</div></section>'''
    page(SITE,'privacy.html',t('Privacy — CALAVERITE','الخصوصية — كالافيريت'),t('Privacy notice.','إشعار الخصوصية.'),None,body,nav())
def build():
    for lang in ('ar','en'):
        core.L=lang
        SITE['legal_links']=[('privacy.html',t('Privacy','الخصوصية'))]
        index();about();governance();sectors();leadership();contact();privacy();careers()
    finish(SITE,['index.html','about.html','governance.html','sectors.html','leadership.html','contact.html','privacy.html','careers.html'])
if __name__=='__main__': build()
