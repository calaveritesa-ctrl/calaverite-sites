"""Standard quotation for the First Advisory Session (approved 7 Dec 2026, all clients).

Usage: python3 tools/quotes/build_quote.py client.json [out_dir]
  client.json: ref, email, company{ar,en}, contact{ar,en}, date{ar,en}, need{ar,en}
  BANK_LETTER=/path/bank_letter.pdf appends the official bank letter as page 2.
Rules: every quote carries the client's name and details; a VAT invoice is sent after the transfer arrives.
"""
import os, re, subprocess
from pypdf import PdfReader, PdfWriter
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts')
SRC = os.path.join(HERE, '..', '..', 'src')
import sys
Q = sys.argv[2] if len(sys.argv) > 2 else os.getcwd()  # output folder
os.makedirs(Q, exist_ok=True)
OLD = os.environ.get('BANK_LETTER', '')  # official bank letter PDF; never committed (public repo)

logo = open(os.path.join(SRC, 'logo.svg')).read()
logo = re.sub(r'<svg ', '<svg class="logo" ', logo, count=1)
RIYAL = open(os.path.join(SRC, 'riyal_path.txt')).read().strip()
sar = f'<svg class="sar" viewBox="0 -960 916 1024"><path transform="scale(1,-1)" d="{RIYAL}"/></svg>'

T = {
 'ar': dict(dir='rtl', lang='ar', doc='عرض سعر', ref='المرجع: {REF}', issued='التاريخ: 7 ديسمبر 2026',
   sub='شركة قابضة',
   title='الجلسة الاستشارية الأولى',
   lead='جلسة مركّزة مع مستشار من كالافيريت للاستشارات، نفهم فيها وضع منشأتكم ونحدد أولوياتها، ونوصي بالمسار المناسب لها.',
   pf='مقدّم إلى:', pd='الموعد المقترح:',
   th=['الخدمة','الأتعاب (شاملة الضريبة)','قبل الضريبة','الضريبة 15%','المدة'],
   row=['الجلسة الاستشارية الأولى','750','652.17','97.83','60 دقيقة'],
   rowsub='جلسة واحدة عن بُعد',
   note='لا رسوم إضافية. تُصدر شركة كالافيريت القابضة فاتورة ضريبية إلكترونية وتُرسل لكم فور وصول التحويل. صلاحية العرض 14 يومًا من تاريخه.',
   inc_h='تشمل الجلسة',
   inc=['استبيان مسبق من 5 أسئلة لنستثمر وقت الجلسة كاملًا.',
        'جلسة 60 دقيقة عن بُعد عبر رابط اجتماع خاص.',
        'مذكرة «القراءة المبدئية والتوصية» خلال 24 ساعة: الوضع، أهم 3 قضايا، التوصية، والخطوة التالية.',
        'سرية تامة لكل ما يُناقش.'],
   bk_h='طريقة الحجز',
   bk=['اختاروا موعدين مناسبين (الأحد–الخميس، 2:00–4:00 مساءً).',
       'حوّلوا الأتعاب إلى حساب الشركة الموضح في خطاب البنك المرفق.',
       'أرسلوا إيصال التحويل إلى consulting@calaverite.sa مع اسم المنشأة الرسمي ورقمها الضريبي (إن وجد).',
       'عند وصول المبلغ نرسل لكم الفاتورة الضريبية وتأكيد الموعد ورابط الاجتماع.'],
   cr_h='تُخصم من أول خدمة',
   cr='تُخصم قيمة الجلسة (750 ريالًا) من أول خدمة تتعاقدون عليها معنا خلال 14 يومًا من الجلسة، سواء التشخيص والتقييم أو العضوية.',
   pay_h='السداد بالتحويل البنكي إلى شركة كالافيريت القابضة — بنك الجزيرة',
   pay='رقم الحساب والآيبان في خطاب البنك الرسمي في الصفحة التالية. لا نطلب بيانات البطاقات أبدًا، ولا نقبل التحويل إلى أي حساب آخر.',
   cn_h='سياسة الإلغاء',
   cn=['قبل الموعد بأكثر من 48 ساعة: استرداد كامل خلال 5 أيام عمل، أو تغيير الموعد مجانًا.',
       'بين 24 و48 ساعة: تغيير الموعد مجانًا دون استرداد.',
       'أقل من 24 ساعة: تغيير الموعد مرة واحدة دون استرداد.'],
   terms='يخضع هذا العرض للشروط والأحكام المنشورة في calaverite.sa/terms',
   f1='شركة كالافيريت القابضة · السجل الموحد 7050541080 · الرقم الضريبي 313093608700003',
   f2='COLABS النرجس، طريق عثمان بن عفان، الرياض 13324 · calaverite.sa'),
 'en': dict(dir='ltr', lang='en', doc='Quotation', ref='Ref: {REF}', issued='Issued: 7 December 2026',
   sub='HOLDING COMPANY',
   title='First Advisory Session',
   lead='A focused session with a CALAVERITE Advisors consultant to understand your business, set its priorities and recommend the right path forward.',
   pf='Prepared for:', pd='Proposed session date:',
   th=['Service','Fee (incl. VAT)','Before VAT','VAT 15%','Duration'],
   row=['First Advisory Session','750','652.17','97.83','60 minutes'],
   rowsub='One remote session',
   note='No additional fees. CALAVERITE Holding Company issues an e-VAT invoice and sends it to you as soon as the transfer arrives. This quotation is valid for 14 days.',
   inc_h='The session includes',
   inc=['A short 5-question pre-session questionnaire, so we use every minute.',
        'A 60-minute remote session via a private meeting link.',
        'An “Initial Reading & Recommendation” memo within 24 hours: situation, top 3 issues, recommendation and next step.',
        'Full confidentiality of everything discussed.'],
   bk_h='How to book',
   bk=['Choose two preferred times (Sunday–Thursday, 2:00–4:00 pm).',
       'Transfer the fee to the company account shown in the attached bank letter.',
       'Send the transfer receipt to consulting@calaverite.sa with your registered company name and VAT number (if any).',
       'Once the payment arrives, we send your VAT invoice, the booking confirmation and the meeting link.'],
   cr_h='Credited to your first service',
   cr='The session fee (SAR 750) is deducted from the first service you engage us for within 14 days of the session — Diagnostic & Assessment or Membership.',
   pay_h='Payment by bank transfer to CALAVERITE Holding Company — Bank AlJazira',
   pay='Account number and IBAN are in the official bank letter on the next page. We never ask for card details and accept transfers to no other account.',
   cn_h='Cancellation policy',
   cn=['More than 48 hours before: full refund within 5 business days, or a free reschedule.',
       '24–48 hours before: a free reschedule, no refund.',
       'Under 24 hours: one reschedule, no refund.'],
   terms='This quotation is subject to the Terms published at calaverite.sa/en/terms',
   f1='CALAVERITE Holding Company · Unified CR 7050541080 · VAT No. 313093608700003',
   f2='COLABS Narjis, Uthman Ibn Affan Rd, Riyadh 13324 · calaverite.sa'),
}

def html(L, C):
    t = T[L]
    fontface = ''.join(f"@font-face{{font-family:'Plex Ar';font-weight:{w};src:url('file://{FONT}/ibm-plex-sans-arabic-arabic-{w}-normal.woff2')}}" for w in (400,600,700))
    li = lambda xs, tag: f'<{tag}>' + ''.join(f'<li>{x}</li>' for x in xs) + f'</{tag}>'
    r = t['row']
    return f'''<!doctype html><html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8"><style>
{fontface}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:{"'Plex Ar'," if L=='ar' else ''}Helvetica,Arial,sans-serif;color:#1d1d1f;font-size:10.5px;line-height:1.6}}
.pg{{width:210mm;height:297mm;padding:16mm 16mm 12mm;position:relative}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1.5px solid #1d1d1f;padding-bottom:10px}}
.brand{{direction:ltr}} .logo{{width:150px;height:auto;display:block}} .logo path{{fill:#1d1d1f}}
.brand small{{display:block;letter-spacing:4px;font-size:6.5px;color:#6e6e73;margin-top:5px}}
.meta{{text-align:{'left' if L=='ar' else 'right'};font-size:9px;color:#6e6e73}} .meta b{{color:#1d1d1f;font-size:10px}}
h1{{font-size:24px;margin:22px 0 4px;font-weight:700}}
.lead{{color:#6e6e73;margin:0 0 14px;font-size:11px}}
.fill{{display:flex;gap:24px;margin-bottom:14px}} .fill div{{flex:1;border-bottom:1px solid #c7c7cc;padding-bottom:8px;color:#6e6e73;font-size:9px}} .fill b{{display:block;color:#1d1d1f;font-size:12px;margin-top:2px}} .fill span{{display:block;font-size:9px}}
table{{width:100%;border-collapse:collapse;margin-top:4px}}
th{{background:#1d1d1f;color:#fff;font-weight:600;font-size:9px;padding:9px 10px;text-align:start}}
td{{padding:12px 10px;border-bottom:1px solid #d2d2d7}} td small{{display:block;color:#6e6e73;font-size:8.5px}}
.fee{{font-weight:700;font-size:14px;white-space:nowrap}} .sar{{height:.82em;width:auto;vertical-align:-.05em;fill:currentColor;margin-inline-end:3px}}
.note{{font-size:8.5px;color:#6e6e73;margin:6px 0 14px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:12px}}
.box{{border:1px solid #d2d2d7;padding:12px 14px}} .box h3,.band h3{{margin:0 0 6px;font-size:11px}}
.box ul,.box ol{{margin:0;padding-inline-start:16px}} .box li{{margin-bottom:3px}}
.band{{background:#f2f2f2;padding:12px 14px;margin-bottom:12px}} .band p{{margin:0;color:#6e6e73}}
.band.dark{{background:#1d1d1f;color:#fff}} .band.dark p{{color:#d2d2d7}}
.terms{{font-size:8.5px;color:#6e6e73;margin-top:6px}}
.foot{{position:absolute;bottom:10mm;left:16mm;right:16mm;border-top:1px solid #d2d2d7;padding-top:6px;display:flex;justify-content:space-between;font-size:7.5px;color:#6e6e73}}
</style></head><body><div class="pg">
<div class="top"><div class="brand">{logo}<small>{'HOLDING COMPANY' if L=='en' else 'H O L D I N G   C O M P A N Y'}</small></div>
<div class="meta"><b>{t['doc']}</b><br>{t['ref'].format(REF=C['ref'])}<br>{t['issued']}</div></div>
<h1>{t['title']}</h1><p class="lead">{t['lead']}</p>
<div class="fill"><div>{t['pf']}<b>{C['company'][L]}</b><span>{C['contact'][L]} · {C['email']}</span></div><div>{t['pd']}<b>{C['date'][L]}</b><span>{C['need'][L]}</span></div></div>
<table><tr>{''.join(f'<th>{h}</th>' for h in t['th'])}</tr>
<tr><td>{r[0]}<small>{t['rowsub']}</small></td><td class="fee">{sar}{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td></tr></table>
<p class="note">{t['note']}</p>
<div class="grid"><div class="box"><h3>{t['inc_h']}</h3>{li(t['inc'],'ul')}</div>
<div class="box"><h3>{t['bk_h']}</h3>{li(t['bk'],'ol')}</div></div>
<div class="band dark"><h3>{t['cr_h']}</h3><p>{t['cr']}</p></div>
<div class="band"><h3>{t['pay_h']}</h3><p>{t['pay']}</p></div>
<div class="box"><h3>{t['cn_h']}</h3>{li(t['cn'],'ul')}<p class="terms">{t['terms']}</p></div>
<div class="foot"><span>{t['f1']}</span><span>{t['f2']}</span></div>
</div></body></html>'''

import json, sys
C = json.load(open(sys.argv[1]))
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for L in ('ar','en'):
        p = os.path.join(Q, f'q_{L}.html'); open(p,'w').write(html(L, C))
        pg = b.new_page(); pg.goto('file://'+p); pg.wait_for_timeout(400)
        pg.pdf(path=os.path.join(Q, f'p1_{L}.pdf'), format='A4', print_background=True)
    b.close()

bank = PdfReader(OLD).pages[-1] if OLD else None
names = {'ar':f"عرض_سعر_{C['ref']}.pdf",'en':f"Quote-{C['ref']}-EN.pdf"}
for L in ('ar','en'):
    w = PdfWriter()
    w.add_page(PdfReader(os.path.join(Q, f'p1_{L}.pdf')).pages[0])
    if bank: w.add_page(bank)
    w.add_metadata({'/Title': 'CALAVERITE — First Advisory Session — Quotation' if L=='en' else 'كالافيريت — عرض سعر الجلسة الاستشارية الأولى'})
    w.write(os.path.join(Q, names[L]))
print('ok')
