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
  redirects='/advisory https://consulting.calaverite.sa/advisory 301\n/en/advisory https://consulting.calaverite.sa/en/advisory 301\n/advisory.html https://consulting.calaverite.sa/advisory 301\n/terms https://consulting.calaverite.sa/terms 301\n/en/terms https://consulting.calaverite.sa/en/terms 301\n/terms.html https://consulting.calaverite.sa/terms 301\n/governance.html /governance 301\n')
def nav(): return [('about.html',t('About','من نحن')),('sectors.html',t('Sectors','القطاعات')),('governance.html',t('Governance','الحوكمة')),('leadership.html',t('Leadership','القيادة')),('contact.html',t('Contact','تواصل'))]
def page(site,fname,title,desc,active,body,navl,extra_head=''): ds.page2(site,fname,title,desc,active,body,navl,extra_head=extra_head)
def img(n): return '/img/'+n
def ext(s): return ds.surl(s)
CONS=lambda: 'https://consulting.calaverite.sa/'+('' if core.L=='ar' else 'en/')
EN={'consulting':'Consulting','retail':'Retail','realestate':'Real Estate','construction':'Construction','events':'Events','culture':'Culture'}
def ROWS(): return {
 'consulting':(t("Diagnostic & Assessment, Advisory Membership and operational transformation for founders and small and medium-sized businesses.","التشخيص والتقييم، والعضوية الاستشارية، والتحوّل التشغيلي لرواد الأعمال والمنشآت الصغيرة والمتوسطة."),t("Visit website","زيارة الموقع")),
 'retail':(t('Building brands and running digital commerce. Its brands include <a class="en" href="https://verite-sa.com" target="_blank" rel="noopener">VÉRITÉ</a>.','بناء العلامات وتشغيل التجارة الرقمية. ومن علاماتها <a class="en" href="https://verite-sa.com" target="_blank" rel="noopener">VÉRITÉ</a>.'),t("Visit website","زيارة الموقع")),
 'realestate':(t("Assessing real estate development and partnership opportunities; we do not provide brokerage or property marketing.","دراسة فرص التطوير العقاري والشراكات، ولا نقدّم الوساطة أو التسويق العقاري."),t("Partnership requests","طلبات الشراكة")),
 'construction':(t("We receive project requests and coordinate delivery with classified contractors and licensed engineering offices.","نتلقى طلبات المشاريع، وننسّق تنفيذها مع مقاولين مصنّفين ومكاتب هندسية مرخّصة."),t("Send a project request","أرسل طلب مشروع")),
 'events':(t("Corporate events and brand activations, produced with licensed partners.","الفعاليات المؤسسية وتفعيلات العلامات التجارية، تُنتج مع شركاء مرخّصين."),t("Partnership requests","طلبات الشراكة")),
 'culture':(t("Partnerships in content, the arts and the creative industries with organisations that share our long-term view.","شراكات في المحتوى والفنون والصناعات الإبداعية مع جهات تشاركنا الرؤية طويلة الأمد."),t("Partnership requests","طلبات الشراكة"))}
def sector_index():
    R=ROWS(); out=''
    for i,s in enumerate(SECTORS,1):
        p,act=R[s['key']]
        host=s['host'] if not s.get('slug') else 'calaverite.sa/sectors/'+s['slug']
        # الصف رابط؛ سطر التجزئة فيه رابط فيريت، فلا نجعل الصف كله رابطًا هناك
        if s['key']=='retail':
            out+=f'<div class="srow"><span class="n">{i:02d}</span><h3><a href="{ext(s)}" style="text-decoration:none">{t(*s["name"])}</a>{"<small class=en>"+EN[s["key"]]+"</small>" if core.L=="ar" else ""}</h3><p>{p}</p><a class="go2" href="{ext(s)}">{act}<span class="en">{host}</span></a></div>'
        else:
            out+=f'<a class="srow" href="{ext(s)}"><span class="n">{i:02d}</span><h3>{t(*s["name"])}{"<small class=en>"+EN[s["key"]]+"</small>" if core.L=="ar" else ""}</h3><p>{p}</p><span class="go2">{act}<span class="en">{host}</span></span></a>'
    return f'<div class="idx">{out}</div>'
def gov3(): return f'''<div class="gov3"><div><h3>{t("Operational independence","استقلالية التشغيل")}</h3><p>{t("Each sector has its own plan and performance indicators, is reviewed regularly and is accountable for its results.","لكل قطاع خطة ومؤشرات أداء يُراجع بها دوريًا، ويُسأل عن نتائجه.")}</p></div>
<div><h3>{t("One governance","حوكمة واحدة")}</h3><p>{t("A written governance charter, a delegation-of-authority matrix and a conflict-of-interest policy.","ميثاق حوكمة مكتوب، ومصفوفة صلاحيات، وسياسة لتعارض المصالح.")}</p></div>
<div><h3>{t("Clear dealings","تعاملات واضحة")}</h3><p>{t("One commercial registration and one VAT number; payments are received into the company bank account only.","سجل تجاري واحد ورقم ضريبي واحد، وتُحصَّل المدفوعات في حساب الشركة البنكي فقط.")}</p></div></div>'''
def cons_band(): return f'''<section class="hband" id="consult" aria-label="{t("Consulting","الاستشارات")}"><div class="wrap"><div><h2>{t("Looking for advice for your business?","تبحث عن استشارة لمنشأتك؟")}</h2><p>{t("Start with a first advisory session at Calaverite Consulting: 60 minutes on one topic you choose.","ابدأ بالجلسة الاستشارية الأولى مع كالافيريت للاستشارات الإدارية: 60 دقيقة في موضوع واحد تختاره.")}</p></div>
<div><a class="btn" href="{CONS()}#book">{t("Request your first session","اطلب الجلسة الأولى")}</a><p class="fine">{t("SAR 1,500 incl. VAT, with a written recommendation memo within 24 hours and a written follow-up question within 7 days.","1,500 ريال شاملة الضريبة، مع مذكرة توصيات مكتوبة خلال 24 ساعة وسؤال متابعة مكتوب خلال 7 أيام.")}</p></div></div></section>'''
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
<section class="blk" id="leadership"><div class="wrap lgrid"><picture><source type="image/webp" srcset="{img('sultan-aldalbahi.webp')}"><img src="{img('sultan-aldalbahi.jpg')}" width="480" height="600" alt="{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}" loading="lazy" decoding="async"></picture>
<div><p class="role">{t("Founding Partner and Chief Executive Officer","الشريك المؤسس والرئيس التنفيذي")}</p><p class="name">{t("Sultan bin Ayed Aldalbahi","سلطان بن عايد الدلبحي")}</p>
<a class="tlink" style="color:#000" href="{core.clean('leadership.html')}">{t("Leadership","القيادة")}</a></div></div></section>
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
        ("2022 – 2025",t("Azoum United Contracting","عزوم المتحدة للمقاولات"),t("Partner and Vice President, Business Development","شريك ونائب الرئيس لتطوير الأعمال")),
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
<div><span>{t("Head office","المقر الرئيسي")}</span><b>{t("COLABS Narjis, Othman Bin Affan Road, Al Narjis, Riyadh 13324, Saudi Arabia","كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324، المملكة العربية السعودية")}</b></div>
<div><span>{t("Response time","مدة الرد")}</span><b>{t("Within two business days","خلال يومي عمل")}</b></div>
<div style="border-top:1px solid var(--line);padding-top:18px"><span>{t("Looking for advice for your business?","تبحث عن استشارة لمنشأتك؟")}</span><b><a href="{CONS()}#book" style="text-decoration:none">{t("Request your first session","اطلب الجلسة الأولى")} ›</a></b></div></div>
{zoho_form(sector='holding')}
</div></section>'''
    page(SITE,'contact.html',t('Contact — Calaverite Holding','تواصل — كالافيريت القابضة'),t('Contact Calaverite Holding.','تواصل مع كالافيريت القابضة.'),'contact.html',body,nav())

# صفحة «انضم إلينا» (hr-20261206-careers، طلب سلطان 6 ديسمبر 2026).
# ضع رابط formperma لنموذج Zoho للسير الذاتية (إشعار إلى hr@) هنا بعد إنشائه؛ حتى ذلك يظهر مسار البريد.
CAREERS_FORM_URL="https://forms.zohopublic.com/sultancalav1/form/CalaveriteCareers/formperma/Q8DjNK3qWNZzOEWOeGilPZRqY6NjLZz4kw3WkyUyXlg"
HR_MAIL='hr@calaverite.sa'
def careers():
    fields=[t("Name","الاسم"),t("Email","البريد الإلكتروني"),t("Mobile","الجوال"),t("Field or sector of interest","المجال أو القطاع الذي يهمك"),t("Years of experience","سنوات الخبرة"),t("City","المدينة"),t("CV (PDF)","السيرة الذاتية (PDF)")]
    mail=f'<!--email_off--><a href="mailto:{HR_MAIL}" dir="ltr" style="text-decoration:none">{HR_MAIL}</a><!--/email_off-->'
    consent=t("By submitting your CV you agree that we keep and process it for recruitment purposes only, as described on this page.","بإرسال سيرتك توافق على حفظها ومعالجتها لأغراض التوظيف فقط، كما هو موضح في هذه الصفحة.")
    if CAREERS_FORM_URL:
        title=t("CV form — Calaverite","نموذج السيرة الذاتية — كالافيريت")
        form=f'''<div class="zf-wrap" style="border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff"><p style="color:var(--muted);font-size:14px;margin:0;padding:14px 16px 0">{consent}</p><p class="zf-load" aria-hidden="true">{t("Loading the form…","جارٍ تحميل النموذج…")}</p><iframe title="{title}" aria-label="{title}" src="{CAREERS_FORM_URL}" loading="lazy" style="width:100%;min-height:1100px;border:0;display:block"></iframe><p style="font-size:13px;color:var(--muted);padding:10px 16px;margin:0">{t("Form not loading?","النموذج لا يظهر؟")} <a href="{CAREERS_FORM_URL}" target="_blank" rel="noopener">{t("Open it in a new tab","افتحه في صفحة مستقلة")} ↗</a></p></div>'''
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
    page(SITE,'careers.html',t('Join us — Calaverite','انضم إلينا — كالافيريت'),t('Share your CV with Calaverite Holding for future opportunities.','شارك سيرتك مع كالافيريت القابضة للفرص القادمة.'),None,body,nav())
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
<p><b>مواقع القطاعات:</b> لموقع كالافيريت للاستشارات ومتجر فيريت إشعارا خصوصية خاصان بهما، ويسري هذا الإشعار على بقية مواقع المجموعة. إشعار خصوصية متجر فيريت: <a href="https://verite-sa.com/pages/privacy-policy">verite-sa.com/pages/privacy-policy</a></p>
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
    pages=['index.html','about.html','governance.html','sectors.html','leadership.html','contact.html','privacy.html','careers.html']
    for lang in ('ar','en'):
        core.L=lang
        SITE['legal_links']=[('privacy.html',t('Privacy notice','إشعار الخصوصية'))]
        index();about();governance();sectors();leadership();contact();privacy();careers()
        for S in SECTORS:
            if S.get('slug'): sector_page(S)
    ds.finish2(SITE,pages+['sectors/'+S['slug']+'.html' for S in SECTORS if S.get('slug')])
    sector_redirects()
if __name__=='__main__': build()
