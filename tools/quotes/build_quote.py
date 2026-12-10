"""Standard quotation for the First Advisory Session (approved 7 Dec 2026, all clients).

Usage: python3 tools/quotes/build_quote.py client.json [out_dir]
  client.json: ref, email, company{ar,en}, contact{ar,en}, date{ar,en}, need{ar,en}
  optional issued: YYYY-MM-DD (default: today in Riyadh time). Valid until = issued + 14 days.
  BANK_LETTER=/path/bank_letter.pdf is required: the official bank letter becomes page 2.
Rules: every quote carries the client's name and details; a VAT invoice is sent after the transfer arrives.
"""
import os, re, subprocess, datetime
from zoneinfo import ZoneInfo
from pypdf import PdfReader, PdfWriter
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts')
SRC = os.path.join(HERE, '..', '..', 'src')
import sys
Q = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.getcwd())  # output folder (absolute: file:// URLs need it)
OLD = os.environ.get('BANK_LETTER', '')  # official bank letter PDF; never committed (public repo)
if not os.path.isfile(OLD):
    sys.exit('check failed: set BANK_LETTER to the official bank letter PDF; the quote refers to it on the next page, so none is issued without it')
OLD = os.path.abspath(OLD)
os.makedirs(Q, exist_ok=True)

logo = open(os.path.join(SRC, 'logo.svg')).read()
logo = re.sub(r'<svg ', '<svg class="logo" ', logo, count=1)
RIYAL = open(os.path.join(SRC, 'riyal_path.txt')).read().strip()
# Unified profile (templates/brand_profile_master) — copied character for character; do not edit here.
NAP = dict(
 name_ar='كالافيريت للاستشارات الإدارية', name_en='Calaverite Consulting',
 line_ar='أحد قطاعات كالافيريت القابضة', line_en='A division of Calaverite Holding',
 legal_ar='شركة كالافيريت القابضة', legal_en='Calaverite Holding Company',
 addr_ar='كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324، المملكة العربية السعودية',
 addr_en='COLABS Narjis, Othman Bin Affan Road, Al Narjis, Riyadh 13324, Saudi Arabia',
 cr='7050541080', vat='313093608700003')
VALID_DAYS = 14
MONTHS_AR = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']
fmt_date = lambda d, L: f'{d.day} {MONTHS_AR[d.month-1]} {d.year}' if L == 'ar' else f'{d.day} {d.strftime("%B")} {d.year}'

sar = f'<svg class="sar" viewBox="0 -960 916 1024"><path transform="scale(1,-1)" d="{RIYAL}"/></svg>'

T = {
 'ar': dict(dir='rtl', lang='ar', doc='عرض سعر', ref='المرجع: {REF}', issued='التاريخ: {D}', valid='صالح حتى: {D}',
   sub='شركة قابضة',
   title='الجلسة الاستشارية الأولى',
   lead='جلسة مركّزة مدتها ساعة مع مستشار من كالافيريت للاستشارات الإدارية، في موضوع واحد تختارونه: قضية تشغلكم أو قرار أمامكم.',
   pf='مقدّم إلى:', pd='الموعد المقترح:',
   th=['الخدمة','الأتعاب (شاملة الضريبة)','قبل الضريبة','الضريبة 15%','المدة'],
   row=['الجلسة الاستشارية الأولى','1,500','1,304.35','195.65','60 دقيقة'],
   rowsub='جلسة واحدة عن بُعد',
   note='لا رسوم إضافية. تُصدر شركة كالافيريت القابضة فاتورة ضريبية إلكترونية وتُرسل لكم فور وصول التحويل. صلاحية العرض 14 يومًا من تاريخ إصداره.',
   val_h='ماذا تحصلون عليه من الجلسة',
   val_for='موضوع جلستكم كما فهمناه من رسالتكم:',
   val=[('رأي مستشار في موضوع واحد','تحددون في الاستبيان المسبق القضية أو القرار الأهم لكم الآن، وتتركز الجلسة عليه وحده.'),
        ('توصية مبدئية وأسبابها','قراءة أولية مبنية على ما تشاركونه في الجلسة، قبل أن تلتزموا بقرار أو تكلفة.'),
        ('2–3 خطوات تبدؤون بها','خطوات عملية واضحة في الموضوع نفسه، تطبقونها بأنفسكم سواء تعاقدتم معنا بعدها أم لا.'),
        ('الخطوة التالية بوضوح','نقترح الخدمة المناسبة إن كان الموضوع يحتاج عملًا أعمق، أو نوضح لكم أنكم لا تحتاجوننا الآن.')],
   ex_h='ما لا تشمله الجلسة',
   ex=['مراجعة القوائم المالية أو البيانات أو المستندات.',
       'تشخيص شامل للمنشأة أو تقرير مفصل — وهذه خدمة «التشخيص والتقييم».',
       'خطة تنفيذ أو متابعة مستمرة بعد الجلسة (عدا سؤال المتابعة المكتوب) — وهذه ضمن «العضوية الاستشارية».'],
   roi='العائد: رأي مستقل وسريع قبل قرار مهم، وخطوات واضحة، ومعرفة إن كانت منشأتكم تحتاج عملًا أعمق — بتكلفة ساعة واحدة.',
   inc_h='تشمل الجلسة',
   inc=['استبيان مسبق من 5 أسئلة تحددون فيه موضوع الجلسة.',
        'جلسة واحدة مدتها 60 دقيقة عن بُعد عبر رابط اجتماع خاص.',
        'مذكرة من صفحة واحدة خلال 24 ساعة: ملخص ما نوقش، التوصية المبدئية، الخطوات، والخدمة المقترحة إن لزم.',
        'سؤال متابعة مكتوب واحد خلال 7 أيام من الجلسة، نجيب عنه كتابيًا.',
        'سرية تامة لكل ما يُناقش.'],
   bk_h='طريقة الحجز',
   bk=['اختاروا موعدين مناسبين (الأحد–الخميس، 2:00–4:00 مساءً).',
       'حوّلوا الأتعاب إلى حساب الشركة الموضح في خطاب البنك المرفق.',
       'أرسلوا إيصال التحويل إلى consulting@calaverite.sa مع اسم المنشأة الرسمي ورقمها الضريبي (إن وجد).',
       'عند وصول المبلغ نرسل لكم الفاتورة الضريبية وتأكيد الموعد ورابط الاجتماع.'],
   cr_h='تُخصم من أول خدمة',
   cr='تُخصم قيمة الجلسة كاملةً (1,500 ريال) من أول خدمة تتعاقدون عليها معنا خلال 14 يومًا من الجلسة، سواء التشخيص والتقييم أو العضوية.',
   pay_h='السداد بالتحويل البنكي إلى شركة كالافيريت القابضة — بنك الجزيرة',
   pay='رقم الحساب والآيبان في خطاب البنك الرسمي في الصفحة التالية. لا نطلب بيانات البطاقات أبدًا، ولا نقبل التحويل إلى أي حساب آخر.',
   cn_h='سياسة الإلغاء',
   cn=['قبل الموعد بأكثر من 48 ساعة: استرداد كامل خلال 5 أيام عمل، أو تغيير الموعد مجانًا.',
       'بين 24 و48 ساعة: تغيير الموعد مجانًا دون استرداد.',
       'أقل من 24 ساعة: تغيير الموعد مرة واحدة دون استرداد.'],
   terms='يخضع هذا العرض للشروط والأحكام المنشورة في calaverite.sa/terms',
   f1=f"{NAP['name_ar']}، {NAP['line_ar']} · عرض سعر — ليس فاتورة ضريبية · السجل الموحد {NAP['cr']} · الرقم الضريبي {NAP['vat']}",
   f2=f"{NAP['addr_ar']} · calaverite.sa"),
 'en': dict(dir='ltr', lang='en', doc='Quotation', ref='Ref: {REF}', issued='Issued: {D}', valid='Valid until: {D}',
   sub='HOLDING COMPANY',
   title='First Advisory Session',
   lead='A focused one-hour session with a Calaverite Consulting consultant on one topic: an issue on your mind or a decision you face.',
   pf='Prepared for:', pd='Proposed session date:',
   th=['Service','Fee (incl. VAT)','Before VAT','VAT 15%','Duration'],
   row=['First Advisory Session','1,500','1,304.35','195.65','60 minutes'],
   rowsub='One remote session',
   note='No additional fees. Calaverite Holding Company issues an e-VAT invoice and sends it to you as soon as the transfer arrives. Valid for 14 days from issue.',
   val_h='What you get from the session',
   val_for='Your session topic, as we understood it from your message:',
   val=[('An adviser’s view on one topic','You choose the issue or decision that matters most right now in the pre-session questionnaire; the session focuses on it alone.'),
        ('An initial recommendation and its reasons','A first reading based on what you share in the session — before you commit to a decision or a cost.'),
        ('2–3 steps you can start with','Clear, practical steps on the same topic that you can apply yourselves, whether or not you engage us afterwards.'),
        ('A clear next step','We suggest the right service if the topic needs deeper work — or tell you frankly that you do not need us now.')],
   ex_h='Not included in the session',
   ex=['Reviewing financial statements, data or documents.',
       'A full diagnostic of the business or a detailed report — that is our Diagnostic & Assessment service.',
       'An implementation plan or ongoing follow-up after the session (beyond the written follow-up question) — that is part of Advisory Membership.'],
   roi='The return: a fast, independent view before an important decision, clear steps, and knowing whether your business needs deeper work — for the cost of one hour.',
   inc_h='The session includes',
   inc=['A 5-question pre-session questionnaire where you set the session topic.',
        'One 60-minute remote session via a private meeting link.',
        'A one-page memo within 24 hours: summary, initial recommendation, steps, and the suggested service if needed.',
        'One written follow-up question within 7 days of the session, answered in writing.',
        'Full confidentiality of everything discussed.'],
   bk_h='How to book',
   bk=['Choose two preferred times (Sunday–Thursday, 2:00–4:00 pm).',
       'Transfer the fee to the company account shown in the attached bank letter.',
       'Send the transfer receipt to consulting@calaverite.sa with your registered company name and VAT number (if any).',
       'Once the payment arrives, we send your VAT invoice, the booking confirmation and the meeting link.'],
   cr_h='Credited to your first service',
   cr='The full session fee (SAR 1,500) is deducted from the first service you engage us for within 14 days of the session — Diagnostic & Assessment or Membership.',
   pay_h='Payment by bank transfer to Calaverite Holding Company — Bank AlJazira',
   pay='Account number and IBAN are in the official bank letter on the next page. We never ask for card details and accept transfers to no other account.',
   cn_h='Cancellation policy',
   cn=['More than 48 hours before: full refund within 5 business days, or a free reschedule.',
       '24–48 hours before: a free reschedule, no refund.',
       'Under 24 hours: one reschedule, no refund.'],
   terms='This quotation is subject to the Terms published at calaverite.sa/en/terms',
   f1=f"{NAP['name_en']}, {NAP['line_en']} · Quotation — not a tax invoice · Unified CR {NAP['cr']} · VAT No. {NAP['vat']}",
   f2=f"{NAP['addr_en']} · calaverite.sa"),
}

def html(L, C, issued):
    t = T[L]
    valid = issued + datetime.timedelta(days=VALID_DAYS)
    fontface = ''.join(f"@font-face{{font-family:'Plex Ar';font-weight:{w};src:url('file://{FONT}/ibm-plex-sans-arabic-arabic-{w}-normal.woff2')}}" for w in (400,600,700))
    fontface += ''.join(f"@font-face{{font-family:'Plex Sans';font-weight:{w};src:url('file://{FONT}/ibm-plex-sans-latin-{w}-normal.woff2')}}" for w in (400,600,700))
    li = lambda xs, tag: f'<{tag}>' + ''.join(f'<li>{x}</li>' for x in xs) + f'</{tag}>'
    r = t['row']
    return f'''<!doctype html><html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8"><style>
{fontface}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:{"'Plex Ar'," if L=='ar' else ''}'Plex Sans',Helvetica,Arial,sans-serif;color:#1d1d1f;font-size:11px;line-height:1.4}}
.pg{{width:210mm;height:297mm;padding:8mm 12mm 12mm;position:relative}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px solid #1B3A5C;padding-bottom:10px}}
.brand{{direction:ltr}} .logo{{width:150px;height:auto;display:block}} .logo path{{fill:#1d1d1f}}
.brand small.sec{{display:block;letter-spacing:6px;font-size:9px;font-weight:700;color:#1B3A5C;margin-top:6px;font-family:'Plex Sans',Helvetica,Arial,sans-serif}} .secof{{display:block;font-size:8.5px;color:#1B3A5C;margin-top:1px;direction:{t['dir']};text-align:{'right' if L=='ar' else 'left'}}} .secname{{display:block;font-size:9px;color:#6e6e73;margin-top:2px;direction:{t['dir']};text-align:{'right' if L=='ar' else 'left'}}}
.meta{{text-align:{'left' if L=='ar' else 'right'};font-size:9px;color:#6e6e73}} .meta b{{color:#1d1d1f;font-size:10px}}
h1{{font-size:22px;margin:10px 0 2px;font-weight:700}}
.lead{{color:#6e6e73;margin:0 0 8px;font-size:11px}}
.fill{{display:flex;gap:24px;margin-bottom:8px}} .fill div{{flex:1;border-bottom:1px solid #c7c7cc;padding-bottom:8px;color:#6e6e73;font-size:9px}} .fill b{{display:block;color:#1d1d1f;font-size:12px;margin-top:2px}} .fill span{{display:block;font-size:9px}}
table{{width:100%;border-collapse:collapse;margin-top:4px}}
th{{background:#1B3A5C;color:#fff;font-weight:600;font-size:9px;padding:7px 10px;text-align:start}}
td{{padding:6px 10px;border-bottom:1px solid #d2d2d7}} td small{{display:block;color:#6e6e73;font-size:8.5px}}
.fee{{font-weight:700;font-size:14px;white-space:nowrap}} .sar{{height:.82em;width:auto;vertical-align:-.05em;fill:currentColor;margin-inline-end:3px}}
.credit{{background:#1B3A5C;color:#fff;padding:6px 12px;margin:-4px 0 8px;font-size:9.5px}} .credit b{{color:#fff}} .note{{font-size:9.5px;color:#6e6e73;margin:5px 0 9px}}
.val{{border:1.5px solid #1B3A5C;padding:8px 14px;margin:0 0 8px}} .val h3{{margin:0 0 8px;font-size:12px}} .vg{{display:grid;grid-template-columns:1fr 1fr;gap:6px 16px}} .vg b{{display:block;font-size:10.5px}} .vg p{{margin:0;color:#4a4a4f;font-size:10.5px}} .roi{{margin:6px 0 0;font-weight:600;color:#1B3A5C;font-size:10px}} .ex{{margin:6px 0 0;padding-top:5px;border-top:1px dashed #c7c7cc;font-size:9.5px;color:#4a4a4f}} .ex b{{color:#1d1d1f}} .ex ul{{margin:3px 0 0;padding-inline-start:16px}} .goals{{margin:8px 0 0;padding-top:6px;border-top:1px solid #d2d2d7}} .goals b{{font-size:10px}} .goals ul{{margin:4px 0 0;padding-inline-start:16px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:8px}}
.box{{border:1px solid #d2d2d7;padding:8px 14px}} .box h3,.band h3{{margin:0 0 6px;font-size:11px}}
.box ul,.box ol{{margin:0;padding-inline-start:16px}} .box li{{margin-bottom:2px}}
.band{{background:#f2f2f2;padding:8px 14px;margin-bottom:8px}} .band p{{margin:0;color:#6e6e73}}
.band.dark{{padding:8px 14px;background:#1B3A5C;color:#fff}} .band.dark p{{color:#d2d2d7}}
.cn p{{margin:0}} .terms{{font-size:9.5px;color:#6e6e73;margin-top:6px}}
.foot{{position:absolute;bottom:6mm;left:12mm;right:12mm;border-top:1px solid #d2d2d7;padding-top:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-size:8.5px;line-height:1.5;color:#6e6e73}}
</style></head><body><div class="pg">
<div class="top"><div class="brand">{logo}<small class="sec">CONSULTING</small><span class="secname">{NAP['name_'+L]}</span><span class="secof">{NAP['line_'+L]}</span></div>
<div class="meta"><b>{t['doc']}</b><br>{t['ref'].format(REF=C['ref'])}<br>{t['issued'].format(D=fmt_date(issued, L))}<br>{t['valid'].format(D=fmt_date(valid, L))}</div></div>
<h1>{t['title']}</h1><p class="lead">{t['lead']}</p>
<div class="fill"><div>{t['pf']}<b>{C['company'][L]}</b><span>{C['contact'][L]} · {C['email']}</span></div><div>{t['pd']}<b>{C['date'][L]}</b><span>{C['need'][L]}</span></div></div>
<table><tr>{''.join(f'<th>{h}</th>' for h in t['th'])}</tr>
<tr><td>{r[0]}<small>{t['rowsub']}</small></td><td class="fee">{sar}{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td></tr></table>
<p class="note">{t['note']}</p><p class="credit"><b>{t['cr_h']}:</b> {t['cr']}</p>
<div class="val"><h3>{t['val_h']}</h3><div class="vg">{''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in t['val'])}</div>{(f'<div class="goals"><b>{t["val_for"]}</b>'+li(C['goals'][L],'ul')+'</div>') if C.get('goals') else ''}<p class="roi">{t['roi']}</p><div class="ex"><b>{t['ex_h']}</b>{li(t['ex'],'ul')}</div></div>
<div class="grid"><div class="box"><h3>{t['inc_h']}</h3>{li(t['inc'],'ul')}</div>
<div class="box"><h3>{t['bk_h']}</h3>{li(t['bk'],'ol')}</div></div>

<div class="band"><h3>{t['pay_h']}</h3><p>{t['pay']}</p></div>
<div class="box cn"><h3>{t['cn_h']}</h3><p>{' · '.join(t['cn'])}</p><p class="terms">{t['terms']}</p></div>
<div class="foot"><span>{t['f1']}</span><span>{t['f2']}</span></div>
</div></body></html>'''

import json, sys
C = json.load(open(sys.argv[1]))
TODAY = datetime.datetime.now(ZoneInfo('Asia/Riyadh')).date()
ISSUED = datetime.date.fromisoformat(C['issued']) if C.get('issued') else TODAY
if ISSUED != TODAY:
    print(f'warning: issued {ISSUED} is not today in Riyadh ({TODAY})', file=sys.stderr)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for L in ('ar','en'):
        p = os.path.join(Q, f'q_{L}.html'); open(p,'w').write(html(L, C, ISSUED))
        pg = b.new_page(); pg.goto('file://'+p); pg.wait_for_timeout(400)
        gap = pg.evaluate("()=>{const f=document.querySelector('.foot');const k=[...document.querySelector('.pg').children].filter(e=>e!==f);return f.getBoundingClientRect().top-Math.max(...k.map(e=>e.getBoundingClientRect().bottom))}")
        if gap < 8:
            sys.exit(f'check failed ({L}): content overlaps the footer ({gap:.0f}px); shorten goals')
        pg.pdf(path=os.path.join(Q, f'p1_{L}.pdf'), format='A4', print_background=True)
    b.close()

# Post-build check: one page, issue date and validity printed, NAP identical to the unified profile.
for L in ('ar','en'):
    h = open(os.path.join(Q, f'q_{L}.html')).read()
    n = len(PdfReader(os.path.join(Q, f'p1_{L}.pdf')).pages)
    want = [fmt_date(ISSUED, L), fmt_date(ISSUED + datetime.timedelta(days=VALID_DAYS), L),
            NAP['addr_'+L], NAP['name_'+L], NAP['line_'+L]]
    miss = [w for w in want if w not in h]
    if n != 1 or miss:
        sys.exit(f'check failed ({L}): pages={n} missing={miss}')

bank = PdfReader(OLD).pages[-1]
names = {'ar':f"عرض_سعر_{C['ref']}.pdf",'en':f"Quote-{C['ref']}-EN.pdf"}
for L in ('ar','en'):
    w = PdfWriter()
    w.add_page(PdfReader(os.path.join(Q, f'p1_{L}.pdf')).pages[0])
    w.add_page(bank)
    w.add_metadata({'/Title': 'Calaverite Consulting — First Advisory Session — Quotation' if L=='en' else 'كالافيريت — عرض سعر الجلسة الاستشارية الأولى'})
    w.write(os.path.join(Q, names[L]))
print('ok')
