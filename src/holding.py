import json
import core, ds
from core import t, phero, zoho_form
from data import SECTORS
# نظام التصميم 2026-12 (committee-20261208-sites-9plus، الخيار أ، اعتماد سلطان 8 ديسمبر 2026 و«اعملها الان»)
SITE=dict(key='holding',url='https://calaverite.sa/',sub='HOLDING COMPANY',ac='#000000',ac2='#000000',acs='#f5f5f7',
  brand=('Calaverite Holding','كالافيريت القابضة'),brand_full=('Calaverite Holding Company','شركة كالافيريت القابضة'),mail='info@calaverite.sa',
  images=['sultan-aldalbahi.webp','sultan-aldalbahi.jpg'],
  legal_links=[('privacy.html',None)],
  nf_links=[('index.html',('Home','الرئيسية')),('sectors.html',('Sectors','القطاعات'))],
  redirects='/advisory https://consulting.calaverite.sa/advisory 301\n/en/advisory https://consulting.calaverite.sa/en/advisory 301\n/advisory.html https://consulting.calaverite.sa/advisory 301\n/terms https://consulting.calaverite.sa/terms 301\n/en/terms https://consulting.calaverite.sa/en/terms 301\n/terms.html https://consulting.calaverite.sa/terms 301\n/governance.html /governance 301\n'+('' if core.CAREERS_LIVE else '/careers / 302\n/careers.html / 302\n/en/careers /en/ 302\n/en/careers.html /en/ 302\n'))
def nav(): return [('about.html',t('About','من نحن')),('sectors.html',t('Sectors','القطاعات')),('governance.html',t('Governance','الحوكمة')),('leadership.html',t('Leadership','القيادة')),('contact.html',t('Contact','تواصل'))]
def page(site,fname,title,desc,active,body,navl,extra_head=''): ds.page2(site,fname,title,desc,active,body,navl,extra_head=extra_head)
def img(n): return '/img/'+n
def ext(s): return ds.surl(s)
CONS=lambda: 'https://consulting.calaverite.sa/'+('' if core.L=='ar' else 'en/')
EN={'consulting':'Consulting','retail':'Retail','realestate':'Real Estate','construction':'Construction','events':'Events','culture':'Culture'}
def ROWS(): return {
 'consulting':(t("Advisory Session, Diagnostic & Assessment and Advisory Membership.","الجلسة الاستشارية، والتشخيص والتقييم، والعضوية الاستشارية."),t("Visit website","زيارة الموقع")),
 'retail':(t('Building brands and running digital commerce. Its brands include <span class="en">VÉRITÉ</span>.','بناء العلامات وتشغيل التجارة الرقمية. ومن علاماتها <span class="en">VÉRITÉ</span>.'),t("Visit website","زيارة الموقع")),
 'realestate':(t("Assessing real estate development and partnership opportunities; we do not provide brokerage or property marketing.","دراسة فرص التطوير العقاري والشراكات، ولا نقدّم الوساطة أو التسويق العقاري."),t("Partnership requests","طلبات الشراكة")),
 'construction':(t("We receive project requests and coordinate delivery with classified contractors and licensed engineering offices.","نتلقى طلبات المشاريع، وننسّق تنفيذها مع مقاولين مصنّفين ومكاتب هندسية مرخّصة."),t("Send a project request","أرسل طلب مشروع")),
 'events':(t("Corporate events and brand activations, produced with licensed partners.","الفعاليات المؤسسية وتفعيلات العلامات التجارية، تُنتج مع شركاء مرخّصين."),t("Partnership requests","طلبات الشراكة")),
 'culture':(t("Partnerships in content, the arts and the creative industries with organisations that share our long-term view.","شراكات في المحتوى والفنون والصناعات الإبداعية مع جهات تشاركنا الرؤية طويلة الأمد."),t("Partnership requests","طلبات الشراكة"))}
def sector_index():
    R=ROWS(); out=''
    for i,s in enumerate(SECTORS,1):
        p,act=R[s['key']]
        host=s['host'] if not s.get('slug') else 'calaverite.sa/sectors/'+s['slug']
        # كل الصفوف روابط كاملة؛ فيريت نص فقط بلا رابط خارجي ولا سهم (approvals/sites-remove-verite-arrow-all-20261218)
        out+=f'<a class="srow" href="{ext(s)}"><span class="n">{i:02d}</span><h3>{t(*s["name"])}{"<small class=en>"+EN[s["key"]]+"</small>" if core.L=="ar" else ""}</h3><p>{p}</p><span class="go2">{act}<span class="en">{host}</span></span></a>'
    return f'<div class="idx">{out}</div>'
def gov3(): return f'''<div class="gov3"><div><h3>{t("Operational independence","استقلالية التشغيل")}</h3><p>{t("Each sector has its own plan and performance indicators, is reviewed regularly and is accountable for its results.","لكل قطاع خطة ومؤشرات أداء يُراجع بها دوريًا، ويُسأل عن نتائجه.")}</p></div>
<div><h3>{t("One governance","حوكمة واحدة")}</h3><p>{t("A written governance charter, a delegation-of-authority matrix and a conflict-of-interest policy.","ميثاق حوكمة مكتوب، ومصفوفة صلاحيات، وسياسة لتعارض المصالح.")}</p></div>
<div><h3>{t("Clear dealings","تعاملات واضحة")}</h3><p>{t("One commercial registration and one VAT number; payments are received into the company bank account only.","سجل تجاري واحد ورقم ضريبي واحد، وتُحصَّل المدفوعات في حساب الشركة البنكي فقط.")}</p></div></div>'''
def cons_band(): return f'''<section class="hband" id="consult" aria-label="{t("Consulting","الاستشارات")}"><div class="wrap"><div><h2>{t("Looking for advice for your business?","تبحث عن استشارة لمنشأتك؟")}</h2><p>{t("Start with a first advisory session at Calaverite Consulting: 75 minutes on one topic you choose.","ابدأ بالجلسة الاستشارية الأولى مع كالافيريت للاستشارات الإدارية: 75 دقيقة في موضوع واحد تختاره.")}</p></div>
<div><a class="btn" href="{CONS()}#book">{t("Request your first session","اطلب الجلسة الأولى")}</a><p class="fine">{t("SAR 7,500 excl. VAT, with a written decision memo within 48 hours and a written follow-up question within 14 days.","7,500 ريال غير شاملة الضريبة، مع مذكرة قرار مكتوبة خلال 48 ساعة وسؤال متابعة مكتوب خلال 14 يومًا.")}</p></div></div></section>'''
def register(): return f'''<div class="register" aria-label="{t("Company details","بيانات الشركة")}"><dl>
<div><dt>{t("Sectors","القطاعات")}</dt><dd>6</dd></div><div><dt>{t("Unified CR","السجل التجاري (الرقم الموحد)")}</dt><dd class="en">7050541080</dd></div>
<div><dt>{t("VAT No.","الرقم الضريبي")}</dt><dd class="en">313093608700003</dd></div><div><dt>{t("Headquarters","المقر الرئيسي")}</dt><dd>{t("Riyadh","الرياض")}<small>{t("Al Narjis","حي النرجس")}</small></dd></div></dl></div>'''
def contact_band(): return f'''<section class="contact2" id="contact"><div class="wrap"><div><h2>{t("Partnerships and investment","الشراكات والاستثمار")}</h2><p>{t("Investors, partners and institutions: send a short profile and the partnership topic.","للمستثمرين والشركاء والمؤسسات: أرسل نبذة عن جهتك وموضوع الشراكة.")}</p></div>
<div><!--email_off--><a class="mail en" href="mailto:info@calaverite.sa">info@calaverite.sa</a><!--/email_off--></div></div></section>'''
def index():
    fac=ds.logo_pattern_svg(t("Pattern derived from the Calaverite logo","نقش مشتق من شعار كالافيريت"))
    body=f'''<section class="hero" style="padding-bottom:0"><div class="wrap"><div class="split75">
<div><p class="kicker">{t("Calaverite Holding Company, Riyadh","شركة كالافيريت القابضة، الرياض")}</p>
<h1 class="lm" style="font-size:clamp(38px,6vw,76px);line-height:1.18">{t("Independent sectors.<br>One standard.","قطاعات مستقلة،<br>بمعيار واحد.")}</h1>
<p class="lead">{t("Calaverite Holding is a Saudi group headquartered in Riyadh. It builds specialised sectors, each run independently to high professional standards.","كالافيريت القابضة مجموعة سعودية مقرها الرياض، تبني قطاعات متخصصة تعمل كل منها باستقلالية وبمعايير مهنية عالية.")}</p>
<div class="ctas"><a class="btn btn--ac" href="#sectors">{t("Explore our sectors","استكشف القطاعات")}</a><a class="tlink" style="color:#000" href="#consult">{t("Looking for advice for your business?","تبحث عن استشارة لمنشأتك؟")}</a></div></div>
<figure class="art" style="aspect-ratio:4/5">{fac}</figure></div>
{register()}</div></section>
<section class="blk" id="sectors"><div class="wrap"><div class="sh"><h2>{t("Our sectors","قطاعات المجموعة")}</h2><p>{t("Six sectors, each with its own remit and request route, under one management and one governance framework.","ستة قطاعات، لكل قطاع نطاقه ومسار طلباته، تحت إدارة واحدة وإطار حوكمة واحد.")}</p></div>{sector_index()}</div></section>
<section class="blk" id="governance" style="background:var(--soft)"><div class="wrap"><div class="sh"><h2>{t("How we run the group","كيف ندير المجموعة")}</h2><p>{t("Every sector works to its own plan and indicators; every decision follows written authorities.","كل قطاع يعمل بخطته ومؤشراته، وكل قرار يمر بصلاحيات مكتوبة.")}</p></div>{gov3()}
<p style="margin-top:var(--s5)"><a class="tlink" style="color:#000" href="{core.clean('governance.html')}">{t("Read the governance framework","اقرأ إطار الحوكمة")}</a></p></div></section>
{cons_band()}
{contact_band()}'''
    page(SITE,'index.html',t('Calaverite Holding','كالافيريت القابضة'),t('Calaverite Holding is a Riyadh-based Saudi group with sectors in consulting, retail, real estate, events, culture and construction.','كالافيريت القابضة مجموعة سعودية في الرياض تدير قطاعات الاستشارات والتجزئة والعقار والفعاليات والثقافة والإنشاءات.'),None,body,nav())
def about():
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('About','من نحن'))],t("About","من نحن"),t("A Saudi group of specialised sectors.","مجموعة سعودية من القطاعات المتخصصة."),t("Riyadh, Kingdom of Saudi Arabia","الرياض، المملكة العربية السعودية"))}
<section class="blk" style="padding-top:0"><div class="wrap split57"><figure class="art" style="aspect-ratio:4/5">{ds.logo_pattern_svg(t("Pattern derived from the Calaverite logo","نقش مشتق من شعار كالافيريت"))}</figure>
<div><p class="sub" style="margin-top:0">{t("Calaverite Holding is a Saudi group headquartered in Riyadh. It builds specialised sectors, each run independently to high professional standards: management consulting, retail and brands, real estate, events and experiences, culture and creative industries, and construction.","كالافيريت القابضة مجموعة سعودية مقرها الرياض، تبني قطاعات متخصصة تعمل كل منها باستقلالية وبمعايير مهنية عالية: الاستشارات الإدارية، والتجزئة والعلامات، والعقار، والفعاليات والتجارب، والثقافة والصناعات الإبداعية، والإنشاءات.")}</p>
<p class="sub">{t("Each sector works to its own plan and indicators, under one management and one governance framework.","يعمل كل قطاع بخطته ومؤشراته، تحت إدارة واحدة وإطار حوكمة واحد.")}</p></div></div></section>
<section class="blk" style="background:var(--soft)"><div class="wrap"><div class="sh"><h2>{t("Our sectors","قطاعات المجموعة")}</h2></div>{sector_index()}</div></section>
{contact_band()}'''
    page(SITE,'about.html',t('About — Calaverite Holding','من نحن — كالافيريت القابضة'),t('A Saudi group of specialised sectors, headquartered in Riyadh.','مجموعة سعودية من القطاعات المتخصصة، مقرها الرياض.'),'about.html',body,nav())
def governance():
    fw=[(t("Written governance charter","ميثاق حوكمة مكتوب"),t("Sets out how the Group and each sector are directed, reviewed and held to account.","يحدد كيف تُدار المجموعة وكل قطاع، وكيف تُراجع وتُساءل.")),(t("Delegation-of-authority matrix","مصفوفة الصلاحيات"),t("Who may approve what, and up to which limit, at Group and sector level.","من يعتمد ماذا، وإلى أي حد، على مستوى المجموعة والقطاع.")),(t("Documented transactions","توثيق المعاملات"),t("Every transaction is documented and approved under a written authority matrix.","تُوثَّق كل معاملة بمستند، وتُعتمد وفق مصفوفة صلاحيات مكتوبة.")),(t("Conflict of interest","تعارض المصالح"),t("Interests are declared in writing, and the conflicted party steps out of the decision.","يُفصح عن المصالح كتابيًا، ويتنحى صاحب المصلحة عن القرار."))]
    steps=[(t("Identify and analyse","التحديد والتحليل"),t("Each opportunity is screened against clear criteria.","تُفحص كل فرصة وفق معايير واضحة.")),(t("Verify","التحقق"),t("Facts, numbers and risks are checked before any commitment.","نتحقق من الحقائق والأرقام والمخاطر قبل أي التزام.")),(t("Structure and plan","الهيكلة والتخطيط"),t("Structure, plan and accountabilities are set in writing.","تُحدد الهيكلة والخطة والمسؤوليات كتابيًا.")),(t("Deliver and monitor","التنفيذ والمتابعة"),t("Work is delivered against plan, with regular performance reporting.","التنفيذ وفق الخطة، مع تقارير أداء دورية.")),(t("Review","المراجعة"),t("Each sector is reviewed against its own plan and indicators.","يُراجع كل قطاع وفق خطته ومؤشراته."))]
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Governance','الحوكمة'))],t("Governance","الحوكمة"),t("Every decision follows written authorities.","كل قرار يمر بصلاحيات مكتوبة."),t("One governance framework for every sector, and one method for assessing every opportunity.","إطار حوكمة واحد لكل القطاعات، ومنهجية واحدة لتقييم كل فرصة."))}
<section class="blk" style="padding-top:0"><div class="wrap">{gov3()}</div></section>
<section class="blk" style="background:var(--soft)"><div class="wrap"><div class="sh"><h2>{t("The governance framework","إطار الحوكمة")}</h2></div><div class="std4">{"".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in fw)}</div></div></section>
<section class="blk"><div class="wrap"><div class="sh"><h2>{t("How we assess opportunities","كيف نقيّم الفرص")}</h2><p>{t("Five steps, from first screening to regular review.","خمس خطوات، من الفحص الأول حتى المراجعة الدورية.")}</p></div>
<div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(steps,1))}</div></div></section>
{contact_band()}'''
    page(SITE,'governance.html',t('Governance — Calaverite Holding','الحوكمة — كالافيريت القابضة'),t('The governance framework of Calaverite Holding: a written charter, a delegation-of-authority matrix and a conflict-of-interest policy, with a five-step method for assessing every opportunity.','إطار حوكمة كالافيريت القابضة: ميثاق مكتوب، ومصفوفة صلاحيات، وسياسة لتعارض المصالح، ومنهجية من خمس خطوات لتقييم كل فرصة.'),'governance.html',body,nav())
def sectors():
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Sectors','القطاعات'))],t("Sectors","القطاعات"),t("Our sectors","قطاعات المجموعة"),t("Six sectors, each with its own remit and request route, under one management and one governance framework.","ستة قطاعات، لكل قطاع نطاقه ومسار طلباته، تحت إدارة واحدة وإطار حوكمة واحد."))}
<section class="blk" style="padding-top:0"><div class="wrap">{sector_index()}</div></section>{cons_band()}'''
    page(SITE,'sectors.html',t('Sectors — Calaverite Holding','القطاعات — كالافيريت القابضة'),t('The six sectors of Calaverite Holding: management consulting, retail and commerce, real estate, construction, events and experiences, and culture and creative industries — each with its own remit and request route under one governance framework.','قطاعات كالافيريت القابضة الستة: الاستشارات الإدارية، والتجزئة والتجارة، والعقار، والإنشاءات، والفعاليات والتجارب، والثقافة والصناعات الإبداعية؛ لكل قطاع نطاقه ومسار طلباته تحت إطار حوكمة واحد.'),'sectors.html',body,nav())
def leadership():
    # المرحلة 0: الأسماء العربية المعتمدة للشركات السابقة (content-20261205 بند 4)، «سابقة» للعضويات المنتهية، بلا سنة تأسيس لكالافيريت، وبلا سطر «3 مليارات».
    tl=[(t("Present","حاليًا"),t("Calaverite Holding","كالافيريت القابضة"),t("Founding Partner and Chief Executive Officer","الشريك المؤسس والرئيس التنفيذي")),
        ("2022 – 2025",t("Azoum United Contracting","عزوم المتحدة للمقاولات"),t("Partner and Vice President, Business Development — Led client relationships and project origination","شريك ونائب الرئيس لتطوير الأعمال — قيادة علاقات العملاء واستقطاب المشاريع")),
        ("2020 – 2022",t("Majdoul Real Estate","مجدول العقارية"),t("Co-Founder and Chief Executive Officer","شريك مؤسس ورئيس تنفيذي")),
        ("2016 – 2020",t("Othoob United Group","مجموعة عذوب المتحدة"),t("Co-Founder and Chief Executive Officer","شريك مؤسس ورئيس تنفيذي")),
        ("2014 – 2016",t("Al-Nawafel Contracting","النوافل للمقاولات"),t("Sales Manager, Prefabricated Buildings","مدير المبيعات، قطاع المباني الجاهزة"))]
    mem=[t("Member, Saudi-Cambodian Business Council, Federation of Saudi Chambers (current)","عضوية مجلس الأعمال السعودي الكمبودي، اتحاد الغرف السعودية (قائمة)"),t("Board member, Arabian Management Company (current)","عضوية مجلس إدارة العربية للإدارة (قائمة)"),t("Board member, Majdoul Real Estate (former)","عضوية مجلس إدارة مجدول العقارية (سابقة)"),t("Board member, Othoob United Group (former)","عضوية مجلس إدارة مجموعة عذوب المتحدة (سابقة)")]
    paras=[t("Sultan bin Ayed Aldalbahi is a Saudi entrepreneur and executive, and the Founding Partner and Chief Executive Officer of Calaverite Holding.","سلطان بن عايد الدلبحي رائد أعمال وتنفيذي سعودي، والشريك المؤسس والرئيس التنفيذي لشركة كالافيريت القابضة."),
           t("His career has centred on founding, developing and leading businesses in contracting, real estate, business services and commerce: turning opportunities into operating companies, building organisational structures and leading growth.","تركّزت مسيرته على تأسيس الأعمال وتطويرها وقيادتها في المقاولات والعقار وخدمات الأعمال والتجارة: تحويل الفرص إلى شركات قائمة، وبناء الهياكل التنظيمية، وقيادة النمو."),
           t("At Calaverite Holding he leads the development of the Group and its sectors under one governance framework.","يقود في كالافيريت القابضة تطوير المجموعة وقطاعاتها ضمن إطار حوكمة واحد.")]
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Leadership','القيادة'))],t("Leadership","القيادة"),t("Leadership","القيادة"))}
<section class="blk" style="padding-top:0"><div class="wrap lgrid" style="align-items:start"><picture><source type="image/webp" srcset="{img('sultan-aldalbahi.webp')}"><img src="{img('sultan-aldalbahi.jpg')}" width="480" height="600" alt="{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}" decoding="async"></picture>
<div><p class="role">{t("Founding Partner and Chief Executive Officer — Calaverite Holding","الشريك المؤسس والرئيس التنفيذي — كالافيريت القابضة")}</p><p class="name">{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}</p>
<p style="margin:0 0 var(--s3);display:flex;gap:14px;align-items:baseline"><b style="font-size:40px;font-weight:600;line-height:1" class="num">{t("12+","+12")}</b><span style="color:var(--ink2)">{t("years of executive experience, since 2014","عامًا من الخبرة التنفيذية، منذ 2014")}</span></p>
{"".join(f'<p style="color:var(--ink2)">{p}</p>' for p in paras)}
<h2 style="font-size:22px;margin:var(--s5) 0 var(--s2)">{t("Career record","السجل المهني")}</h2><ol class="recl">{"".join(f'<li><span>{a}</span><div><b style="font-weight:600">{b}</b><br><span style="color:var(--ink2)">{c}</span></div></li>' for a,b,c in tl)}</ol>
<h2 style="font-size:22px;margin:var(--s5) 0 var(--s2)">{t("Memberships","العضويات")}</h2><ul class="need">{"".join(f"<li>{m}</li>" for m in mem)}</ul></div></div></section>'''
    # exec-20261211-ceo-leadership-page (approvals/brand-20261210-ceo-search-presence): العنوان والوصف بالنص المعتمد حرفيًا؛ ProfilePage/Person بلا sameAs حتى يصل رابط لينكدإن المعتمد
    url=SITE['url']+('' if core.L=='ar' else 'en/')+'leadership'
    person={"@type":"Person","@id":SITE['url']+'leadership#person',"name":t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي"),"jobTitle":t("Founding Partner and Chief Executive Officer","الشريك المؤسس والرئيس التنفيذي"),
            "worksFor":{"@type":"Organization","name":t("Calaverite Holding","كالافيريت القابضة"),"url":SITE['url']},"image":SITE['url']+'img/sultan-aldalbahi.jpg',"url":url}
    ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ProfilePage","inLanguage":core.L,"url":url,"mainEntity":person},ensure_ascii=False).replace('</','<\\/')+'</script>'
    page(SITE,'leadership.html',t('Sultan bin Ayed Aldalbahi — Chief Executive Officer, Calaverite Holding','سلطان بن عايد الدلبحي — الرئيس التنفيذي، كالافيريت القابضة'),t('Sultan bin Ayed Aldalbahi, Founding Partner and Chief Executive Officer of Calaverite Holding. His career record since 2014 and memberships.','سلطان بن عايد الدلبحي، الشريك المؤسس والرئيس التنفيذي لكالافيريت القابضة. سجله المهني منذ 2014 وعضوياته.'),'leadership.html',body,nav(),extra_head=ld)
def contact():
    body=f'''{phero([('index.html',t('Home','الرئيسية')),(None,t('Contact','تواصل'))],t("Contact","تواصل"),t("Contact us.","تواصل معنا."),t("For partnership, investment and business development enquiries.","لاستفسارات الشراكة والاستثمار وتطوير الأعمال."))}
<section class="blk" style="padding-top:0"><div class="wrap split">
<div class="kv"><div><span>{t("Email","البريد الإلكتروني")}</span><b><!--email_off--><a href="mailto:info@calaverite.sa" style="text-decoration:none">info@calaverite.sa</a><!--/email_off--></b></div>
<div><span>{t("Head office","المقر الرئيسي")}</span><b>{t("Othman Bin Affan Road, Al Narjis, Riyadh 13324, Saudi Arabia","طريق عثمان بن عفان، حي النرجس، الرياض 13324، المملكة العربية السعودية")}</b></div>
<div><span>{t("Response time","مدة الرد")}</span><b>{t("Within two business days","خلال يومي عمل")}</b></div>
<div style="border-top:1px solid var(--line);padding-top:18px"><span>{t("Looking for advice for your business?","تبحث عن استشارة لمنشأتك؟")}</span><b><a href="{CONS()}#book" style="text-decoration:none">{t("Request your first session","اطلب الجلسة الأولى")} ›</a></b></div></div>
{zoho_form(sector='holding')}
</div></section>'''
    page(SITE,'contact.html',t('Contact — Calaverite Holding','تواصل — كالافيريت القابضة'),t('Contact Calaverite Holding.','تواصل مع كالافيريت القابضة.'),'contact.html',body,nav())

# صفحة «انضم إلينا» (hr-20261206-careers) — «شبكة خبراء كالافيريت» 23/12/2026، منشورة بأمر سلطان «سو صفحة الخبراء».
# CAREERS_FORM_URL: نموذج Zoho العام للسير (يبقى مسارًا ثانويًا للوظائف المستقبلية).
CAREERS_FORM_URL="https://forms.zohopublic.com/sultancalav1/form/CalaveriteCareers/formperma/Q8DjNK3qWNZzOEWOeGilPZRqY6NjLZz4kw3WkyUyXlg"
HR_MAIL='hr@calaverite.sa'
# شبكة الخبراء: يُرسل النموذج إلى Worker «calaverite-experts» (نمط verite-returns). فارغ = مسودة، الإرسال معطّل.
EXPERTS_ENDPOINT='https://calaverite-experts.calaverite-sa.workers.dev/submit'
TURNSTILE_SITEKEY='0x4AAAAAAG-ouyw-WXHR9XN-'  # مفتاح الموقع العام (ويدجت Turnstile «calaverite-experts»)
EXPERTS_MAIL='experts@calaverite.sa'
RETENTION_MONTHS=24
def expert_areas(): return [
  ('waqf',t("Awqaf (endowments) and waqf asset revival","الأوقاف وإحياء الأصول الوقفية")),
  ('nonprofit',t("Non-profit sector and governance","القطاع غير الربحي والحوكمة")),
  ('strategy',t("Strategy and planning","الاستراتيجية والتخطيط")),
  ('mgmt',t("Management consulting and restructuring","الاستشارات الإدارية وإعادة الهيكلة")),
  ('hr',t("Human resources and organisation design","الموارد البشرية والتصميم التنظيمي")),
  ('finance',t("Finance, feasibility and valuation","المالية ودراسات الجدوى والتقييم")),
  ('research',t("Research, field studies and statistics","البحوث والدراسات الميدانية والإحصاء")),
  ('re_val',t("Real estate valuation and studies","التقييم والدراسات العقارية")),
  ('re_dev',t("Real estate development","التطوير العقاري")),
  ('contracting',t("Contracting and engineering project management","المقاولات وإدارة المشاريع الهندسية")),
  ('legal',t("Legal and regulatory affairs","الشؤون القانونية والأنظمة")),
  ('digital',t("Digital transformation and data","التحول الرقمي والبيانات"))]
CAREERS_CSS='''<style>
.xp-hero h1{max-width:900px}
.xp-terms{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s5);border-top:1px solid #000}
.xp-terms>div{padding-top:var(--s3)}.xp-terms .n{font-size:14px;color:var(--muted);font-feature-settings:"tnum"}
.xp-terms h3{font-size:22px;margin:6px 0 10px}.xp-terms p{margin:0;color:var(--ink2);font-size:17px}
.xp-areas{list-style:none;margin:0;padding:0;border-top:1px solid #000;display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s5)}
.xp-areas li{display:flex;gap:16px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--line2);font-size:17px}
.xp-areas li span{font-size:13px;color:var(--muted);min-width:22px;font-feature-settings:"tnum"}
.xp-areas li.pri b{font-weight:600}.xp-areas li.pri em{font-style:normal;font-size:13px;color:#000;border:1px solid #000;border-radius:3px;padding:0 8px;margin-inline-start:auto;white-space:nowrap}
.xpf{background:#fff;border:1px solid var(--line2);border-radius:6px;padding:var(--s4);display:grid;gap:20px}
.xpf .row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.xpf label,.xpf legend{display:block;font-size:15px;font-weight:600;margin:0 0 6px;color:var(--ink)}
.xpf .xo{font-weight:400;color:var(--muted);font-size:13px}
.xpf input[type=text],.xpf input[type=email],.xpf input[type=tel],.xpf input[type=url],.xpf input[type=number],.xpf select,.xpf textarea{font:inherit;font-size:16px;width:100%;border:1px solid var(--line2);border-radius:4px;padding:12px 14px;background:#fff;color:var(--ink);min-height:48px}
.xpf input:focus,.xpf select:focus,.xpf textarea:focus{outline:2px solid #000;outline-offset:1px;border-color:#000}
.xpf textarea{min-height:96px;resize:vertical}
.xpf fieldset{border:0;margin:0;padding:0;min-width:0}
.xpf .chipset{display:flex;flex-wrap:wrap;gap:8px}
.xpf .chip{position:relative}.xpf .chip input{position:absolute;opacity:0;inset:0;cursor:pointer}
.xpf .chip span{display:inline-flex;align-items:center;min-height:40px;border:1px solid var(--line2);border-radius:4px;padding:6px 14px;font-size:15px;cursor:pointer;background:#fff}
.xpf .chip input:checked+span{background:#000;color:#fff;border-color:#000}
.xpf .chip input:focus-visible+span{outline:2px solid #000;outline-offset:2px}
.xpf .file{border:1px dashed var(--line2);border-radius:4px;padding:14px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;font-size:15px;color:var(--ink2)}
.xpf .file input{font:inherit;font-size:14px;max-width:100%}
.xpf .hint{font-size:13px;color:var(--muted);margin:6px 0 0}
.xpf .err{font-size:13px;color:#b3261e;margin:6px 0 0}
.xpf [aria-invalid=true]{border-color:#b3261e!important}
.xpf .consent{display:flex;gap:12px;align-items:flex-start;font-size:14px;font-weight:400;color:var(--ink2);line-height:1.7;background:var(--soft);border-radius:4px;padding:14px 16px;margin:0}
.xpf .consent input{width:20px;height:20px;flex:none;margin-top:3px;accent-color:#000}
.xpf .hp{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.xpf .btn{width:100%}
.xpf .status{font-size:15px;border-radius:4px;padding:14px 16px;margin:0}
.xpf .status.ok{background:var(--soft);color:var(--ink)}.xpf .status.bad{background:#fdecea;color:#8c1d18}
.xpf .draft{font-size:13px;color:var(--muted);text-align:center;margin:0}
.xp-steps{list-style:none;margin:var(--s3) 0 0;padding:0;border-top:1px solid #000}.xp-steps li{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid var(--line2);font-size:17px}.xp-steps li span{font-size:13px;color:var(--muted);min-width:22px;padding-top:4px;font-feature-settings:"tnum"}
.xp-data{max-width:860px}.xp-data p{color:var(--ink2)}.xp-data b{color:var(--ink)}
@media (max-width:1000px){.xp-terms{grid-template-columns:1fr;gap:var(--s3)}.xp-areas{grid-template-columns:1fr}}
@media (max-width:640px){.xpf{padding:var(--s3) 16px}.xpf .row2{grid-template-columns:1fr}}
</style>'''
def careers():
    mail=f'<!--email_off--><a href="mailto:{EXPERTS_MAIL}" dir="ltr" style="text-decoration:none">{EXPERTS_MAIL}</a><!--/email_off-->'
    areas=expert_areas()
    alist="".join((f'<li class="pri"><span>{i:02d}</span><b>{n}</b><em>{t("Priority","أولوية")}</em></li>' if k=='waqf' else f'<li><span>{i:02d}</span>{n}</li>') for i,(k,n) in enumerate(areas,1))
    chips="".join(f'<label class="chip"><input type="checkbox" name="areas" value="{k}"><span>{n}</span></label>' for k,n in areas)
    eng=[('project',t("Per project","بالمشروع")),('parttime',t("Part-time","دوام جزئي")),('advisory',t("Advisory / review","استشاري أو مراجع"))]
    engchips="".join(f'<label class="chip"><input type="checkbox" name="engagement" value="{k}"><span>{n}</span></label>' for k,n in eng)
    yrs=[('','—'),('3-5',t("3–5 years","3–5 سنوات")),('6-10',t("6–10 years","6–10 سنوات")),('11-15',t("11–15 years","11–15 سنة")),('16+',t("16 years or more","16 سنة فأكثر"))]
    yopts="".join(f'<option value="{v}">{n}</option>' for v,n in yrs)
    live=bool(EXPERTS_ENDPOINT)
    ts=f'<div class="cf-turnstile" data-sitekey="{TURNSTILE_SITEKEY}" data-language="{core.L}"></div>' if live and TURNSTILE_SITEKEY else ''
    consent=t(f"I agree that Calaverite Holding Company may process my details and CV only to assess me for its projects, and keep them for {RETENTION_MONTHS} months. I may withdraw this consent or request deletion at any time via ",
              f"أوافق على أن تعالج شركة كالافيريت القابضة بياناتي وسيرتي لتقييمي لمشاريعها فقط، وأن تحتفظ بها {RETENTION_MONTHS} شهرًا، ولي سحب موافقتي أو طلب حذفها في أي وقت عبر ")
    form=f'''<form class="xpf" id="xpf" novalidate data-endpoint="{EXPERTS_ENDPOINT}" aria-describedby="xpf-note">
<div class="row2"><div><label for="xp-name">{t("Full name","الاسم الكامل")}</label><input id="xp-name" name="name" type="text" autocomplete="name" required maxlength="120"></div>
<div><label for="xp-city">{t("City","المدينة")}</label><input id="xp-city" name="city" type="text" autocomplete="address-level2" required maxlength="60"></div></div>
<div class="row2"><div><label for="xp-email">{t("Email","البريد الإلكتروني")}</label><input id="xp-email" name="email" type="email" dir="ltr" autocomplete="email" required maxlength="160"></div>
<div><label for="xp-phone">{t("Mobile","الجوال")}</label><input id="xp-phone" name="phone" type="tel" dir="ltr" inputmode="tel" autocomplete="tel" placeholder="05XXXXXXXX" required maxlength="20"></div></div>
<fieldset><legend>{t("Areas of expertise","مجالات الخبرة")} <span class="xo">{t("(choose up to three)","(اختر حتى ثلاثة)")}</span></legend><div class="chipset" data-max="3" role="group">{chips}</div></fieldset>
<div class="row2"><div><label for="xp-years">{t("Years of experience in this field","سنوات الخبرة في المجال")}</label><select id="xp-years" name="years" required>{yopts}</select></div>
<div><label for="xp-li">{t("LinkedIn profile","حساب لينكدإن")} <span class="xo">{t("(optional)","(اختياري)")}</span></label><input id="xp-li" name="linkedin" type="url" dir="ltr" placeholder="https://www.linkedin.com/in/…" maxlength="200"></div></div>
<fieldset><legend>{t("How would you like to work with us?","كيف تفضّل العمل معنا؟")}</legend><div class="chipset">{engchips}</div></fieldset>
<div><label for="xp-rate">{t("Expected day rate, SAR","الأجر اليومي المتوقع بالريال")} <span class="xo">{t("(optional)","(اختياري)")}</span></label><input id="xp-rate" name="rate" type="number" inputmode="numeric" min="0" step="50" dir="ltr"></div>
<div><label for="xp-cv">{t("CV (PDF, up to 5 MB)","السيرة الذاتية (PDF، حتى 5 ميجابايت)")}</label><div class="file"><input id="xp-cv" name="cv" type="file" accept="application/pdf,.pdf" required></div><p class="hint">{t("Please do not include your national ID or iqama number.","نرجو ألا تتضمن السيرة رقم الهوية أو الإقامة.")}</p></div>
<div><label for="xp-note">{t("A line on your most relevant project","سطر عن أقرب مشروع نفّذته لمجالك")} <span class="xo">{t("(optional)","(اختياري)")}</span></label><textarea id="xp-note" name="note" maxlength="500"></textarea></div>
<div class="hp" aria-hidden="true"><label for="xp-web">Website</label><input id="xp-web" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<div><label class="consent"><input type="checkbox" name="consent" value="yes" required><span>{consent}<bdi dir="ltr">{EXPERTS_MAIL}</bdi>{t(", ","، ")}{t("as set out in the data notice below.","كما في إشعار البيانات أدناه.")}</span></label></div>
{ts}<button class="btn btn--ac" type="submit"{"" if live else " aria-disabled=\"true\""}>{t("Join the network","انضم إلى الشبكة")}</button>
<p class="status" role="status" aria-live="polite" hidden></p>
{"" if live else f'<p class="draft" id="xpf-note">{t("Draft preview — submission is not connected yet.","معاينة مسودة — الإرسال غير مفعّل بعد.")}</p>'}
</form>'''
    js='''<script>(function(){var f=document.getElementById('xpf');if(!f)return;var AR=document.documentElement.lang==='ar';
var M={req:AR?'هذا الحقل مطلوب.':'This field is required.',mail:AR?'أدخل بريدًا صحيحًا.':'Enter a valid email.',tel:AR?'أدخل رقم جوال صحيحًا.':'Enter a valid mobile number.',area:AR?'اختر مجالًا واحدًا على الأقل.':'Choose at least one area.',eng:AR?'اختر طريقة واحدة على الأقل.':'Choose at least one option.',pdf:AR?'ارفع ملف PDF لا يتجاوز 5 ميجابايت.':'Upload a PDF up to 5 MB.',ok:AR?'شكرًا لك، وصلتنا خبرتك. نتواصل معك حين يحتاج أحد مشاريعنا إلى تخصصك.':'Thank you. We have your details and will be in touch when one of our projects needs your expertise.',bad:AR?'تعذّر الإرسال. حاول مرة أخرى أو راسلنا على experts@calaverite.sa':'Could not send. Try again or email experts@calaverite.sa',draft:AR?'هذه مسودة؛ الإرسال غير مفعّل بعد.':'Draft: submission is not connected yet.'};
var set=f.querySelector('[data-max]');set.addEventListener('change',function(e){var c=set.querySelectorAll('input:checked');if(c.length>3)e.target.checked=false;});
function mark(el,msg){var w=el.closest('fieldset')||(el.closest('.file')?el.closest('.file').parentNode:el.closest('div'));var p=w.querySelector('.err');if(msg){if(!p){p=document.createElement('p');p.className='err';p.id='e-'+(el.name||el.id);el.setAttribute('aria-describedby',p.id);w.appendChild(p);}p.textContent=msg;el.setAttribute('aria-invalid','true');}else{if(p)p.remove();el.removeAttribute('aria-invalid');}return !msg;}
function check(){var ok=true,first=null;function g(el,m){if(!mark(el,m)){ok=false;first=first||el;}}
['name','city','years'].forEach(function(n){var el=f.elements[n];g(el,el.value.trim()?'':M.req);});
var em=f.elements.email;g(em,/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em.value.trim())?'':M.mail);
var ph=f.elements.phone;var d=ph.value.replace(/[\\u0660-\\u0669]/g,function(c){return c.charCodeAt(0)-1632}).replace(/[^\\d+]/g,'');g(ph,/^(\\+?9665|05)\\d{8}$/.test(d)||/^\\+\\d{8,15}$/.test(d)?'':M.tel);
var a=f.querySelector('[name=areas]');g(a,f.querySelectorAll('[name=areas]:checked').length?'':M.area);
var e=f.querySelector('[name=engagement]');g(e,f.querySelectorAll('[name=engagement]:checked').length?'':M.eng);
var cv=f.elements.cv,fl=cv.files&&cv.files[0];g(cv,fl&&/\\.pdf$/i.test(fl.name)&&fl.size<=5242880?'':M.pdf);
var cs=f.elements.consent;g(cs,cs.checked?'':M.req);if(first)first.focus();return ok;}
f.addEventListener('submit',function(ev){ev.preventDefault();var st=f.querySelector('.status');st.hidden=true;if(!check())return;
var url=f.dataset.endpoint;if(!url){st.className='status bad';st.textContent=M.draft;st.hidden=false;return;}
var b=f.querySelector('button[type=submit]');b.disabled=true;var fd=new FormData(f);fd.append('lang',AR?'ar':'en');
fetch(url,{method:'POST',body:fd}).then(function(r){return r.json().catch(function(){return{ok:false}})}).then(function(j){if(j&&j.ok){f.reset();st.className='status ok';st.textContent=M.ok+(j.ref?' ('+j.ref+')':'');}else{st.className='status bad';st.textContent=M.bad;}st.hidden=false;b.disabled=false;}).catch(function(){st.className='status bad';st.textContent=M.bad;st.hidden=false;b.disabled=false;});});})();</script>'''
    tsjs='<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>' if live and TURNSTILE_SITEKEY else ''
    offer=[(t("Work that matters","مشاريع ذات أثر"),t("Studies, strategies and transformation programmes for government, non-profit and waqf entities, and for owners in real estate and construction.","دراسات واستراتيجيات وبرامج تحوّل لجهات حكومية وغير ربحية ووقفية، ولملاك المشاريع في العقار والمقاولات.")),
           (t("A defined role","دور محدد"),t("You join the project team with a clear scope, deliverables and timeline, in a team led by Calaverite.","تنضم إلى فريق المشروع بنطاق ومخرجات وجدول واضحة، ضمن فريق تقوده كالافيريت.")),
           (t("Flexibility that fits","مرونة تناسبك"),t("Per project, part-time, or as an adviser and reviewer — matched to your expertise and time.","بالمشروع، أو بدوام جزئي، أو مستشارًا ومراجعًا، بما يناسب خبرتك ووقتك."))]
    oblock="".join(f'<div><span class="n">0{i}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(offer,1))
    steps=[(t("Share your expertise","سجّل خبرتك")),(t("We match it to our projects","نطابقها مع مشاريعنا")),(t("We contact you when a project needs you, and ask your consent before naming you in any proposal","نتواصل معك عند حاجة مشروع لخبرتك، ونأخذ موافقتك قبل إدراج اسمك في أي عرض")),(t("We contract for the project once it is awarded, with agreed scope and fees","يكون التعاقد على المشروع عند ترسيته، بنطاق وأتعاب متفق عليها"))]
    slist="".join(f'<li><span>0{i}</span>{x}</li>' for i,x in enumerate(steps,1))
    body=f'''<section class="hero xp-hero"><div class="wrap">{core.crumbs([(core.clean('index.html'),t('Home','الرئيسية')),(None,t('Join us','انضم إلينا'))])}
<p class="kicker">{t("Calaverite Expert Network","شبكة خبراء كالافيريت")}</p>
<h1 class="lm">{t("Join Calaverite.","انضم إلى كالافيريت.")}</h1>
<p class="lead">{t("Bring your expertise to the national projects Calaverite bids for and leads — in government, the non-profit and waqf sector, real estate and consulting.","شارك بخبرتك في المشاريع الوطنية التي تتقدم لها كالافيريت وتقودها، في القطاع الحكومي والقطاع غير الربحي والأوقاف والعقار والاستشارات.")}</p>
<div class="ctas"><a class="btn btn--ac" href="#apply">{t("Join the network","انضم إلى الشبكة")}</a><a class="tlink" style="color:#000" href="#how">{t("How we work together","كيف نعمل معًا")}</a></div></div></section>
<section class="blk" style="padding-top:0" aria-label="{t("What we offer","ما نقدمه")}"><div class="wrap"><div class="xp-terms">{oblock}</div></div></section>
<section class="blk" style="background:var(--soft)"><div class="wrap"><div class="sh"><h2>{t("Who we are looking for","من نبحث عنه")}</h2><p>{t("Specialists and independent experts with at least three years of hands-on experience. Our current priority is awqaf and waqf asset specialists.","مختصون وخبراء مستقلون بخبرة عملية لا تقل عن ثلاث سنوات، والأولوية حاليًا لمختصي الأوقاف والأصول الوقفية.")}</p></div><ul class="xp-areas">{alist}</ul></div></section>
<section class="blk" id="apply"><div class="wrap split57" style="align-items:start"><div id="how"><h2>{t("How we work together","كيف نعمل معًا")}</h2><p class="sub">{t("Register in two minutes with one PDF. We reach out when a project needs your expertise, and we contract for the project once it is awarded.","سجّل في دقيقتين بملف PDF واحد. نتواصل معك عند حاجة مشروع لخبرتك، ويكون التعاقد على المشروع عند ترسيته.")}</p>
<ol class="xp-steps">{slist}</ol>
<p class="fine">{t("Looking for a full-time role? ","تبحث عن وظيفة بدوام كامل؟ ")}<a href="{CAREERS_FORM_URL}" target="_blank" rel="noopener">{t("Send your CV through the general form","أرسل سيرتك عبر النموذج العام")} ↗</a></p></div>
{form}</div></section>
<section class="blk" id="data" style="background:var(--soft)"><div class="wrap xp-data"><h2 style="font-size:30px">{t("Your data","خصوصية بياناتك")}</h2>
<p><b>{t("Controller: ","الجهة المسؤولة: ")}</b>{t("Calaverite Holding Company, Unified CR 7050541080, Riyadh.","شركة كالافيريت القابضة، الرقم الموحد للسجل التجاري 7050541080، الرياض.")}</p>
<p><b>{t("Purpose and basis: ","الغرض والأساس: ")}</b>{t("assessing you for Calaverite projects and contacting you about them, based on your consent under the Personal Data Protection Law. No marketing use.","تقييمك لمشاريع كالافيريت والتواصل معك بشأنها، بناءً على موافقتك وفق نظام حماية البيانات الشخصية، دون أي استخدام تسويقي.")}</p>
<p><b>{t("Retention: ","مدة الحفظ: ")}</b>{t(f"{RETENTION_MONTHS} months from submission, then deletion, unless you renew your consent or a signed engagement requires otherwise.",f"{RETENTION_MONTHS} شهرًا من تاريخ الإرسال ثم تُحذف، ما لم تجدد موافقتك أو يقتضِ عقد موقّع غير ذلك.")}</p>
<p><b>{t("In proposals: ","في العروض: ")}</b>{t("your name and CV appear in a proposal only with your separate written consent for that proposal.","لا يظهر اسمك وسيرتك في أي عرض إلا بموافقتك الكتابية المستقلة لذلك العرض.")}</p>
<p><b>{t("Storage: ","مكان الحفظ: ")}</b>{t("with our email and hosting providers (Zoho, Cloudflare), possibly outside the Kingdom, in line with the rules on transfers abroad.","لدى مزودي البريد والاستضافة (Zoho وCloudflare)، وقد تُعالج خارج المملكة وفق ضوابط نقل البيانات الشخصية.")}</p>
<p><b>{t("Your rights: ","حقوقك: ")}</b>{t("access, correction, deletion and withdrawal of consent at any time via ","الاطلاع والتصحيح والحذف وسحب الموافقة في أي وقت عبر ")}{mail}{t(", answered within 30 days. You may also complain to SDAIA. We never ask for a national ID or iqama number.","، ونرد خلال 30 يومًا، ولك تقديم شكوى إلى الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا). ولا نطلب رقم الهوية أو الإقامة.")}</p></div></section>{js}{tsjs}'''
    page(SITE,'careers.html',t('Join Calaverite — Expert Network','انضم إلى كالافيريت — شبكة الخبراء'),t('Join the Calaverite Expert Network and bring your expertise to national projects in government, the non-profit and waqf sector, real estate and consulting.','انضم إلى شبكة خبراء كالافيريت وشارك بخبرتك في مشاريع وطنية في القطاع الحكومي والقطاع غير الربحي والأوقاف والعقار والاستشارات.'),None,body,nav(),extra_head=CAREERS_CSS)


def privacy():
    body=f'''<section class="hero"><div class="wrap legal"><p class="eyebrow" style="color:var(--muted)">{t("Privacy","الخصوصية")}</p><h1 style="font-size:42px">{t("Privacy Notice","إشعار الخصوصية")}</h1></div></section>
<section class="band" style="padding-top:0"><div class="wrap legal" lang="ar" dir="rtl">{'' if core.L=='ar' else '<p class="legal-note" dir="ltr" lang="en">The Arabic text below is the governing version.</p>'}
<p class="meta">آخر تحديث: 11 ديسمبر 2026</p>
<p>يوضح هذا الإشعار كيف تتعامل شركة كالافيريت القابضة (الرقم الموحد للسجل التجاري 7050541080، الرياض) مع البيانات التي ترسلها عبر هذا الموقع.</p>
<p><b>ما الذي نجمعه:</b> لا نطلب منك أي بيانات عند تصفح الموقع، ولا نستخدم أدوات تتبع إعلانية؛ وقد يسجّل مزود الاستضافة بيانات تقنية (مثل عنوان IP) لتشغيل الموقع وحمايته. وإذا راسلتنا أو استخدمت نموذج التواصل، نتلقى ما تكتبه فقط (الاسم والبريد والجهة ونص الرسالة).</p>
<p><b>الأساس النظامي:</b> نعالج بيانات التواصل بناءً على طلبك، للرد على استفسارك ومتابعته.</p>
<p><b>لماذا نجمعها:</b> للرد على استفسارك ومتابعته فقط، ولا نستخدمها في التسويق.</p>
<p><b>مع من نشاركها:</b> لا نبيعها ولا نشاركها، إلا مع القطاع المعني باستفسارك داخل المجموعة، أو مع مزودي الخدمة بالقدر اللازم: نموذج التواصل والبريد (Zoho)، واستضافة الموقع (Cloudflare)؛ أو مع جهة رسمية إذا أوجب النظام ذلك.</p>
<p><b>أين تُحفظ:</b> قد تُعالج بعض البيانات أو تُحفظ خارج المملكة لدى مزودي الخدمة المذكورين، وفق الضوابط النظامية لنقل البيانات الشخصية خارج المملكة.</p>
<p><b>كم نحتفظ بها:</b> 12 شهرًا من آخر تواصل، ثم نحذفها.</p>
<p><b>حقوقك:</b> يحق لك طلب نسخة من بياناتك أو تصحيحها أو حذفها عبر info@calaverite.sa، ونرد خلال 30 يومًا، ويحق لك تقديم شكوى إلى الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا).</p>
<p><b>مواقع القطاعات:</b> لموقع كالافيريت للاستشارات ومتجر فيريت إشعارا خصوصية خاصان بهما، ويسري هذا الإشعار على بقية مواقع المجموعة. للاطلاع عليه: <a href="https://verite-sa.com/pages/privacy-policy">إشعار خصوصية متجر فيريت</a></p>
</div></section>'''
    page(SITE,'privacy.html',t('Privacy — Calaverite','الخصوصية — كالافيريت'),t('Privacy notice.','إشعار الخصوصية.'),None,body,nav())

# ===== صفحات القطاعات الناشئة داخل القابضة (الخيار أ) =====
# صياغة الإنشاءات والعقار: الصيغة المحسّنة المعتمدة من سلطان 9/12 في legal-20261207-construction-claims (لا ادعاء إشراف هندسي أو مقاولات بلا ترخيص).
SP={
 'realestate':dict(motif='realestate',
   lead=("Assessing real estate development and partnership opportunities; we do not provide brokerage or property marketing.","دراسة فرص التطوير العقاري والشراكات، ولا نقدّم الوساطة أو التسويق العقاري."),
   scope=[(("Land and residential development","تطوير الأراضي والمشاريع السكنية"),("Site and feasibility review, design through licensed engineering offices, and delivery followed through licensed supervision offices.","دراسة الموقع والجدوى، والتصميم عبر مكاتب هندسية مرخّصة، ومتابعة التنفيذ والتسليم عبر مكاتب إشراف هندسية مرخّصة.")),
          (("Commercial investment","الاستثمار في العقار التجاري"),("The Group assesses commercial property opportunities using its opportunity-evaluation method.","تدرس المجموعة فرص الاستثمار في العقار التجاري وفق منهجيتها في تقييم الفرص."))],
   note=("We do not offer brokerage, property marketing or property management services. Any future project will be marketed through licensed brokers and real estate marketers.","لا نقدم خدمات الوساطة أو التسويق العقاري أو إدارة الأملاك، وأي مشروع مستقبلي يُسوَّق عبر وسطاء ومسوّقين عقاريين مرخّصين."),
   who=("Landowners, developers and licensed brokers.","ملاك الأراضي، والمطورون، والوسطاء العقاريون المرخّصون."),
   need=[("Location of the land or property","موقع الأرض أو العقار"),("Area","المساحة"),("Type of partnership you propose","نوع الشراكة المقترحة"),("Your role (owner, developer, licensed broker)","صفتك (مالك، مطور، وسيط مرخّص)")],
   act=("Send a partnership request","أرسل طلب شراكة")),
 'construction':dict(motif='construction',
   lead=("Calaverite Construction receives requests for infrastructure, urban and residential projects, refers their delivery to classified contractors and licensed engineering offices, and follows it up.","تستقبل كالافيريت للإنشاءات طلبات مشاريع البنية التحتية والتطوير العمراني والسكني، وتُحيل تنفيذها إلى مقاولين مصنفين ومكاتب هندسية مرخّصة وتتابعه."),
   scope=[(("Project coordination for owners","تنسيق المشاريع لصالح الملاك"),("Scope, schedule and cost tracked for the owner, with regular reporting.","متابعة النطاق والجدول والتكلفة لصالح المالك، مع تقارير دورية.")),
          (("Delivery through classified contractors","التنفيذ عبر مقاولين مصنفين"),("Contractor qualification and selection, and follow-up of delivery contracts with classified contractors.","تأهيل المقاولين واختيارهم، ومتابعة عقود التنفيذ مع المقاولين المصنفين.")),
          (("Handover follow-up","متابعة التسليم"),("Delivery and handover followed through licensed engineering supervision offices.","متابعة التنفيذ والتسليم عبر مكاتب إشراف هندسية مرخّصة."))],
   note=("Engineering and contracting works are carried out by parties holding the required licences and regulatory classification.","تُنفّذ الأعمال الهندسية وأعمال المقاولات عبر جهات حاصلة على التراخيص والتصنيف النظامي."),
   who=("Project owners and developers in the public and private sectors.","ملاك المشاريع والمطورون في القطاعين العام والخاص."),
   need=[("Project type","نوع المشروع"),("Location and area","الموقع والمساحة"),("Indicative budget","الميزانية التقديرية"),("Target start or completion date","موعد البدء أو الإنجاز المطلوب")],
   act=("Send a project request","أرسل طلب مشروع")),
 'events':dict(motif='events',
   lead=("Corporate events and brand activations, produced with licensed partners.","الفعاليات المؤسسية وتفعيلات العلامات التجارية، تُنتج مع شركاء مرخّصين."),
   scope=[(("Corporate events","الفعاليات المؤسسية"),("Forums, conferences and corporate occasions, from concept to delivery on the day.","المنتديات والمؤتمرات والمناسبات المؤسسية، من الفكرة حتى التنفيذ يوم الفعالية.")),
          (("Brand activations","تفعيلات العلامات التجارية"),("Launches and field activations that connect brands with their audience.","الإطلاقات والتفعيلات الميدانية التي تربط العلامات بجمهورها.")),
          (("Cultural programmes","البرامج الثقافية"),("Programmes and content designed for a defined audience.","برامج ومحتوى مصمم لجمهور محدد."))],
   note=("Every event is delivered once the required licences and permits have been obtained from the competent authorities.","تُنفّذ كل فعالية بعد استكمال التراخيص والتصاريح النظامية من الجهات المختصة."),
   who=("Companies, brands and public entities.","الشركات والعلامات التجارية والجهات العامة."),
   need=[("Event type","نوع الفعالية"),("Date and city","التاريخ والمدينة"),("Expected attendance","عدد الحضور التقديري"),("Indicative budget","الميزانية التقديرية")],
   act=("Send a partnership request","أرسل طلب شراكة")),
 'culture':dict(motif='culture',
   lead=("Partnerships in content, the arts and the creative industries with organisations that share our long-term view.","شراكات في المحتوى والفنون والصناعات الإبداعية مع جهات تشاركنا الرؤية طويلة الأمد."),
   scope=[(("Content and media","المحتوى والإعلام"),("Content partnerships with a Saudi identity.","شراكات محتوى بهوية سعودية.")),
          (("The arts","الفنون"),("Programmes and projects with artists and cultural institutions.","برامج ومشاريع مع الفنانين والمؤسسات الثقافية.")),
          (("Talent and content creators","المواهب وصنّاع المحتوى"),("Developing creative talent into sustainable careers.","تطوير المواهب الإبداعية إلى مسارات مهنية مستدامة."))],
   note=None,
   who=("Cultural institutions, creators and sponsors.","المؤسسات الثقافية، والمبدعون، والرعاة."),
   need=[("Type of organisation","نوع الجهة"),("Partnership topic","موضوع الشراكة"),("Scope and timing","النطاق والموعد")],
   act=("Send a partnership request","أرسل طلب شراكة"))}
def sector_page(S):
    X=SP[S['key']]; name=t(*S['name'])
    vis=ds.motif_svg(X['motif'],t(f"Illustration for {S['name'][0]}",f"رسم توضيحي لقطاع {S['name'][1]}"))
    note=f'<p class="fine" style="margin-top:var(--s4)">{t(*X["note"])}</p>' if X.get('note') else ''
    body=f'''<section class="hero"><div class="wrap">{core.crumbs([(core.clean('index.html'),t('Home','الرئيسية')),(core.clean('sectors.html'),t('Sectors','القطاعات')),(None,name)])}<div class="split75" style="align-items:center">
<div><p class="kicker">{t("A sector of Calaverite Holding","أحد قطاعات كالافيريت القابضة")}</p><h1 class="lm">{name}</h1><p class="lead">{t(*X['lead'])}</p>
<div class="ctas"><a class="btn btn--ac" href="#request">{t(*X['act'])}</a></div></div>
<figure class="art" style="aspect-ratio:3/2">{vis}</figure></div></div></section>
<section class="blk" style="padding-top:var(--s5)"><div class="wrap"><div class="sh"><h2>{t("Scope","النطاق")}</h2><p>{t("Who we work with: ","مع من نعمل: ")}{t(*X['who'])}</p></div>
<div class="gov3">{"".join(f"<div><h3>{t(*a)}</h3><p>{t(*b)}</p></div>" for a,b in X['scope'])}</div>{note}</div></section>
<section class="blk" id="request" style="background:var(--soft)"><div class="wrap split" style="align-items:start"><div><h2>{t(*X['act'])}</h2><p class="sub">{t("Include the following in your request, and we reply within two business days.","اذكر في طلبك ما يلي، ونرد خلال يومي عمل.")}</p>
<ul class="need">{"".join(f"<li>{t(*n)}</li>" for n in X['need'])}</ul><p class="fine">{t("Email","البريد")}: <!--email_off--><a href="mailto:{S['mail']}">{S['mail']}</a><!--/email_off--></p></div>
{zoho_form(sector=S['slug'])}</div></section>
{cons_band()}'''
    full={'realestate':t('Calaverite Real Estate','كالافيريت العقارية'),'construction':t('Calaverite Construction','كالافيريت للإنشاءات'),'events':t('Calaverite Events & Experiences','كالافيريت للفعاليات والتجارب'),'culture':t('Calaverite Culture & Creative Industries','كالافيريت للثقافة والصناعات الإبداعية')}[S['key']]
    page(SITE,'sectors/'+S['slug']+'.html',full+t(' — Calaverite Holding',' — كالافيريت القابضة'),full+t(', a sector of Calaverite Holding. ','، أحد قطاعات كالافيريت القابضة. ')+t(*X['lead'])+' '+t('Who we work with: ','مع من نعمل: ')+t(*X['who']),'sectors.html',body,nav())
def sector_redirects():
    """ملفات _redirects لمشاريع Cloudflare Pages الأربعة: كل مسار في النطاق الفرعي يتحول 301 إلى صفحة القطاع في القابضة."""
    import os
    for S in SECTORS:
        if not S.get('slug'): continue
        root=os.path.join(core.OUT,S['key']); os.makedirs(root,exist_ok=True)
        ar=core.HOLD+'sectors/'+S['slug']; en=core.HOLD+'en/sectors/'+S['slug']
        open(os.path.join(root,'_redirects'),'w').write(f'/en {en} 301\n/en/ {en} 301\n/en/* {en} 301\n/ {ar} 301\n/* {ar} 301\n')
        open(os.path.join(root,'index.html'),'w',encoding='utf-8').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{ar}"><meta http-equiv="refresh" content="0; url={ar}"><title>{S["name"][1]} — كالافيريت القابضة</title></head><body><p><a href="{ar}">{S["name"][1]}</a> · <a href="{en}" lang="en">{S["name"][0]}</a></p></body></html>')

def build():
    pages=['index.html','about.html','governance.html','sectors.html','leadership.html','contact.html','privacy.html']+(['careers.html'] if core.CAREERS_LIVE else [])
    for lang in ('ar','en'):
        core.L=lang
        SITE['legal_links']=[('privacy.html',t('Privacy notice','إشعار الخصوصية'))]
        index();about();governance();sectors();leadership();contact();privacy()
        if core.CAREERS_LIVE: careers()
        for S in SECTORS:
            if S.get('slug'): sector_page(S)
    ds.finish2(SITE,pages+['sectors/'+S['slug']+'.html' for S in SECTORS if S.get('slug')])
    sector_redirects()
if __name__=='__main__': build()
