import core, shutil, os, ds, json, re, icons
from core import t, logo, page, finish, md, money, phero, zoho_form
from data import SECTORS
S=[s for s in SECTORS if s['key']=='consulting'][0]
SITE=dict(S); SITE['images']=[]; SITE['body_class']='st-advisory'
SITE['nf_links']=[('index.html',('Home','الرئيسية')),('services.html',('Services','الخدمات')),('index.html#book',('Book a session','احجز جلسة'))]
SITE.update(brand=('Management Consulting','للاستشارات الإدارية'),brand_full=('Calaverite Consulting','كالافيريت للاستشارات الإدارية'),brand_line=('A division of Calaverite Holding','أحد قطاعات كالافيريت القابضة'),mail='consulting@calaverite.sa')
MAIL='consulting@calaverite.sa'
# خدمة «عقد التحوّل التشغيلي» أُلغيت بكل فئاتها (approvals/consult-20261215-cancel-transformation): روابطها القديمة تتحول 301 إلى الخدمات.
SITE['redirects']='/transformation /services 301\n/transformation.html /services 301\n/en/transformation /en/services 301\n/en/transformation.html /en/services 301\n'
def nav(): return [('approach.html',t('How we work','كيف نعمل')),('services.html',t('Services','الخدمات')),('expertise.html',t('Expertise','مجالات الخبرة')),('about.html',t('About us','من نحن'))]+([('insights/owner-guide.html','دليل صاحب المنشأة')] if core.L=='ar' else [])+[('contact.html',t('Contact','تواصل'))]
def page(site,fname,title,desc,active,body,navl,extra_head='',**kw):
    # نظام التصميم 2026-12: ترويسة بزر ثابت «اطلب الجلسة الأولى» (committee-20261208-sites-9plus)
    # + شريط الجوال الثابت (site-20261208-sultan-urgent 1ج)
    # عنصر «دليل صاحب المنشأة» في القائمة العربية يطيلها: تضييق الفراغ بين الروابط قرب نقطة التحول حتى لا يظهر تمرير أفقي عند 1001–1120px (approvals/webdev-20261215-guide-nav-link)
    if core.L=='ar': extra_head='<style>@media (min-width:1001px) and (max-width:1120px){.nav2{gap:20px}}</style>'+extra_head
    ds.page2(site,fname,title,desc,active,body,navl,cta=(core.clean('index.html#book'),t('Request your first session','اطلب الجلسة الأولى')),extra_head=extra_head,after=mbar(),**kw)
def mbar():
    # شريط ثابت على الجوال فقط، يختفي عند ظهور النموذج (JS في ds.JS2)، ويقفز إلى #book في الصفحة إن وُجد
    return f'<div class="mbar" role="complementary" aria-label="{t("Book","الحجز")}"><a href="{core.clean("index.html#book")}" data-src="mbar">{t("Request your first session · SAR 7,500","اطلب الجلسة الأولى · 7,500 ريال")}</a></div>'

# ===== الأسئلة الشائعة المعتمدة (site-20261208-improve، النص بالحرف) =====
def FAQ_MAIN(): return [
 (t("What does the first session include?","ما الذي تشمله الجلسة الأولى؟"),t("A 75-minute session on one decision or problem you choose, followed by a written decision memo within 48 hours and one written follow-up question within 14 days. Fee: SAR 7,500 excl. VAT (SAR 8,625 incl. VAT).","جلسة مدتها 75 دقيقة على موضوع واحد تختاره، قرار أو مشكلة، تليها مذكرة قرار مكتوبة خلال 48 ساعة، وسؤال متابعة مكتوب واحد خلال 14 يومًا. الأتعاب 7,500 ريال غير شاملة الضريبة (8,625 ريالًا شاملة الضريبة).")),
 (t("How do I pay?","كيف أدفع؟"),t("By bank transfer to the company account once your slot is confirmed; you receive a tax invoice.","بتحويل بنكي إلى حساب الشركة بعد تأكيد الموعد، وتصلك فاتورة ضريبية.")),
 (t("Is the session fee separate from later services?","هل أتعاب الجلسة مستقلة عن الخدمات اللاحقة؟"),t("Yes. The session fee stands on its own; any later service is priced separately.","نعم. أتعاب الجلسة مستقلة ولا تُحتسب من أتعاب أي خدمة لاحقة.")),
 (t("Session vs diagnostic?","ما الفرق بين الجلسة والتشخيص؟"),t("A session covers one decision; the diagnostic scores your business across six dimensions in four to six weeks, from SAR 120,000 excl. VAT.","الجلسة لقرار واحد. التشخيص يقيّم منشأتك في ستة محاور خلال أربعة إلى ستة أسابيع، وأتعابه من 120,000 ريال غير شاملة الضريبة.")),
 (t("Do you serve businesses outside Riyadh?","هل تخدمون منشآت خارج الرياض؟"),t("Yes, inside and outside Saudi Arabia.","نعم، نخدم المنشآت داخل المملكة وخارجها.")),
 (t("What don't you do?","ما الذي لا تقدمونه؟"),t("Legal and accounting advice; we refer those to specialists.","لا نقدّم الاستشارات القانونية والمحاسبية، ونوجّه هذه المسائل إلى المختصين."))]
def faq_html(items): return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)
def _ld(d): return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+'</script>'
def _plain(s): return re.sub(r'<[^>]+>','',s)
def ld_faq(items):
    return _ld({"@context":"https://schema.org","@type":"FAQPage","inLanguage":core.L,"mainEntity":[{"@type":"Question","name":_plain(q),"acceptedAnswer":{"@type":"Answer","text":_plain(a)}} for q,a in items]})
def ld_service():
    # ProfessionalService + Offer بالأسعار المعتمدة فقط: الجلسة 7500 غير شاملة الضريبة، والتشخيص من 120,000 غير شاملة (قرار سلطان 18/12 — approvals/consult-20261218-price-floors؛ أُلغيت فئتا 45,000/75,000)
    base=SITE['url']+('' if core.L=='ar' else 'en/')
    def price(p,vat): return {"@type":"UnitPriceSpecification","price":p,"priceCurrency":"SAR","valueAddedTaxIncluded":vat}
    def offer(name,p,vat,url,desc=None):
        o={"@type":"Offer","name":name,"price":p,"priceCurrency":"SAR","priceSpecification":price(p,vat),"url":url,"availability":"https://schema.org/InStock","itemOffered":{"@type":"Service","name":name}}
        if desc: o["description"]=desc
        return o
    diag=t("Diagnostic & Assessment","التشخيص والتقييم")
    offers=[offer(t("First Advisory Session","الجلسة الاستشارية الأولى"),"7500",False,base+'advisory',t("A 75-minute session on one decision or problem, followed by a written decision memo within 48 hours and one written follow-up question within 14 days.","جلسة مدتها 75 دقيقة على قرار أو مشكلة واحدة، تليها مذكرة قرار مكتوبة خلال 48 ساعة وسؤال متابعة مكتوب واحد خلال 14 يومًا.")),
            offer(diag,"120000",False,base+'diagnostic')]
    return _ld({"@context":"https://schema.org","@type":"ProfessionalService","@id":SITE['url']+'#service',"name":t("Calaverite Consulting","كالافيريت للاستشارات الإدارية"),
        "alternateName":t("كالافيريت للاستشارات الإدارية","Calaverite Consulting"),"description":t("Calaverite Consulting helps executive teams make clearer decisions on profitability, operations and governance.","كالافيريت للاستشارات الإدارية: نساعد الإدارات التنفيذية على قرارات أوضح في الربحية والتشغيل والحوكمة."),
        "url":base,"email":MAIL,"logo":SITE['url']+"img/icon.png","image":SITE['url']+"img/og.png","inLanguage":core.L,
        "address":{"@type":"PostalAddress","streetAddress":"Othman Bin Affan Road, Al Narjis","addressLocality":"Riyadh","postalCode":"13324","addressCountry":"SA"},
        "parentOrganization":{"@type":"Organization","name":"Calaverite Holding Company","url":"https://calaverite.sa/","vatID":"313093608700003"},
        "areaServed":{"@type":"Country","name":"Saudi Arabia"},
        "makesOffer":offers})

# ===== «ماذا يحدث بعد الإرسال» (1د) =====
def next_steps():
    st=[t("We reply within one business day with two available slots","نرد خلال يوم عمل واحد بموعدين متاحين"),t("Slot confirmation, invoice and bank transfer","تأكيد الموعد والفاتورة والتحويل"),t("A one-page preparatory brief from your questionnaire, then the 75-minute session","موجز تحضيري من صفحة واحدة من إجابات الاستبيان، ثم الجلسة 75 دقيقة"),t("Your 2–3 page decision memo within 48 hours, plus one written follow-up question within 14 days","مذكرة القرار (من صفحتين إلى ثلاث) خلال 48 ساعة، وسؤال متابعة مكتوب خلال 14 يومًا")]
    return f'<p class="nexth">{t("What happens after you submit","ماذا يحدث بعد الإرسال")}</p><ol class="next4">{"".join(f"<li>{s}</li>" for s in st)}</ol>'
# ===== صندوق إجابات «جهّز جلستك» فوق نموذج الحجز (1هـ) — يظهر فقط إن أرسل الزائر إجاباته =====
def prep_box():
    subj=t("Session preparation answers","إجابات تحضير الجلسة")
    return f'''<div class="prepbox" hidden><h3>{t("Your «Prepare your session» answers are ready","إجابات «جهّز جلستك» جاهزة")}</h3><p>{t("Copy them into the form below, or email them with your name so they are attached to your request.","انسخها في النموذج أدناه، أو أرسلها بالبريد مع اسمك لتُرفق بطلبك.")}</p><pre></pre>
<div class="ctas"><button type="button" class="btn btn--ac" data-copy data-done="{t("Copied","نُسخت")}">{t("Copy answers","انسخ الإجابات")}</button><a class="btn btn--ghost2" data-mail="{MAIL}" data-subject="{subj}" href="mailto:{MAIL}">{t("Email them","أرسلها بالبريد")}</a></div></div>'''
def img(n): return ('img/' if core.L=='ar' else '../img/')+n
HOME=lambda:('index.html',t('Home','الرئيسية'))
SERV=lambda:('services.html',t('Services','الخدمات'))
ARW='<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
GO='<span class="go" aria-hidden="true">'+icons.svg('w')+'</span>'
def go(): return f'<span class="go" aria-hidden="true">{icons.fwd(core.L)}</span>'

def AREAS(): return [
 (t("Strategy & planning","التخطيط الاستراتيجي"),t("Setting direction, defining priorities and translating them into a plan with clear owners and measures.","تحديد الاتجاه وترتيب الأولويات وترجمتها إلى خطة عمل بمسؤوليات ومؤشرات واضحة."),[t("What should our strategic priorities be for the next twelve months?","ما الأولويات الاستراتيجية للأشهر الاثني عشر القادمة؟"),t("Which opportunities should we pursue, and which should we decline?","أي الفرص نغتنم، وأيها نعتذر عنه؟")]),
 (t("Business formation & structuring","تأسيس المنشآت وهيكلتها"),t("Choosing the right legal form, partnership terms and organisational structure from the outset.","اختيار الكيان النظامي المناسب، وترتيب العلاقة بين الشركاء، وبناء الهيكل التنظيمي منذ البداية."),[t("Sole establishment or company, and how should equity be allocated?","مؤسسة فردية أم شركة، وكيف تُوزَّع الحصص؟"),t("What structure supports growth without adding cost too early?","ما الهيكل الذي يدعم النمو دون تحميل المنشأة تكاليف مبكرة؟")]),
 (t("Operational performance","الأداء التشغيلي"),t("Identifying bottlenecks, improving processes and restoring the link between revenue and profit.","تحديد مواضع الاختناق، وتحسين العمليات، وإعادة الربط بين نمو الإيرادات ونمو الربحية."),[t("Why has revenue grown while margins have not?","لماذا نمت الإيرادات ولم تنمُ الأرباح؟"),t("Where are time and cost being lost in our operations?","أين يُهدر الوقت والتكلفة في عملياتنا؟")]),
 (t("Governance","الحوكمة"),t("Defining authorities, roles and controls that allow delegation without loss of oversight.","تحديد الصلاحيات والأدوار والضوابط التي تتيح التفويض دون فقدان الرقابة."),[t("How do I delegate effectively while retaining control?","كيف أفوّض بفاعلية مع الاحتفاظ بالرقابة؟"),t("What delegation-of-authority matrix fits our size?","ما مصفوفة الصلاحيات الملائمة لحجم منشأتنا؟")]),
 (t("Risk management","إدارة المخاطر"),t("Identifying, prioritising and mitigating the risks most likely to affect your objectives.","تحديد المخاطر الأكثر تأثيرًا في أهدافك، وترتيبها، ووضع إجراءات الحد منها."),[t("What are the principal risks to this project over the coming year?","ما أبرز المخاطر على المشروع خلال العام القادم؟"),t("Which risks should we accept, transfer or mitigate?","أي المخاطر نتقبّلها، وأيها ننقلها أو نحدّ منها؟")]),
 (t("Feasibility assessment","تقييم الجدوى"),t("Testing the commercial logic and key assumptions of an idea before capital is committed.","اختبار المنطق التجاري والافتراضات الرئيسية للفكرة قبل الالتزام برأس المال."),[t("Does this opportunity justify the capital required?","هل تبرّر الفرصة رأس المال المطلوب؟"),t("Which assumptions must hold for the plan to succeed?","ما الافتراضات التي يجب أن تصح لينجح المشروع؟")]),
 (t("Talent & content creators","إدارة المواهب وصناع المحتوى"),t("Turning a personal brand into a structured business, with sound commercial terms and the right team behind it.","تحويل العلامة الشخصية إلى نشاط تجاري منظم، بشروط تعاقدية سليمة وفريق مناسب."),[t("How should brand collaborations be priced and contracted?","كيف تُسعَّر التعاونات مع العلامات التجارية وتُدار عقودها؟"),t("When is the right time to establish a company and hire a manager?","متى يكون التوقيت المناسب لتأسيس كيان وتعيين مدير أعمال؟")])]

def contact_form(service_default=0):
    # كل طلب في موقع الاستشارات يمر عبر نموذج «اطلب الجلسة الاستشارية الأولى» (bd-20261206-booking)
    return booking_form()
    return zoho_form(t('By submitting, you agree to the <a href="terms.html" target="_blank">Terms and Conditions</a>, including the cancellation policy, and the <a href="privacy.html" target="_blank">Privacy Notice</a>.','بإرسال الطلب فإنك توافق على <a href="terms.html" target="_blank">الشروط والأحكام</a> بما فيها سياسة الإلغاء، و<a href="privacy.html" target="_blank">إشعار الخصوصية</a>.'))

def cta_band(h=None):
    return f'''<section class="band dark"><div class="wrap split"><div><p class="eyebrow" style="color:rgba(255,255,255,.7)">{t("Next step","الخطوة التالية")}</p><h2>{h or t("Start with a conversation.","ابدأ بمحادثة.")}</h2><p class="sub">{t("Tell us about your business and the decision in front of you. We will propose the engagement that fits.","حدّثنا عن منشأتك والقرار الذي أمامك، ونقترح عليك نموذج التعاقد المناسب.")}</p></div>
<div style="align-self:center"><div class="btn-row" style="justify-content:flex-end"><a class="btn btn--light" href="advisory.html#book">{t("Request your first session","اطلب الجلسة الأولى")}</a><a class="btn btn--ghost" href="services.html">{t("Explore services","استعرض الخدمات")}</a></div>{reassure()}</div></div></section>'''

# نموذج «اطلب الجلسة الاستشارية الأولى» (bd-20261206-booking، موافقة سلطان 6 ديسمبر 2026).
# ضع رابط formperma لنموذج Zoho الجديد هنا بعد إنشائه؛ حتى ذلك يُعرض النموذج المشترك الحالي.
BOOKING_FORM_URL="https://forms.zohopublic.com/sultancalav1/form/CalaveriteFirstSession/formperma/jZ9x2qTtKOlKX37RR6JkfD0sfcjuNSI88n2DaJRmXh4"
def reassure(center=False):
    # سطر الطمأنة تحت زر الحجز (committee-20261208-sites-review مقترح 2، اعتماد سلطان 8 ديسمبر 2026)
    al="text-align:center;" if center else ""
    return f'<p class="reassure" style="{al}font-size:13px;opacity:.82;margin:12px 0 0">{t("SAR 7,500 excl. VAT · Written decision memo within 48 hours · A written follow-up question within 14 days","7,500 ريال غير شاملة الضريبة · مذكرة قرار مكتوبة خلال 48 ساعة · سؤال متابعة مكتوب خلال 14 يومًا")}</p>'
def mail_visible(m=None):
    m=m or MAIL
    # email_off يمنع Cloudflare من إخفاء البريد خلف «[email protected]»
    return f'<!--email_off--><a href="mailto:{m}" dir="ltr" style="text-decoration:none">{m}</a><!--/email_off-->'
# نص «حدود الخدمة» حرفيًا (legal-20261209-financial-license-scope، webdev-20261211-license-boundary). عربي فقط حتى اعتماد ترجمة.
LICENSE_BOUNDARY_AR="خدماتنا استشارات إدارية. لا نقدّم مشورة في الأوراق المالية أو في أعمال تمويل الشركات، ولا نرتّب طرحًا أو تمويلًا، ولا نربط العميل بجهة تمويل أو نتواصل معها نيابة عنه، ولا نتقاضى عمولة من أي ممول. ولا نصدر تقارير تقييم لقيمة المنشآت أو الحصص، ولا نقدّم خدمات المحاسبة أو المراجعة أو الاستشارات الضريبية. ما يتطلب ذلك نحيله إلى جهة مرخّصة: هيئة السوق المالية، أو البنك المركزي السعودي، أو مقيّم معتمد من الهيئة السعودية للمقيمين المعتمدين، أو محاسب قانوني مرخّص."
# الترجمة الإنجليزية المعتمدة حرفيًا (approvals/webdev-20261211-license-boundary.committee.english_translation_draft — قرار سلطان 11/12)
LICENSE_BOUNDARY_EN="Our services are management consulting. We do not advise on securities or on corporate finance, do not arrange any offering or financing, do not connect clients with any financier or contact one on a client's behalf, and do not take commissions from any financier. We do not issue valuation reports on businesses or shares, and we do not provide accounting, audit or tax advisory services. Where any of these is required, we refer you to a licensed provider: the Capital Market Authority, the Saudi Central Bank, a valuer accredited by the Saudi Authority for Accredited Valuers, or a licensed certified public accountant."
def license_boundary(style="margin-top:22px;font-size:14px"):
    txt=LICENSE_BOUNDARY_AR if core.L=='ar' else LICENSE_BOUNDARY_EN
    return f'<p class="note boundary" style="{style}">{txt}</p>'
def booking_questions(): return [
 t("Your business activity and how long it has been operating","نشاط منشأتك وعمرها"),
 t("Number of employees and approximate annual revenue","عدد الموظفين والإيراد التقريبي"),
 t("The one topic for the session (a single decision or problem)","ما الموضوع الواحد للجلسة؟ (قرار أو مشكلة واحدة)"),
 t("What you have already tried","ما جرّبته حتى الآن"),
 t("The result you want","النتيجة التي تريدها")]
# المصدر حقل مستقل في النموذج وليس من الأسئلة الخمسة (templates/operating_model — بوابة الجلسة الأولى)
def booking_source(): return t("The form also asks how you heard about us (X, search, Etimad or a platform, referral, other).","ويسألك النموذج أيضًا: كيف عرفتنا؟ (إكس، بحث، اعتماد أو منصة، إحالة، أخرى)")
def booking_form():
    consent=t('By submitting, you agree to the <a href="terms.html" target="_blank">Terms and Conditions</a>, including the cancellation policy, and to the processing of your data as set out in the <a href="privacy.html" target="_blank">Privacy Notice</a>.','بإرسال الطلب توافق على <a href="terms.html" target="_blank">الشروط والأحكام</a> بما فيها سياسة الإلغاء، وعلى معالجة بياناتك وفق <a href="privacy.html" target="_blank">إشعار الخصوصية</a>.')
    if not BOOKING_FORM_URL: return zoho_form(consent)
    title=t("Request your first advisory session — Calaverite","اطلب الجلسة الاستشارية الأولى — كالافيريت")
    return f'''<div class="zf-wrap" style="border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff"><p class="zf-note" style="color:var(--muted);font-size:14px;margin:0;padding:14px 16px 0">{consent}</p><p class="zf-load" aria-hidden="true">{t("Loading the form…","جارٍ تحميل النموذج…")}</p><iframe title="{title}" aria-label="{title}" src="{BOOKING_FORM_URL}" loading="lazy" style="width:100%;min-height:1180px;border:0;display:block"></iframe>
<p style="font-size:13px;color:var(--muted);padding:10px 16px;margin:0">{t("Form not loading?","النموذج لا يظهر؟")} <a href="{BOOKING_FORM_URL}" target="_blank" rel="noopener">{t("Open it in a new tab","افتحه في صفحة مستقلة")} {icons.ext(core.L)}</a></p></div>'''
def budget_topic():
    # approvals/bd-20261209-budget-season (موافق) — content_full.booking_subtitle حرفيًا، عربي فقط، ويختفي تلقائيًا بعد 15 يناير 2027.
    import datetime
    if core.L!='ar' or datetime.date.today()>datetime.date(2027,1,15): return ''
    return '<p class="topic" style="margin:14px 0 0;padding:12px 14px;border-inline-start:3px solid var(--ac,#8a6d3b);background:#fff;border-radius:6px;font-size:15px;line-height:1.8">موضوع مقترح حتى 15 يناير: قرار واحد في موازنة 2027 — تسعير، أو توسع أو تقليص، أو توظيف، أو خفض تكلفة، أو تمويل. 75 دقيقة، ومذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة.</p>'
def booking_section(sec_id="book"):
    qs="".join(f"<li>{q}</li>" for q in booking_questions())
    return f'''<section class="band soft" id="{sec_id}"><div class="wrap split">
<div><p class="eyebrow">{t("First Advisory Session","الجلسة الاستشارية الأولى")}</p><h2>{t("Request your first session.","اطلب الجلسة الأولى.")}</h2>
<p class="sub">{t("One request, one step: answer five short questions and we reply within one business day with your proposal.","طلب واحد بخطوة واحدة: أجب عن خمسة أسئلة قصيرة، ونرد خلال يوم عمل واحد بعرضك.")}</p>
{budget_topic()}
<div class="card" style="margin-top:22px"><div class="k">{t("What the form asks","ما يسألك عنه النموذج")}</div><ol style="margin:10px 0 0;padding-inline-start:20px;line-height:1.9">{qs}</ol><p class="note" style="margin:10px 0 0;font-size:14px">{booking_source()}</p></div>
<p class="note" style="margin-top:16px;font-size:14px">{t("The session covers one topic. It does not include a financial review, a full diagnostic of the business, or implementation and ongoing follow-up beyond one written follow-up question within 14 days; those come with the Diagnostic & Assessment or membership.","تغطي الجلسة موضوعًا واحدًا، ولا تشمل مراجعة مالية، ولا تشخيصًا شاملًا للمنشأة، ولا تنفيذًا أو متابعة مستمرة عدا سؤال متابعة مكتوب واحد خلال 14 يومًا؛ هذه ضمن التشخيص والتقييم أو العضوية.")}</p>
<div class="kv" style="margin-top:22px"><div><span>{t("Prefer email?","تفضّل البريد؟")}</span><b>{mail_visible()}</b></div><div><span>{t("Session hours","مواعيد الجلسات")}</span><b>{t("Sunday to Thursday, 2–4 pm (Riyadh time)","الأحد إلى الخميس، 2–4 مساءً بتوقيت الرياض")}</b></div></div></div>
<div>{prep_box()}{next_steps()}{booking_form()}{license_boundary("margin-top:16px;font-size:13px")}</div></div></section>'''

def index():
    AX=[t("Strategy","الاستراتيجية"),t("Finance & cash","المالية والسيولة"),t("Sales & customers","المبيعات والعملاء"),t("Operations","العمليات"),t("Organisation & people","الهيكل والأفراد"),t("Governance & risk","الحوكمة والمخاطر")]
    VALS=[3.2,2.0,3.6,2.8,3.1,1.8]  # منشأة افتراضية — مثال توضيحي فقط
    ill=t("Illustrative example — fictional business","مثال توضيحي لمنشأة افتراضية")
    _ra=t("Illustration: a fictional business scored across six areas","رسم توضيحي لتقييم منشأة افتراضية في ستة محاور")
    rad=ds.radar(AX,VALS,_ra,R=140,fs=21,cls='rd-d',wrap=True)+ds.radar(AX,VALS,_ra,R=96,fs=24,cls='rd-m',wrap=True)
    assure=''.join(f'<li>{ds.CHECK}{x}</li>' for x in [t("SAR 7,500 excl. VAT","7,500 ريال غير شاملة الضريبة"),t("Written decision memo within 48 hours","مذكرة قرار مكتوبة خلال 48 ساعة"),t("A written follow-up question within 14 days","سؤال متابعة مكتوب خلال 14 يومًا")])
    def stp(k,h,p,rows,href,more):
        dl=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows)
        return f'<div class="pstep"><span class="k">{k}</span><h3>{h}</h3><p>{p}</p><dl>{dl}</dl><a class="tlink" href="{href}">{more}</a></div>'
    path=(stp(t("Step 1","الخطوة 1"),t("First Advisory Session","الجلسة الاستشارية الأولى"),t("An executive read of one topic you choose: a decision or a problem in front of you now.","قراءة تنفيذية لموضوع واحد تختاره: قرار أو مشكلة تواجهك الآن."),[(t("Duration","المدة"),t("75 minutes","75 دقيقة")),(t("You receive","تستلم"),t("Decision memo within 48 hours, plus a written follow-up question within 14 days","مذكرة قرار خلال 48 ساعة، وسؤال متابعة مكتوب خلال 14 يومًا")),(t("Fee","الأتعاب"),f'{money("7,500")} {t("excl. VAT","غير شاملة الضريبة")}')],"advisory.html",t("Session details","تفاصيل الجلسة"))
         +stp(t("Step 2","الخطوة 2"),t("Diagnostic & Assessment","التشخيص والتقييم"),t("We assess your business across six areas and show the gaps and their value in riyals, before any commitment.","نقيّم منشأتك في ستة محاور، ونبيّن الفجوات وقيمتها بالريال، قبل أي التزام."),[(t("Duration","المدة"),t("Four to six weeks","أربعة إلى ستة أسابيع")),(t("You receive","تستلم"),t("The Diagnostic & Assessment report","تقرير التشخيص والتقييم")),(t("Fee","الأتعاب"),f'{t("From","من")} {money("120,000")} {t("excl. VAT","غير شاملة الضريبة")}')],"diagnostic.html",t("Diagnostic details","تفاصيل التشخيص"))
         +stp(t("Step 3","الخطوة 3"),t("Development","التطوير"),t("The annual Advisory Membership with a monthly rhythm.","العضوية الاستشارية بإيقاع شهري."),[(t("Membership","العضوية"),t("Annual: mostly upfront, the rest on results","سنوية: معظمها مقدمًا والباقي بالنتائج")),(t("You receive","تستلم"),t("Monthly indicators and reviews","مؤشرات ومراجعات شهرية")),(t("Fee","الأتعاب"),f'{t("From","من")} {money("180,000")} {t("a year, excl. VAT","سنويًا، غير شاملة الضريبة")}')],"membership.html",t("Membership","العضوية")))
    std=[(t("Independence","الاستقلالية"),t("We take no commission from any supplier we may recommend.","لا نتقاضى عمولة من أي مورد قد نوصي به.")),(t("Confidentiality","السرية"),t("Your information is used only to deliver the service, under the Personal Data Protection Law.","تُستخدم معلوماتك لتقديم الخدمة فقط، وفق نظام حماية البيانات الشخصية.")),(t("Written scope","نطاق مكتوب"),t("Scope, deliverables and fees are agreed in writing before work begins.","نتفق كتابيًا على النطاق والمخرجات والأتعاب قبل بدء العمل.")),(t("Limits of expertise","حدود الاختصاص"),t("We provide management consulting and refer legal and accounting matters to specialists.","نقدم الاستشارات الإدارية، ونوجّه المسائل القانونية والمحاسبية إلى المختصين."))]
    qs=''.join(f'<li>{q}</li>' for q in booking_questions())
    body=f'''<section class="hero"><div class="wrap split2">
<div><p class="kicker">{t("Calaverite Consulting, a division of Calaverite Holding","كالافيريت للاستشارات الإدارية، أحد قطاعات كالافيريت القابضة")}</p>
<h1 class="lm">{t("Clearer decisions.<br>Leaner operations.<br>Disciplined growth.","قرارات أوضح.<br>تشغيل أكفأ.<br>نمو منضبط.")}</h1>
<p class="lead">{t("We work with business owners and growing companies to diagnose what holds them back and turn it into measurable results.","نعمل مع أصحاب المنشآت والشركات النامية على تشخيص ما يعيقها، وتحويله إلى نتائج قابلة للقياس.")}</p>
<div class="ctas"><a class="btn btn--ac" href="#book">{t("Request your first session","اطلب الجلسة الأولى")}</a><a class="btn btn--ghost2" href="#how">{t("How we work","كيف نعمل")}</a></div>
<ul class="assure">{assure}</ul></div>
<div class="visual"><figure class="report" aria-label="{t("Sample page from the Diagnostic & Assessment report","نموذج من تقرير التشخيص والتقييم")}"><span class="rtag">{ill}</span>
<header><b>{t("Diagnostic & Assessment report","تقرير التشخيص والتقييم")}</b><span>{t("Six areas, scored out of 5","تقييم المحاور الستة، من 5")}</span></header>{rad}
<dl class="finding"><div><dt>{t("Two weakest areas","أضعف محورين")}</dt><dd>{t("Governance & risk; finance & cash","الحوكمة والمخاطر، المالية والسيولة")}</dd></div><div><dt>{t("First recommended decision","أول قرار مقترح")}</dt><dd>{t("A 13-week cash forecast","توقعات نقد لثلاثة عشر أسبوعًا")}</dd></div></dl></figure></div>
</div></section>
<section class="blk" id="how" style="padding-top:var(--s5)"><div class="wrap"><div class="sh"><h2>{t("We start with a session, diagnose, then improve.","نبدأ بجلسة، نشخّص، ثم نطوّر.")}</h2><p>{t("Every step ends with a written document, and you move to the next only if the consultant recommends it and you agree.","كل خطوة تنتهي بوثيقة مكتوبة، ولا تنتقل إلى التي تليها إلا إذا أوصى بها المستشار ووافقت.")}</p></div>
<div class="path">{path}</div></div></section>
<section class="blk tintbg"><div class="wrap split57"><div><h2 style="margin-bottom:var(--s4)">{t("What you receive","ما الذي ستستلمه")}</h2>
<ul class="dlist"><li>{t("A one-page executive summary: the decision and the recommendation.","ملخص تنفيذي في صفحة واحدة: القرار والتوصية.")}</li><li>{t("An assessment across six areas, and where your business stands in each.","تقييم في ستة محاور، وأين تقف منشأتك في كل محور.")}</li><li>{t("A 30-day action plan, with an owner and a date for every item.","خطة عمل لثلاثين يومًا، بمسؤول وموعد لكل بند.")}</li></ul>
<p class="fine">{t("The report shown on this page is an illustrative example of a fictional business; it does not represent a real client.","النموذج المعروض في هذه الصفحة مثال توضيحي لمنشأة افتراضية، ولا يمثل عميلًا حقيقيًا.")}</p></div>
<div class="pages" aria-hidden="true"><div class="pg"><b>{t("Executive summary","الملخص التنفيذي")}</b><i></i><i class="m"></i><i></i><i class="s"></i><i class="m"></i><i></i><i class="s"></i><small>{t("Page 1 of 6","صفحة 1 من 6")}</small></div>
<div class="pg"><b>{t("Area scores","تقييم المحاور")}</b><i class="m"></i><i class="s"></i><div class="bars"><span style="height:64%"></span><span style="height:40%"></span><span style="height:72%"></span><span style="height:56%"></span><span style="height:62%"></span><span style="height:36%"></span></div><small>{t("Page 3 of 6","صفحة 3 من 6")}</small></div>
<div class="pg"><b>{t("30-day plan","خطة 30 يومًا")}</b><div class="chk"><em></em><i class="m"></i></div><div class="chk"><em></em><i></i></div><div class="chk"><em></em><i class="s"></i></div><div class="chk"><em></em><i class="m"></i></div><div class="chk"><em></em><i class="s"></i></div><small>{t("Page 6 of 6","صفحة 6 من 6")}</small></div></div></div></section>
<section class="blk"><div class="wrap"><div class="sh"><h2>{t("How we work with clients","كيف نعمل مع عملائنا")}</h2></div>
<div class="std4">{"".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in std)}</div>
<div class="regline"><span>{t("Calaverite Holding Company, Unified CR","شركة كالافيريت القابضة، الرقم الموحد للسجل التجاري")} <b class="en">7050541080</b></span><span>{t("VAT No.","الرقم الضريبي")} <b class="en">313093608700003</b></span><span>{t("Payment by bank transfer to the company account only","الدفع بتحويل بنكي إلى حساب الشركة فقط")}</span><span>{t("Othman Bin Affan Road, Al Narjis, Riyadh 13324","طريق عثمان بن عفان، حي النرجس، الرياض 13324")}</span></div></div></section>
<section class="blk" id="faq" style="padding-top:0"><div class="wrap faq"><div class="sh" style="margin-bottom:var(--s4)"><h2>{t("Frequently asked questions","الأسئلة الشائعة")}</h2></div>{faq_html(FAQ_MAIN())}</div></section>
<section class="blk bookv" id="book"><div class="wrap"><div class="bkgrid"><div>
<h2>{t("Request your first session","اطلب الجلسة الأولى")}</h2><p>{t("Answer five short questions and we reply with your quote within one business day.","أجب عن خمسة أسئلة قصيرة، ونرد خلال يوم عمل واحد بعرضك.")}</p>
<ul class="assure">{assure}</ul>
<p class="scope">{t("The session covers one topic. It does not include a financial review, a full diagnostic or implementation; those come with the Diagnostic & Assessment or membership.","تغطي الجلسة موضوعًا واحدًا، ولا تشمل مراجعة مالية ولا تشخيصًا شاملًا ولا تنفيذًا؛ هذه ضمن التشخيص والتقييم أو العضوية.")}</p>
<div class="meta"><div>{t("Session hours","مواعيد الجلسات")}<b>{t("Sunday to Thursday, 2–4 pm (Riyadh time)","الأحد إلى الخميس، 2–4 مساءً بتوقيت الرياض")}</b></div><div>{t("Prefer email?","تفضّل البريد؟")}<b>{mail_visible()}</b></div></div></div>
<div><p style="margin:0 0 8px;color:#fff;font-weight:500">{t("What the form asks","ما يسألك عنه النموذج")}</p><ol class="qs">{qs}</ol><p class="scope">{booking_source()}</p></div></div>
<div style="margin-top:var(--s5)">{prep_box()}{next_steps()}{booking_form()}</div></div></section>'''
    page(SITE,'index.html',t('Calaverite Consulting — management consulting, Riyadh','كالافيريت للاستشارات الإدارية — شركة استشارات إدارية في الرياض'),t('Calaverite Consulting helps business owners and growing companies make clearer decisions on profitability, operations and governance. Based in Riyadh, serving businesses across Saudi Arabia. Start with a first advisory session.','كالافيريت للاستشارات الإدارية: نساعد أصحاب المنشآت والشركات النامية على قرارات أوضح في الربحية والتشغيل والحوكمة. مقرنا الرياض ونخدم المنشآت في كل مناطق المملكة. ابدأ بالجلسة الاستشارية الأولى.'),'index.html',body,nav(),extra_head=ld_service()+ld_faq(FAQ_MAIN()))

def services():
    rows=[(t("Purpose","الغرض"),t("A quick question or one decision","استشارة سريعة أو قرار واحد"),t("Measuring your business before any commitment","قياس منشأتك قبل أي التزام"),t("Ongoing senior advice and a programme with targets","مشورة تنفيذية مستمرة وبرنامج بأهداف")),
          (t("Format","الصيغة"),t("One 75-minute remote session","جلسة واحدة عن بُعد مدتها 75 دقيقة"),t("Data review, interviews and a site visit","تحليل بيانات ومقابلات وزيارة"),t("Meetings, dashboard, plan and reviews","لقاءات ولوحة مؤشرات وخطة ومراجعات")),
          (t("Duration","المدة"),t("One session","جلسة واحدة"),t("Four to six weeks","أربعة إلى ستة أسابيع"),t("12 months","12 شهرًا")),
          (t("Deliverable","المخرج"),t("A preparatory brief before the session, a 2–3 page decision memo within 48 hours and a written follow-up question within 14 days","موجز تحضيري قبل الجلسة، ومذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة، وسؤال متابعة مكتوب خلال 14 يومًا"),t("Business Diagnostic Report and roadmap","تقرير تشخيص المنشأة وخارطة طريق"),t("Monthly report and year-end results review","تقرير شهري ومراجعة النتائج آخر السنة")),
          (t("Fees","الأتعاب"),f'{money("7,500")} {t("excl. VAT","غير شاملة الضريبة")}',f'{t("From","من")} {money("120,000")} {t("excl. VAT","غير شاملة الضريبة")}',f'{t("From","من")} {money("180,000")} {t("a year, excl. VAT","سنويًا، غير شاملة الضريبة")}')]

    body=f'''{phero([HOME(),(None,t("Services","الخدمات"))],t("Services","الخدمات"),t("Engagements designed around the decision in front of you.","نماذج تعاقد مصممة حول القرار الذي أمامك."),t("One path: a first session, then the route your consultant recommends.","مسار واحد: جلسة أولى، ثم المسار الذي يوصي به المستشار."))}
<section class="band" style="padding-top:20px"><div class="wrap">
<a class="linkrow" href="advisory.html"><div><p class="eyebrow" style="margin:0 0 4px">01</p><h3>{t("Advisory Sessions","الجلسات الاستشارية")}</h3><p>{t("Where every new client starts: one 75-minute session on one topic, then a 2–3 page decision memo within 48 hours recommending your path.","نقطة بداية كل عميل جديد: جلسة واحدة 75 دقيقة في موضوع واحد، ثم مذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة توصي بمسارك.")}</p></div>{go()}</a>
<a class="linkrow" href="diagnostic.html"><div><p class="eyebrow" style="margin:0 0 4px">02</p><h3>{t("Diagnostic & Assessment","التشخيص والتقييم")}</h3><p>{t("Your business diagnosed and scored across six dimensions, with a prioritised roadmap — the starting point for any development.","تشخيص منشأتك وتقييمها في ستة محاور مع خارطة طريق مرتبة بالأولوية — نقطة البداية لأي تطوير.")}</p></div>{go()}</a>
<a class="linkrow" href="membership.html"><div><p class="eyebrow" style="margin:0 0 4px">03</p><h3>{t("Advisory Membership","العضوية الاستشارية")}</h3><p>{t("A senior adviser in your business all year — three annual levels.","مستشار تنفيذي في منشأتك طوال السنة — ثلاثة مستويات سنوية.")}</p></div>{go()}</a>
{license_boundary()}</div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Compare","المقارنة")}</p><h2>{t("Which engagement fits?","أي نموذج يناسبك؟")}</h2></div>
<div class="tblwrap"><table class="tbl"><thead><tr><th></th><th>{t("Advisory Session","الجلسة الاستشارية")}</th><th>{t("Diagnostic & Assessment","التشخيص والتقييم")}</th><th>{t("Advisory Membership","العضوية الاستشارية")}</th></tr></thead><tbody>{"".join(f"<tr><th>{a}</th><td>{b}</td><td>{d}</td><td>{m}</td></tr>" for a,b,d,m in rows)}</tbody></table></div></div></section>
{cta_band()}'''
    page(SITE,'services.html',t('Services — Calaverite Consulting','الخدمات — كالافيريت للاستشارات'),t('Advisory Sessions and Advisory Membership.','الجلسات الاستشارية، والعضوية الاستشارية.'),'services.html',body,nav())

# ===== «ما الذي تحصل عليه مقابل 7,500 ريال» (قرار 18/12 consult-20261218-price-floors) أعلى صفحة الجلسة (agent_tasks/committee-20261216-1940-session-5000-r2 الخطوة 5) =====
def session_gets():
    xs=[t("A one-page preparatory brief we prepare from your questionnaire","موجز تحضيري من صفحة واحدة نعدّه من إجابات الاستبيان"),t("75 minutes remotely with the decision-maker (plus one colleague if needed)","75 دقيقة عن بُعد مع صاحب القرار (ومعه زميل واحد عند الحاجة)"),t("A 2–3 page decision memo within 48 hours","مذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة"),t("One written follow-up question within 14 days","سؤال متابعة مكتوب واحد خلال 14 يومًا")]
    li=''.join(f'<li>{ds.CHECK}{x}</li>' for x in xs)
    return f'<div class="getbox" style="margin:22px 0 20px;padding:16px 18px;border:1px solid var(--line);border-radius:10px;background:#fff"><p style="margin:0;font-weight:700;font-size:16px">{t("What you receive for SAR 7,500","ما الذي تحصل عليه مقابل 7,500 ريال")}</p><ul class="assure" style="flex-direction:column;gap:6px;margin-top:10px">{li}</ul></div>'

def advisory():
    phases=[(t("Before","قبل الجلسة"),t("Preparation","التحضير"),[t("Five short questions answered with your request.","خمسة أسئلة قصيرة تجيب عنها مع طلبك."),t("We prepare a one-page brief from your answers and any documents you share.","نعدّ من إجاباتك وأي مستندات تشاركها موجزًا تحضيريًا من صفحة واحدة."),t("A private meeting link is issued with your confirmation.","يصلك رابط اجتماع خاص مع تأكيد الموعد.")]),
     (t("During","خلال الجلسة"),t("75 minutes on one decision","75 دقيقة على قرار واحد"),[t("Clarify the context and constraints.","توضيح السياق والقيود."),t("Assess the options against clear criteria.","تقييم البدائل وفق معايير واضحة."),t("Reach a reasoned recommendation.","الوصول إلى توصية مسبّبة.")]),
     (t("After","بعد الجلسة"),t("A 2–3 page decision memo within 48 hours","مذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة"),[t("The decision and the recommendation.","القرار والتوصية."),t("A 30-day action plan.","خطة عمل لثلاثين يومًا."),t("Key risks and indicators to monitor.","أبرز المخاطر والمؤشرات الواجب متابعتها."),t("One written follow-up question within 14 days of the session, answered in writing.","سؤال متابعة مكتوب واحد خلال 14 يومًا من الجلسة، يُجاب عنه كتابيًا.")])]
    fees=[(t("Single session","جلسة واحدة"),"7,500",t("SAR 8,625 incl. VAT","8,625 ريالًا شاملة الضريبة"),t("One topic: a single decision or problem","موضوع واحد: قرار أو مشكلة واحدة"),[t("Five questions answered with your request","خمسة أسئلة تجيب عنها مع طلبك"),t("A one-page preparatory brief we prepare from your answers before the session","موجز تحضيري من صفحة واحدة نعدّه قبل الجلسة من إجابات الاستبيان"),t("One 75-minute session with the decision-maker and up to one colleague","جلسة واحدة مدتها 75 دقيقة مع صاحب القرار وزميل واحد على الأكثر"),t("A 2–3 page decision memo within 48 hours","مذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة"),t("A written follow-up question within 14 days","سؤال متابعة مكتوب خلال 14 يومًا")],t("Request your first session","اطلب الجلسة الأولى"),True,0)]
    faq=[(t("Who is the session for?","لمن الجلسة؟"),t("It is the starting point for every new client. You leave with advice on your decision and a written recommendation of the right next step: a Diagnostic & Assessment, membership, or nothing more for now.","هي نقطة البداية لكل عميل جديد. تخرج منها بمشورة في قرارك وتوصية مكتوبة بالخطوة التالية المناسبة: التشخيص والتقييم، أو العضوية، أو لا شيء الآن.")),
     (t("Does the session fee count towards the next service?","هل تُحتسب رسوم الجلسة من الخدمة التالية؟"),t("No. Each service is priced on its own: the session fee is separate from the Diagnostic & Assessment and the membership fees.","لا. لكل خدمة أتعابها المستقلة: رسوم الجلسة منفصلة عن أتعاب التشخيص والتقييم وأتعاب العضوية.")),
     (t("What follow-up is included?","ما المتابعة المشمولة؟"),t("Besides the written decision memo within 48 hours, you may send one written follow-up question within 14 days of the session, and we answer it in writing.","إضافةً إلى مذكرة القرار المكتوبة خلال 48 ساعة، يحق لك إرسال سؤال متابعة مكتوب واحد خلال 14 يومًا من الجلسة، ونجيب عنه كتابيًا.")),
     (t("Is a single session sufficient?","هل تكفي جلسة واحدة؟"),t("For one well-defined decision, yes — the pre-session questionnaire and brief ensure the 75 minutes are used fully.","نعم لقرار واحد محدد المعالم، إذ يضمن الاستبيان التحضيري الاستفادة الكاملة من الجلسة.")),
     (t("Who attends the session?","من يحضر الجلسة؟"),t("The decision-maker, and one colleague if needed. On our side, your lead consultant, who also reviews the preparatory brief and signs the decision memo.","صاحب القرار، ومعه زميل واحد عند الحاجة. ومن جهتنا المستشار المسؤول، وهو من يراجع الموجز التحضيري ويوقّع مذكرة القرار.")),
     (t("Are sessions held in person?","هل الجلسات حضورية؟"),t("Sessions are held remotely via a private link issued with your confirmation.","تُعقد الجلسات عن بُعد عبر رابط خاص يصلك مع تأكيد الموعد.")),
     (t("What is the rescheduling policy?","ما سياسة تغيير الموعد؟"),t("More than 48 hours before the session: full refund or rescheduling at no charge. Between 24 and 48 hours: rescheduling at no charge, without refund. Less than 24 hours: one rescheduling at no charge, without refund.","قبل الجلسة بأكثر من 48 ساعة: استرداد كامل أو تغيير الموعد دون رسوم. بين 24 و48 ساعة: تغيير الموعد دون رسوم ودون استرداد. أقل من 24 ساعة: تغيير الموعد مرة واحدة دون رسوم ودون استرداد.")),
     (t("Will I receive a tax invoice?","هل أحصل على فاتورة ضريبية؟"),t("Yes. A tax invoice is issued by Calaverite Holding Company, which is VAT-registered.","نعم، تصدر الفاتورة الضريبية باسم شركة كالافيريت القابضة المسجلة في ضريبة القيمة المضافة.")),
     (t("Do you provide legal or accounting advice?","هل تقدمون استشارات قانونية أو محاسبية؟"),t("No. Our sessions are management advisory only. Where a matter requires legal or accounting opinion, we will say so.","لا. جلساتنا استشارات إدارية فقط، وإذا تطلّب الموضوع رأيًا قانونيًا أو محاسبيًا نوضح ذلك."))]
    body=f'''<section class="hero phero"><div class="wrap grid">
<div>{core.crumbs([HOME(),SERV(),(None,t("Advisory Sessions","الجلسات الاستشارية"))])}<p class="eyebrow">{t("Advisory Sessions","الجلسات الاستشارية")}</p>
<h1 class="cine-letters">{t("Executive advice for the decisions that matter.","مشورة تنفيذية لقراراتك المهمة.")}</h1>
<p class="lead" style="margin-top:18px">{t("The first step for business owners and executives. A one-page brief we prepare from your questionnaire before the session, 75 minutes of advice with the decision-maker, and within 48 hours a 2–3 page decision memo with the recommendation and the path.","الخطوة الأولى لأصحاب المنشآت والتنفيذيين: موجز تحضيري من صفحة واحدة نعدّه قبل الجلسة من إجابات الاستبيان، و75 دقيقة مشورة مع صاحب القرار، وخلال 48 ساعة مذكرة قرار من صفحتين إلى ثلاث فيها التوصية والمسار.")}</p>
{session_gets()}
<div class="btn-row"><a class="btn btn--ac" href="#book">{t("Request your first session","اطلب الجلسة الأولى")}</a><a class="btn btn--line" href="#fees">{t("Engagement options","خيارات التعاقد")}</a></div>
{reassure()}
<ul class="facts"><li>{money("7,500")} {t("excl. VAT","غير شاملة الضريبة")}</li><li>{t("One 75-minute remote session","جلسة واحدة 75 دقيقة عن بُعد")}</li><li>{t("Sun–Thu, 2–4 pm","الأحد–الخميس، 2–4 مساءً")}</li></ul></div>
<div class="memo"><span class="pill">{t("Illustrative example — fictional business","مثال توضيحي لمنشأة افتراضية")}</span>
<div class="memo-head"><b>{t("Decision memo","مذكرة قرار")}</b><span>{t("Issued within 48 hours","تصدر خلال 48 ساعة")}</span></div>
<h4>{t("Question","السؤال")}</h4><p>{t("Brand collaborations are increasing but income remains irregular. Should a company be established and a business manager appointed?","تتزايد التعاونات مع العلامات التجارية مع تذبذب الدخل. هل يُؤسَّس كيان تجاري ويُعيَّن مدير أعمال؟")}</p>
<h4>{t("Basis","المعطيات")}</h4><p>{t("Six months of collaboration income, current agency terms and existing commitments.","دخل التعاونات لستة أشهر، وشروط الوكالة الحالية، والالتزامات القائمة.")}</p>
<div class="box"><h4 style="margin-top:0">{t("Recommendation","التوصية")}</h4><p>{t("Establish a legal entity for the personal brand and route all contracts through it; defer the business-manager hire for three months.","تأسيس كيان تجاري للعلامة الشخصية وتمرير جميع العقود عبره، وتأجيل تعيين مدير الأعمال ثلاثة أشهر.")}</p></div>
<h4>{t("30-day plan","خطة 30 يومًا")}</h4><ol><li>{t("A three-tier rate card for collaborations.","قائمة أسعار للتعاونات من ثلاث فئات.")}</li><li>{t("A standard contract for all brands.","عقد موحّد مع جميع العلامات.")}</li><li>{t("Separate business and personal accounts.","فصل الحساب التجاري عن الشخصي.")}</li></ol>
<div class="memo-foot">{t("Two to three pages: decision, recommendation, 30-day plan and risks.","من صفحتين إلى ثلاث: القرار، والتوصية، وخطة 30 يومًا، والمخاطر.")}</div></div>
</div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("How it works","آلية العمل")}</p><h2>{t("The session is one part of a structured engagement.","الجلسة جزء من تكليف منظم قبلها وبعدها.")}</h2></div>
<div class="grid3">{"".join(f'<div class="card"><div class="k">{w}</div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for w,h,xs in phases)}</div></div></section>
<section class="band" id="fees"><div class="wrap"><div class="head"><p class="eyebrow">{t("Engagement options","خيارات التعاقد")}</p><h2>{t("One session. A clear fee.","جلسة واحدة، وأتعاب واضحة.")}</h2><p class="sub">{t("One first session for every new client; the recommended path follows.","جلسة أولى لكل عميل جديد، ثم المسار الموصى به.")}</p></div>
<div class="fees grid2">{"".join(f'<div class="fee{" feat" if ft else ""}"><div class="sz">{d}</div><h3>{n}</h3><div class="amt">{money(a)}</div>{f"<div class=save>{s}</div>" if s else ""}<ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul><a class="btn {"btn--ac" if ft else "btn--line"}" href="#book">{b}</a></div>' for n,a,s,d,xs,b,ft,_ in fees)}<div class="fee"><div class="sz">{t("To develop your business","لتطوير منشأتك")}</div><h3>{t("Diagnostic & Assessment","التشخيص والتقييم")}</h3><div class="amt" style="font-size:28px">{t("From","من")} {money("120,000")}</div><div class="vat">{t("fixed fee · excl. VAT","أتعاب ثابتة · غير شاملة الضريبة")}</div><ul><li>{t("Your business scored across six dimensions","تقييم منشأتك في ستة محاور")}</li><li>{t("Gaps and their cost in riyals, with a roadmap","الفجوات وكلفتها بالريال مع خارطة طريق")}</li></ul><a class="btn btn--line" href="diagnostic.html">{t("Learn more","اعرف المزيد")}</a></div></div></div>
<div class="terms3"><div><b>{t("Availability","المواعيد")}</b>{t("Sunday to Thursday, 2–4 pm Riyadh time, excluding official holidays.","الأحد إلى الخميس، 2–4 مساءً بتوقيت الرياض، عدا العطل الرسمية.")}</div><div><b>{t("Cancellation","الإلغاء")}</b>{t("Full refund or rescheduling at no charge up to 48 hours before the session. See the Terms for details.","استرداد كامل أو تغيير الموعد دون رسوم حتى 48 ساعة قبل الجلسة. التفاصيل في الشروط والأحكام.")}</div><div><b>{t("Invoicing","الفوترة")}</b>{t("Tax invoice from Calaverite Holding Company. Fees exclude 15% VAT.","فاتورة ضريبية من شركة كالافيريت القابضة، والأتعاب غير شاملة ضريبة القيمة المضافة 15٪.")}</div></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Expertise","مجالات الخبرة")}</p><h2>{t("Seven areas, one decision per session.","سبعة مجالات، وقرار واحد في كل جلسة.")}</h2></div>
<div class="chips">{"".join(f'<span>{a[0]}</span>' for a in AREAS())}</div><a style="display:inline-block;margin-top:26px;font-weight:600;color:var(--ac);text-decoration:none" href="expertise.html">{t("Example questions by area","أمثلة للأسئلة في كل مجال")} ›</a></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Trust","الثقة")}</p><h2>{t("Your information is protected.","معلوماتك محمية.")}</h2></div>
<div class="grid4"><div class="card"><h3>{t("Confidentiality","السرية")}</h3><p>{t("Everything discussed remains between you and your consultant.","كل ما يُناقش يبقى بينك وبين المستشار.")}</p></div><div class="card"><h3>{t("Bank transfer","التحويل البنكي")}</h3><p>{t("Payment by transfer to Calaverite Holding only; card details are never requested.","الدفع بتحويل إلى حساب كالافيريت القابضة فقط، ولا نطلب بيانات البطاقات.")}</p></div><div class="card"><h3>{t("Data minimisation","الحد الأدنى من البيانات")}</h3><p>{t("We retain only what is necessary to deliver the service.","نحتفظ بالحد الأدنى اللازم لتقديم الخدمة.")}</p></div><div class="card"><h3>{t("No recording","دون تسجيل")}</h3><p>{t("Sessions are never recorded without your written consent.","لا تُسجَّل الجلسات إلا بموافقتك الكتابية.")}</p></div></div>
<p class="note" style="margin-top:22px;font-size:13px">{t("Advisory Sessions constitute management advice only. They are not legal, accounting or tax advice, nor a recommendation to invest in securities.","الجلسات الاستشارية استشارات إدارية فقط، وليست استشارة قانونية أو محاسبية أو ضريبية، ولا توصية بالاستثمار في الأوراق المالية.")}</p></div></section>
<section class="band soft"><div class="wrap faq"><div class="head"><p class="eyebrow">{t("FAQ","الأسئلة الشائعة")}</p><h2>{t("Before you book","قبل الحجز")}</h2></div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}</div></section>
{booking_section()}'''
    page(SITE,'advisory.html',t('Advisory Sessions — Calaverite Consulting','الجلسات الاستشارية — كالافيريت للاستشارات'),t('The first advisory session: where every new client starts, with a 2–3 page decision memo within 48 hours recommending the right path, and a written follow-up question within 14 days. SAR 7,500 excl. VAT.','الجلسة الاستشارية الأولى: نقطة بداية كل عميل جديد، بمذكرة قرار من صفحتين إلى ثلاث خلال 48 ساعة توصي بالمسار المناسب، وسؤال متابعة مكتوب خلال 14 يومًا. 7,500 ريال غير شاملة الضريبة.'),'services.html',body,nav())

MEM_TIERS=lambda:[
 ('member',t("Member","العضوية"),"15,000",60,t("Medium-sized and family businesses that need two development tracks with the management team (50–249 employees or revenue of SAR 40–200m)","للمنشآت المتوسطة والشركات العائلية التي تحتاج مسارين للتطوير مع فريق الإدارة (50–249 موظفًا أو إيراد 40–200 مليون ريال)"),
  [t("Two development tracks, with the management team","مساران للتطوير، مع فريق الإدارة"),t("Weekly working session led by our team, and a monthly steering meeting with the lead consultant","جلسة عمل أسبوعية يقودها فريقنا، ولجنة توجيه شهرية مع المستشار المسؤول"),t("Monthly dashboard of up to 15 KPIs, with variance analysis","لوحة مؤشرات شهرية حتى 15 مؤشرًا مع تحليل الانحرافات"),t("Quarterly business review with management","مراجعة أعمال ربعية مع فريق الإدارة"),t("One process redesigned each quarter (policy, procedure, ownership)","إعادة تصميم إجراء واحد كل ربع (السياسة والإجراء والمسؤوليات)"),t("Quarterly organisational support: structure, job descriptions or authority matrix","دعم تنظيمي ربعي: الهيكل أو الأوصاف الوظيفية أو مصفوفة الصلاحيات"),t("Review of up to 3 documents a month","مراجعة حتى 3 وثائق شهريًا"),t("Response within one business day","الرد خلال يوم عمل")],True,""),
 ('executive',t("Executive","العضوية التنفيذية"),"19,500",86,t("Large companies (250+ employees or revenue above SAR 200m), or those with several branches or activities","للشركات الكبيرة (250 موظفًا فأكثر أو إيراد فوق 200 مليون ريال)، أو ذات الفروع والأنشطة المتعددة"),
  [t("The full programme across all six dimensions","البرنامج كاملًا في المحاور الستة"),t("Acts as your part-time executive (fractional COO)","مستشار بمثابة مدير تنفيذي بدوام جزئي"),t("Attendance at the monthly management meeting","حضور اجتماع الإدارة الشهري"),t("Quarterly board or partners' meeting, with the board pack prepared","اجتماع المجلس أو الشركاء كل ربع مع إعداد ملف المجلس"),t("Annual strategic plan, refreshed quarterly","خطة استراتيجية سنوية تُحدَّث كل ربع"),t("Initiative tracking through a light PMO (up to 6 initiatives)","متابعة المبادرات بمكتب إدارة مشاريع مبسط (حتى 6 مبادرات)"),t("A governance framework within the first six months","إطار حوكمة خلال أول ستة أشهر"),t("An annual bank and investor readiness pack","ملف جاهزية سنوي للبنوك والمستثمرين"),t("One on-site visit a month in Riyadh; same-day response","زيارة حضورية شهريًا في الرياض، والرد في اليوم نفسه")],False,"7,500")]

def _radar(cur,tgt,labels,cap_cur,cap_tgt):
    import math
    cx,cy,R=260,250,165
    def pt(i,v,r=None):
        a=-math.pi/2+i*2*math.pi/6
        rr=(R*v/5) if r is None else r
        return cx+rr*math.cos(a), cy+rr*math.sin(a)
    rings=''.join(f'<polygon class="rg" points="{" ".join("%.1f,%.1f"%pt(i,l) for i in range(6))}"/>' for l in range(1,6))
    spokes=''.join(f'<line class="sp" x1="{cx}" y1="{cy}" x2="{pt(i,5)[0]:.1f}" y2="{pt(i,5)[1]:.1f}"/>' for i in range(6))
    tp=" ".join("%.1f,%.1f"%pt(i,v) for i,v in enumerate(tgt))
    cp=" ".join("%.1f,%.1f"%pt(i,v) for i,v in enumerate(cur))
    dots=''.join(f'<circle class="dt" cx="{pt(i,v)[0]:.1f}" cy="{pt(i,v)[1]:.1f}" r="5"/>' for i,v in enumerate(cur))
    labs=''
    for i,l in enumerate(labels):
        x,y=pt(i,5,R+30); right=x>cx
        # في RTL يبدأ النص من اليمين، فنعكس الارتكاز كي يمتد الوسم بعيدًا عن الرسم
        anc='middle' if abs(x-cx)<20 else (('end' if right else 'start') if core.L=='ar' else ('start' if right else 'end'))
        import re as _re
        parts=[p for p in _re.split(r'(?<=&) | (?=و)',l) if p]+[f'{cur[i]}/5']
        n=len(parts); y0=y+6-(n-1)*18 if y<cy-R else (y+6-(n-1)*9 if y<cy+R else y+6)
        labs+=f'<text x="{x:.1f}" y="{y0:.1f}" text-anchor="{anc}">'+''.join(f'<tspan x="{x:.1f}" dy="{0 if k==0 else 1.15}{"" if k==0 else "em"}"{" class=sc" if k==n-1 else ""}>{p}</tspan>' for k,p in enumerate(parts))+'</text>'
    alt=t("Illustrative example: business scores across six dimensions out of 5 — ","مثال توضيحي: درجات المنشأة في ستة محاور من 5 — ")+t("; ","؛ ").join(f"{l} {cur[i]} ({cap_tgt}: {tgt[i]})" for i,l in enumerate(labels))
    return (f'<svg class="radar" viewBox="-85 0 690 500" role="img" aria-label="{alt}"><g class="grid">{rings}{spokes}</g>'
            f'<polygon class="tg" points="{tp}"/><polygon class="cu" points="{cp}"/>{dots}<g class="lb">{labs}</g></svg>'
            f'<div class="rlegend"><span><i class="k1"></i>{cap_cur}</span><span><i class="k2"></i>{cap_tgt}</span></div>')

CHART_CSS="""<style>
.flow.diag,.rbox.diag{background:none;color:inherit;border-radius:0;padding:0;display:block;margin-top:34px}
.flow.diag{display:grid}
.flow{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:34px}
.flow:before{content:"";position:absolute;top:27px;left:8%;right:8%;height:2px;background:var(--ac);opacity:.45;transform:scaleX(0);transform-origin:right;transition:transform 1.4s cubic-bezier(.16,1,.3,1) .2s}
[dir=ltr] .flow:before{transform-origin:left}
.flow.in:before{transform:scaleX(1)}
.flow .nd{position:relative;text-align:center;opacity:0;transform:translateY(18px);transition:opacity .8s ease,transform .8s cubic-bezier(.16,1,.3,1)}
.flow.in .nd{opacity:1;transform:none}.flow.in .nd:nth-child(2){transition-delay:.35s}.flow.in .nd:nth-child(3){transition-delay:.7s}
.flow .no{position:relative;width:56px;height:56px;border-radius:50%;margin:0 auto 18px;display:flex;align-items:center;justify-content:center;background:var(--ac);color:#fff;font-weight:600;font-size:20px;box-shadow:0 0 0 8px #f5f5f7}
.flow .nd:last-child .no{background:#8A6A2E}
.flow .wk{font-size:13px;letter-spacing:.04em;color:#8A6A2E;font-weight:600}
.flow h3{margin:6px 0 10px}
.flow ul{list-style:none;padding:0;margin:0;color:#4a4a4f;font-size:15px;line-height:1.8}
.flow .out{margin-top:14px;display:inline-block;font-size:14px;font-weight:600;color:var(--ac);border-top:1px solid rgba(0,0,0,.1);padding-top:10px}
@media(max-width:760px){.flow{grid-template-columns:1fr}.flow:before{display:none}}
.rwrap{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center;margin-top:30px}
.radar{width:100%;height:auto;max-width:600px;display:block;margin:10px auto 0}
.radar .rg{fill:none;stroke:rgba(0,0,0,.14)}.radar .sp{stroke:rgba(0,0,0,.14)}
.radar .tg{fill:none;stroke:#8A6A2E;stroke-width:2.5;stroke-dasharray:6 6;opacity:0;transition:opacity .8s ease 1.3s}
.radar .cu{fill:var(--ac);fill-opacity:.24;stroke:var(--ac);stroke-width:3;transform-origin:260px 250px;transform:scale(.05);opacity:0;transition:transform 1.4s cubic-bezier(.16,1,.3,1) .3s,opacity .6s ease .3s}
.radar .dt{fill:var(--ac);opacity:0;transition:opacity .5s ease 1.4s}
.radar .lb text{font-size:15px;font-weight:600;fill:#1d1d1f;font-family:inherit}
.diag.in .radar .cu{transform:scale(1);opacity:1}.diag.in .radar .tg,.diag.in .radar .dt{opacity:1}
.rlegend{display:flex;gap:22px;justify-content:center;margin-top:14px;font-size:15px;font-weight:600;color:#1d1d1f}
.rlegend i{display:inline-block;width:26px;height:4px;vertical-align:middle;margin-inline-end:8px;background:var(--ac)}.rlegend i.k2{background:#8A6A2E}
.rlist{list-style:none;padding:0;margin:18px 0 0}.rlist li{padding:14px 0;border-top:1px solid rgba(0,0,0,.08);font-size:17px;line-height:1.6}.rlist li b{display:block;color:var(--ac)}
@media(max-width:860px){.rwrap{grid-template-columns:1fr}}
@media(max-width:520px){.radar .lb text{font-size:23px}}
.radar .lb .sc{fill:var(--ac)}
@media (prefers-reduced-motion:reduce){.flow:before{transform:none}.flow .nd{opacity:1;transform:none}.radar .cu{transform:none;opacity:1}.radar .tg,.radar .dt{opacity:1}}
</style>"""

def diagnostic():
    axes=[(t("Strategy","الاستراتيجية"),t("Direction, priorities and competitive position.","الاتجاه والأولويات والموقع التنافسي.")),(t("Finance & cash","المالية والسيولة"),t("Profitability, margins, cash cycle and cost structure.","الربحية والهوامش ودورة النقد وهيكل التكاليف.")),(t("Sales & customers","المبيعات والعملاء"),t("Pipeline, pricing, customer concentration and retention.","خط المبيعات والتسعير وتركّز العملاء والاحتفاظ بهم.")),(t("Operations","العمليات"),t("Processes, bottlenecks, productivity and quality.","الإجراءات ومواضع الاختناق والإنتاجية والجودة.")),(t("Organisation & people","الهيكل والأفراد"),t("Structure, roles, capabilities and dependence on the owner.","الهيكل والأدوار والقدرات والاعتماد على المالك.")),(t("Governance & risk","الحوكمة والمخاطر"),t("Authorities, controls, compliance and key risks.","الصلاحيات والضوابط والامتثال وأبرز المخاطر."))]
    phases=[(t("Weeks 1–2","الأسبوعان 1–2"),t("Diagnose","التشخيص"),[t("Financial and operational data request","طلب البيانات المالية والتشغيلية"),t("Up to 8 interviews with the owner and management","حتى 8 مقابلات مع المالك والإدارة"),t("One site visit","زيارة واحدة للمنشأة")]),
            (t("Weeks 3–6","الأسابيع 3–6"),t("Assess","التقييم"),[t("A maturity score for each of the six dimensions","درجة نضج لكل محور من المحاور الستة"),t("Gaps ranked by priority, with their impact in riyals","الفجوات مرتبة بالأولوية مع أثرها بالريال"),t("A 12-month roadmap with 90-day priorities","خارطة طريق لاثني عشر شهرًا بأولويات أول 90 يومًا"),t("A two-hour results presentation to the owner and management","جلسة عرض للنتائج مدتها ساعتان مع المالك والإدارة")]),
            (t("Then","بعد ذلك"),t("Develop","التطوير"),[t("Advisory Membership — for continuous improvement","العضوية الاستشارية — للتحسين المستمر")])]
    fees=[(t("Medium business and above","منشأة متوسطة فأكبر"),t("50+ employees or revenue above SAR 40m. Larger or multi-activity businesses: by proposal, never below this fee.","50 موظفًا فأكثر أو إيراد فوق 40 مليون ريال. الأكبر أو متعددة الأنشطة: بعرض سعر، ولا تقل عن هذه الأتعاب."),"120,000",True)]
    faq=[(t("Why start with a diagnostic?","لماذا نبدأ بالتشخيص؟"),t("Because we do not propose a solution before we understand and measure the problem. The assessment tells you, in numbers, where the issue is and what it costs you.","لأننا لا نقترح حلًا قبل أن نفهم المشكلة ونقيسها. التقييم يخبرك بالأرقام أين الخلل وكم يكلفك.")),
         (t("What do I need to provide?","ماذا أحتاج أن أقدّم؟"),t("Financial statements for the last 2–3 years, basic sales and operations data, and access to the owner and key managers for interviews.","القوائم المالية لآخر سنتين إلى ثلاث، وبيانات أساسية عن المبيعات والتشغيل، وإتاحة المالك وأبرز المديرين للمقابلات.")),
         (t("Am I obliged to continue afterwards?","هل أنا ملزم بالاستمرار بعده؟"),t("No. The report is yours to act on as you see fit.","لا. التقرير لك وتتصرف فيه كما تشاء.")),
         (t("How is my size category set?","كيف تُحدَّد فئة منشأتي؟"),t("By the official SME definition (Monshaat): full-time employees and annual revenue. Where the two differ, the higher category applies. Both are confirmed from your latest financial statements or VAT return before signing. Government entities are served through a custom-scope engagement, quoted on request.","وفق تعريف منشآت الرسمي: عدد الموظفين بدوام كامل والإيراد السنوي، وإذا اختلف المعياران تُعتمد الفئة الأعلى. ويُؤكَّدان من آخر قوائم مالية أو إقرار ضريبة قيمة مضافة قبل التوقيع. أما الجهات الحكومية فنخدمها بمشروع بنطاق مخصص وعرض سعر.")),
         (t("Is my information confidential?","هل معلوماتي سرية؟"),t("Yes. A non-disclosure agreement is signed before any data is shared.","نعم. تُوقَّع اتفاقية عدم إفصاح قبل مشاركة أي بيانات.")),
         (t("How is payment made?","كيف يتم الدفع؟"),t("Half on signing and half on delivery of the report, by bank transfer to Calaverite Holding Company against a tax e-invoice. Fees exclude 15% VAT.","نصف الأتعاب عند التوقيع ونصفها عند تسليم التقرير، بتحويل بنكي إلى حساب شركة كالافيريت القابضة مقابل فاتورة ضريبية إلكترونية. الأتعاب غير شاملة ضريبة القيمة المضافة 15٪."))]
    body=f'''<section class="hero phero"><div class="wrap grid">
<div>{core.crumbs([HOME(),SERV(),(None,t("Diagnostic & Assessment","التشخيص والتقييم"))])}<p class="eyebrow">{t("After your first session","بعد جلستك الأولى")}</p>
<h1 class="cine-letters">{t("Know where your business stands — in numbers.","اعرف أين تقف منشأتك، بالأرقام.")}</h1>
<p class="lead" style="margin-top:18px">{t("In four to six weeks we diagnose your business, score it across six dimensions, and show you the gaps, what they cost you, and the path to close them — before you commit to anything else.","خلال أربعة إلى ستة أسابيع نشخّص منشأتك، ونقيّمها في ستة محاور، ونبيّن لك الفجوات وكم تكلفك وطريق سدّها، قبل أي التزام آخر.")}</p>
<div class="btn-row"><a class="btn btn--ac" href="#request">{t("Request a diagnostic","اطلب التشخيص")}</a><a class="btn btn--line" href="#fees">{t("Fees","الأتعاب")}</a></div>
<ul class="facts"><li>{t("From","من")} {money("120,000")} {t("excl. VAT","غير شاملة الضريبة")}</li><li>{t("Four to six weeks","أربعة إلى ستة أسابيع")}</li><li>{t("Business Diagnostic Report","تقرير تشخيص المنشأة")}</li></ul></div>
<div class="memo"><span class="pill">{t("Illustrative example — fictional business","مثال توضيحي لمنشأة افتراضية")}</span>
<div class="memo-head"><b>{t("Business Diagnostic Report","تقرير تشخيص المنشأة")}</b><span>{t("Summary","الملخص")}</span></div>
{"".join(f'<div class="row"><span>{a}</span><b>{b}</b></div>' for a,b in [(t("Strategy","الاستراتيجية"),"3/5"),(t("Finance & cash","المالية والسيولة"),"2/5"),(t("Sales & customers","المبيعات والعملاء"),"3/5"),(t("Operations","العمليات"),"2/5"),(t("Organisation & people","الهيكل والأفراد"),"2/5"),(t("Governance & risk","الحوكمة والمخاطر"),"1/5")])}
<div class="box"><h4 style="margin-top:0">{t("Largest gap","أكبر فجوة")}</h4><p>{t("Collection cycle of 96 days ties up about 1.2 million riyals of cash.","دورة تحصيل 96 يومًا تحجز نحو 1.2 مليون ريال من السيولة.")}</p></div>
<div class="memo-foot">{t("Figures are illustrative.","الأرقام توضيحية.")}</div></div>
</div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("How it works","كيف يعمل")}</p><h2>{t("Start with a session. Diagnose. Develop.","نبدأ بجلسة، نشخّص، ثم نطوّر.")}</h2></div>
{CHART_CSS}<div class="flow diag">{"".join(f'<div class="nd"><div class="no">{i+1}</div><div class="wk">{w}</div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul><span class="out">{o}</span></div>' for i,((w,h,xs),o) in enumerate(zip(phases,[t("Output: a full picture of where you stand","المخرج: صورة كاملة عن وضعك"),t("Output: the Business Diagnostic Report and roadmap","المخرج: تقرير تشخيص المنشأة وخارطة الطريق"),t("Output: measurable results","المخرج: نتائج تُقاس")])))}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Six dimensions","ستة محاور")}</p><h2>{t("What we assess.","ما الذي نقيّمه.")}</h2></div>
<div class="grid3">{"".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in axes)}</div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("What you receive","ما الذي تستلمه")}</p><h2>{t("Your business on one page.","منشأتك في صفحة واحدة.")}</h2><p class="sub">{t("Each dimension is scored from 1 to 5, set against where you should be in twelve months.","نعطي كل محور درجة من 1 إلى 5، ونضعها أمام المكان الذي يجب أن تصل إليه خلال اثني عشر شهرًا.")}</p></div>
<div class="rwrap"><div class="rbox diag"><span class="pill">{t("Illustrative example — fictional business","مثال توضيحي لمنشأة افتراضية")}</span>{_radar([3,2,3,2,2,1],[4,4,4,3,4,3],[a for a,b in axes],t("Today","الوضع الحالي"),t("Target in 12 months","المستهدف خلال 12 شهرًا"))}</div>
<div><ul class="rlist">{"".join(f"<li><b>{a}</b>{b}</li>" for a,b in [(t("A score for each dimension","درجة لكل محور"),t("Where you stand today, in one view.","أين تقف اليوم، في نظرة واحدة.")),(t("The gaps that cost you most","الفجوات الأكثر كلفة عليك"),t("Ranked by priority, with their impact in riyals.","مرتبة بالأولوية، مع أثرها بالريال.")),(t("A twelve-month roadmap","خارطة طريق لاثني عشر شهرًا"),t("Measurable targets and who does what.","أهداف قابلة للقياس، ومن يفعل ماذا.")),(t("A clear recommendation","توصية واضحة"),t("The development path that fits you — or none, if you do not need one.","مسار التطوير المناسب لك، أو لا شيء إن لم تكن بحاجة إليه."))])}</ul></div></div></div></section>
<section class="band soft" id="fees"><div class="wrap"><div class="head"><p class="eyebrow">{t("Fees","الأتعاب")}</p><h2>{t("A fixed fee, agreed before we start.","أتعاب ثابتة نتفق عليها قبل البدء.")}</h2><p class="sub">{t("Fees exclude 15% VAT.","الأتعاب غير شاملة ضريبة القيمة المضافة 15٪.")}</p></div>
<div class="fees grid2" style="max-width:560px">{"".join(f'<div class="fee{" feat" if ft else ""}"><h3>{n}</h3><div class="amt" style="font-size:30px">{t("From","من")} {money(a)}</div><div class="vat">{t("Fixed fee · excl. VAT","أتعاب ثابتة · غير شاملة الضريبة")}</div><p style="font-size:14px;opacity:.85;margin:10px 0 14px">{d}</p><a class="btn {"btn--ac" if ft else "btn--line"}" href="#request">{t("Request a diagnostic","اطلب التشخيص")}</a></div>' for n,d,a,ft in fees)}</div></div></section>
<section class="band" id="faq"><div class="wrap faq"><div class="head"><p class="eyebrow">{t("FAQ","الأسئلة الشائعة")}</p><h2>{t("Before you start","قبل أن تبدأ")}</h2></div>{faq_html(FAQ_MAIN())}
<h3 style="font-size:20px;margin:var(--s5) 0 0">{t("Before you start the diagnostic","قبل أن تبدأ التشخيص")}</h3>{faq_html(faq)}</div></section>
<section class="band dark" id="request"><div class="wrap split"><div><p class="eyebrow" style="color:rgba(255,255,255,.7)">{t("Request a diagnostic","اطلب التشخيص")}</p><h2>{t("Start by measuring.","ابدأ بالقياس.")}</h2><p class="sub">{t("Tell us about your business and its size; we will send the engagement letter and the list of data we need.","حدّثنا عن منشأتك وحجمها، ونرسل لك خطاب الارتباط وقائمة البيانات المطلوبة.")}</p></div>{contact_form(1)}</div></section>'''
    page(SITE,'diagnostic.html',t('Business diagnostic & assessment — Calaverite Consulting','تشخيص المنشأة وتقييم أدائها — كالافيريت للاستشارات'),t('Your business diagnosed and scored across six dimensions in four to six weeks, with the gaps, their cost and a roadmap. From 120,000 SAR excl. VAT.','تشخيص منشأتك وتقييمها في ستة محاور خلال أربعة إلى ستة أسابيع، مع الفجوات وكلفتها وخارطة طريق. من 120,000 ريال غير شاملة الضريبة.'),'services.html',body,nav(),extra_head=ld_service()+ld_faq(FAQ_MAIN()+faq))

def membership():
    tiers=MEM_TIERS()
    def f(v): return f"{v:,}"
    PR={'member':180000,'executive':260000}
    RISK={'member':45000,'executive':65000}  # member 180,000 = 135,000 upfront + up to 45,000 on results (25%, same ratio as executive 65,000/260,000) — approvals/consult-svc-20261217-legal-redlines option (أ), Sultan 22/12 «اعتمد»; premier 130,000 removed
    common=[(t("Starts from a measured baseline","تبدأ من خط أساس مقاس"),t("Membership follows the Diagnostic & Assessment. Its first month opens with a baseline measurement that sets the year's targets.","تأتي العضوية بعد التشخيص والتقييم، ويُخصص شهرها الأول لقياس خط الأساس الذي تُبنى عليه أهداف السنة.")),
            (t("Monthly membership report","تقرير العضوية الشهري"),t("One page: what was achieved, the indicators, and the priorities ahead.","صفحة واحدة: ما أُنجز، والمؤشرات، والأولويات القادمة.")),
            (t("Confidentiality","السرية"),t("A membership agreement and a non-disclosure agreement with every member.","اتفاقية عضوية واتفاقية عدم إفصاح مع كل عضو.")),
            (t("One accountable consultant","مستشار واحد مسؤول"),t("The consultant who knows your business, month after month.","المستشار نفسه الذي يعرف منشأتك، شهرًا بعد شهر."))]
    faq=[(t("How is membership different from Advisory Sessions?","ما الفرق بين العضوية والجلسات الاستشارية؟"),t("A session answers one question when you need it. Membership gives you a consultant who follows your business every month, with a dashboard, a plan and agreed response times.","الجلسة تجيب عن سؤال واحد عند الحاجة. أما العضوية فتمنحك مستشارًا يتابع منشأتك كل شهر، بلوحة مؤشرات وخطة عمل ومواعيد رد متفق عليها.")),
         (t("How is payment made?","كيف يتم الدفع؟"),t("The fixed part is paid once, in advance; the results-linked part is invoiced once the year-end results report is approved. Both by bank transfer to Calaverite Holding Company against a tax e-invoice. There are no other fees.","الجزء الثابت يُدفع مرة واحدة مقدمًا، والجزء المرتبط بالنتائج يُفوتَر بعد اعتماد تقرير النتائج آخر السنة، وكلاهما بتحويل بنكي إلى حساب شركة كالافيريت القابضة مقابل فاتورة ضريبية إلكترونية، ولا توجد أي رسوم أخرى.")),
         (t("Is there a usage limit?","هل يوجد حد للاستخدام؟"),t("Yes. Each level has an annual cap on the lead consultant's time, covering meetings, preparation and reviews: Member 60 hours, including the monthly steering meeting; Executive 86 hours. Weekly working sessions are led by our team. We notify you in writing when 80% of the cap is used, and additional hours, only at your written request, are billed at SAR 3,000 an hour excl. VAT.","نعم، لكل مستوى سقف سنوي لوقت المستشار المسؤول يشمل اللقاءات والإعداد والمراجعات: العضوية 60 ساعة منها لجنة التوجيه الشهرية، والتنفيذية 86 ساعة. ويقود فريقنا جلسات العمل الأسبوعية. ونبلغك كتابةً عند استهلاك 80٪ من السقف، والساعات الإضافية بطلبك الكتابي فقط تُفوتَر بسعر 3,000 ريال للساعة غير شاملة الضريبة.")),
         (t("Can I change my level?","هل يمكن تغيير المستوى؟"),t("You can upgrade at any time by paying the difference for the remaining months of the year. Moving to a lower level takes effect at renewal.","يمكنك الترقية في أي وقت بدفع الفرق عن الأشهر المتبقية من السنة، والانتقال إلى مستوى أقل يكون عند التجديد.")),
         (t("How does renewal work?","كيف يتم التجديد؟"),t("Membership renews for another year unless you notify us in writing at least 30 days before it ends. The paid year is non-refundable, unless we fail to deliver and do not remedy it within 15 days.","تتجدد العضوية لسنة أخرى ما لم تُشعرنا كتابيًا قبل انتهائها بثلاثين يومًا على الأقل. السنة المدفوعة لا تُسترد، إلا إذا أخللنا بالتزامنا ولم نعالجه خلال 15 يومًا.")),
         (t("Do I need the Diagnostic & Assessment first?","هل يلزم التشخيص والتقييم أولًا؟"),t("Yes, for every level: membership starts after the Diagnostic & Assessment report is delivered, and its first month measures your baseline.","نعم، لكل الفئات: تبدأ العضوية بعد تسليم تقرير التشخيص والتقييم، ويُخصص شهرها الأول لقياس خط الأساس.")),
         (t("What is outside the scope?","ما الذي يقع خارج النطاق؟"),t("Legal representation, statutory accounting and audit, hands-on execution in place of your staff, and software purchases. Larger projects are quoted separately.","التمثيل القانوني، والمحاسبة والمراجعة النظامية، والتنفيذ الفعلي بدل فريقك، وشراء الأنظمة. المشاريع الكبيرة تُسعَّر بعرض منفصل."))]
    Y=icons.svg('check',t('Included','مشمول')); N='—'
    SC=[(t("Section 1 — Programme and results","القسم 1 — البرنامج والنتائج"),None,None,None),
        (t("Annual value creation plan, built on your Diagnostic Report, with 2–3 measurable targets","خطة خلق القيمة السنوية مبنية على تقرير التقييم، بمؤشرين إلى ثلاثة مؤشرات قابلة للقياس"),Y,Y,Y),
        (t("Development tracks running in parallel","مسارات التطوير المتوازية"),t("1 track at a time","مسار واحد في كل مرة"),t("2 tracks","مساران"),t("All six dimensions","المحاور الستة كاملة")),
        (t("Initiatives delivered each quarter","المبادرات المنفذة كل ربع"),t("Up to 2","حتى 2"),t("Up to 4","حتى 4"),t("Up to 6","حتى 6")),
        (t("Monthly steering meeting with the owner, chaired by the lead consultant (progress against targets, decisions)","لجنة توجيه شهرية مع المالك يرأسها المستشار المسؤول (التقدم مقابل الأهداف، والقرارات)"),Y,Y,Y),
        (t("Quarterly results review and plan reset","مراجعة ربعية للنتائج وتحديث الخطة"),Y,Y,Y),
        (t("Year-end results review against the baseline","مراجعة النتائج آخر السنة مقابل خط الأساس"),Y,Y,Y),
        (t("Section 2 — Working with your team","القسم 2 — العمل مع فريقك"),None,None,None),
        (t("Working sessions","جلسات العمل"),t("1 a month, 60 min","1 شهريًا، 60 دقيقة"),t("Weekly, 60 min, led by our team","أسبوعيًا، 60 دقيقة، يقودها فريقنا"),t("Weekly, 60 min, led by our team","أسبوعيًا، 60 دقيقة، يقودها فريقنا")),
        (t("Who we work with","مع من نعمل"),t("The owner","المالك"),t("The owner and management team","المالك وفريق الإدارة"),t("The owner, management and board","المالك والإدارة والمجلس")),
        (t("Attendance at your management meeting","حضور اجتماع الإدارة لديك"),N,N,t("Monthly","شهريًا")),
        (t("Board or partners' meeting, with board pack","اجتماع المجلس أو الشركاء مع إعداد ملفه"),N,N,t("Quarterly","كل ربع")),
        (t("On-site visits in Riyadh","زيارات حضورية في الرياض"),N,N,t("1 a month","1 شهريًا")),
        (t("Section 3 — Measurement","القسم 3 — القياس"),None,None,None),
        (t("KPI dashboard","لوحة مؤشرات الأداء"),t("Monthly, up to 8 KPIs","شهرية، حتى 8 مؤشرات"),t("Monthly, up to 15 KPIs + variance analysis","شهرية، حتى 15 مؤشرًا + تحليل الانحرافات"),t("Monthly, tied to initiatives","شهرية، مرتبطة بالمبادرات")),
        (t("Monthly membership report","تقرير العضوية الشهري"),Y,Y,Y),
        (t("Section 4 — Building the organisation","القسم 4 — بناء المنظمة"),None,None,None),
        (t("Process redesign (policy, procedure, ownership)","إعادة تصميم إجراء (السياسة والإجراء والمسؤوليات)"),t("Within the track","ضمن المسار"),t("1 a quarter","1 كل ربع"),t("1 a quarter","1 كل ربع")),
        (t("Organisational support: structure, job descriptions or authority matrix","دعم تنظيمي: الهيكل أو الأوصاف الوظيفية أو مصفوفة الصلاحيات"),N,t("1 a quarter","1 كل ربع"),t("1 a quarter","1 كل ربع")),
        (t("Governance framework (policies, authorities, committees)","إطار الحوكمة (السياسات والصلاحيات واللجان)"),N,N,t("Within the first 6 months","خلال أول 6 أشهر")),
        (t("Annual strategic plan","الخطة الاستراتيجية السنوية"),N,N,t("Annual, refreshed quarterly","سنوية، تُحدَّث كل ربع")),
        (t("Bank and investor readiness pack","ملف الجاهزية للبنوك والمستثمرين"),N,N,t("Annual","سنوي")),
        (t("Review of your documents (offers, policies, pricing, plans)","مراجعة وثائقك (العروض، السياسات، التسعير، الخطط)"),t("Up to 2 a month","حتى 2 شهريًا"),t("Up to 3 a month","حتى 3 شهريًا"),t("Up to 4 a month","حتى 4 شهريًا")),
        (t("Section 5 — Service level","القسم 5 — مستوى الخدمة"),None,None,None),
        (t("Email response time","سرعة الرد بالبريد"),t("Within 2 business days","خلال يومي عمل"),t("Within 1 business day","خلال يوم عمل"),t("Same business day","في يوم العمل نفسه")),
        (t("Quality review before every deliverable","مراجعة جودة قبل كل تسليم"),Y,Y,Y),
        (t("Statutory deadlines tracked for you","متابعة مواعيد شركتك النظامية"),Y,Y,Y),
        (t("Lead consultant's time (meetings, preparation, reviews)","وقت المستشار المسؤول (لقاءات، إعداد، مراجعات)"),t("60 hours a year","60 ساعة سنويًا"),t("60 hours a year, including the monthly steering meeting (12 hours)","60 ساعة سنويًا، منها لجنة التوجيه الشهرية (12 ساعة)"),t("86 hours a year","86 ساعة سنويًا")),
        (t("Additional hours, at your written request","الساعات الإضافية بطلبك الكتابي"),t("SAR 3,000 an hour, excl. VAT","3,000 ريال للساعة، غير شاملة الضريبة"),t("SAR 3,000 an hour, excl. VAT","3,000 ريال للساعة، غير شاملة الضريبة"),t("SAR 3,000 an hour, excl. VAT","3,000 ريال للساعة، غير شاملة الضريبة"))]
    # قرار سلطان 22/12 «اعتمد» (consult-lead-20261218-exec-tier-rate + devil-20261222-2): سقف وقت المستشار المسؤول 60/86 ساعة سنويًا بدل حد الاستخدام الشهري 14/30؛ الجلسة الأسبوعية بقيادة الفريق؛ الزائد 3,000/ساعة.
    # قرار 18/12 (consult-20261218-price-floors): العضوية 180,000 تأخذ نطاق المميزة السابقة.
    SC=[(a,c,c,d) for a,b,c,d in SC]
    # consult-svc-20261210-site-alignment (9): يبقى عمود «العضوية» فقط، وتُخفى تفاصيل المميزة والتنفيذية (تُحدَّد في عرضها بعد التشخيص).
    SC=[r for r in SC if r[1]!=N]
    SC=[r for i,r in enumerate(SC) if r[1] is not None or (i+1<len(SC) and SC[i+1][1] is not None)]
    scope_rows=''.join((f'<tr><th colspan="2" style="background:var(--soft,#f5f5f7);font-size:13px;letter-spacing:.02em">{a}</th></tr>' if b is None else f'<tr><th style="width:62%">{a}</th><td>{b}</td></tr>') for a,b,c,d in SC)
    DEF=[(t("Value creation plan","خطة خلق القيمة"),t("The year's programme: the 2–3 targets from your assessment, the tracks and initiatives that will move them, owners and dates. It is the basis of the results-linked fee.","برنامج السنة: الأهداف المأخوذة من تقرير التقييم، والمسارات والمبادرات التي ستحققها، والمسؤولون والمواعيد. وهي أساس الجزء المرتبط بالنتائج.")),
         (t("Steering meeting","لجنة التوجيه"),t("A monthly meeting with the owner, chaired by the lead consultant, to review progress against targets, unblock issues and take decisions — minuted.","اجتماع شهري مع المالك يرأسه المستشار المسؤول، لمراجعة التقدم مقابل الأهداف، وحل العوائق، واتخاذ القرارات — بمحضر مكتوب.")),
         (t("KPI dashboard","لوحة مؤشرات الأداء"),t("A one-page view of the indicators agreed with you (sales, margin, collections, cash, operations), with a short reading and recommended actions.","صفحة واحدة بالمؤشرات المتفق عليها معك (المبيعات، الهامش، التحصيل، النقد، التشغيل)، مع قراءة مختصرة وإجراءات مقترحة.")),
         (t("90-day action plan","خطة عمل لتسعين يومًا"),t("The 3–5 priorities for the quarter, each with an owner, a deadline and a measure of success.","3 إلى 5 أولويات للربع، لكل منها مسؤول وموعد ومؤشر نجاح.")),
         (t("Process redesign","إعادة تصميم إجراء"),t("One process (e.g. purchasing, collections, onboarding) rewritten end to end: policy, steps, responsibilities and controls.","إجراء واحد (مثل المشتريات أو التحصيل أو التعيين) يُعاد كتابته كاملًا: السياسة والخطوات والمسؤوليات والضوابط.")),
         (t("Governance framework","إطار الحوكمة"),t("Delegation-of-authority matrix, core policies and committee charters, sized to your company.","مصفوفة الصلاحيات والسياسات الأساسية ولوائح اللجان، بحجم يناسب شركتك.")),
         (t("Board pack","ملف المجلس"),t("Agenda, performance summary, decisions required and supporting papers, prepared before each board or partners' meeting.","جدول الأعمال وملخص الأداء والقرارات المطلوبة والمستندات الداعمة، يُعدّ قبل كل اجتماع مجلس أو شركاء.")),
         (t("Statutory deadlines","المواعيد النظامية"),t("We track your company's deadlines with government bodies and remind you ahead of each one, so you can avoid any penalty.","نتابع مواعيد شركتك لدى الجهات الحكومية ونذكّرك بها قبل وقتها، لتتجنب أي غرامة.")),
         (t("Bank and investor readiness pack","ملف الجاهزية للبنوك والمستثمرين"),t("Company profile, financial summary, plan and key risks, organised the way lenders and investors review them.","ملف الشركة والملخص المالي والخطة وأبرز المخاطر، مرتبة بالطريقة التي تراجعها البنوك والمستثمرون."))]
    scope_defs=''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in DEF)
    cards=''.join(f'''<div class="fee{" feat" if ft else ""}"><div class="sz">{who}</div><h3>{name}</h3><div class="amt">{money(f(PR[k]))}</div><div class="vat">{t("per year · excl. VAT","سنويًا · غير شاملة الضريبة")}{f'<br>{money(f(PR[k]-RISK[k]))} {t("in advance","مقدمًا")} + {money(f(RISK[k]))} {t("on results","مرتبطة بالنتائج")}' if RISK[k] else ''}</div><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul><a class="btn {"btn--ac" if ft else "btn--line"}" href="#join">{t("Request membership","اطلب العضوية")}</a></div>''' for k,name,price,hrs,who,xs,ft,setup in tiers)
    body=f'''<section class="hero phero"><div class="wrap grid">
<div>{core.crumbs([HOME(),SERV(),(None,t("Advisory Membership","العضوية الاستشارية"))])}<p class="eyebrow">{t("Calaverite Advisory Membership","عضوية كالافيريت الاستشارية")}</p>
<h1 class="cine-letters">{t("A senior adviser in your business, every month.","مستشار تنفيذي في منشأتك، كل شهر.")}</h1>
<p class="lead" style="margin-top:18px">{t("The judgement of an in-house strategy and operations lead, without the cost of a full-time hire. One consultant who knows your business, a monthly rhythm, and decisions you can act on.","خبرة مدير استراتيجية وعمليات داخلي، دون تكلفة التوظيف بدوام كامل. مستشار واحد يعرف منشأتك، وإيقاع شهري منتظم، وقرارات قابلة للتنفيذ.")}</p>
<div class="btn-row"><a class="btn btn--ac" href="#join">{t("Request membership","اطلب العضوية")}</a><a class="btn btn--line" href="#pricing">{t("Prices","الأسعار")}</a></div>
<ul class="facts"><li>{t("From","من")} {money("180,000")} {t("a year, excl. VAT","سنويًا، غير شاملة الضريبة")}</li><li>{t("Part of the fee is linked to results, by membership level","جزء من الأتعاب مرتبط بالنتائج حسب مستوى العضوية")}</li><li>{t("Starts after the Diagnostic & Assessment","تبدأ بعد التشخيص والتقييم")}</li></ul></div>
<div class="memo"><span class="pill">{t("Illustrative example — fictional business","مثال توضيحي لمنشأة افتراضية")}</span>
<div class="memo-head"><b>{t("Monthly membership report","تقرير العضوية الشهري")}</b><span>{t("Month 3","الشهر الثالث")}</span></div>
<h4>{t("Achieved","ما أُنجز")}</h4><p>{t("Authority matrix approved; weekly sales review in place; collection cycle cut from 74 to 51 days.","اعتماد مصفوفة الصلاحيات، وتفعيل مراجعة المبيعات الأسبوعية، وتقليص دورة التحصيل من 74 إلى 51 يومًا.")}</p>
<div class="box"><h4 style="margin-top:0">{t("Decision this month","قرار هذا الشهر")}</h4><p>{t("Open the second branch in Q3, conditional on gross margin holding above 32% for two months.","افتتاح الفرع الثاني في الربع الثالث، بشرط ثبات هامش الربح الإجمالي فوق 32٪ لشهرين.")}</p></div>
<h4>{t("Next 30 days","الثلاثون يومًا القادمة")}</h4><ol><li>{t("Branch business case and break-even.","دراسة الفرع ونقطة التعادل.")}</li><li>{t("Job descriptions for the two new roles.","الأوصاف الوظيفية للوظيفتين الجديدتين.")}</li><li>{t("Supplier terms renegotiation.","إعادة التفاوض على شروط الموردين.")}</li></ol>
<div class="memo-foot">{t("Figures are illustrative.","الأرقام توضيحية.")}</div></div>
</div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Who it is for","لمن العضوية")}</p><h2>{t("For owners who carry the business themselves.","للمالك الذي يحمل منشأته بنفسه.")}</h2><p class="sub">{t("Businesses run by their owners, and family businesses, that do not have a strategy or operations lead of their own.","المنشآت التي يديرها مالكوها والشركات العائلية، التي ليس لديها مدير استراتيجية أو عمليات.")}</p></div>
<div class="grid4">{"".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in common)}</div></div></section>
<section class="band soft" id="levels"><div class="wrap"><div class="head"><p class="eyebrow">{t("Membership levels","مستويات العضوية")}</p><h2>{t("Two levels. One standard of advice.","مستويان، ومعيار واحد للمشورة.")}</h2><p class="sub">{t("Each level is defined by its scope, meeting rhythm and response time.","كل مستوى يُحدَّد بنطاقه وإيقاع لقاءاته وسرعة الرد.")}</p></div>
<div class="fees grid2">{cards}</div></div></section>
<section class="band" id="scope"><div class="wrap"><div class="head"><p class="eyebrow">{t("Scope of work","نطاق العمل")}</p><h2>{t("Exactly what each level includes.","ما يشمله كل مستوى بالتفصيل.")}</h2><p class="sub">{t("Every deliverable, how often, and how fast we respond.","كل مخرج، وكم مرة يُقدَّم، وسرعة الرد.")}</p></div>
<div class="tblwrap"><table class="tbl"><thead><tr><th>{t("Deliverable","المخرج")}</th><th>{t("Member","العضوية")}</th></tr></thead><tbody>{scope_rows}</tbody></table></div>
<p class="note" style="margin:16px 0 0;font-size:14px">{t("Executive benefits are set out in its proposal, after the Diagnostic & Assessment. Not included at any level: legal representation, statutory accounting and audit, tax advice, business valuation, securities or financing advice, hands-on execution in place of your staff, and software purchases.","تُحدَّد مزايا التنفيذية في عرضها بعد التشخيص والتقييم. ولا يشمل أي مستوى: التمثيل القانوني، والمحاسبة والمراجعة النظامية، والاستشارات الضريبية، وتقييم المنشآت، ومشورة الأوراق المالية والتمويل، والتنفيذ الفعلي بدل فريقك، وشراء الأنظمة.")}</p>
<div class="grid2" style="margin-top:26px">{scope_defs}</div></div></section>
<section class="band" id="pricing"><div class="wrap"><div class="head"><p class="eyebrow">{t("Pricing","الأسعار")}</p><h2>{t("Part of our fee depends on your results.","جزء من أتعابنا مرتبط بنتائجك.")}</h2><p class="sub">{t("An annual fee: most of it paid in advance, and the rest paid at year-end only according to the results achieved.","رسوم سنوية: معظمها يُدفع مقدمًا، والباقي يُدفع آخر السنة حسب النتائج المحققة فقط.")}</p></div>
<div class="tblwrap"><table class="tbl"><thead><tr><th></th><th>{t("Paid in advance","يُدفع مقدمًا")}</th><th>{t("Linked to results (year-end)","مرتبط بالنتائج (آخر السنة)")}</th><th>{t("Annual total","الإجمالي السنوي")}</th></tr></thead><tbody>{"".join(f"<tr><th>{name}</th><td>{money(f(PR[k]-RISK[k])) if RISK[k] else '—'}</td><td>{(t('up to','حتى')+' '+money(f(RISK[k]))) if RISK[k] else '—'}</td><td><b style='font-size:18px'>{money(f(PR[k]))}</b></td></tr>" for k,name,price,hrs,who,xs,ft,setup in tiers)}</tbody></table></div>
<p class="note" style="margin:16px 0 0;font-size:14px">{t("Amounts exclude 15% VAT. There are no other fees.","المبالغ غير شاملة ضريبة القيمة المضافة 15٪، ولا توجد أي رسوم أخرى.")}</p>
<div class="grid2" style="margin-top:26px">
<div class="card"><div class="k">{t("How results are measured","كيف تُقاس النتائج")}</div><ul><li>{t("In the first month we agree 2–3 measurable indicators with you (e.g. margin, collection cycle, costs), each with a baseline and a target you sign off.","نتفق معك في الشهر الأول على مؤشرين أو ثلاثة قابلة للقياس (مثل الهامش، ودورة التحصيل، والتكاليف)، لكل مؤشر خط أساس وهدف توقّع عليه.")}</li><li>{t("At year-end, they are measured from your financial statements.","آخر السنة تُقاس من قوائمك المالية.")}</li><li>{t("The results-linked fee is due in proportion to what was achieved, from 50% of target upwards, and never above 100%.","يُستحق الجزء المرتبط بالنتائج بنسبة ما تحقق، ابتداءً من 50٪ من الهدف، ولا يتجاوز 100٪.")}</li></ul></div>
<div class="card"><div class="k">{t("Fair to both sides","عادل للطرفين")}</div><ul><li>{t("Results are a shared responsibility: if you do not carry out an action you committed to in the indicators sheet, after written notice in two consecutive steering-committee minutes, the indicator linked to that action counts as fully achieved.","النتيجة مسؤولية مشتركة: إذا لم تنفّذ إجراءً التزمت به في ورقة المؤشرات، بعد تنبيهك كتابةً في محضرين متتاليين للجنة التوجيه، عُدَّ المؤشر المرتبط بذلك الإجراء متحققًا بالكامل.")}</li><li>{t("If your business changes materially, the indicators are adjusted by mutual agreement.","إذا تغيّر نشاطك بشكل جوهري، تُعدَّل المؤشرات باتفاق الطرفين.")}</li></ul></div>
</div></div></section>
<section class="band soft"><div class="wrap faq"><div class="head"><p class="eyebrow">{t("FAQ","الأسئلة الشائعة")}</p><h2>{t("Before you join","قبل الانضمام")}</h2></div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}
<p class="note" style="margin-top:22px;font-size:13px">{t("Membership is management advice only. It is not legal, accounting or tax advice, nor a recommendation to invest in securities.","العضوية استشارات إدارية فقط، وليست استشارة قانونية أو محاسبية أو ضريبية، ولا توصية بالاستثمار في الأوراق المالية.")}</p>{license_boundary("margin-top:10px;font-size:13px")}</div></section>
<section class="band dark" id="join"><div class="wrap split"><div><p class="eyebrow" style="color:rgba(255,255,255,.7)">{t("Request membership","اطلب العضوية")}</p><h2>{t("Start with a conversation about your business.","ابدأ بحديث عن منشأتك.")}</h2><p class="sub">{t("Tell us about your business; we will recommend the level that fits, and send the membership proposal by email.","حدّثنا عن منشأتك، ونقترح عليك المستوى المناسب، ويصلك عرض العضوية عبر البريد الإلكتروني.")}</p></div>{contact_form(2)}</div></section>'''
    page(SITE,'membership.html',t('Advisory Membership — Calaverite Consulting','عضوية كالافيريت الاستشارية — كالافيريت للاستشارات'),t('A senior adviser in your business all year. Annual membership from 180,000 SAR excl. VAT, with part of the fee linked to results by membership level.','مستشار تنفيذي في منشأتك طوال السنة. عضوية سنوية من 180,000 ريال غير شاملة الضريبة، وجزء من الأتعاب مرتبط بالنتائج حسب مستوى العضوية.'),'services.html',body,nav())

def prep_section():
    # «جهّز جلستك» (site-20261208-sultan-urgent 1هـ، المرحلة أ من الابتكار): خمسة أسئلة تُرفق إجاباتها بطلب الجلسة، بلا نتيجة مجانية.
    # تحل محل «قيّم جاهزية منشأتك» (مؤشر وباقة استرشادية). الأسئلة هي أسئلة نموذج الحجز نفسها (booking_questions).
    qs="".join(f'<li><label for="pq{i}">{q}</label><textarea id="pq{i}" name="q{i}" rows="2" data-q="{q}"></textarea></li>' for i,q in enumerate(booking_questions(),1))
    return f'''<section class="band" id="prep"><div class="wrap"><div class="head"><p class="eyebrow">{t("Before your first session","قبل جلستك الأولى")}</p><h2>{t("Prepare your session","جهّز جلستك")}</h2><p class="sub">{t("Five questions whose answers are attached to your first-session request. There is no score or result here; the reading happens in the session.","خمسة أسئلة تُرفق إجاباتها بطلب الجلسة الأولى. لا نتيجة ولا تقييم هنا؛ القراءة تتم في الجلسة.")}</p></div>
<form class="prep" id="prepf" action="{core.clean('index.html#book')}" data-mail="{MAIL}" data-subject="{t("Session preparation answers","إجابات تحضير الجلسة")}" novalidate><ol>{qs}</ol><p class="perr" role="alert" hidden>{t("Answer at least one question.","أجب عن سؤال واحد على الأقل.")}</p>
<div class="ctas"><button class="btn btn--ac" type="submit">{t("Attach to my session request","أرفقها بطلب الجلسة")}</button></div>{reassure()}<p class="fine">{t("Your answers stay in this browser until you send them with your request.","تبقى إجاباتك في متصفحك حتى ترسلها مع طلبك.")}</p></form></div></section>'''
def expertise():
    body=f'''{phero([HOME(),(None,t("Expertise","مجالات الخبرة"))],t("Expertise","مجالات الخبرة"),t("Seven areas of management expertise.","سبعة مجالات في الاستشارات الإدارية."),t("Each area is covered by all our services — from a single session to the full membership programme. Below are examples of the questions we help clients resolve.","تغطي خدماتنا كلها هذه المجالات، من الجلسة الواحدة إلى برنامج العضوية. وفيما يلي أمثلة للأسئلة التي نساعد عملاءنا في حسمها."))}
<section class="band" style="padding-top:10px"><div class="wrap">{"".join(f'<div class="svc"><div><div class="n">{i:02d}</div><h3>{a}</h3><p>{b}</p></div><div><div class="lbl">{t("Typical questions","أسئلة نموذجية")}</div><ul>{"".join(f"<li>{q}</li>" for q in qs)}</ul></div></div>' for i,(a,b,qs) in enumerate(AREAS(),1))}</div></section>
{cta_band(t("Have a question in one of these areas?","لديك سؤال في أحد هذه المجالات؟"))}'''
    page(SITE,'expertise.html',t('Expertise — Calaverite Consulting','مجالات الخبرة — كالافيريت للاستشارات'),t('Strategy, formation, operations, governance, risk, feasibility, and talent management.','الاستراتيجية، والتأسيس، والتشغيل، والحوكمة، والمخاطر، والجدوى، وإدارة المواهب.'),'expertise.html',body,nav())

def approach():
    st=[(t("Diagnose","التشخيص"),t("We gather the data and listen to the owner and management to find the root issue, not the symptom.","نجمع البيانات ونستمع للمالك والإدارة لنصل إلى أصل المشكلة لا أعراضها.")),(t("Assess","التقييم"),t("We score the business across six dimensions and size each gap in riyals.","نقيّم المنشأة في ستة محاور ونقدّر كل فجوة بالريال.")),(t("Plan","التخطيط"),t("We agree measurable targets, initiatives, owners and dates.","نتفق على أهداف قابلة للقياس ومبادرات ومسؤولين ومواعيد.")),(t("Develop","التطوير"),t("We work alongside your team to deliver the initiatives, with monthly steering.","نعمل مع فريقك على تنفيذ المبادرات، بلجنة توجيه شهرية.")),(t("Measure","القياس"),t("We measure results against the baseline — and part of our fee depends on them.","نقيس النتائج مقابل خط الأساس، وجزء من أتعابنا مرتبط بها."))]
    pr=[(t("Independence","الاستقلالية"),t("Our advice is objective; we have no commission from any supplier we may recommend.","مشورتنا موضوعية، ولا نتقاضى عمولة من أي مورد قد نوصي به.")),(t("Confidentiality","السرية"),t("Client information is used solely to deliver the engagement.","تُستخدم معلومات العميل لتقديم الخدمة فقط.")),(t("Clarity of scope","وضوح النطاق"),t("Scope, deliverables and fees are agreed in writing before work begins.","يُتفق كتابيًا على النطاق والمخرجات والأتعاب قبل بدء العمل.")),(t("Professional boundaries","حدود الاختصاص"),t("We provide management advice only, and refer legal or accounting matters to the appropriate specialists.","نقدم الاستشارات الإدارية فقط، ونوجّه المسائل القانونية والمحاسبية إلى المختصين.")),(t("Written accountability","المساءلة المكتوبة"),t("Every recommendation is documented, so it can be reviewed and measured.","كل توصية موثقة كتابيًا لتكون قابلة للمراجعة والقياس.")),(t("Compliance","الامتثال"),t("We operate in line with the regulations of the Kingdom, including personal data protection.","نعمل وفق أنظمة المملكة، بما فيها نظام حماية البيانات الشخصية."))]
    body=f'''{phero([HOME(),(None,t("Our approach","منهجيتنا"))],t("Our approach","منهجيتنا"),t("A consistent method behind every recommendation.","منهجية ثابتة خلف كل توصية."),t("Start with a session, diagnose, then develop — and measure the results.","نبدأ بجلسة، نشخّص، ثم نطوّر، ونقيس النتائج."))}
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Method","المنهجية")}</p><h2>{t("Five steps from diagnosis to results.","خمس خطوات من التشخيص إلى النتائج.")}</h2></div>
<div class="steps">{"".join(f'<div class="step"><div class="n">0{i}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(st,1))}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Professional standards","المعايير المهنية")}</p><h2>{t("The principles we work by.","المبادئ التي نعمل بها.")}</h2></div>
<div class="grid3">{"".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in pr)}</div></div></section>
{cta_band()}'''
    page(SITE,'approach.html',t('Our approach — Calaverite Consulting','منهجيتنا — كالافيريت للاستشارات'),t('Our consulting method and professional standards.','منهجيتنا الاستشارية ومعاييرنا المهنية.'),'approach.html',body,nav())

def about():
    who=[(t("Medium-sized businesses","المنشآت المتوسطة"),t("Organising operations and preparing for growth. (50–249 employees or revenue of SAR 40–200m)","تنظّم عملياتها وتستعد للنمو. (50–249 موظفًا أو إيراد 40–200 مليون ريال)")),(t("Family businesses","الشركات العائلية"),t("Building governance, management systems and continuity.","تبني الحوكمة وأنظمة الإدارة والاستمرارية.")),(t("Large and multi-activity companies","الشركات الكبيرة ومتعددة الأنشطة"),t("Keeping control across activities and deciding on one set of numbers.","تُحكم الرقابة على أنشطتها وتقرر بأرقام موحّدة."))]
    body=f'''{phero([HOME(),(None,t("About us","من نحن"))],t("About us","من نحن"),t("Management consulting measured by results.","استشارات إدارية تُقاس بالنتائج."),t("Calaverite Consulting is the advisory arm of Calaverite Holding, based in Riyadh.","كالافيريت للاستشارات الإدارية هي الذراع الاستشارية لكالافيريت القابضة، ومقرها الرياض."))}
<section class="band"><div class="wrap grid2">
<div><p class="eyebrow">{t("Mission","رسالتنا")}</p><h2>{t("Better decisions, better-run businesses.","قرارات أفضل، ومنشآت تُدار بشكل أفضل.")}</h2></div>
<div><p class="sub" style="margin-top:0">{t("We help business owners and growing companies diagnose where they stand, make better decisions and achieve measurable results.","نساعد أصحاب المنشآت والشركات النامية على معرفة أين تقف، واتخاذ قرارات أفضل، وتحقيق نتائج قابلة للقياس.")}</p><p class="sub">{t("Every engagement has a written scope, written deliverables and published fees, under the governance of Calaverite Holding.","لكل تكليف نطاق مكتوب ومخرجات مكتوبة وأتعاب معلنة، ضمن إطار حوكمة كالافيريت القابضة.")}</p></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><p class="eyebrow">{t("Who we serve","من نخدم")}</p><h2>{t("Our clients.","عملاؤنا.")}</h2></div>
<div class="grid4">{"".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in who)}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><p class="eyebrow">{t("Values","قيمنا")}</p><h2>{t("What guides our work.","ما يوجّه عملنا.")}</h2></div>
<div class="pillars"><div><div class="n">01</div><h3>{t("Integrity","النزاهة")}</h3><p>{t("We say what we believe is right, even when it is not what the client hopes to hear.","نقول ما نراه صوابًا، حتى إن لم يكن ما يتوقعه العميل.")}</p></div><div><div class="n">02</div><h3>{t("Discipline","الانضباط")}</h3><p>{t("Clear scope, clear timelines, written outputs.","نطاق واضح، وجداول زمنية واضحة، ومخرجات مكتوبة.")}</p></div><div><div class="n">03</div><h3>{t("Partnership","الشراكة")}</h3><p>{t("We measure our work by the client's results.","نقيس عملنا بنتائج العميل.")}</p></div></div></div></section>
{cta_band()}'''
    page(SITE,'about.html',t('About us — Calaverite Consulting','من نحن — كالافيريت للاستشارات'),t('Calaverite Consulting, the advisory arm of Calaverite Holding.','كالافيريت للاستشارات الإدارية، الذراع الاستشارية لكالافيريت القابضة.'),'about.html',body,nav())

def contact():
    body=f'''{phero([HOME(),(None,t("Contact","تواصل"))],t("Contact","تواصل"),t("Let us discuss your requirement.","لنناقش احتياجك."),t("Submit your request and our proposal, including fees and payment details, will follow by email.","أرسل طلبك، ويصلك عرضنا متضمنًا الأتعاب وبيانات الدفع عبر البريد الإلكتروني."))}
<section class="band" style="padding-top:10px"><div class="wrap split">
<div class="kv"><div><span>{t("Email","البريد الإلكتروني")}</span><b>{mail_visible()}</b></div>
<div><span>{t("Session hours","مواعيد الجلسات")}</span><b>{t("Sunday to Thursday, 2–4 pm (Riyadh time)","الأحد إلى الخميس، 2–4 مساءً بتوقيت الرياض")}</b></div>
<div><span>{t("Response time","مدة الرد")}</span><b>{t("Within one business day","خلال يوم عمل واحد")}</b></div>
<div><span>{t("Office","المكتب")}</span><b>{t("Othman bin Affan Rd, Al Narjis, Riyadh 13324","طريق عثمان بن عفان، حي النرجس، الرياض 13324")}</b></div>
<div><span>{t("First Advisory Session","الجلسة الاستشارية الأولى")}</span><b><a href="advisory.html#book" style="text-decoration:none">{t("Request your first session","اطلب الجلسة الأولى")} ›</a></b></div></div>
{booking_form()}</div></section>'''
    page(SITE,'contact.html',t('Contact — Calaverite Consulting','تواصل — كالافيريت للاستشارات'),t('Contact Calaverite Consulting.','تواصل مع كالافيريت للاستشارات الإدارية.'),'contact.html',body,nav())

def legal(fname,title_ar,title_en,src):
    note='' if core.L=='ar' else '<p class="legal-note" dir="ltr" lang="en">The Arabic text below is the governing version.</p>'
    if core.L=='en' and fname=='terms.html':
        note+=f'<p class="legal-note" dir="ltr" lang="en"><b>4.4 Service boundary.</b> {LICENSE_BOUNDARY_EN}</p>'
    body=f'''{phero([HOME(),(None,t(title_en,title_ar))],t("Legal","قانوني"),t(title_en,title_ar))}
<section class="band" style="padding-top:0"><div class="wrap legal" lang="ar" dir="rtl">{note}{md(open(os.path.join(core.SRC,src),encoding='utf-8').read())}</div></section>'''
    page(SITE,fname,t(title_en,title_ar)+' — '+t('Calaverite Consulting','كالافيريت للاستشارات'),t(title_en,title_ar),None,body,nav())

# ===== «دليل صاحب المنشأة» — مقالات عربية فقط (mkt-20261209-owner-guide-1، اعتماد سلطان 2026-12-10) =====
# المتن يُقرأ حرفيًا من src/insights/<id>_ar.txt (نسخة details المعتمدة) ولا يُعدّل هنا؛ التعديلات الأربعة للجنة في الحقول فقط.
# القسم: /insights/owner-guide — المقال: /insights/<slug>. رابط القسم في القائمة والتذييل (عبر nav()) للنسخة العربية فقط؛ لا عنصر في الإنجليزية لأن الدليل عربي (approvals/webdev-20261215-guide-nav-link، اعتماد سلطان 2026-12-15).
GUIDE_FNAME='insights/owner-guide.html'
GUIDE=[dict(id='owner-guide-1',slug='liquidity-before-financing',date='2026-12-10',
  seo_title='كيف تفحص السيولة قبل طلب التمويل؟ ثلاثة فحوص في أسبوع',
  meta='ثلاثة فحوص يطبقها صاحب المنشأة في أسبوع — عمر المستحقات، المخزون الراكد، فرق أيام الدفع — قبل أن يطلب تمويلًا.',
  cta_href='https://consulting.calaverite.sa/advisory?utm_source=insights&utm_medium=article&utm_campaign=owner_guide_1',
  og='img/og-owner-guide-1.png')]
ARTICLE_CSS='''<style>.guide-art{max-width:720px;margin:0 auto}.guide-art .sec{font-size:15px;color:var(--muted);margin:0 0 var(--s2)}.guide-art .sec a{color:var(--ac);font-weight:600;text-decoration:none}
.guide-art h1{font-size:clamp(30px,6vw,46px);line-height:1.3;margin:0 0 var(--s4)}.guide-art h2{font-size:22px;line-height:1.5;margin:var(--s5) 0 var(--s2)}
.guide-art p{color:var(--ink2);margin:0 0 var(--s3)}.guide-art .url a{color:var(--ac);font-weight:600;word-break:break-all}.guide-art hr{border:0;border-top:1px solid var(--line);margin:var(--s5) 0 var(--s3)}
.guide-art .disc{font-size:14px;color:var(--muted)}.guide-art .foot-note{border-top:1px solid var(--line);margin-top:var(--s5);padding-top:var(--s3)}.guide-art .dash{margin:0}.guide-art .crumbs{margin-bottom:var(--s3)}</style>'''
def _esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
def guide_href(a): return '/insights/'+a['slug']
def article_body(a,txt):
    """يحوّل النص المعتمد إلى HTML دون تغيير أي كلمة: سطر القسم، العنوان، الفقرات، العناوين الفرعية، رابط الدعوة، التنويه."""
    blocks=[b.split('\n') for b in txt.strip().split('\n\n')]
    sec_line=blocks[0][0]; title=blocks[1][0]
    sec_name,_,rest=sec_line.partition(' | ')
    out=[f'<nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><i>/</i><a href="/insights/owner-guide">{_esc(sec_name)}</a></nav>',
         f'<p class="sec"><a href="/insights/owner-guide">{_esc(sec_name)}</a> | {_esc(rest)}</p>',f'<h1>{_esc(title)}</h1>']
    for b in blocks[2:]:
        if b[0]=='—':
            out.append('<div class="foot-note"><p class="disc dash">—</p>'+''.join(f'<p class="disc">{_esc(x)}</p>' for x in b[1:])+'</div>'); continue
        if b[-1].startswith('consulting.calaverite.sa/'):
            out+= [f'<p>{_esc(x)}</p>' for x in b[:-1]]+[f'<p class="url" dir="ltr" style="text-align:right"><a href="{_esc(a["cta_href"])}" data-src="owner_guide_1">{_esc(b[-1])}</a></p>']; continue
        if len(b)>1: out.append(f'<h2>{_esc(b[0])}</h2>'); b=b[1:]
        out+= [f'<p>{_esc(x)}</p>' for x in b]
    return title,sec_name,'\n'.join(out)
def owner_guide():
    if core.L!='ar': return
    items=[]
    for a in GUIDE:
        txt=open(os.path.join(core.SRC,'insights',a['id']+'_ar.txt'),encoding='utf-8').read()
        title,sec_name,html=article_body(a,txt)
        url=SITE['url']+'insights/'+a['slug']
        ld={"@context":"https://schema.org","@type":"Article","headline":title,"alternativeHeadline":a['seo_title'],"description":a['meta'],"inLanguage":"ar","datePublished":a['date'],"dateModified":a['date'],
            "image":SITE['url']+a['og'],"mainEntityOfPage":url,"isPartOf":{"@type":"CollectionPage","name":sec_name,"url":SITE['url']+'insights/owner-guide'},
            "author":{"@type":"Organization","name":"كالافيريت للاستشارات الإدارية","url":SITE['url']},
            "publisher":{"@type":"Organization","name":"Calaverite Consulting","url":SITE['url'],"logo":{"@type":"ImageObject","url":SITE['url']+'img/icon.png'}}}
        body=f'<section class="band"><div class="wrap"><article class="guide-art">{html}</article></div></section>'
        page(SITE,'insights/'+a['slug']+'.html',_esc(a['seo_title']),_esc(a['meta']),None,body,nav(),extra_head=ARTICLE_CSS+_ld(ld),
             og_image=a['og'],og_alt=_esc(title),og_type='article',ar_only=True)
        items.append((a,title))
    cards=''.join(f'<article class="card"><div class="k">{a["date"]}</div><h3><a href="{guide_href(a)}" style="color:inherit;text-decoration:none">{_esc(ti)}</a></h3><p>{_esc(a["meta"])}</p><a class="more" href="{guide_href(a)}">اقرأ المقال {go()}</a></article>' for a,ti in items)
    body=f'''{phero([(core.clean('index.html'),'الرئيسية'),(None,'دليل صاحب المنشأة')],'كالافيريت للاستشارات الإدارية','دليل صاحب المنشأة',lead='مقالات عملية قصيرة لصاحب المنشأة.')}
<section class="band" style="padding-top:0"><div class="wrap"><div class="grid3">{cards}</div></div></section>'''
    page(SITE,GUIDE_FNAME,'دليل صاحب المنشأة — كالافيريت للاستشارات','مقالات عملية قصيرة لصاحب المنشأة من كالافيريت للاستشارات الإدارية.',None,body,nav(),ar_only=True)
def guide_finish():
    """صورة المشاركة + روابط الدليل العربية في sitemap (بعد finish2 حتى لا تُضاف نسخ إنجليزية غير موجودة)."""
    root=os.path.join(core.OUT,'consulting')
    for a in GUIDE: shutil.copy(os.path.join(core.SRC,a['og']),os.path.join(root,a['og']))
    sm=os.path.join(root,'sitemap.xml'); x=open(sm,encoding='utf-8').read()
    add=''.join(f'<url><loc>{SITE["url"]}{u}</loc></url>' for u in ['insights/owner-guide']+['insights/'+a['slug'] for a in GUIDE])
    open(sm,'w',encoding='utf-8').write(x.replace('</urlset>',add+'</urlset>'))

PAGES=['index.html','services.html','advisory.html','diagnostic.html','membership.html','expertise.html','approach.html','about.html','contact.html','terms.html','privacy.html']
def build():
    for lang in ('ar','en'):
        core.L=lang
        SITE['legal_links']=[('terms.html',t('Terms','الشروط والأحكام')),('privacy.html',t('Privacy','الخصوصية'))]
        index();services();advisory();diagnostic();membership();expertise();approach();about();contact()
        legal('terms.html','الشروط والأحكام','Terms and Conditions','terms_ar.txt')
        legal('privacy.html','إشعار الخصوصية','Privacy Notice','privacy_ar.txt')
        owner_guide()
    ds.finish2(SITE,PAGES)
    # quiz.js لم يعد يُنشر: لا تحمّله أي صفحة منذ «جهّز جلستك»، وكان يحمل أسعار التحوّل الملغاة 16,000/24,000/55,000 (approvals/consult-20261215-repricing).
    guide_finish()
if __name__=='__main__': build()
