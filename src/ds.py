"""نظام التصميم الموحد 2026-12 (approvals/committee-20261208-sites-9plus، اعتماد سلطان 8 ديسمبر 2026).
خط IBM Plex Sans Arabic مستضاف ذاتيًا (OFL)، سلّم طباعي ومسافات بنظام 8 نقاط، المحتوى مرئي بلا JavaScript،
لحظة حركة واحدة عند التحميل تحترم prefers-reduced-motion، وصور مولّدة بالكود (SVG) بدل صور المخزون."""
import os, re, json, math, shutil
import core
from core import t

FONT_DIR = os.path.join(core.SRC, 'fonts')
FACES = json.load(open(os.path.join(FONT_DIR, 'faces.json')))
# ===== القياس (site-20261208-sultan-urgent البند 1أ) =====
# Cloudflare Web Analytics: الصق هنا قيمة "token" من Cloudflare ← Web Analytics ← Add a site ← (JS snippet: data-cf-beacon='{"token": "..."}')
# ثم ادفع إلى main. فارغ = لا قياس ولا أحداث. عند تعبئته:
#  • يُحمَّل beacon.min.js في كل صفحات المواقع المبنية بهذا النظام.
#  • تُسجَّل أحداث النقر كصفحات افتراضية في اللوحة نفسها: /ev/book-click (نقر «اطلب الجلسة الأولى»)
#    و/ev/form-open (ظهور نموذج الحجز للزائر). صفحات /ev/ لا تُفهرس (noindex + robots).
#  • إن فُعّل Cloudflare Zaraz على النطاق تُرسل الأحداث نفسها أيضًا عبر zaraz.track.
CF_BEACON_TOKEN = ''
EVENTS = ('book-click', 'form-open')
VER = '20261218lg'

def font_css():
    out = []
    for fn, w, ur in FACES:
        out.append(f"@font-face{{font-family:'Plex';font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/{fn}) format('woff2');unicode-range:{ur}}}")
    return '\n'.join(out)

CSS2 = r"""
/* ===== نظام التصميم 2026-12 — committee-20261208-sites-9plus ===== */
:root{--ink:#1d1d1f;--ink2:#3a3a3c;--muted:#6e6e73;--line:#e6e9ee;--line2:#d2d2d7;--soft:#f5f5f7;--bg:#fff;--r:6px;
 --s1:8px;--s2:16px;--s3:24px;--s4:32px;--s5:48px;--s6:72px;--s7:112px;--gut:24px}
html{scroll-behavior:auto;-webkit-text-size-adjust:100%}
body,html[lang="ar"] body,html[lang="en"] body{font:400 18px/1.75 'Plex',system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;color:var(--ink)}
html[lang="en"] body{line-height:1.65}
h1,h2,h3,h4,html[lang="ar"] h1,html[lang="ar"] h2,html[lang="ar"] h3,html[lang="ar"] h4,section.black p{font-family:'Plex',system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;font-weight:600;letter-spacing:0}
:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.wrap{max-width:1200px;padding:0 var(--gut)}
.en,[dir=ltr].en{direction:ltr;unicode-bidi:isolate}
.num{font-feature-settings:"tnum"}
/* type scale: 64/40 · 42/30 · 24/22 · 20/18 · 18 · 15 · 13 */
.hero{padding:var(--s6) 0}
.hero h1,.phero h1{font-size:56px;line-height:1.22;font-weight:600;letter-spacing:0;margin:0 0 var(--s3)}
.hero .tag{font-size:22px;color:var(--ink2);font-weight:500;margin:8px 0 var(--s3);line-height:1.5}
.lead{font-size:20px;color:var(--ink2);margin:0 0 var(--s4)}
h2{font-size:42px;line-height:1.3;font-weight:600}
.sub{font-size:19px;color:var(--ink2)}
.head{margin-bottom:var(--s5)}
section.band{padding:var(--s7) 0}
.eyebrow{font-size:15px;font-weight:500;color:var(--muted);letter-spacing:0;text-transform:none}
.st-advisory .eyebrow,.st-luxe .eyebrow,.st-invest .eyebrow{font-size:15px;letter-spacing:0;text-transform:none;font-weight:500}
.btn,.st-advisory .btn,.st-luxe .btn,.st-invest .btn,.st-build .btn{height:52px;padding:0 28px;border-radius:4px;font-size:16px;font-weight:500;letter-spacing:0;text-transform:none}
.btn--line{border-color:var(--line2)}
.card,.step,.fee,.memo,.form,.tblwrap,.quiz,.svc li,.st-advisory .card,.st-advisory .step,.st-advisory .fee,.st-advisory .memo,.st-advisory .form,.st-advisory .tblwrap,.st-advisory .quiz{border-radius:var(--r)}
.card h3{font-size:22px}.svc h3{font-size:24px}.step h3{font-size:19px}
/* no motion that hides or moves content */
.reveal,.reveal.in{opacity:1!important;transform:none!important;transition:none!important}
.hero::before,section.dark::before,.progress,.marquee,.scroll-hint,.zoomwrap{display:none!important}
.card:hover,.step:hover,.fee:hover,.memo:hover,.sector:hover{transform:none;box-shadow:none}
.cine-letters span{opacity:1;transform:none;filter:none;animation:none}
.stat b{background:none;color:var(--ink);-webkit-background-clip:initial;background-clip:initial}
section.black{padding:var(--s7) 0}section.black p{font-size:36px;line-height:1.5;font-weight:600}
section.black .words span{color:#fff}
.flow .nd,.flow.diag .nd{opacity:1!important;transform:none!important}.flow:before{transform:none!important}
.radar .cu{transform:none!important;opacity:1!important}.radar .tg,.radar .dt{opacity:1!important}
/* header v2 */
.hdr{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.96);border-bottom:1px solid var(--line)}
.hdr::before{content:"";display:block;height:3px;background:var(--ac)}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;height:70px;gap:var(--s4)}
.brand{display:flex;align-items:center;gap:14px;text-decoration:none;color:var(--ink)}
.brand svg{width:140px;height:auto;fill:var(--ac);display:block}
/* lockup v2 — نفس قياسات رأس الصفحات الرئيسية (src/home): الرمز 1.8× ارتفاع الحرف، الفراغ 0.5× الرمز، الوصف يتدلّى تحت الكلمة (approvals/sites-logo-consistency-20261218) */
.lk{display:inline-flex;align-items:flex-start;gap:11.4px;direction:ltr;line-height:1}.lk .em{width:24.8px;height:24.8px;flex:none;display:block;margin-top:-5.8px}
.lk .wm{display:inline-flex;flex-direction:column;gap:6px}.lk svg,.brand .lk svg,.ftr .fl .lk svg{width:140px;height:auto;fill:#1d1d1f;display:block;margin:0}
.lk .ds{font:600 10px/1 'Plex',system-ui,sans-serif;letter-spacing:.42em;color:#48484a;text-align:left;white-space:nowrap}
.fl .lk{margin-bottom:12px;gap:12.2px}.fl .lk .em{width:26.6px;height:26.6px;margin-top:-6.2px}.ftr .fl .lk svg{width:150px}
@media (max-width:700px){.hdr .lk{gap:9.6px}.hdr .lk .em{width:20.9px;height:20.9px;margin-top:-4.9px}.hdr .lk svg,.brand .lk svg{width:118px}}
.brand .bn{font-size:14px;font-weight:600;line-height:1.25;padding-inline-start:14px;border-inline-start:1px solid var(--line2);white-space:nowrap}
.nav2{display:flex;gap:28px;font-size:15px}
.nav2 a{text-decoration:none;color:var(--ink2);white-space:nowrap}.nav2 a:hover{color:var(--ink)}
.nav2 a[aria-current]{color:var(--ink);font-weight:600}
.hside{display:flex;align-items:center;gap:20px}
.hside .lang2{font-size:14px;text-decoration:none;color:var(--ink2)}
.btn.sm{height:42px;padding:0 18px;font-size:14px}
.mm{display:none;position:relative}
.mm summary{list-style:none;cursor:pointer;border:1px solid var(--line2);height:40px;padding:0 14px;display:flex;align-items:center;border-radius:4px;font-size:14px;font-weight:500}
.mm summary::-webkit-details-marker{display:none}
.mm[open] .mmp{display:block}
.mmp{position:absolute;inset-inline-end:0;top:48px;width:min(320px,calc(100vw - 40px));background:#fff;border:1px solid var(--line);box-shadow:0 20px 40px -20px rgba(0,0,0,.25);padding:8px 18px 18px;border-radius:6px}
.mmp a{display:block;padding:12px 0;border-bottom:1px solid var(--line);text-decoration:none}
.mmp .btn{display:flex;margin-top:14px;color:#fff;border-bottom:0}
/* footer v2 */
.ftr{background:var(--soft);font-size:14px;color:var(--ink2);padding:var(--s6) 0 var(--s4)}
.ftr .cols{display:grid;grid-template-columns:4fr 3fr 3fr 4fr;gap:var(--s4)}
.ftr h4{font-size:14px;font-weight:600;margin:0 0 12px}
.ftr ul{list-style:none;margin:0;padding:0}.ftr li{margin:0 0 8px}.ftr a{text-decoration:none}.ftr a:hover{text-decoration:underline}
.ftr .fl svg{width:124px;fill:var(--ac);margin-bottom:12px;display:block}
.ftr .fl p{margin:0}
.ftr .legal2{margin-top:var(--s5);padding-top:var(--s3);border-top:1px solid var(--line2);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;color:var(--muted)}
.ftr .legal2 a{margin-inline-start:16px}
/* shared blocks */
.kicker{font-size:15px;color:var(--muted);margin:0 0 var(--s3)}
.ctas{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.btn--ghost2{background:transparent;color:var(--ac);border:1px solid var(--ac)}.btn--ghost2:hover{background:var(--acs)}
.tlink{color:var(--ac);font-weight:500;text-decoration:none;border-bottom:1px solid currentColor;padding-bottom:1px}
.assure{margin:var(--s3) 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:15px;color:var(--ink2)}
.assure li{display:flex;gap:8px;align-items:center}
.assure svg{width:16px;height:16px;flex:none;stroke:var(--ac);fill:none;stroke-width:2}
.sh{max-width:760px;margin-bottom:var(--s6)}.sh h2{margin:0 0 14px}.sh p{margin:0;font-size:19px;color:var(--ink2)}
section.blk{padding:var(--s7) 0}
section.tintbg{background:var(--acs)}
.split2{display:grid;grid-template-columns:6fr 6fr;gap:var(--s6);align-items:center}
.split2>*,.split57>*,.split75>*{min-width:0}
.split57{display:grid;grid-template-columns:5fr 7fr;gap:var(--s6);align-items:center}
.split75{display:grid;grid-template-columns:7fr 5fr;gap:var(--s5);align-items:end}
.art{margin:0;background:var(--soft);border-radius:6px;overflow:hidden}
.art svg{display:block;width:100%;height:auto}
/* consulting: illustrative report */
.visual{background:var(--acs);padding:56px 44px 44px;border-radius:8px}
.report{margin:0;background:#fff;border:1px solid var(--line);box-shadow:0 30px 60px -30px rgba(18,40,63,.35);border-radius:6px;padding:28px 30px 24px;position:relative}
.report .rtag{position:absolute;top:-13px;inset-inline-start:24px;background:var(--ac);color:#fff;font-size:13px;padding:3px 12px;border-radius:3px;line-height:1.6}
.report header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:1px solid var(--line);padding-bottom:12px;margin-bottom:6px;flex-wrap:wrap}
.report header b{font-size:17px;font-weight:600}.report header span{font-size:13px;color:var(--muted)}
.report svg{width:100%;height:auto;display:block}
.report .finding{display:grid;grid-template-columns:1fr 1fr;gap:16px;border-top:1px solid var(--line);padding-top:14px;font-size:14px;margin:0}
.report .finding dt{color:var(--muted);font-size:13px}.report .finding dd{margin:2px 0 0;font-weight:500}
.path{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid var(--ac)}
.pstep{padding:var(--s4);border-inline-start:1px solid var(--line)}
.pstep:first-child{border-inline-start:0;padding-inline-start:0}
.pstep .k{font-size:14px;color:var(--ac);font-weight:600}
.pstep h3{font-size:24px;margin:6px 0 10px}
.pstep p{margin:0 0 18px;font-size:16px;color:var(--ink2)}
.pstep dl{margin:0;font-size:15px;border-top:1px solid var(--line)}
.pstep dl div{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}
.pstep dt{color:var(--muted);flex:none}.pstep dd{margin:0;font-weight:500;text-align:end}
.pstep .tlink{display:inline-block;margin-top:16px;font-size:15px}
.pages{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pg{background:#fff;aspect-ratio:1/1.414;border-radius:3px;box-shadow:0 12px 30px -18px rgba(18,40,63,.45);padding:16px;display:flex;flex-direction:column;gap:8px;min-width:0}
.pg b{font-size:13px;font-weight:600;color:var(--ac)}
.pg i{display:block;height:6px;background:#e3e8ef;border-radius:2px}.pg i.s{width:60%}.pg i.m{width:80%}
.pg .bars{margin-top:auto;display:flex;align-items:flex-end;gap:6px;height:60px}.pg .bars span{flex:1;background:var(--ac);opacity:.8;border-radius:1px}
.pg .chk{display:flex;gap:6px;align-items:center}.pg .chk em{width:9px;height:9px;border:1.5px solid var(--ac);border-radius:2px;flex:none}.pg .chk i{flex:1}
.pg small{font-size:13px;color:var(--muted);margin-top:auto}
.dlist{margin:0 0 var(--s4);padding:0;list-style:none;font-size:17px}
.dlist li{padding:12px 0;border-bottom:1px solid #d9e0ea}
.fine{font-size:14px;color:var(--muted);margin:12px 0 0}
.std4{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s4)}
.std4 h3{font-size:19px;margin:0 0 8px;padding-top:var(--s3);border-top:2px solid var(--ac)}
.std4 p{margin:0;font-size:16px;color:var(--ink2)}
.regline{margin-top:var(--s5);display:flex;flex-wrap:wrap;gap:12px 40px;font-size:15px;color:var(--ink2);padding-top:var(--s3);border-top:1px solid var(--line)}
.regline b{font-weight:600;color:var(--ink)}
.bookv{background:var(--ac2);color:#fff}
.bookv h2{color:#fff}.bookv p{color:#c9d4e3}
.bookv .qs{margin:0;padding:0;list-style:none;counter-reset:q}
.bookv .qs li{counter-increment:q;display:flex;gap:16px;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.14);font-size:17px}
.bookv .qs li::before{content:counter(q);font-size:14px;color:#9fb2c9;min-width:18px;font-feature-settings:"tnum"}
.bookv .btn{background:#fff;color:var(--ac2);border-color:#fff;margin-top:var(--s4)}
.bookv .scope{font-size:15px;color:#9fb2c9;margin-top:var(--s3)}
.bookv .meta{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:var(--s4);font-size:15px;color:#c9d4e3}
.bookv .meta b{display:block;color:#fff;font-weight:500}
.bookv .assure{color:#dfe6ef}.bookv .assure svg{stroke:#fff}
.bookv .bkgrid{display:grid;grid-template-columns:6fr 6fr;gap:var(--s6)}
.bookv .bkgrid>*{min-width:0}
/* holding */
.register{margin-top:var(--s6);border-top:1px solid #000}
.register dl{display:grid;grid-template-columns:repeat(4,1fr);margin:0}
.register dl>div{padding:var(--s3) 0;border-inline-start:1px solid var(--line);padding-inline-start:var(--s3);min-width:0}
.register dl>div:first-child{border-inline-start:0;padding-inline-start:0}
.register dt{font-size:14px;color:var(--muted);margin-bottom:6px}
.register dd{margin:0;font-size:20px;font-weight:600;font-feature-settings:"tnum";overflow-wrap:anywhere}
.register dd small{display:block;font-size:14px;font-weight:400;color:var(--muted)}
.idx{border-top:1px solid #000}
.srow{display:grid;grid-template-columns:72px 4fr 6fr 190px;gap:var(--s3);align-items:baseline;padding:28px 0;border-bottom:1px solid var(--line2);text-decoration:none;color:inherit}
.srow:hover{background:var(--soft)}
.srow .n{font-size:15px;color:var(--muted);font-feature-settings:"tnum";padding-inline-start:4px}
.srow h3{font-size:26px;margin:0;line-height:1.35}
.srow h3 small{display:block;font-size:13px;font-weight:500;color:var(--muted);letter-spacing:.06em;margin-top:4px}
.srow p{margin:0;font-size:17px;color:var(--ink2);line-height:1.7}
.srow .go2{font-size:15px;white-space:nowrap;text-align:end}
.srow .go2 span{display:block;font-size:13px;color:var(--muted)}
.gov3{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s5)}
.gov3 h3{font-size:22px;margin:0 0 12px;padding-top:var(--s3);border-top:2px solid #000}
.gov3 p{margin:0;font-size:17px;color:var(--ink2)}
.hband{background:#000;color:#fff}
.hband .wrap{display:grid;grid-template-columns:7fr 5fr;gap:var(--s5);align-items:center;padding-top:var(--s6);padding-bottom:var(--s6)}
.hband h2{color:#fff;font-size:36px}.hband p{color:#c7c7cc;margin:12px 0 0;font-size:18px}
.hband .btn{background:#fff;color:#000;border-color:#fff}
.hband .fine{color:#a1a1a6}
.lgrid{display:grid;grid-template-columns:4fr 8fr;gap:var(--s6);align-items:center}
.lgrid picture{display:block;min-width:0}.lgrid img{width:100%;aspect-ratio:4/5;object-fit:cover;filter:grayscale(1)}
.lgrid .role{font-size:16px;color:var(--muted);margin:0 0 8px}
.lgrid .name{font-size:34px;font-weight:600;margin:0 0 var(--s3)}
.recl{list-style:none;margin:0 0 var(--s4);padding:0;border-top:1px solid var(--line2)}
.recl li{display:grid;grid-template-columns:150px 1fr;gap:var(--s3);padding:14px 0;border-bottom:1px solid var(--line2);font-size:17px}
.recl li span{color:var(--muted);font-feature-settings:"tnum"}
.contact2{border-top:1px solid #000}
.contact2 .wrap{display:grid;grid-template-columns:7fr 5fr;gap:var(--s5);padding-top:var(--s6);padding-bottom:var(--s6);align-items:end}
.contact2 h2{font-size:40px}.contact2 p{margin:12px 0 0;color:var(--ink2)}
.mail{font-size:24px;font-weight:600;text-decoration:none;border-bottom:2px solid #000}
.need{list-style:none;margin:var(--s3) 0 0;padding:0;border-top:1px solid var(--line2)}
.need li{padding:12px 0;border-bottom:1px solid var(--line2);font-size:17px}
.cine{margin-top:0;min-height:auto;display:block;background:#fff;color:var(--ink);text-align:start}
.cine .bg{display:none}.cine::before{display:none}
.cine .in-wrap{max-width:1200px;margin:0 auto;padding:var(--s6) var(--gut)}
.cine h1{color:var(--ink);font-size:56px;line-height:1.22;font-weight:600}
.cine .eyebrow{color:var(--muted);text-transform:none;letter-spacing:0;font-size:15px}
.cine .tag{color:var(--ink2);margin:16px 0 var(--s4);font-size:22px;max-width:none}
.cine .btn-row{justify-content:flex-start}
.cine .btn--line{background:#fff;color:var(--ink);border-color:var(--line2)}
/* one load moment */
@media (prefers-reduced-motion:no-preference){
 .lm{animation:lmrise .9s cubic-bezier(.2,.7,.1,1) both}
 .report{animation:lmrise 1s .15s cubic-bezier(.2,.7,.1,1) both}
}
@keyframes lmrise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes lmgrow{from{transform:scale(.2);opacity:0}to{transform:none;opacity:1}}
@media (max-width:1000px){
 .nav2,.hside .lang2,.hside>.btn{display:none}
 .mm{display:block}
 .ftr .cols{grid-template-columns:1fr 1fr}
 .split2,.split57,.split75,.lgrid,.bookv .bkgrid{grid-template-columns:1fr;gap:var(--s5)}
 .std4{grid-template-columns:1fr 1fr}
 .srow{grid-template-columns:36px 1fr;gap:6px 12px;padding:22px 0}
 .srow p,.srow .go2{grid-column:2}.srow .go2{text-align:start}
 .gov3{grid-template-columns:1fr;gap:var(--s4)}
 .hband .wrap,.contact2 .wrap{grid-template-columns:1fr}
}
@media (max-width:640px){
 :root{--gut:20px;--s6:56px;--s7:72px}
 .wrap{padding:0 var(--gut)}
 .hdr .wrap{height:62px}.brand .bn{font-size:13px;padding-inline-start:10px;white-space:normal;max-width:9em}
 .hero h1,.phero h1,.cine h1{font-size:38px}
 .hero .tag,.cine .tag{font-size:19px}
 .lead{font-size:18px}
 h2{font-size:30px}.sub,.sh p{font-size:17px}
 section.band{padding:var(--s7) 0}
 .sh{margin-bottom:var(--s5)}
 .ctas .btn,.hero .btn-row .btn,.cine .btn-row .btn{flex:1 1 100%}
 .assure{flex-direction:column;gap:6px}
 .visual{padding:36px 12px 12px}
 .report{padding:24px 16px 16px}.report .finding{grid-template-columns:1fr}
 .path{grid-template-columns:1fr}
 .pstep{border-inline-start:0;padding:var(--s4) 0;border-bottom:1px solid var(--line)}
 .pages{gap:10px}.pg{padding:10px;aspect-ratio:auto;min-height:150px}.pg b{font-size:13px;line-height:1.3}
 .std4{grid-template-columns:1fr}
 .bookv .meta{grid-template-columns:1fr}
 .register dl{grid-template-columns:1fr 1fr}
 .register dl>div{padding-inline-start:14px}
 .register dl>div:nth-child(3){border-inline-start:0;padding-inline-start:0;border-top:1px solid var(--line)}
 .register dl>div:nth-child(4){border-top:1px solid var(--line)}
 .register dd{font-size:17px}.register dt{font-size:13px}
 .srow h3{font-size:22px}
 .hband h2{font-size:28px}
 .lgrid img{max-width:240px}
 .recl li{grid-template-columns:104px 1fr;font-size:16px}
 .ftr .cols{grid-template-columns:1fr}
 .mail{font-size:19px;overflow-wrap:anywhere}
 section.black p{font-size:26px}
 .tbl{font-size:14px}
}
/* committee build review (7 fixes): min 13px, form placeholder and height, register on mobile */
.memo .pill,.memo-head span,.memo-foot,.fee .vat,.note,.group,.report .rtag,.report header span,.report .finding dt,.zf-wrap p{font-size:13px!important}
.zf-wrap{position:relative;background:#fff}
.zf-wrap .zf-load{position:absolute;top:64px;inset-inline:0;text-align:center;color:var(--muted);font-size:15px;margin:0;z-index:0}
.zf-wrap iframe{position:relative;z-index:1;background:transparent;min-height:900px!important}
.report svg.rd-m{display:none}
@media (max-width:640px){
 .zf-wrap iframe{min-height:820px!important}
 .register dl>div:nth-child(3),.register dl>div:nth-child(4){grid-column:1/-1;border-inline-start:0;padding-inline-start:0;border-top:1px solid var(--line)}
 .register dd{overflow-wrap:normal;white-space:nowrap}
 .report svg.rd-d{display:none}.report svg.rd-m{display:block}
}
/* site-20261208-sultan-urgent: mobile booking bar, «what happens next», «prepare your session», form loaded state */
.zf-wrap.ld .zf-load{display:none}
.mbar{display:none}
@media (max-width:760px){
 .mbar{display:flex;position:fixed;inset-inline:0;bottom:0;z-index:30;padding:10px var(--gut) calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);border-top:1px solid var(--line);box-shadow:0 -10px 24px -18px rgba(0,0,0,.35);transition:transform .25s ease,visibility .25s}
 .mbar a{flex:1;display:flex;align-items:center;justify-content:center;min-height:50px;border-radius:4px;background:var(--ac);color:#fff;text-decoration:none;font-size:16px;font-weight:600;text-align:center}
 .mbar.off{transform:translateY(120%);visibility:hidden}
 body.has-mbar{padding-bottom:74px}
}
@media (prefers-reduced-motion:reduce){.mbar{transition:none}}
.nexth{font-size:15px;font-weight:600;margin:0 0 14px}
.next4{list-style:none;margin:0 0 var(--s4);padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s3);counter-reset:n}
.next4 li{counter-increment:n;border-top:2px solid var(--ac);padding-top:12px;font-size:16px;line-height:1.6;color:var(--ink2)}
.next4 li::before{content:counter(n);display:block;font-size:14px;font-weight:600;color:var(--ac);font-feature-settings:"tnum";margin-bottom:4px}
.bookv .nexth{color:#fff}
.bookv .next4 li{border-top-color:rgba(255,255,255,.55);color:#dfe6ef}
.bookv .next4 li::before{color:#fff}
.prep{max-width:860px}
.prep ol{list-style:none;margin:0;padding:0;counter-reset:p;border-top:1px solid var(--line2)}
.prep li{counter-increment:p;padding:18px 0;border-bottom:1px solid var(--line2)}
.prep label{display:block;font-weight:600;font-size:17px;margin-bottom:10px}
.prep label::before{content:counter(p) ". ";color:var(--ac);font-feature-settings:"tnum"}
.prep textarea{width:100%;min-height:72px;border:1px solid var(--line2);border-radius:4px;padding:12px 14px;font:inherit;font-size:16px;line-height:1.6;resize:vertical;background:#fff;color:var(--ink)}
.prep textarea:focus{outline:2px solid var(--ac);outline-offset:1px}
.prep .ctas{margin-top:var(--s4)}
.prep .perr{color:#b42318;font-size:15px;margin:12px 0 0}
.prepbox{background:#fff;color:var(--ink);border:1px solid var(--line);border-inline-start:3px solid var(--ac);border-radius:var(--r);padding:20px 22px;margin:0 0 var(--s3)}
.prepbox h3{font-size:18px;margin:0 0 6px}.prepbox p{margin:0 0 12px;font-size:15px;color:var(--ink2)}
.prepbox pre{white-space:pre-wrap;font:inherit;font-size:15px;line-height:1.7;background:var(--soft);border-radius:4px;padding:12px 14px;margin:0 0 14px;max-height:240px;overflow:auto}
.prepbox .ctas .btn{height:44px;font-size:15px}
.prepbox .ctas .btn,.bookv .prepbox .btn{margin-top:0}.bookv .prepbox .btn--ac{background:var(--ac);color:#fff;border-color:var(--ac)}.bookv .prepbox .btn--ghost2{background:#fff;color:var(--ac);border:1px solid var(--ac)}
@media (max-width:1000px){.next4{grid-template-columns:1fr 1fr}}
.split .next4{grid-template-columns:1fr 1fr}
@media (max-width:640px){.next4,.split .next4{grid-template-columns:1fr;gap:14px}}
"""

JS2 = r"""
document.querySelectorAll('form[data-mail]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
 const fd=new FormData(f);const subj=f.dataset.subject||'';let body='';
 f.querySelectorAll('[name]').forEach(el=>{if(el.type==='checkbox')return;const lab=el.closest('label');const k=lab?lab.firstChild.textContent.trim():el.name;if(el.value)body+=k+': '+el.value+'\n';});
 location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent(subj+(fd.get('name')?' — '+fd.get('name'):''))+'&body='+encodeURIComponent(body);}));
document.querySelectorAll('.mm a').forEach(a=>a.addEventListener('click',()=>{const d=a.closest('details');if(d)d.open=false}));
/* site-20261208-sultan-urgent: measurement, mobile booking bar, form loaded state, «prepare your session» */
(function(){
 var B=document.body,ON=B.getAttribute('data-ev')==='1';
 function track(n,p){try{(window.__calEv=window.__calEv||[]).push([n,p||{},Date.now()]);
  if(window.zaraz&&typeof window.zaraz.track==='function')window.zaraz.track(n.replace(/-/g,'_'),p||{});
  if(!ON)return;var f=document.createElement('iframe');f.hidden=true;f.tabIndex=-1;f.setAttribute('aria-hidden','true');f.title='ev';f.src='/ev/'+n;B.appendChild(f);setTimeout(function(){f.remove()},15000);}catch(e){}}
 window.calTrack=track;
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="#book"]');if(a)track('book-click',{src:a.getAttribute('data-src')||'link'});});
 var book=document.getElementById('book'),form=book&&book.querySelector('.zf-wrap'),bar=document.querySelector('.mbar');
 if(bar&&book)bar.querySelector('a').setAttribute('href','#book');
 if('IntersectionObserver' in window){
  var seen=false;
  if(form)new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting&&!seen){seen=true;track('form-open',{})}})},{threshold:.2}).observe(form);
  if(bar&&book)new IntersectionObserver(function(es){es.forEach(function(x){bar.classList.toggle('off',x.isIntersecting)})},{threshold:0}).observe(book);
 }
 document.querySelectorAll('.zf-wrap iframe').forEach(function(f){f.addEventListener('load',function(){var w=f.closest('.zf-wrap');if(w)w.classList.add('ld')})});
 var pf=document.getElementById('prepf');
 if(pf)pf.addEventListener('input',function(){var er=pf.querySelector('.perr');if(er)er.hidden=true});
 if(pf)pf.addEventListener('submit',function(e){e.preventDefault();var out=[];
  pf.querySelectorAll('textarea').forEach(function(t,i){var v=t.value.trim();if(v)out.push((i+1)+'. '+t.getAttribute('data-q')+'\n'+v)});
  var er=pf.querySelector('.perr');if(!out.length){if(er)er.hidden=false;return}
  var txt=out.join('\n\n'),ok=false;try{sessionStorage.setItem('calPrep',txt);ok=sessionStorage.getItem('calPrep')===txt}catch(x){}
  track('book-click',{src:'prep'});
  if(ok)location.href=pf.getAttribute('action');else location.href='mailto:'+pf.getAttribute('data-mail')+'?subject='+encodeURIComponent(pf.getAttribute('data-subject'))+'&body='+encodeURIComponent(txt);});
 var pb=document.querySelector('.prepbox'),saved=null;try{saved=sessionStorage.getItem('calPrep')}catch(x){}
 if(pb&&saved){pb.hidden=false;pb.querySelector('pre').textContent=saved;
  var m=pb.querySelector('a[data-mail]');if(m)m.href='mailto:'+m.getAttribute('data-mail')+'?subject='+encodeURIComponent(m.getAttribute('data-subject'))+'&body='+encodeURIComponent(saved);
  var c=pb.querySelector('button[data-copy]');if(c)c.addEventListener('click',function(){var done=function(){c.textContent=c.getAttribute('data-done')};
   if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(saved).then(done,function(){});else{var r=document.createRange();r.selectNodeContents(pb.querySelector('pre'));var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy');done()}catch(x){}}});}
})();
"""

# ---------- helpers ----------
CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>'

EMBLEM = {'holding': 'mono', 'consulting': 'consulting', 'retail': 'retail', 'realestate': 'realestate',
          'construction': 'construction', 'events': 'events', 'culture': 'culture'}

# وصف القطاع تحت الكلمة — مطابق لرأس الصفحات الرئيسية في src/home (القابضة بلا وصف)
EMBLEM_DESC = {'consulting': 'CONSULTING', 'retail': 'RETAIL', 'realestate': 'REAL ESTATE',
               'construction': 'CONSTRUCTION', 'events': 'EVENTS', 'culture': 'CULTURE'}

def logo_svg(label='CALAVERITE', key='holding'):
    # شعار «المحور والستة» المعتمد 17/12 (approvals/design-20261217-holding-emblem): أحادي للقابضة، ورأس القطاع وحده ملوّن في مواقع القطاعات
    # مصدر واحد للشعار في كل الصفحات المولّدة: رمز + كلمة + وصف، بلا نص جانبي (approvals/sites-logo-consistency-20261218)
    d = EMBLEM_DESC.get(key, '')
    return (f'<span class="lk"><img class="em" src="/i/em/e-{EMBLEM.get(key, "mono")}.svg" alt="" width="24" height="24">'
            f'<span class="wm"><svg viewBox="0 0 {core.LW} {core.LH}" role="img" aria-label="{label}"><path d="{core.LPATH}"/></svg>'
            + (f'<span class="ds" lang="en">{d}</span>' if d else '') + '</span></span>')

def icon_svg(bg, fg='#fff'):
    """أيقونة من الحرف الأول في الشعار الأصلي (C) — بدل حرف Arial."""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{bg}"/><svg x="12" y="12" width="40" height="40" viewBox="0 0 60 68" preserveAspectRatio="xMidYMid meet"><path fill="{fg}" d="{core.LPATH}"/></svg></svg>'

def surl(s, lang=None):
    """رابط القطاع: الاستشارات والتجزئة مواقع مستقلة؛ القطاعات الناشئة صفحات داخل القابضة (الخيار أ)."""
    lang = lang or core.L
    if s.get('slug'):
        return core.HOLD + ('' if lang == 'ar' else 'en/') + 'sectors/' + s['slug']
    return s['url'] + ('' if lang == 'ar' else 'en/')

def header2(site, nav, active, fname, cta=None):
    links = ''.join(f'<a href="{core.clean(h)}"{" aria-current=\"page\"" if h==active else ""}>{n}</a>' for h, n in nav)
    other = core.clean(f'en/{fname}' if core.L == 'ar' else f'../{fname}')
    lang = t(f'<a class="lang2" href="{other}" lang="ar" hreflang="ar">العربية</a>', f'<a class="lang2" href="{other}" lang="en" hreflang="en">English</a>')
    lang_m = lang.replace('class="lang2"', '')
    ctab = f'<a class="btn sm btn--ac" href="{cta[0]}">{cta[1]}</a>' if cta else ''
    ctam = f'<a class="btn btn--ac" href="{cta[0]}">{cta[1]}</a>' if cta else ''
    return f'''<header class="hdr"><div class="wrap">
<a class="brand" href="{core.clean('index.html')}" aria-label="{t(site['brand'][0],site['brand'][1])} — {t('Home','الرئيسية')}">{logo_svg(key=site['key'])}</a>
<nav class="nav2" aria-label="{t('Main','القائمة الرئيسية')}">{links}</nav>
<div class="hside">{lang}{ctab}<details class="mm"><summary>{t('Menu','القائمة')}</summary><div class="mmp"><nav aria-label="{t('Menu','القائمة')}">{links}{lang_m}</nav>{ctam}</div></details></div>
</div></header>'''

def group_links():
    from data import SECTORS
    hl = core.HOLD + ('' if core.L == 'ar' else 'en/')
    return f'<li><a href="{hl}">{t("Calaverite Holding","كالافيريت القابضة")}</a></li>' + ''.join(f'<li><a href="{surl(s)}">{t(*s["name"])}</a></li>' for s in SECTORS)

def footer2(site, nav, email):
    links = ''.join(f'<li><a href="{core.clean(h)}">{n}</a></li>' for h, n in nav)
    legal = ''.join(f'<a href="{core.clean(h)}">{n}</a>' for h, n in site.get('legal_links', []))
    addr = t("COLABS Narjis, Othman Bin Affan Road, Al Narjis, Riyadh 13324, Saudi Arabia", "كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324، المملكة العربية السعودية")
    return f'''<footer class="ftr"><div class="wrap"><div class="cols">
<div class="fl">{logo_svg(key=site['key'])}<p>{t(*site['brand_full'])}<br>{t(*site['brand_line']) + '<br>' if site.get('brand_line') else ''}{addr}</p></div>
<div><h4>{t("This site","هذا الموقع")}</h4><ul>{links}</ul></div>
<div><h4>{t("The Group","المجموعة")}</h4><ul>{group_links()}</ul></div>
<div><h4>{t("Company details","البيانات النظامية")}</h4><ul><li>{t("Unified CR No.","الرقم الموحد للسجل التجاري:")} <span class="en">7050541080</span></li><li>{t("VAT No.","الرقم الضريبي:")} <span class="en">313093608700003</span></li><li>{t("E-commerce authentication certificate for the VÉRITÉ online store (Saudi Business Center):","شهادة توثيق التجارة الإلكترونية لمتجر فيريت الإلكتروني (المركز السعودي للأعمال):")} <span class="en">0000353128</span></li><li><!--email_off--><a class="en" href="mailto:{email}">{email}</a><!--/email_off--></li><li><a href="https://x.com/calaverite_sa" rel="me noopener" target="_blank">{t("X","إكس")}: <span class="en">@calaverite_sa</span></a></li></ul></div>
</div><div class="legal2"><span>© 2026 {t("Calaverite Holding Company","شركة كالافيريت القابضة")}</span><span>{legal}</span></div></div></footer>'''

def beacon_tag():
    return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token":"{CF_BEACON_TOKEN}"}}\'></script>' if CF_BEACON_TOKEN else ''

def event_pages(root):
    """صفحات الأحداث الافتراضية /ev/<name>: يفتحها track() في إطار مخفي فيحسبها Cloudflare Web Analytics صفحةً مستقلة."""
    d = os.path.join(root, 'ev'); os.makedirs(d, exist_ok=True)
    for n in EVENTS:
        open(os.path.join(d, n + '.html'), 'w', encoding='utf-8').write(
            f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>ev {n}</title></head><body>{beacon_tag()}</body></html>')

# المواقع المشمولة الآن بتحسينات الظهور (x-default وsitemap بـhreflang): الاستشارات فقط حتى 22 ديسمبر 2026 (قرار التجميد)
SEO_NOW = {'consulting'}

def page2(site, fname, title, desc, active, body, nav, cta=None, extra_head='', after='', og_image=None, og_alt=None, og_type='website', ar_only=False):
    L = core.L
    lang_attr = 'ar' if L == 'ar' else 'en'; d = 'rtl' if L == 'ar' else 'ltr'
    slug = '' if fname == 'index.html' else fname[:-5]
    canon = site['url'] + ('' if L == 'ar' else 'en/') + slug
    alt_ar = site['url'] + slug; alt_en = site['url'] + 'en/' + slug
    depth = fname.count('/') + (0 if L == 'ar' else 1)
    pre = '../' * depth
    sub = 'arabic' if L == 'ar' else 'latin'
    pl = ''.join(f'<link rel="preload" href="{pre}fonts/plex-arabic-{sub}-{w}.woff2" as="font" type="font/woff2" crossorigin>' for w in (400, 600))
    beacon = beacon_tag()
    # x-default للعربي — موقع الاستشارات الآن، وبقية المواقع بعد 22 ديسمبر (webdev-20261207-presence-seo، الجولة 2)
    xdef = f'<link rel="alternate" hreflang="x-default" href="{alt_ar}">' if site['key'] in SEO_NOW else ''
    html = f'''<!doctype html><html lang="{lang_attr}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="en" href="{alt_en}">{xdef}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:image" content="{site['url']}img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{t(*site['brand_full'])}"><meta property="og:locale" content="{'ar_SA' if L=='ar' else 'en_GB'}"><meta property="og:site_name" content="Calaverite"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{site['url']}img/og.png"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="{pre}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{pre}img/icon.png"><script type="application/ld+json">{core.ld_json(site)}</script>
{pl}<link rel="stylesheet" href="{pre}styles.css?v={VER}"><style>:root{{--ac:{site['ac']};--ac2:{site['ac2']};--acs:{site['acs']}}}</style>{extra_head}</head>
<body class="{site.get('body_class','')}{' has-mbar' if after else ''}" data-ev="{'1' if CF_BEACON_TOKEN else ''}"><a class="visually-hidden" href="#main">{t('Skip to content','انتقل إلى المحتوى')}</a>{header2(site,nav,active,fname,cta)}<main id="main">{body}</main>{footer2(site,nav,site.get('mail','info@calaverite.sa'))}{after}<script defer src="{pre}main.js?v={VER}"></script>{site.get('extra_js','')}{beacon}</body></html>'''
    # خيارات اختيارية لصفحات المقالات (mkt-20261209-owner-guide-1) — لا تغيّر أي صفحة أخرى:
    # og_image: صورة مشاركة خاصة (مسار نسبي من جذر الموقع)، og_alt: وصفها، og_type: article،
    # ar_only: صفحة عربية فقط — بلا hreflang إنجليزي، وزر اللغة يذهب إلى الرئيسية الإنجليزية.
    if og_image:
        html = html.replace(f'content="{site["url"]}img/og.png"', f'content="{site["url"]}{og_image}"')
        if og_alt: html = html.replace(f'<meta property="og:image:alt" content="{t(*site["brand_full"])}">', f'<meta property="og:image:alt" content="{og_alt}">', 1)
    if og_type != 'website': html = html.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{og_type}">', 1)
    if ar_only:
        html = html.replace(f'<link rel="alternate" hreflang="en" href="{alt_en}">', '', 1)
        html = html.replace(f'href="{core.clean("en/" + fname)}"', 'href="/en/"')
    out = os.path.join(core.OUT, site['key'], '' if L == 'ar' else 'en', os.path.dirname(fname))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, os.path.basename(fname)), 'w', encoding='utf-8').write(html)

def base_css():
    """الطبقة الأساسية من core.CSS بلا طبقة الحركة السينمائية ولا خط Google."""
    c = core.CSS
    a = c.index('/* ===== cinematic 2026 layer ===== */'); b = c.index('/* ===== riyal, crumbs, IA ===== */')
    c = c[:a] + c[b:]
    c = c[:c.index('/* design-20261207-1')]
    return c

def notfound(site):
    """صفحة 404 حقيقية لكل لغة (tech-20261208-site-fixes 2): نص فقط بهوية الموقع، روابط مطلقة، أقل من 30KB.
    Cloudflare Pages يخدم أقرب 404.html بحالة 404 بدل الرئيسية بحالة 200 (soft-404)."""
    for L in ('ar', 'en'):
        core.L = L
        links = ' · '.join(f'<a href="{core.clean(h)}">{t(*n)}</a>' for h, n in site['nf_links'])
        html = f'''<!doctype html><html lang="{L}" dir="{'rtl' if L=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>{t("Page not found","الصفحة غير موجودة")} — {t(*site['brand_full'])}</title><link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/icon.png"><link rel="stylesheet" href="/styles.css?v={VER}"><style>:root{{--ac:{site['ac']};--ac2:{site['ac2']};--acs:{site['acs']}}}
.nf{{max-width:640px;padding:var(--s7) var(--gut)}}.nf .c{{font-size:15px;color:var(--muted);margin:0 0 var(--s2);font-feature-settings:"tnum"}}.nf h1{{font-size:40px;margin:0 0 var(--s2)}}.nf p{{color:var(--ink2);margin:0 0 var(--s4)}}.nf nav{{font-size:17px}}.nf nav a{{color:var(--ac);font-weight:500}}</style></head>
<body><header class="hdr"><div class="wrap"><a class="brand" href="{core.clean('index.html')}" aria-label="{t(*site['brand_full'])}">{logo_svg(key=site['key'])}</a><a class="lang2" href="{'/en/' if L=='ar' else '/'}" style="font-size:14px;text-decoration:none;color:var(--ink2)">{'English' if L=='ar' else 'العربية'}</a></div></header>
<main class="wrap nf"><p class="c">404</p><h1>{t("Page not found","الصفحة غير موجودة")}</h1><p>{t("The link you followed is unavailable or has moved.","الرابط الذي فتحته غير متاح أو تغيّر عنوانه.")}</p><nav aria-label="{t("Links","روابط")}">{links}</nav></main>{beacon_tag()}</body></html>'''
        d = os.path.join(core.OUT, site['key'], '' if L == 'ar' else 'en'); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, '404.html'), 'w', encoding='utf-8').write(html)

def finish2(site, pages, webp=()):
    root = os.path.join(core.OUT, site['key'])
    os.makedirs(root, exist_ok=True)
    open(os.path.join(root, 'styles.css'), 'w').write(font_css() + base_css() + CSS2)
    open(os.path.join(root, 'main.js'), 'w').write(JS2)
    shutil.copy(os.path.join(core.SRC, 'home', 'i', 'em', 'fav', site['key'] + '.svg'), os.path.join(root, 'favicon.svg')); shutil.copy(os.path.join(core.SRC, 'home', 'i', 'em', 'fav', site['key'] + '.ico'), os.path.join(root, 'favicon.ico'))
    fd = os.path.join(root, 'fonts'); os.makedirs(fd, exist_ok=True)
    for fn, _, _ in FACES: shutil.copy(os.path.join(FONT_DIR, fn), fd)
    shutil.copy(os.path.join(FONT_DIR, 'OFL.txt'), fd)
    imgd = os.path.join(root, 'img'); os.makedirs(imgd, exist_ok=True)
    for im in list(site.get('images', [])) + list(webp): shutil.copy(os.path.join(core.SRC, 'img', im), imgd)
    shutil.copy(os.path.join(core.SRC, 'img', 'og-' + site['key'] + '.png'), os.path.join(imgd, 'og.png'))
    shutil.copy(os.path.join(core.SRC, 'img', 'icon-' + site['key'] + '.png'), os.path.join(imgd, 'icon.png'))
    urls = []
    for f in pages:
        slug = '' if f == 'index.html' else f[:-5]
        urls += [site['url'] + slug, site['url'] + 'en/' + slug]
    if site['key'] in SEO_NOW:
        # sitemap بروابط hreflang عربي/إنجليزي وx-default (webdev-20261207-presence-seo، الجولة 2)
        ents = ''
        for f in pages:
            slug = '' if f == 'index.html' else f[:-5]
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{site["url"] + ("en/" if h == "en" else "") + slug}"/>' for h in ('ar', 'en', 'x-default'))
            for u in (site['url'] + slug, site['url'] + 'en/' + slug): ents += f'<url><loc>{u}</loc>{alts}</url>\n'
        open(os.path.join(root, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ents + '</urlset>\n')
    else:
        open(os.path.join(root, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
    open(os.path.join(root, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /ev/\nSitemap: {site["url"]}sitemap.xml\n')
    event_pages(root)
    # ترويسات الأمان (tech-20261208-site-fixes 3)؛ HSTS لاحقًا من إعدادات Cloudflare
    open(os.path.join(root, '_headers'), 'w').write('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Content-Security-Policy: frame-ancestors \'self\'\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/img/*\n  Cache-Control: public, max-age=2592000\n')
    if site.get('nf_links'): notfound(site)
    if site.get('redirects'): open(os.path.join(root, '_redirects'), 'w').write(site['redirects'])

# ---------- code-generated visuals (no stock photography) ----------
def _wrap_label(l):
    # وسم على سطرين عند « & » أو قبل «و» العطف، ليضيق عرض الرسم ويكبر خطه على الجوال (web-20261204-charts)
    import re
    return [p for p in re.split(r'(?<=&) | (?=و)', l) if p]

def radar(labels, vals, aria, navy='#1B3A5C', R=120, fs=18, cls='', wrap=False):
    cx, cy = 0, 0
    lines = [(_wrap_label(l) if wrap else [l]) for l in labels]
    lw = max(len(p) for i, ls in enumerate(lines) if i not in (0, 3) for p in ls) * fs * 0.47
    half = R + 22 + lw + 6
    top = R + 32 + 2.6 * fs
    def pt(i, r):
        a = -math.pi / 2 + i * math.pi / 3
        return cx + r * math.cos(a), cy + r * math.sin(a)
    g = ''.join('<polygon points="%s" fill="none" stroke="#d5dde8"/>' % ' '.join('%.1f,%.1f' % pt(i, R * l / 5) for i in range(6)) for l in range(1, 6))
    g += ''.join('<line x1="0" y1="0" x2="%.1f" y2="%.1f" stroke="#d5dde8"/>' % pt(i, R) for i in range(6))
    shp = ' '.join('%.1f,%.1f' % pt(i, R * v / 5) for i, v in enumerate(vals))
    weak = sorted(range(6), key=lambda i: vals[i])[:2]
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2.5"/>' % (pt(i, R * v / 5) + (('6.5', '#fff') if i in weak else ('4.5', navy)) + (navy,)) for i, v in enumerate(vals))
    txt = ''
    for i, (ls, v) in enumerate(zip(lines, vals)):
        x, y = pt(i, R + 22)
        anc = 'middle' if abs(x) < 5 else ('start' if x > 0 else 'end')
        ex = (len(ls) - 1) * fs * 1.2
        if anc == 'middle': y = y - 1.4 * fs - 6 - ex if y < 0 else y + fs + 8
        else: y -= fs * 0.55 + ex / 2
        txt += ''.join(f'<text x="{x:.1f}" y="{y+k*fs*1.2:.1f}" text-anchor="{anc}" font-size="{fs}" fill="#3a3a3c" font-family="Plex">{p}</text>' for k, p in enumerate(ls))
        txt += f'<text x="{x:.1f}" y="{y+len(ls)*fs*1.2:.1f}" text-anchor="{anc}" font-size="{fs}" font-weight="600" fill="{navy}" font-family="Plex">{v:.1f}</text>'
    return f'<svg class="{cls}" viewBox="{-half:.0f} {-top:.0f} {2*half:.0f} {2*top:.0f}" direction="ltr" role="img" aria-label="{aria}"><g class="shape-wrap">{g}<polygon class="shape" points="{shp}" fill="rgba(27,58,92,.14)" stroke="{navy}" stroke-width="2.5"/>{dots}</g>{txt}</svg>'

def facade_svg(aria, w=480, h=600, ink='#1d1d1f'):
    """واجهة حجرية بمداميك أفقية (حجر مقصوص بفواصل متناوبة) ونوافذ غائرة وظل جانبي — أحادية اللون ومولّدة بالكود."""
    o=[f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{aria}" preserveAspectRatio="xMidYMid slice"><defs>'
       '<linearGradient id="fst" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4f4f5"/><stop offset="1" stop-color="#dcdcdf"/></linearGradient>'
       '<linearGradient id="fwin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2c2e"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient>'
       '<linearGradient id="fsh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient></defs>'
       f'<rect width="{w}" height="{h}" fill="url(#fst)"/>']
    ch = 24; y = 0; r = 0
    while y < h:
        off = 0 if r % 2 == 0 else 46
        x = -off
        while x < w:
            bw = 92 if (r + int(x)) % 3 else 70
            o.append(f'<rect x="{x+1:.0f}" y="{y+1}" width="{bw-2}" height="{ch-2}" fill="#000" fill-opacity="{0.015 + 0.03 * ((r * 5 + int(x) // 23) % 3):.3f}"/>')
            o.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x:.0f}" y2="{y+ch}" stroke="#b9b9be" stroke-width="1"/>')
            x += bw
        o.append(f'<line x1="0" y1="{y+ch}" x2="{w}" y2="{y+ch}" stroke="#a9a9ae" stroke-width="1.4"/>')
        y += ch; r += 1
    # recessed windows: 3 columns x 4 floors, aligned to courses
    for fl in range(4):
        for c in range(3):
            wx = 66 + c * 128; wy = 72 + fl * 120
            o.append(f'<rect x="{wx-6}" y="{wy-6}" width="{76+12}" height="{72+12}" fill="#cfcfd3"/>')
            o.append(f'<rect x="{wx}" y="{wy}" width="76" height="72" fill="url(#fwin)"/>')
            o.append(f'<polygon points="{wx},{wy} {wx+76},{wy} {wx+64},{wy+12} {wx+12},{wy+12}" fill="#000" fill-opacity=".35"/>')
            o.append(f'<rect x="{wx-10}" y="{wy+72+4}" width="96" height="8" fill="#ededef" stroke="#a9a9ae"/>')
    o.append(f'<rect x="{w*0.72:.0f}" y="0" width="{w*0.28:.0f}" height="{h}" fill="url(#fsh)"/></svg>')
    return ''.join(o)

def logo_pattern_svg(aria, w=480, h=600, uid='lp'):
    """نقش مشتق من الشعار (site-20261208-sultan-urgent 2أ): الكلمة الشعارية مكررة في مداميك متناوبة بلون خافت،
    ومدماك واحد بالحبر الكامل — بلا صور مخزون، مولّد بالكود من مسار الشعار نفسه (يُعرَّف مرة واحدة ويُعاد استخدامه)."""
    lw, lh = int(core.LW), int(core.LH)
    sc = 0.62; rw = lw * sc; rh = lh * sc; gap = 30
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{aria}" preserveAspectRatio="xMidYMid slice"><defs><symbol id="{uid}" viewBox="0 0 {lw} {lh}"><path d="{core.LPATH}"/></symbol></defs>',
         f'<rect width="{w}" height="{h}" fill="#f5f5f7"/>']
    rows = int((h + gap) // (rh + gap)) + 1
    hi = rows // 2
    for r in range(rows):
        y = 28 + r * (rh + gap)
        off = (w - rw) / 2 if r == hi else -rw * (0.18 if r % 2 == 0 else 0.62)
        x = off
        while x < w:
            fill = '#000' if r == hi and x == off else ('#d8d8dd' if r % 3 == 0 else '#e6e6ea')
            o.append(f'<use href="#{uid}" x="{x:.1f}" y="{y:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="{fill}"/>')
            x += rw + 36
        o.append(f'<line x1="0" y1="{y + rh + gap/2:.1f}" x2="{w}" y2="{y + rh + gap/2:.1f}" stroke="#e3e3e7" stroke-width="1"/>')
    o.append('</svg>')
    return ''.join(o)

def motif_svg(kind, aria, ink='#1d1d1f', w=600, h=400):
    """رسوم القطاعات الأحادية المولّدة بالكود."""
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{aria}" preserveAspectRatio="xMidYMid slice"><rect width="{w}" height="{h}" fill="#f5f5f7"/>']
    if kind == 'realestate':
        # مخطط أراضٍ (منظر علوي): قطع وطرق، وقطعة واحدة مطوّرة
        o.append(f'<rect x="0" y="170" width="{w}" height="26" fill="#fff"/><rect x="250" y="0" width="26" height="{h}" fill="#fff"/>')
        o.append(f'<line x1="0" y1="183" x2="{w}" y2="183" stroke="{ink}" stroke-opacity=".35" stroke-dasharray="8 8"/><line x1="263" y1="0" x2="263" y2="{h}" stroke="{ink}" stroke-opacity=".35" stroke-dasharray="8 8"/>')
        blocks=[(20,20,220,140),(286,20,294,140),(20,206,220,174),(286,206,294,174)]
        for bi,(x,y,bw,bh) in enumerate(blocks):
            cols=3 if bw<250 else 4; rows=2
            pw=bw/cols; ph=bh/rows
            for r in range(rows):
                for c in range(cols):
                    px=x+c*pw; py=y+r*ph
                    dev=(bi==3 and r==0 and c in (1,2)) or (bi==0 and r==1 and c==0)
                    o.append(f'<rect x="{px+4:.1f}" y="{py+4:.1f}" width="{pw-8:.1f}" height="{ph-8:.1f}" fill="{ink if dev else "#fff"}" fill-opacity="{.88 if dev else 1}" stroke="{ink}" stroke-width="1.2"/>')
                    if dev:
                        for k in range(1,4):
                            o.append(f'<line x1="{px+4+k*(pw-8)/4:.1f}" y1="{py+10:.1f}" x2="{px+4+k*(pw-8)/4:.1f}" y2="{py+ph-10:.1f}" stroke="#fff" stroke-opacity=".5"/>')
    elif kind == 'construction':
        # هيكل إنشائي: أعمدة وجسور وتدعيم قطري في فتحتين — بلا شعارات ولا صور
        x0, x1, y0, y1, nb, nf = 60, 540, 70, 370, 8, 6
        bw = (x1 - x0) / nb; fh = (y1 - y0) / nf
        for j in range(nf):
            for i in (1, 6):
                xa = x0 + i * bw; ya = y0 + j * fh
                o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xa+bw:.1f}" y2="{ya+fh:.1f}" stroke="{ink}" stroke-width="1.3"/><line x1="{xa+bw:.1f}" y1="{ya:.1f}" x2="{xa:.1f}" y2="{ya+fh:.1f}" stroke="{ink}" stroke-width="1.3"/>')
        for i in range(nb + 1):
            o.append(f'<rect x="{x0+i*bw-3:.1f}" y="{y0}" width="6" height="{y1-y0}" fill="{ink}"/>')
        for j in range(nf + 1):
            o.append(f'<rect x="{x0-6}" y="{y0+j*fh-2.5:.1f}" width="{x1-x0+12}" height="5" fill="{ink}"/>')
        o.append(f'<rect x="0" y="{y1+2}" width="{w}" height="{h-y1}" fill="#e3e3e7"/>')
        for i in range(nb):
            o.append(f'<rect x="{x0+i*bw+8:.1f}" y="{y0+3*fh+8:.1f}" width="{bw-16:.1f}" height="{fh-16:.1f}" fill="{ink}" fill-opacity=".08"/>')
    elif kind == 'events':
        cx, cy = 300, 420
        for r in range(40, 460, 34):
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ink}" stroke-opacity="{max(.12, .9 - r/520):.2f}" stroke-width="1.4"/>')
        for a in range(-70, 71, 20):
            x = cx + 520 * math.sin(math.radians(a)); y = cy - 520 * math.cos(math.radians(a))
            o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{ink}" stroke-opacity=".18"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="{ink}"/>')
    elif kind == 'culture':
        # نجمة ثمانية (خاتم) بخطوط رفيعة — نقش هندسي عربي مولّد بالكود
        def sq(x, y, r, rot):
            return ' '.join('%.1f,%.1f' % (x + r * math.cos(rot + k * math.pi / 2), y + r * math.sin(rot + k * math.pi / 2)) for k in range(4))
        step = 82
        for j in range(-1, 6):
            for i in range(-1, 8):
                x = i * step + 50; y = j * step + 50
                hi = (i, j) in ((3, 1), (4, 2))
                for rot in (0, math.pi / 4):
                    o.append(f'<polygon points="{sq(x, y, 46, rot)}" fill="{ink if hi else "none"}" fill-opacity=".9" stroke="{ink}" stroke-width="1.2"/>')
                o.append(f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="{ink}" stroke-opacity=".5"/>')
    o.append('</svg>')
    return ''.join(o)
