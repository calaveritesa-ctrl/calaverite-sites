import core
from core import t, page, finish, phero, zoho_form
from data import SECTORS
# each service: (title, description, [deliverables])
EXTRA={
 'retail':dict(style='luxe',
   tag=("Brands built with intent. Operated with precision.","علامات تُبنى بقصد، وتُدار بدقة."),
   words=("We build brands people return to — and run every part of the journey ourselves, from the product to the customer's door.","نبني علامات يعود إليها العملاء، وندير كل مراحل الرحلة بأنفسنا، من المنتج حتى باب العميل."),
   about=("CALAVERITE Retail & Commerce builds and operates consumer brands across product development, digital commerce, store operations and distribution. It owns and operates VÉRITÉ, a luxury fragrance house.","تبني كالافيريت للتجزئة والتجارة العلامات الاستهلاكية وتشغّلها، من تطوير المنتج والتجارة الرقمية إلى تشغيل المتاجر والتوزيع، وتملك وتدير دار العطور الفاخرة VÉRITÉ."),
   services=[(("Brand development","تطوير العلامات التجارية"),("Brands with a clear promise, a consistent identity and a considered position in the market.","علامات بوعد واضح وهوية متسقة وتموضع مدروس في السوق."),[("Brand strategy and positioning","استراتيجية العلامة وتموضعها"),("Visual and verbal identity","الهوية البصرية واللفظية"),("Product and collection development","تطوير المنتجات والتشكيلات")]),
     (("Store operations","تشغيل المتاجر"),("Disciplined daily operation, from order to customer experience.","تشغيل يومي منضبط، من الطلب إلى تجربة العميل."),[("Order and inventory management","إدارة الطلبات والمخزون"),("Customer service and after-sales","خدمة العملاء وما بعد البيع"),("Performance indicators and reporting","مؤشرات الأداء والتقارير")]),
     (("Digital commerce","التجارة الرقمية"),("Online channels that convert, supported by data.","قنوات بيع إلكترونية فعّالة، مدعومة بالبيانات."),[("E-commerce stores and payments","المتاجر الإلكترونية وبوابات الدفع"),("Digital marketing and campaigns","التسويق الرقمي وإدارة الحملات"),("Sales and customer analytics","تحليل المبيعات وسلوك العملاء")]),
     (("Supply & distribution","التوريد والتوزيع"),("A reliable chain from source to customer.","سلسلة موثوقة من المصدر حتى العميل."),[("Sourcing and supplier management","التوريد وإدارة الموردين"),("Packaging and presentation","التعبئة والتغليف"),("Fulfilment and delivery across the Kingdom","التجهيز والتوصيل في أنحاء المملكة")])],
   partners=[(("Brands","العلامات التجارية"),("Seeking an operating or distribution partner in the Kingdom.","الباحثة عن شريك تشغيل أو توزيع في المملكة.")),(("Manufacturers & suppliers","المصنّعون والموردون"),("Looking for a disciplined route to market.","الباحثون عن قناة منضبطة إلى السوق.")),(("Wholesale & distribution","الجملة والتوزيع"),("Retailers and distributors seeking curated products.","تجار التجزئة والموزعون الباحثون عن منتجات منتقاة."))]),
 'realestate':dict(style='invest',
   tag=("Disciplined real estate investment and development.","استثمار وتطوير عقاري بانضباط."),
   words=("We treat every property as an investment: underwritten with discipline, developed with care, and managed for long-term value.","نتعامل مع كل عقار بوصفه استثمارًا: يُدرس بانضباط، ويُطوَّر بعناية، ويُدار لقيمة طويلة الأمد."),
   about=("CALAVERITE Real Estate develops land and residential projects and invests in commercial property for the Group, applying the Group's investment methodology from due diligence through to value management. Marketing and sales of its projects are handled by licensed brokers and real estate marketers.","تطوّر كالافيريت العقارية الأراضي والمشاريع السكنية وتستثمر في العقار التجاري لصالح المجموعة، وفق منهجية المجموعة الاستثمارية من العناية الواجبة حتى إدارة القيمة، وتعمل مع وسطاء ومسوّقين عقاريين مرخّصين لتسويق مشاريعها."),
   services=[(("Land & residential development","تطوير الأراضي والمشاريع السكنية"),("From site to handover, with cost and quality under control.","من الموقع حتى التسليم، مع ضبط التكلفة والجودة."),[("Site and feasibility studies","دراسات الموقع والجدوى"),("Master planning, design and permitting","التخطيط والتصميم والترخيص"),("Delivery oversight and handover","الإشراف على التنفيذ والتسليم")]),
     (("The Group's own assets","أصول المجموعة"),("Protecting and growing the value of the Group's own real estate.","نحمي قيمة الأصول العقارية المملوكة للمجموعة وننمّيها."),[("Maintenance and value preservation","الصيانة والحفاظ على القيمة"),("Cost and performance monitoring","متابعة التكلفة والأداء"),("Performance reporting to the Group","تقارير الأداء للمجموعة")]),
     (("Licensed marketing partners","شركاء تسويق مرخّصون"),("Our projects are marketed through licensed brokers and real estate marketers.","نسوّق مشاريعنا عبر وسطاء ومسوّقين عقاريين مرخّصين."),[("Selecting licensed partners","اختيار الشركاء المرخّصين"),("Product definition and pricing for our projects","تحديد منتج مشاريعنا وتسعيره"),("Monitoring compliance with real estate advertising rules","متابعة الالتزام بضوابط الإعلان العقاري")]),
     (("Commercial investment","الاستثمار في العقار التجاري"),("The Group invests its own capital in commercial property.","تستثمر المجموعة رأسمالها في العقار التجاري."),[("Opportunity screening and valuation","فرز الفرص وتقييمها"),("Structuring the Group's deals and partnerships","هيكلة صفقات المجموعة وشراكاتها"),("Investment performance monitoring","متابعة أداء الاستثمار")])],
   partners=[(("Landowners","ملاك الأراضي"),("Seeking a development partner to unlock land value.","الباحثون عن شريك تطوير لاستثمار أراضيهم.")),(("Licensed brokers & marketers","الوسطاء والمسوّقون المرخّصون"),("Marketing partners for our projects.","شركاء تسويق مشاريعنا.")),(("Developers","المطورون"),("Seeking joint-venture partners.","الباحثون عن شركاء في مشاريع مشتركة."))]),
 'construction':dict(style='build',
   tag=("Projects managed with discipline. Delivered with qualified partners.","مشاريع تُدار بانضباط، وتُنفَّذ مع شركاء مؤهلين."),
   words=("We manage what we commit to: to specification, within budget and on schedule — with safety ahead of everything.","ندير ما نلتزم به: وفق المواصفات، وضمن الميزانية، وفي الموعد، والسلامة قبل كل شيء."),
   about=("CALAVERITE Construction manages infrastructure and urban and residential development projects on behalf of owners and developers. Construction works are delivered through partnerships with contractors classified under the applicable regulations, with integrated project management, supply-chain control and quality and safety systems.","تدير كالافيريت للإنشاءات مشاريع البنية التحتية والتطوير العمراني والسكني لصالح الملاك والمطورين، وتُنفَّذ أعمال البناء عبر شراكات مع مقاولين مصنفين وفق الأنظمة المعمول بها، بإدارة متكاملة للمشاريع وسلاسل الإمداد ونظم الجودة والسلامة."),
   services=[(("Project management","إدارة المشاريع"),("Scope, schedule and cost under control, on the owner's behalf.","النطاق والجدول والتكلفة تحت السيطرة، نيابةً عن المالك."),[("Planning and scheduling","التخطيط والجدولة"),("Cost and change control","ضبط التكلفة والتغييرات"),("Performance reporting to owners","تقارير الأداء للملاك")]),
     (("Delivery partnerships","شراكات التنفيذ"),("Infrastructure and residential works delivered through classified contractors.","تنفيذ أعمال البنية التحتية والمشاريع السكنية عبر مقاولين مصنفين."),[("Contractor qualification and selection","تأهيل المقاولين واختيارهم"),("Contract and subcontractor management","إدارة العقود والمقاولين من الباطن"),("Delivery oversight and handover","الإشراف على التنفيذ والتسليم")]),
     (("Supply chain","سلاسل الإمداد"),("Reliable materials and qualified suppliers.","مواد موثوقة وموردون مؤهلون."),[("Materials procurement","تأمين المواد"),("Supplier qualification","تأهيل الموردين"),("Site logistics","الخدمات اللوجستية للمواقع")]),
     (("Quality, health & safety","الجودة والصحة والسلامة"),("Safety first on every site.","السلامة أولًا في كل موقع."),[("Quality plans and inspection","خطط الجودة والفحص"),("Occupational health and safety","الصحة والسلامة المهنية"),("Compliance with the Saudi Building Code","الامتثال لكود البناء السعودي")])],
   partners=[(("Project owners","ملاك المشاريع"),("Public and private entities commissioning works.","الجهات العامة والخاصة المالكة للمشاريع.")),(("Developers","المطورون العقاريون"),("Seeking a disciplined project management partner.","الباحثون عن شريك منضبط لإدارة المشاريع.")),(("Classified contractors","المقاولون المصنفون"),("Delivery partners for works packages.","شركاء التنفيذ لحزم الأعمال."))]),
 'events':dict(style='show',
   tag=("Moments designed with care. Delivered without compromise.","لحظات تُصمَّم بعناية، وتُنفَّذ دون تنازل."),
   words=("An event lasts a few hours. The impression it leaves should last far longer.","تدوم الفعالية ساعات، أما أثرها فيجب أن يدوم أطول بكثير."),
   about=("CALAVERITE Events & Experiences designs and produces events, cultural programmes and immersive experiences — from corporate forums and national occasions to private gatherings and brand activations across the Kingdom.","تصمّم كالافيريت للفعاليات والتجارب الفعاليات والبرامج الثقافية والتجارب الغامرة وتنتجها، من المنتديات المؤسسية والمناسبات الوطنية إلى المناسبات الخاصة وتفعيلات العلامات التجارية في أنحاء المملكة."),
   services=[(("Event production","إنتاج الفعاليات"),("From concept to the final moment on the day.","من الفكرة حتى اللحظة الأخيرة يوم الفعالية."),[("Creative concept and design","المفهوم الإبداعي والتصميم"),("Technical production and staging","الإنتاج الفني والتجهيز"),("On-site event management","إدارة التنفيذ في الموقع")]),
     (("Cultural programming","البرامج الثقافية"),("Programmes that bring culture closer to audiences.","برامج تقرّب الثقافة من الجمهور."),[("Programme and content design","تصميم البرامج والمحتوى"),("Speakers and performers","استقطاب المتحدثين والفنانين"),("Audience experience","إدارة تجربة الجمهور")]),
     (("Immersive experiences","التجارب الغامرة"),("Experiences audiences remember.","تجارب تبقى في ذاكرة الجمهور."),[("Experience design","تصميم التجربة"),("Interactive technologies","التقنيات التفاعلية"),("Spatial and visual storytelling","السرد المكاني والبصري")]),
     (("Brand activations","تفعيلات العلامات التجارية"),("Connecting brands with people across the Kingdom.","ربط العلامات التجارية بالجمهور في أنحاء المملكة."),[("Product launches","إطلاق المنتجات"),("Field activations","التفعيلات الميدانية"),("Impact measurement","قياس الأثر")])],
   note=("Every event is delivered once the required licences and permits have been obtained from the competent authorities.","تُنفّذ كل فعالية بعد استكمال التراخيص والتصاريح النظامية من الجهات المختصة."),
   partners=[(("Government & public entities","الجهات الحكومية والعامة"),("National occasions, forums and public programmes.","المناسبات الوطنية والمنتديات والبرامج العامة.")),(("Corporates & brands","الشركات والعلامات التجارية"),("Launches, conferences and activations.","الإطلاقات والمؤتمرات والتفعيلات.")),(("Private clients","العملاء الأفراد"),("Private gatherings produced with discretion.","مناسبات خاصة تُنتج بخصوصية تامة."))]),
 'culture':dict(style='show',
   tag=("Investing in Saudi culture and creativity.","استثمار في الثقافة والإبداع السعودي."),
   words=("Culture is an asset. We invest in it with the same discipline we bring to every sector — in support of Saudi Vision 2030.","الثقافة أصل، ونستثمر فيها بالانضباط ذاته الذي نعمل به في كل قطاع، دعمًا لمستهدفات رؤية السعودية 2030."),
   about=("CALAVERITE Culture & Creative Industries invests in and develops arts, media, entertainment and creative talent, through content, talent development and institutional partnerships.","تستثمر كالافيريت للثقافة والصناعات الإبداعية في الفنون والإعلام والترفيه والمواهب الإبداعية وتطوّرها، من خلال المحتوى وتنمية المواهب والشراكات المؤسسية."),
   services=[(("Arts","الفنون"),("Supporting artists and art projects.","دعم الفنانين والمشاريع الفنية."),[("Exhibitions and art programmes","المعارض والبرامج الفنية"),("Artist support","دعم الفنانين"),("Partnerships with cultural institutions","الشراكات مع المؤسسات الثقافية")]),
     (("Media","الإعلام"),("Content with a Saudi identity.","محتوى بهوية سعودية."),[("Content production","إنتاج المحتوى"),("Digital platforms","المنصات الرقمية"),("Content partnerships","شراكات المحتوى")]),
     (("Entertainment","الترفيه"),("Entertainment projects and partnerships.","مشاريع وشراكات ترفيهية."),[("Entertainment concepts","تطوير المفاهيم الترفيهية"),("Co-investment in projects","الاستثمار المشترك في المشاريع"),("Operating partnerships","شراكات التشغيل")]),
     (("Talent & creators","المواهب وصناع المحتوى"),("Developing creative talent into sustainable careers.","تطوير المواهب الإبداعية إلى مسارات مهنية مستدامة."),[("Talent discovery and development","اكتشاف المواهب وتطويرها"),("Talent and creator management","إدارة المواهب وصناع المحتوى"),("Institutional partnerships","الشراكات المؤسسية")])],
   partners=[(("Cultural institutions","المؤسسات الثقافية"),("Bodies and institutions developing the sector.","الهيئات والمؤسسات المطوّرة للقطاع.")),(("Creators & talent","المبدعون والمواهب"),("Seeking a long-term development partner.","الباحثون عن شريك تطوير طويل الأمد.")),(("Brands & sponsors","العلامات والرعاة"),("Supporting cultural content and programmes.","الداعمون للمحتوى والبرامج الثقافية."))]),
}
STEPS=[(("Identify & analyse","التحديد والتحليل"),("We screen each opportunity against clear criteria.","نفحص كل فرصة وفق معايير واضحة.")),(("Due diligence","العناية الواجبة"),("We verify the facts, the numbers and the risks.","نتحقق من الحقائق والأرقام والمخاطر.")),(("Structure & plan","الهيكلة والتخطيط"),("We set the structure, the plan and the accountabilities.","نحدد الهيكل والخطة والمسؤوليات.")),(("Execute & monitor","التنفيذ والمتابعة"),("We deliver against plan and measure performance.","ننفّذ وفق الخطة ونقيس الأداء.")),(("Manage value","إدارة القيمة"),("We protect and grow value over the long term.","نحمي القيمة وننمّيها على المدى الطويل."))]
PRIN=[(("Governance","الحوكمة"),("Clear authorities and independent accounts for every sector.","صلاحيات واضحة وحسابات مستقلة لكل قطاع.")),(("Compliance","الامتثال"),("We operate in full compliance with the regulations of the Kingdom.","نعمل بالتزام كامل بأنظمة المملكة.")),(("Long-term partnership","الشراكة طويلة الأمد"),("We choose partners carefully, and keep them.","نختار شركاءنا بعناية، ونحافظ عليهم."))]
MODELS=[(("Strategic partnership","الشراكة الاستراتيجية"),("A long-term relationship built on shared objectives.","علاقة طويلة الأمد قائمة على أهداف مشتركة.")),(("Joint venture","المشروع المشترك"),("A dedicated vehicle for a specific opportunity.","كيان مخصص لفرصة محددة.")),(("Project engagement","التعاقد على مشروع"),("A defined scope, timeline and deliverables.","نطاق وجدول زمني ومخرجات محددة."))]
def build_one(S):
    X=EXTRA[S['key']]
    SITE=dict(S); SITE['images']=[S['img']]
    def nav():
        n=[('index.html',t('Home','الرئيسية')),('about.html',t('About the sector','عن القطاع')),('services.html',t('Services','الخدمات'))]
        if S['key']=='retail': n.append(('brands.html',t('Our brands','علاماتنا')))
        return n+[('approach.html',t('Our approach','منهجيتنا')),('contact.html',t('Contact','تواصل'))]
    pages=['index.html','about.html','services.html','approach.html','contact.html']+(['brands.html'] if S['key']=='retail' else [])
    for lang in ('ar','en'):
        core.L=lang
        img=('img/' if lang=='ar' else '../img/')+S['img']
        SITE['legal_links']=[(core.HOLD+('' if lang=='ar' else 'en/')+'privacy',t('Privacy','الخصوصية'))]
        SITE['body_class']='st-'+X['style']
        H=('index.html',t('Home','الرئيسية'))
        name=t(*S['name'])
        AR={'retail':'كالافيريت للتجزئة والتجارة','realestate':'كالافيريت العقارية','construction':'كالافيريت للإنشاءات','events':'كالافيريت للفعاليات والتجارب','culture':'كالافيريت للثقافة والصناعات الإبداعية'}
        full=t('CALAVERITE '+S['name'][0],AR[S['key']])
        go=f'<span class="go" aria-hidden="true">{t("→","←")}</span>'
        note=f'<p class="note" style="margin-top:26px;font-size:15px;color:var(--ink2)">{t(*X["note"])}</p>' if X.get('note') else ''
        cta=f'''<section class="band dark"><div class="wrap split"><div><p class="eyebrow" style="color:rgba(255,255,255,.7)">{t("Work with us","اعمل معنا")}</p><h2>{t("Let us explore it together.","لنستكشفها معًا.")}</h2><p class="sub">{t("We welcome partnership and project opportunities in this sector." if S['key']!='retail' else "For brand partnerships, wholesale and supply.","نرحّب بفرص الشراكة والمشاريع في هذا القطاع." if S['key']!='retail' else "للشراكات بين العلامات، والبيع بالجملة، والتوريد.")}</p></div><div class="btn-row" style="align-self:center;justify-content:flex-end"><a class="btn btn--light" href="contact.html">{t("Contact us","تواصل معنا")}</a><a class="btn btn--ghost" href="services.html">{t("Our services","خدماتنا")}</a></div></div></section>'''
        brand_card=f'''<section class="band tint"><div class="wrap split"><div><p class="eyebrow">{t("Owned brand","علامة مملوكة")}</p><h2>VÉRITÉ</h2><p class="sub">{t("A luxury fragrance house crafting refined, contemporary scents for a discerning clientele.","دار عطور فاخرة تصنع روائح راقية ومعاصرة لعملاء ذوي ذوق رفيع.")}</p><div class="btn-row" style="margin-top:26px"><a class="btn btn--ac" href="https://verite-sa.com" target="_blank" rel="noopener">{t("Visit the store","زيارة المتجر")} ↗</a></div></div><div class="card" style="text-align:center;padding:64px 32px"><div class="maison">VÉRITÉ</div><p style="margin-top:18px">verite-sa.com</p></div></div></section>'''
        body=f'''<section class="cine"><div class="bg" style="background-image:url({img})"></div><div class="in-wrap">
<p class="eyebrow">{t(*S['k'])}</p><h1 class="cine-letters">{name}</h1><p class="tag">{t(*X['tag'])}</p>
<div class="btn-row"><a class="btn btn--ac" href="services.html">{t("Our services","خدماتنا")}</a><a class="btn btn--line" href="contact.html">{t("Contact us","تواصل معنا")}</a></div>
</div><span class="scroll-hint" aria-hidden="true"></span></section>
<section class="black"><div class="wrap"><p class="words">{t(*X['words'])}</p></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Services","الخدمات")}</p><h2>{t("What we do.","ما نقدمه.")}</h2><p class="sub">{t(*S['desc'])}</p></div>
{"".join(f'<a class="linkrow" href="services.html#s{i}"><div><p class="eyebrow" style="margin:0 0 4px">{i:02d}</p><h3>{t(*a)}</h3><p>{t(*d)}</p></div>{go}</a>' for i,(a,d,_) in enumerate(X["services"],1))}{note}</div></section>
{brand_card if S['key']=='retail' else ''}
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Our approach","منهجيتنا")}</p><h2>{t("Disciplined from the first step.","منضبطون من الخطوة الأولى.")}</h2></div>
<div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{t(*a)}</h3></div>' for i,(a,_) in enumerate(STEPS,1))}</div><a style="display:inline-block;margin-top:26px;font-weight:600;color:var(--ac);text-decoration:none" href="approach.html">{t("Read more about our approach","اعرف المزيد عن منهجيتنا")} ›</a></div></section>
{cta}'''
        KW={'construction':('construction project management, Riyadh','إدارة مشاريع الإنشاءات في الرياض')}  # mkt-20261207-keywords
        ttl=full+(' — '+t(*KW[S['key']]) if S['key'] in KW else '')
        page(SITE,'index.html',ttl,t(*S['desc']),'index.html',body,nav())
        body=f'''{phero([H,(None,t("About the sector","عن القطاع"))],t("About the sector","عن القطاع"),name,t(*X['tag']))}
<div class="zoomwrap"><div class="banner" style="background-image:url({img})"></div></div>
<section class="band"><div class="wrap grid2"><div><p class="eyebrow">{t("Who we are","من نحن")}</p><h2>{t("One of CALAVERITE Holding's sectors.","أحد قطاعات كالافيريت القابضة.")}</h2></div><div><p class="sub" style="margin-top:0">{t(*X['about'])}</p><p class="sub">{t("Each CALAVERITE sector runs with a dedicated team and clear accountability, under the Group's governance and commercial registration.","يعمل كل قطاع في كالافيريت بفريق ومسؤوليات واضحة، ضمن إطار حوكمة المجموعة وسجلها التجاري.")}</p></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Who we work with","مع من نعمل")}</p><h2>{t("Our partners and clients.","شركاؤنا وعملاؤنا.")}</h2></div>
<div class="pillars">{"".join(f'<div><div class="n">0{i}</div><h3>{t(*a)}</h3><p>{t(*d)}</p></div>' for i,(a,d) in enumerate(X["partners"],1))}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Engagement models","نماذج التعاون")}</p><h2>{t("How we partner.","كيف نتشارك.")}</h2></div>
<div class="grid3">{"".join(f'<div class="card"><h3>{t(*a)}</h3><p>{t(*d)}</p></div>' for a,d in MODELS)}</div></div></section>
{cta}'''
        page(SITE,'about.html',t('About the sector','عن القطاع')+' — '+full,t(*X['about']),'about.html',body,nav())
        body=f'''{phero([H,(None,t("Services","الخدمات"))],t("Services","الخدمات"),t("Our capabilities.","قدراتنا."),t(*S['desc']))}
<section class="band" style="padding-top:10px"><div class="wrap">{"".join(f'<div class="svc" id="s{i}"><div><div class="n">{i:02d}</div><h3>{t(*a)}</h3><p>{t(*d)}</p></div><div><div class="lbl">{t("What we deliver","ما نقدمه")}</div><ul>{"".join(f"<li>{t(*x)}</li>" for x in xs)}</ul></div></div>' for i,(a,d,xs) in enumerate(X["services"],1))}{note}</div></section>
{cta}'''
        page(SITE,'services.html',t('Services','الخدمات')+' — '+full,t(*S['desc']),'services.html',body,nav())
        body=f'''{phero([H,(None,t("Our approach","منهجيتنا"))],t("Our approach","منهجيتنا"),t("One methodology across the Group.","منهجية واحدة على مستوى المجموعة."),t("Every opportunity follows the same disciplined sequence, from identification to long-term value management.","تمر كل فرصة بالتسلسل المنضبط نفسه، من تحديدها حتى إدارة قيمتها على المدى الطويل."))}
<section class="band soft"><div class="wrap"><div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{t(*a)}</h3><p>{t(*d)}</p></div>' for i,(a,d) in enumerate(STEPS,1))}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Principles","المبادئ")}</p><h2>{t("What we hold ourselves to.","ما نلتزم به.")}</h2></div>
<div class="pillars">{"".join(f'<div><div class="n">0{i}</div><h3>{t(*a)}</h3><p>{t(*d)}</p></div>' for i,(a,d) in enumerate(PRIN,1))}</div></div></section>
{cta}'''
        page(SITE,'approach.html',t('Our approach','منهجيتنا')+' — '+full,t('One disciplined methodology across the Group.','منهجية منضبطة واحدة على مستوى المجموعة.'),'approach.html',body,nav())
        if S['key']=='retail':
            body=f'''{phero([H,(None,t("Our brands","علاماتنا"))],t("Our brands","علاماتنا"),t("Brands we own and operate.","علامات نملكها وندير تشغيلها."))}{brand_card}{cta}'''
            page(SITE,'brands.html',t('Our brands','علاماتنا')+' — '+full,t('VÉRITÉ, a luxury fragrance house.','VÉRITÉ، دار عطور فاخرة.'),'brands.html',body,nav())
        body=f'''{phero([H,(None,t("Contact","تواصل"))],t("Contact","تواصل"),t("Let us talk.","لنتحدث."),t("For partnership, project and business enquiries.","لاستفسارات الشراكة والمشاريع والأعمال."))}
<section class="band" style="padding-top:10px"><div class="wrap split"><div class="kv"><div><span>{t("Email","البريد الإلكتروني")}</span><b><a href="mailto:{S['mail']}" style="text-decoration:none">{S['mail']}</a></b></div><div><span>{t("Head office","المقر الرئيسي")}</span><b>{t("Collabs Al Narjis, Othman bin Affan Rd, Riyadh 13324","كولابز النرجس، طريق عثمان بن عفان، الرياض 13324")}</b></div><div><span>{t("Response time","مدة الرد")}</span><b>{t("Within two business days","خلال يومي عمل")}</b></div></div>
{zoho_form()}</div></section>'''
        page(SITE,'contact.html',t('Contact','تواصل')+' — '+full,t('Contact us.','تواصل معنا.'),'contact.html',body,nav())
    finish(SITE,pages)
def build():
    for S in SECTORS:
        if S['key'] in EXTRA: build_one(S)
if __name__=='__main__': build()
