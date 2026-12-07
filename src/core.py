import os, re, shutil, json
SRC=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(os.path.dirname(SRC),'build')
svg=open(os.path.join(SRC,'logo.svg')).read()
LW,LH=re.search(r'viewBox="0 0 (\d+) (\d+)"',svg).groups()
LPATH=re.search(r'd="([^"]+)"',svg).group(1)
L='ar'
def t(en,ar): return ar if L=='ar' else en
def logo(cls,sub):
    return f'<span class="logo {cls}"><svg viewBox="0 0 {LW} {LH}" role="img" aria-label="CALAVERITE"><path d="{LPATH}"/></svg><small>{sub}</small></span>'
HOLD='https://calaverite.sa/'
RIYAL=open(os.path.join(SRC,'riyal_path.txt')).read().strip()
def sar(): return f'<svg class="sar" viewBox="0 -960 916 1024" role="img" aria-label="{t("Saudi riyal","ريال سعودي")}"><path transform="scale(1,-1)" d="{RIYAL}"/></svg>'
def money(n): return f'<span class="money" dir="ltr">{sar()}<bdi>{n}</bdi></span>'
def crumbs(items):
    return '<nav class="crumbs" aria-label="'+t("Breadcrumb","مسار الصفحة")+'">'+'<i>/</i>'.join(f'<a href="{h}">{n}</a>' if h else f'<span>{n}</span>' for h,n in items)+'</nav>'
def phero(cr,eyebrow,title,tag='',lead=''):
    return f'''<section class="hero phero"><div class="wrap">{crumbs(cr)}<p class="eyebrow">{eyebrow}</p><h1 class="cine-letters">{title}</h1>{f'<p class="tag">{tag}</p>' if tag else ''}{f'<p class="lead">{lead}</p>' if lead else ''}</div></section>'''
CSS=r"""
.visually-hidden{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
:root{--ink:#1d1d1f;--ink2:#424245;--muted:#6e6e73;--line:#e5e5ea;--line2:#d2d2d7;--soft:#f5f5f7;--bg:#fff;--r:22px;--ac:#1d1d1f;--ac2:#000;--acs:#f5f5f7}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.9 -apple-system,"SF Pro Text","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
[lang=en] body,body[lang=en]{line-height:1.7}
h1,h2,h3,h4{font-family:-apple-system,"SF Pro Display","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif;color:var(--ink);margin:0}
a{color:inherit}img{max-width:100%;display:block}
.wrap{max-width:1140px;margin:0 auto;padding:0 24px}
.logo{display:inline-flex;flex-direction:column;align-items:center;gap:4px;line-height:1;text-decoration:none}
.logo svg{display:block;fill:var(--ac);height:auto}
.logo small{font:500 7px/1 -apple-system,"SF Pro Text","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif;letter-spacing:.42em;color:var(--muted);direction:ltr;padding-left:.42em;white-space:nowrap}
.logo--nav svg{width:128px}.logo--md svg{width:168px}.logo--md small{font-size:8.5px}
.logo--hero svg{width:min(560px,80vw)}.logo--hero small{font-size:13px;margin-top:10px}
.site-header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.82);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(0,0,0,.06)}
.site-header::before{content:"";display:block;height:3px;background:var(--ac)}
.site-header .wrap{display:flex;align-items:center;justify-content:space-between;height:56px;gap:20px}
.site-header nav{display:flex;gap:28px;font-size:13px}
.site-header nav a{text-decoration:none;color:var(--ink2);white-space:nowrap}
.site-header nav a:hover{color:var(--ink)}
.site-header nav a[aria-current]{color:var(--ink);font-weight:700}
.lang{font-size:13px;text-decoration:none;border:1px solid var(--line2);border-radius:999px;padding:6px 14px;white-space:nowrap}
.burger{display:none;background:none;border:0;padding:6px;cursor:pointer}
.burger span{display:block;width:20px;height:1.5px;background:var(--ink);margin:5px 0}
.mnav{display:none;border-top:1px solid var(--line);padding:10px 24px 20px;background:#fff}
.mnav a{display:block;padding:10px 0;text-decoration:none;border-bottom:1px solid var(--line)}
.mnav.open{display:block}
.eyebrow{font-size:13px;color:var(--ac);font-weight:600;margin:0 0 14px;letter-spacing:.01em}
.hero{padding:96px 0 72px}
.hero--center{text-align:center}
.hero--center .lead{margin-inline:auto}
.hero .grid{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.hero h1{font-size:56px;line-height:1.3;font-weight:700;letter-spacing:-.01em}
.hero .tag{font-size:26px;color:var(--ink2);font-weight:500;margin:12px 0 18px;line-height:1.5}
.lead{font-size:19px;color:var(--ink2);margin:0 0 30px;max-width:620px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border-radius:999px;padding:13px 24px;font-weight:600;font-size:15px;line-height:1.2;font-family:inherit;text-decoration:none;cursor:pointer;border:1px solid transparent;transition:.2s;text-align:center}
.btn--ac{background:var(--ac);color:#fff}.btn--ac:hover{background:var(--ac2)}
.btn--line{border-color:var(--line2);color:var(--ink);background:#fff}.btn--line:hover{border-color:var(--ink)}
.btn--light{background:#fff;color:var(--ink)}
.btn--ghost{border-color:rgba(255,255,255,.4);color:#fff;background:transparent}
.btn-row{display:flex;gap:10px;flex-wrap:wrap}
.hero--center .btn-row{justify-content:center}
.facts{display:flex;gap:22px;flex-wrap:wrap;margin:26px 0 0;font-size:14px;color:var(--ink2);padding:0;list-style:none}
.facts li::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--ac);margin-inline-end:8px;vertical-align:middle}
.memo{background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 30px 60px -30px rgba(0,0,0,.25);padding:26px;position:relative}
.memo .pill{position:absolute;top:-13px;inset-inline-start:22px;background:var(--acs);border:1px solid var(--line);border-radius:999px;font-size:11px;padding:3px 12px;color:var(--ink2)}
.memo-head{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--ac);padding-bottom:12px;margin-bottom:10px;gap:10px}
.memo-head b{font-size:17px}.memo-head span{font-size:12px;color:var(--muted)}
.memo h4{margin:14px 0 4px;font-size:13px}
.memo p{margin:0;font-size:14px;color:var(--ink2);line-height:1.8}
.memo .box{background:var(--acs);border-radius:12px;padding:12px 14px;margin-top:12px}
.memo ol{margin:4px 0 0;padding-inline-start:20px;font-size:14px;color:var(--ink2)}
.memo .row{display:flex;justify-content:space-between;gap:10px;font-size:14px;color:var(--ink2);padding:9px 0;border-bottom:1px solid var(--line)}
.memo .row b{color:var(--ac)}
.memo-foot{margin-top:14px;font-size:12px;color:var(--muted)}
.banner{border-radius:28px;overflow:hidden;height:440px;background-size:cover;background-position:center 40%;filter:grayscale(1)}
section.band{padding:110px 0}
section.soft{background:var(--soft)}
section.tint{background:var(--acs)}
section.dark{background:var(--ac);color:#fff}section.dark h2,section.dark h3{color:#fff}section.dark .sub,section.dark p{color:rgba(255,255,255,.75)}
section.black{background:#000;color:#fff;padding:150px 0;text-align:center}
section.black p{font-size:44px;line-height:1.5;font-weight:700;margin:0;font-family:-apple-system,"SF Pro Display","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif}
section.black p span{color:#6e6e73}
h2{font-size:46px;line-height:1.35;font-weight:700;letter-spacing:-.01em}
.sub{font-size:19px;color:var(--ink2);margin:14px 0 0;max-width:720px}
.head{margin-bottom:56px}.head.center{text-align:center}.head.center .sub{margin-inline:auto}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:32px}
.card .k{font-size:13px;color:var(--ac);font-weight:600}
.card h3{font-size:23px;margin:8px 0 10px;line-height:1.4}
.card p{margin:0;color:var(--ink2)}
.card ul{margin:12px 0 0;padding-inline-start:20px;color:var(--ink2)}
.card .more{display:inline-block;margin-top:18px;font-weight:600;font-size:15px;text-decoration:none;color:var(--ac)}
.card--ac{background:var(--ac);border-color:var(--ac);color:#fff}.card--ac h3{color:#fff}.card--ac p,.card--ac .k,.card--ac li,.card--ac ul{color:rgba(255,255,255,.85)}.card--ac .more{color:#fff}
.sector{display:grid;grid-template-columns:1fr 1fr;gap:0;border:1px solid var(--line);border-radius:28px;overflow:hidden;background:#fff;margin-bottom:22px}
.sector .img{min-height:320px;background-size:cover;background-position:center;filter:grayscale(1);transition:filter .4s}
.sector:hover .img{filter:grayscale(0)}
.sector .txt{padding:44px;display:flex;flex-direction:column;justify-content:center}
.sector .k{font-size:13px;color:var(--muted)}
.sector h3{font-size:30px;margin:8px 0 12px}
.sector p{margin:0 0 20px;color:var(--ink2)}
.sector .sw{display:inline-block;width:28px;height:6px;border-radius:6px;margin-bottom:14px}
.sector .brand{border-top:1px solid var(--line);margin-top:4px;padding-top:16px;font-size:14px;color:var(--ink2)}
.sector .brand b{display:block;color:var(--ink);font-size:15px}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.stat{border-top:2px solid var(--ac);padding-top:18px}
.stat b{display:block;font-size:52px;line-height:1.1;font-weight:700;font-family:-apple-system,"SF Pro Display",sans-serif}
.stat span{color:var(--ink2);font-size:15px}
.list{border-top:1px solid var(--line2)}
.list .it{display:grid;grid-template-columns:1fr 1.4fr;gap:24px;padding:24px 0;border-bottom:1px solid var(--line2)}
.list .it h3{font-size:20px}
.list .it p{margin:0;color:var(--ink2)}
.list .it q{display:block;color:var(--muted);font-size:15px;margin-top:6px}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.step{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:26px 22px}
.step .n{font-size:13px;color:var(--ac);font-weight:700;letter-spacing:.08em}
.step h3{font-size:19px;margin:10px 0 8px;line-height:1.4}
.step p{margin:0;font-size:15px;color:var(--ink2);line-height:1.8}
.pairs{border-top:1px solid var(--line2)}
.pair{display:grid;grid-template-columns:1fr 44px 1fr;align-items:center;gap:18px;padding:22px 0;border-bottom:1px solid var(--line2)}
.pair .was{color:var(--muted)}.pair .now{font-weight:600}
.pair .arw{width:44px;height:44px;border-radius:50%;background:var(--acs);display:grid;place-items:center}
.pair .arw svg{width:18px;height:18px;stroke:var(--ac)}
[dir=ltr] .pair .arw svg{transform:scaleX(-1)}
.pairs-head{display:grid;grid-template-columns:1fr 44px 1fr;gap:18px;font-size:13px;color:var(--muted);font-weight:600;padding-bottom:12px}
.fees{display:grid;gap:16px}
.fee{border:1px solid var(--line);border-radius:var(--r);padding:28px 24px;background:#fff;display:flex;flex-direction:column}
.fee.feat{border:2px solid var(--ac)}
.fee .sz{font-size:13px;color:var(--muted);font-weight:600}
.fee h3{font-size:20px;margin:6px 0 16px}
.fee .amt{font-size:36px;font-weight:700;line-height:1}
.fee .amt small{font-size:14px;font-weight:500;color:var(--muted)}
.fee .save{font-size:13px;color:var(--ac);font-weight:600;margin-top:8px}
.fee .vat{font-size:12px;color:var(--muted);margin-top:8px}
.fee ul{padding-inline-start:18px;color:var(--ink2);font-size:15px;margin:16px 0 22px;flex:1}
.diag{margin-top:16px;background:var(--ac);color:#fff;border-radius:var(--r);padding:30px 34px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.diag b{font-size:22px}.diag p{margin:4px 0 0;color:rgba(255,255,255,.75);font-size:15px}
.terms3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}
.terms3 div{background:var(--soft);border-radius:16px;padding:18px 20px;font-size:14px;color:var(--ink2)}
.terms3 b{display:block;color:var(--ink);font-size:15px;margin-bottom:4px}
.faq{max-width:860px}
.faq details{border-bottom:1px solid var(--line2);padding:22px 0}
.faq summary{cursor:pointer;font-size:19px;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-weight:300;font-size:24px;line-height:1;color:var(--ac)}
.faq details[open] summary::after{content:"−"}
.faq p{margin:10px 0 0;color:var(--ink2)}
.quiz{background:#fff;border:1px solid var(--line);border-radius:28px;padding:40px;max-width:820px;margin:0 auto;box-shadow:0 30px 60px -40px rgba(0,0,0,.25)}
.prog{display:flex;gap:5px;margin-bottom:28px}.prog i{flex:1;height:4px;border-radius:4px;background:var(--line)}.prog i.on{background:var(--ac)}
.qn{font-size:13px;color:var(--muted)}
.q h3{font-size:26px;line-height:1.5;margin:6px 0 24px}
.opts{display:grid;gap:10px}
.opt{display:flex;justify-content:space-between;align-items:center;gap:12px;border:1px solid var(--line2);border-radius:14px;padding:16px 20px;background:#fff;cursor:pointer;font:500 17px/1.4 inherit;color:var(--ink);text-align:start;transition:.15s}
.opt:hover{border-color:var(--ac);background:var(--acs)}
.opt::after{content:"";flex:none;width:18px;height:18px;border-radius:50%;border:1.5px solid var(--line2)}
.back{background:none;border:0;color:var(--muted);font:inherit;font-size:14px;cursor:pointer;margin-top:18px;padding:0}
.res-top{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center}
.ring{width:150px;height:150px}
.res-top .lvl{font-size:28px;font-weight:700;line-height:1.4}
.res-top p{margin:6px 0 0;color:var(--ink2)}
.res h4{font-size:17px;margin:32px 0 12px}
.drains{display:grid;gap:10px}
.drain{display:grid;grid-template-columns:28px 1fr;gap:12px;background:var(--acs);border-radius:14px;padding:14px 16px}
.drain i{font-style:normal;width:28px;height:28px;border-radius:50%;background:var(--ac);color:#fff;display:grid;place-items:center;font-size:13px;font-weight:700}
.drain b{display:block}.drain span{color:var(--ink2);font-size:15px}
.minis{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:22px 0 26px}
.mini{border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.mini span{font-size:13px;color:var(--muted)}.mini b{display:block;font-size:21px;margin-top:2px}
.note{font-size:12px;color:var(--muted);margin:18px 0 0}
.form{background:#fff;color:var(--ink);border-radius:var(--r);padding:32px;display:grid;gap:14px}
.form label{display:grid;gap:6px;font-size:14px;font-weight:600}
.form input,.form select,.form textarea{font:inherit;font-weight:400;border:1px solid var(--line2);border-radius:12px;padding:12px 14px;background:var(--soft);color:var(--ink);width:100%}
.form textarea{min-height:110px;resize:vertical}
.form .two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.form .consent{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:13px;color:var(--ink2)}
.form .consent input{width:auto;margin-top:4px}
.form .done{background:var(--acs);border-radius:12px;padding:12px 14px;font-size:14px}.form .done .fb p{margin:8px 0}.form .done .fb .btn{padding:9px 18px;font-size:14px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.kv{display:grid;gap:18px}.kv div span{display:block;font-size:13px;color:var(--muted)}.kv div b{font-weight:600}
.legal{max-width:820px;margin:0 auto}
.legal h2{font-size:22px;margin:36px 0 10px}
.legal p,.legal li{color:var(--ink2)}
.legal .meta{color:var(--muted);font-size:14px}
.legal-note{background:var(--soft);border-radius:12px;padding:12px 16px;font-size:14px;color:var(--ink2)}
.person{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px;align-items:start}
.person .ph{border-radius:28px;overflow:hidden;filter:grayscale(1);background:var(--soft)}
.person .role{font-size:14px;color:var(--ac);font-weight:600}
.person h2{font-size:38px;margin:6px 0 4px}
.person .org{color:var(--muted);margin-bottom:24px}
.person p{color:var(--ink2)}
.tl{border-inline-start:2px solid var(--line2);margin:10px 0 0;padding-inline-start:24px}
.tl div{position:relative;padding:0 0 26px}
.tl div::before{content:"";position:absolute;inset-inline-start:-31px;top:8px;width:12px;height:12px;border-radius:50%;background:#fff;border:2px solid var(--ac)}
.tl small{color:var(--muted);font-weight:600;direction:ltr;display:inline-block}
.tl b{display:block;font-size:17px}.tl span{display:block;color:var(--ink2);font-size:15px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{border:1px solid var(--line2);background:#fff;border-radius:999px;padding:9px 18px;font-size:15px}
.cta{text-align:center}.cta h2{max-width:780px;margin:0 auto}.cta .sub{margin:14px auto 34px}.cta .btn-row{justify-content:center}
footer{background:var(--soft);padding:56px 0 28px;font-size:13px;color:var(--ink2)}
.foot{display:grid;grid-template-columns:1.2fr 1.6fr 1fr;gap:40px;padding-bottom:36px;border-bottom:1px solid var(--line2)}
.foot p{margin:8px 0 0}.foot b{color:var(--ink);font-size:14px}
.foot nav{display:grid;gap:8px;justify-items:start}.foot nav a{text-decoration:none}
.foot-bottom{display:flex;justify-content:space-between;padding-top:20px;color:var(--muted);flex-wrap:wrap;gap:10px}
.foot-bottom a{text-decoration:none}
.group{font-size:12px;color:var(--muted);margin-top:14px}
.group a{color:var(--ink2)}
@media (max-width:1000px){.site-header nav{display:none}.burger{display:block}.hero .grid,.split,.person{grid-template-columns:1fr}.steps{grid-template-columns:1fr 1fr}.grid4{grid-template-columns:1fr 1fr}.foot{grid-template-columns:1fr}.sector{grid-template-columns:1fr}.sector .img{min-height:220px}}
@media (max-width:640px){.wrap{padding:0 16px}.hero{padding:56px 0 48px}.hero h1{font-size:36px}.hero .tag{font-size:20px}h2{font-size:30px}section.band{padding:72px 0}section.black{padding:90px 0}section.black p{font-size:28px}.grid2,.grid3,.grid4,.minis,.terms3,.stats,.form .two{grid-template-columns:1fr}.steps{grid-template-columns:1fr}.banner{height:240px;border-radius:20px}.pair,.pairs-head{grid-template-columns:1fr;gap:6px}.pair .arw,.pairs-head{display:none}.quiz{padding:24px 18px}.q h3{font-size:21px}.res-top{grid-template-columns:1fr;justify-items:center;text-align:center}.diag{padding:24px}.list .it{grid-template-columns:1fr;gap:6px}.sector .txt{padding:28px}.card{padding:26px}.stat b{font-size:40px}.lang{padding:5px 10px}}

/* ===== cinematic 2026 layer ===== */
.progress{position:fixed;top:0;inset-inline-start:0;height:3px;width:0;background:var(--ac);z-index:60;transition:width .1s linear}
.reveal{opacity:0;transform:translateY(34px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.reveal.in{opacity:1;transform:none}
.cine{position:relative;min-height:100vh;min-height:100svh;display:grid;place-items:center;overflow:hidden;background:#000;color:#fff;text-align:center;margin-top:-59px}
.cine .bg{position:absolute;inset:-4%;background-size:cover;background-position:center;filter:grayscale(1) contrast(1.05) brightness(.62);transform:scale(1.12);animation:kb 14s cubic-bezier(.16,1,.3,1) forwards;will-change:transform}
@keyframes kb{to{transform:scale(1)}}
.cine::before{content:"";position:absolute;inset:0;z-index:1;background:radial-gradient(60% 50% at 50% 60%,color-mix(in srgb,var(--ac) 38%,transparent),transparent 70%),linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,.15) 40%,rgba(0,0,0,.85) 100%)}
.cine .in-wrap{position:relative;z-index:2;padding:120px 24px 90px;max-width:980px}
.cine .eyebrow{color:rgba(255,255,255,.72);letter-spacing:.18em;font-weight:500;text-transform:uppercase;font-size:12px}
.cine h1{color:#fff;font-size:clamp(40px,7vw,92px);line-height:1.12;font-weight:700;letter-spacing:-.02em;margin:0}
.cine .tag{color:rgba(255,255,255,.82);font-size:clamp(18px,2.2vw,26px);margin:22px auto 34px;max-width:760px}
.cine .logo svg{fill:#fff}.cine .logo small{color:rgba(255,255,255,.7)}
.cine .btn-row{justify-content:center}
.cine .btn--line{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.35);color:#fff;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
.cine .btn--line:hover{background:rgba(255,255,255,.16);border-color:#fff}
.cine .btn--ac{box-shadow:0 18px 40px -16px color-mix(in srgb,var(--ac) 80%,#000)}
.cine .scroll-hint{position:absolute;bottom:28px;left:50%;transform:translateX(-50%);z-index:2;width:22px;height:36px;border:1.5px solid rgba(255,255,255,.5);border-radius:12px}
.cine .scroll-hint::after{content:"";position:absolute;left:50%;top:7px;width:3px;height:7px;border-radius:2px;background:#fff;transform:translateX(-50%);animation:sh 1.8s infinite}
@keyframes sh{0%{opacity:0;top:6px}40%{opacity:1}100%{opacity:0;top:18px}}
.cine-letters span{display:inline-block;opacity:0;transform:translateY(.4em);filter:blur(8px);animation:lt 1.1s cubic-bezier(.16,1,.3,1) forwards}
@keyframes lt{to{opacity:1;transform:none;filter:none}}
body.has-cine .site-header{position:fixed;inset-inline:0;background:transparent;border-bottom-color:transparent;backdrop-filter:none;-webkit-backdrop-filter:none;transition:background .4s,border-color .4s}
body.has-cine .site-header:not(.scrolled) nav a,body.has-cine .site-header:not(.scrolled) .lang{color:rgba(255,255,255,.85)}
body.has-cine .site-header:not(.scrolled) nav a[aria-current]{color:#fff}
body.has-cine .site-header:not(.scrolled) .lang{border-color:rgba(255,255,255,.35)}
body.has-cine .site-header:not(.scrolled) .logo svg{fill:#fff}
body.has-cine .site-header:not(.scrolled) .logo small{color:rgba(255,255,255,.7)}
body.has-cine .site-header:not(.scrolled) .burger span{background:#fff}
body.has-cine .site-header.scrolled{background:rgba(255,255,255,.78);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom-color:rgba(0,0,0,.06)}
.hero{position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;width:900px;height:900px;border-radius:50%;top:-420px;inset-inline-end:-260px;background:radial-gradient(closest-side,color-mix(in srgb,var(--ac) 16%,transparent),transparent);pointer-events:none;animation:drift 18s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate(-80px,60px) scale(1.1)}}
.hero>.wrap{position:relative}
.zoomwrap{padding:0 24px}
.banner{transform-origin:center;will-change:transform}
.memo{transition:transform .6s cubic-bezier(.16,1,.3,1),box-shadow .6s}
.memo:hover{transform:translateY(-6px) rotate(-.3deg);box-shadow:0 40px 80px -30px rgba(0,0,0,.35)}
.card,.step,.fee{transition:transform .5s cubic-bezier(.16,1,.3,1),box-shadow .5s,border-color .5s}
.card:hover,.step:hover,.fee:hover{transform:translateY(-6px);box-shadow:0 30px 60px -36px rgba(0,0,0,.35);border-color:color-mix(in srgb,var(--ac) 35%,var(--line))}
.sector{transition:transform .6s cubic-bezier(.16,1,.3,1),box-shadow .6s}
.sector:hover{transform:translateY(-6px);box-shadow:0 40px 80px -40px rgba(0,0,0,.35)}
.sector .img{transition:filter .8s,transform 1.2s cubic-bezier(.16,1,.3,1)}
.sector:hover .img{transform:scale(1.04)}
section.black .words span{color:#3a3a3c;transition:color .3s}
section.black .words span.on{color:#fff}
.marquee{overflow:hidden;border-block:1px solid var(--line);padding:22px 0;background:#fff}
.marquee .track{display:flex;gap:56px;width:max-content;animation:mq 38s linear infinite}
.marquee span{font:700 clamp(22px,3vw,40px)/1 -apple-system,"SF Pro Display","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif;color:var(--ink);white-space:nowrap;opacity:.9}
.marquee span i{font-style:normal;color:var(--muted);margin-inline-start:56px}
@keyframes mq{to{transform:translateX(-50%)}}
[dir=rtl] .marquee .track{animation-name:mqr}
@keyframes mqr{to{transform:translateX(50%)}}
.stat b{background:linear-gradient(180deg,var(--ink),color-mix(in srgb,var(--ac) 70%,var(--ink)));-webkit-background-clip:text;background-clip:text;color:transparent}
section.dark{position:relative;overflow:hidden}
section.dark::before{content:"";position:absolute;width:700px;height:700px;border-radius:50%;bottom:-360px;inset-inline-start:-200px;background:radial-gradient(closest-side,rgba(255,255,255,.12),transparent);pointer-events:none}
section.dark>.wrap{position:relative}
@media (max-width:640px){.cine .in-wrap{padding:110px 16px 80px}.zoomwrap{padding:0 16px}.hero::before{width:520px;height:520px;top:-260px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}.cine-letters span{opacity:1;transform:none;filter:none}}
/* ===== riyal, crumbs, IA ===== */
.sar{display:inline-block;width:.86em;height:.96em;fill:currentColor;vertical-align:-.1em;flex:none}
.money{display:inline-flex;align-items:baseline;gap:.22em;white-space:nowrap;unicode-bidi:isolate}
.money .sar{align-self:center}
.fee .amt .money{gap:.16em}
.crumbs{font-size:13px;color:var(--muted);margin:0 0 26px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.crumbs a{text-decoration:none;color:var(--muted)}.crumbs a:hover{color:var(--ink)}.crumbs i{font-style:normal;opacity:.5}.crumbs span{color:var(--ink2)}
.phero{padding:84px 0 64px}.phero h1{font-size:clamp(38px,5.4vw,64px);line-height:1.22;max-width:900px}.phero .tag{max-width:820px}
.svc{display:grid;grid-template-columns:.9fr 1.1fr;gap:48px;padding:48px 0;border-top:1px solid var(--line2)}
.svc:last-child{border-bottom:1px solid var(--line2)}
.svc .n{font-size:13px;color:var(--ac);font-weight:700;letter-spacing:.08em}
.svc h3{font-size:28px;margin:8px 0 10px;line-height:1.35}
.svc p{margin:0;color:var(--ink2)}
.svc ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.svc li{background:var(--soft);border-radius:14px;padding:14px 18px;color:var(--ink);font-weight:500;display:flex;gap:12px;align-items:flex-start}
.svc li::before{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:var(--ac);margin-top:.7em}
.svc .lbl{font-size:13px;color:var(--muted);font-weight:600;margin-bottom:12px}
.tbl{width:100%;border-collapse:collapse;font-size:16px}
.tbl th,.tbl td{text-align:start;padding:18px 16px;border-bottom:1px solid var(--line2);vertical-align:top}
.tbl thead th{font-size:13px;color:var(--muted);font-weight:600}
.tbl tbody th{font-weight:600;color:var(--ink);width:22%}
.tbl td{color:var(--ink2)}
.tblwrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r);background:#fff;padding:6px 10px}
.pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:2px solid var(--ac)}
.pillars>div{padding:28px 28px 0 0}[dir=rtl] .pillars>div{padding:28px 0 0 28px}
.pillars .n{font-size:13px;color:var(--ac);font-weight:700}
.pillars h3{font-size:22px;margin:8px 0 8px}.pillars p{margin:0;color:var(--ink2)}
.linkrow{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:22px 0;border-bottom:1px solid var(--line2);text-decoration:none}
.linkrow h3{font-size:22px}.linkrow p{margin:4px 0 0;color:var(--ink2);font-size:15px}
.linkrow .go{flex:none;width:44px;height:44px;border-radius:50%;border:1px solid var(--line2);display:grid;place-items:center;transition:.3s}
.linkrow:hover .go{background:var(--ac);border-color:var(--ac);color:#fff}
.org{display:grid;gap:14px}
.org .top{justify-self:center;background:#1d1d1f;color:#fff;border-radius:16px;padding:16px 28px;font-weight:700;text-align:center}
.org .kids{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;position:relative;padding-top:22px;border-top:1px solid var(--line2)}
.org .kids a{border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;background:#fff;border-top:4px solid var(--c);transition:.3s}
.org .kids a:hover{transform:translateY(-4px);box-shadow:0 20px 40px -26px rgba(0,0,0,.35)}
.org .kids b{display:block}.org .kids span{font-size:13px;color:var(--muted)}
.foot{grid-template-columns:1.3fr 1fr 1fr 1.2fr}
.foot .col b{display:block;margin-bottom:10px}
.foot .col a{display:block;text-decoration:none;padding:3px 0;color:var(--ink2)}.foot .col a:hover{color:var(--ink)}
.foot .col a.me{color:var(--ink);font-weight:600}
.foot .reg p{margin:4px 0 0}
@media (max-width:1000px){.svc{grid-template-columns:1fr;gap:20px}.pillars{grid-template-columns:1fr}.pillars>div,[dir=rtl] .pillars>div{padding:24px 0 0}.org .kids{grid-template-columns:1fr 1fr}.foot{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.phero{padding:48px 0 36px}.svc{padding:34px 0}.svc h3{font-size:23px}.org .kids{grid-template-columns:1fr}.foot{grid-template-columns:1fr}.tbl{font-size:14px}.tbl th,.tbl td{padding:14px 10px}}

/* ===== sector design languages ===== */
.maison{font:500 44px/1 -apple-system,"SF Pro Display","IBM Plex Sans","Segoe UI",Helvetica,Arial,sans-serif;letter-spacing:.42em;color:var(--ac);padding-inline-start:.42em}
.st-luxe .eyebrow,.st-invest .eyebrow,.st-advisory .eyebrow{text-transform:uppercase;letter-spacing:.22em;font-size:11px;font-weight:600}
[dir=rtl] .st-luxe .eyebrow,[dir=rtl] .st-invest .eyebrow,[dir=rtl] .st-advisory .eyebrow{letter-spacing:.02em;font-size:13px}
.st-luxe h1,.st-luxe h2{font-weight:500;letter-spacing:.01em}
.st-luxe .btn{border-radius:0;letter-spacing:.16em;text-transform:uppercase;font-size:12px;padding:16px 32px}
[dir=rtl] .st-luxe .btn{letter-spacing:0;font-size:14px}
.st-luxe .card,.st-luxe .step,.st-luxe .form,.st-luxe .tblwrap,.st-luxe .svc li{border-radius:0}
.st-luxe section.band{padding:140px 0}
.st-luxe .cine .bg{filter:grayscale(1) contrast(1.15) brightness(.5)}
.st-invest .card,.st-invest .step,.st-invest .form,.st-invest .svc li,.st-advisory .card,.st-advisory .step,.st-advisory .fee,.st-advisory .memo,.st-advisory .form,.st-advisory .tblwrap,.st-advisory .quiz{border-radius:6px}
.st-invest .btn,.st-advisory .btn{border-radius:4px}
.st-invest .steps,.st-build .steps{gap:0;border-top:2px solid var(--ink)}
.st-invest .step,.st-build .step{border:0;border-inline-end:1px solid var(--line);border-radius:0;background:transparent}
.st-invest .step:last-child,.st-build .step:last-child{border-inline-end:0}
.st-build h1,.st-build h2{font-weight:800;letter-spacing:-.02em}
.st-build .btn{border-radius:2px;font-weight:700}
.st-build .card,.st-build .form,.st-build .svc li{border-radius:2px}
.st-build .step .n,.st-invest .step .n{font-size:34px;letter-spacing:-.02em;color:var(--ac)}
.st-build .svc .n{font-size:44px;line-height:1}
.st-show .cine::before{background:radial-gradient(70% 60% at 30% 70%,color-mix(in srgb,var(--ac) 65%,transparent),transparent 70%),radial-gradient(50% 50% at 80% 20%,color-mix(in srgb,var(--ac2) 55%,transparent),transparent 70%),linear-gradient(180deg,rgba(0,0,0,.3),rgba(0,0,0,.85))}
.st-show .card,.st-show .step{border-radius:28px}
.st-advisory h2{font-weight:600}
@media (max-width:1000px){.st-invest .step,.st-build .step{border-inline-end:0;border-bottom:1px solid var(--line)}}

/* sector logos on holding */
.slogo{margin-bottom:16px}.slogo .logo{align-items:flex-start}.slogo .logo svg{width:150px}[dir=rtl] .slogo .logo{align-items:flex-end}
.lwall{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.lwall a{background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:46px 20px;text-decoration:none;transition:background .4s}
.lwall a span{font-size:14px;color:var(--muted)}
.lwall a:hover{background:color-mix(in srgb,var(--ac) 7%,#fff)}
.lwall .logo svg{width:170px}
.org .top .logo svg{fill:#fff}.org .top .logo small{color:rgba(255,255,255,.7)}.org .top{padding:20px 30px}
.org .kids a .logo{margin-bottom:10px}.org .kids a .logo svg{width:112px}
@media (max-width:640px){.lwall{grid-template-columns:1fr 1fr}.lwall a{padding:30px 10px}.lwall .logo svg{width:120px}}
"""
JS=r"""
document.querySelectorAll('.burger').forEach(b=>b.onclick=()=>document.querySelector('.mnav').classList.toggle('open'));
document.querySelectorAll('form[data-mail]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
 const fd=new FormData(f);const subj=f.dataset.subject||'';let body='';
 f.querySelectorAll('[name]').forEach(el=>{if(el.type==='checkbox')return;const lab=el.closest('label');const k=lab?lab.firstChild.textContent.trim():el.name;if(el.value)body+=k+': '+el.value+'\n';});
 const S=subj+(fd.get('name')?' — '+fd.get('name'):'');
 location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent(S)+'&body='+encodeURIComponent(body);
 const d=f.querySelector('.done');if(d){d.hidden=false;const AR=document.documentElement.lang==='ar';
  if(!d.querySelector('.fb')){const w=document.createElement('div');w.className='fb';
   w.innerHTML='<p>'+(AR?'إن لم يفتح تطبيق البريد، انسخ طلبك وأرسله إلى ':'If your email app did not open, copy your request and send it to ')+'<a href="mailto:'+f.dataset.mail+'">'+f.dataset.mail+'</a></p><button type="button" class="btn btn--line">'+(AR?'نسخ الطلب':'Copy request')+'</button>';
   d.appendChild(w);const b=w.querySelector('button');b.onclick=()=>{const txt=S+'\n\n'+body;(navigator.clipboard?navigator.clipboard.writeText(txt):Promise.reject()).then(()=>{b.textContent=AR?'تم النسخ ✓':'Copied ✓'}).catch(()=>{const ta=document.createElement('textarea');ta.value=txt;w.appendChild(ta);ta.select();try{document.execCommand('copy');b.textContent=AR?'تم النسخ ✓':'Copied ✓'}catch(e){}ta.remove()})};}}}));

(function(){const R=matchMedia('(prefers-reduced-motion: reduce)').matches;
const bar=document.querySelector('.progress');const hd=document.querySelector('.site-header');
const banners=[...document.querySelectorAll('.banner')];const words=[...document.querySelectorAll('section.black .words')];
words.forEach(w=>{w.innerHTML=w.textContent.trim().split(/\s+/).map(x=>'<span>'+x+'</span>').join(' ')});
function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;if(bar)bar.style.width=(h>0?y/h*100:0)+'%';
 if(hd)hd.classList.toggle('scrolled',y>40);
 if(!R)banners.forEach(b=>{const r=b.getBoundingClientRect();const p=Math.min(1,Math.max(0,1-(r.top/innerHeight)));b.style.transform='scale('+(0.9+0.1*p)+')';});
 words.forEach(w=>{const r=w.getBoundingClientRect();const p=Math.min(1,Math.max(0,(innerHeight*0.85-r.top)/(r.height+innerHeight*0.35)));const sp=w.querySelectorAll('span');const n=Math.round(p*sp.length);sp.forEach((s,i)=>s.classList.toggle('on',i<n||R));});}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
const els=document.querySelectorAll('.svc,.pillars>div,.linkrow,.org .kids a,.tblwrap,.head,.card,.step,.sector,.fee,.pair,.stat,.list .it,.faq details,.memo,.quiz,.form,.diag,.gmap,.terms3>div,.person>div,.chips span,.kv>div,.legal>*');
if(R||!('IntersectionObserver' in window)){els.forEach(e=>e.classList.add('reveal','in'));}else{
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{rootMargin:'0px 0px -8% 0px'});
 els.forEach(e=>{const sib=[...e.parentElement.children].indexOf(e);e.classList.add('reveal');e.style.transitionDelay=Math.min(sib,6)*70+'ms';io.observe(e);});}
document.querySelectorAll('[data-count]').forEach(el=>{const to=+el.dataset.count,pre=el.dataset.pre||'',suf=el.dataset.suf||'';if(R){el.textContent=pre+to.toLocaleString('en-US')+suf;return;}
 const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();const t0=performance.now(),d=1600;(function f(t){const p=Math.min(1,(t-t0)/d),e=1-Math.pow(1-p,3);el.textContent=pre+Math.round(to*e).toLocaleString('en-US')+suf;if(p<1)requestAnimationFrame(f)})(t0)});io.observe(el);});
document.querySelectorAll('.cine-letters').forEach(h=>{if(R)return;const txt=h.textContent;h.innerHTML=txt.split(/(\s+)/).map((w,i)=>/\s/.test(w)?w:'<span style="animation-delay:'+(120+i*60)+'ms">'+w+'</span>').join('');});
})();
window.addEventListener('load',function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 try{if(window.Lenis){const l=new Lenis({lerp:.085,anchors:true});(function raf(t){l.raf(t);requestAnimationFrame(raf)})(performance.now());if(window.ScrollTrigger)l.on('scroll',ScrollTrigger.update);}}catch(e){}
 try{if(window.gsap&&window.ScrollTrigger){gsap.registerPlugin(ScrollTrigger);
  document.querySelectorAll('.cine').forEach(c=>{const w=c.querySelector('.in-wrap');if(w)gsap.to(w,{yPercent:-22,opacity:0,ease:'none',scrollTrigger:{trigger:c,start:'top top',end:'bottom top',scrub:true}});});
  document.querySelectorAll('.svc .n,.step .n').forEach(n=>gsap.from(n,{y:30,opacity:0,duration:1,ease:'power3.out',scrollTrigger:{trigger:n,start:'top 90%'}}));
  document.querySelectorAll('.phero h1').forEach(h=>gsap.from(h,{letterSpacing:'.04em',duration:1.6,ease:'power3.out'}));
 }}catch(e){}
});
"""
def clean(h,lang=None):
    """رابط داخلي نظيف: services.html → /services (أو /en/services)، index.html → / — بلا قفزة تحويل (tech-20261206-redirects)."""
    if not h or h.startswith(('http','#','/','mailto:')): return h
    lang=lang or L
    base,_,frag=h.partition('#')
    if base.startswith('en/'): lang='en'; base=base[3:]
    elif base.startswith('../'): lang='ar'; base=base[3:]
    pre='/' if lang=='ar' else '/en/'
    slug='' if base in ('index.html','') else base[:-5] if base.endswith('.html') else base
    return pre+slug+('#'+frag if frag else '')
def header(site,nav,active,fname):
    links="".join(f'<a href="{clean(h)}"{" aria-current=\"page\"" if h==active else ""}>{n}</a>' for h,n in nav)
    other=clean(f'en/{fname}' if L=='ar' else f'../{fname}')
    lang=t(f'<a class="lang" href="{other}" lang="ar" hreflang="ar">العربية</a>',f'<a class="lang" href="{other}" lang="en" hreflang="en">English</a>')
    return f'''<header class="site-header"><div class="wrap">
<a href="{clean('index.html')}" aria-label="{t("Home","الرئيسية")}">{logo("logo--nav",site["sub"])}</a>
<nav aria-label="{t("Main","القائمة الرئيسية")}">{links}</nav>
<div style="display:flex;gap:8px;align-items:center">{lang}<button class="burger" aria-label="{t("Menu","القائمة")}"><span></span><span></span></button></div>
</div><div class="mnav">{links}</div></header>'''
def footer(site,nav):
    from data import SECTORS
    legal=site.get('legal_links',[])
    leg=" · ".join(f'<a href="{clean(h)}">{n}</a>' for h,n in legal) if legal else ''
    links="".join(f'<a href="{clean(h)}">{n}</a>' for h,n in nav)
    def u(x): return x+('' if L=='ar' else 'en/')
    grp=f'<a href="{u(HOLD)}"{" class=me" if site["key"]=="holding" else ""}>{t("CALAVERITE Holding","كالافيريت القابضة")}</a>'+"".join(f'<a href="{u(s["url"])}"{" class=me" if s["key"]==site["key"] else ""}>{t(*s["name"])}</a>' for s in SECTORS)+f'<a href="{u(HOLD)}careers">{t("Join us","انضم إلينا")}</a>'
    return f'''<footer><div class="wrap">
<div class="foot">
<div>{logo("logo--md",site["sub"])}<p>{t("Riyadh · Kingdom of Saudi Arabia","الرياض · المملكة العربية السعودية")}</p></div>
<nav class="col" aria-label="{t("This site","روابط الموقع")}"><b>{t("This site","هذا الموقع")}</b>{links}</nav>
<nav class="col" aria-label="{t("The Group","المجموعة")}"><b>{t("The Group","المجموعة")}</b>{grp}</nav>
<div class="col reg"><b>{t("CALAVERITE Holding Company","شركة كالافيريت القابضة")}</b><p>{t("Unified CR No.","الرقم الموحد للسجل التجاري:")} 7050541080</p><p>{t("VAT No.","الرقم الضريبي:")} 313093608700003</p><p>{t("Collabs Al Narjis, Othman bin Affan Rd, Al Narjis, Riyadh 13324","كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324")}</p></div>
</div>
<div class="foot-bottom"><span>© 2026 {t("CALAVERITE. All rights reserved.","كالافيريت. جميع الحقوق محفوظة.")}</span><span>{leg}</span><span>{t("Saudi Arabia","السعودية")}</span></div>
</div></footer>'''
ZOHO_FORM_URL="https://forms.zoho.com/sultancalav1/form/Untitled/formperma/wwh3JuNwXO-XubRnVViKw6kSsGOtlzAgW2nFTNuw7OY"
def zoho_form(note=""):
    """Shared Zoho contact form (approved by Sultan 5 Dec 2026). Submissions notify sultan@calaverite.sa."""
    title=t("Contact form — CALAVERITE","نموذج التواصل — كالافيريت")
    n=f'<p class="zf-note" style="color:var(--muted);font-size:14px;margin:0 0 12px">{note}</p>' if note else ''
    return f'''<div class="zf-wrap" style="border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff">{n}<iframe title="{title}" aria-label="{title}" src="{ZOHO_FORM_URL}" loading="lazy" style="width:100%;min-height:1080px;border:0;display:block"></iframe>
<p style="font-size:13px;color:var(--muted);padding:10px 16px;margin:0">{t("Form not loading?","النموذج لا يظهر؟")} <a href="{ZOHO_FORM_URL}" target="_blank" rel="noopener">{t("Open it in a new tab","افتحه في صفحة مستقلة")} ↗</a></p></div>'''

# الملف الموحّد (NAP) منسوخ حرفيًا من templates/brand_profile_master — لا يُعدَّل إلا بقرار سلطان (webdev-20261207-presence-seo).
# sameAs: الحسابات المسجّلة فقط في presence_registry (status «مسجّل»).
BRAND={
 'address':{'ar':'كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324، المملكة العربية السعودية','en':'COLABS Narjis, Othman Bin Affan Road, Al Narjis, Riyadh 13324, Saudi Arabia'},
 'holding':dict(name_ar='شركة كالافيريت القابضة',name_en='Calaverite Holding Company',brand_ar='كالافيريت القابضة',brand_en='Calaverite Holding',email='info@calaverite.sa',url='https://calaverite.sa/',
  long_ar='كالافيريت القابضة مجموعة سعودية مقرها الرياض، تبني قطاعات متخصصة تعمل كل منها باستقلالية وبمعايير مهنية عالية: الاستشارات الإدارية، والتجزئة والعلامات، والعقار، والفعاليات والتجارب، والثقافة والصناعات الإبداعية، والإنشاءات.',
  long_en='Calaverite Holding is a Saudi group headquartered in Riyadh. It builds specialised sectors, each run independently to high professional standards: management consulting, retail and brands, real estate, events and experiences, culture and creative industries, and construction.',sameAs=[]),
 'consulting':dict(name_ar='كالافيريت للاستشارات الإدارية',name_en='Calaverite Consulting',email='consulting@calaverite.sa',url='https://consulting.calaverite.sa/',logo='https://calaverite.sa/img/mail/consulting.png',
  long_ar='كالافيريت للاستشارات الإدارية، أحد قطاعات كالافيريت القابضة، تعمل مع رواد الأعمال والمنشآت الصغيرة والمتوسطة والشركات العائلية والجهات الحكومية وشبه الحكومية في المملكة. نبدأ بجلسة، نشخّص ونقيّم، ثم نطوّر: من تشخيص الوضع وتقييم المنشأة إلى التحول التشغيلي والحوكمة والهيكلة وتأسيس الأعمال.',
  long_en='Calaverite Consulting, a division of Calaverite Holding, works with founders, SMEs, family businesses and public-sector entities across Saudi Arabia. We start with a session, diagnose and assess, then improve: from business diagnostics and assessment to operational transformation, governance, restructuring and business setup.',
  services_ar=['الجلسة الاستشارية','التشخيص والتقييم','عضوية كالافيريت الاستشارية','التحول التشغيلي','تأسيس الأعمال','الحوكمة والهيكلة التنظيمية','السياسات والإجراءات','دراسات الجدوى'],
  services_en=['Advisory Session','Business Diagnostic & Assessment','Calaverite Advisory Membership','Operational Transformation','Business Setup','Governance & Organisational Design','Policies & Procedures','Feasibility Studies'],
  sameAs=['https://x.com/calaverite_sa']),
}
def _addr(lang):
    return {"@type":"PostalAddress","streetAddress":BRAND['address'][lang].split('، الرياض')[0] if lang=='ar' else 'COLABS Narjis, Othman Bin Affan Road, Al Narjis',"addressLocality":t("Riyadh","الرياض"),"postalCode":"13324","addressCountry":"SA"}
def ld_json(site):
    import json as _j
    from data import SECTORS
    lang='ar' if L=='ar' else 'en'
    H=BRAND['holding']; parent={"@type":"Organization","name":H['name_'+lang],"url":H['url']}
    if site['key']=='holding':
        d={"@context":"https://schema.org","@type":"Organization","@id":H['url']+"#org","name":H['name_'+lang],"alternateName":[H['brand_ar'],H['brand_en'],H['name_en' if lang=='ar' else 'name_ar']],"url":H['url'],"logo":H['url']+"img/icon.png","email":H['email'],"description":H['long_'+lang],"foundingDate":"2025-07-01","address":_addr(lang),"inLanguage":lang,
           "subOrganization":[{"@type":"Organization","name":t("Calaverite "+s['name'][0],"كالافيريت — "+s['name'][1]),"url":s['url']} for s in SECTORS]}
    elif site['key']=='consulting':
        C=BRAND['consulting']
        d={"@context":"https://schema.org","@type":"ProfessionalService","@id":C['url']+"#org","name":C['name_'+lang],"alternateName":C['name_en' if lang=='ar' else 'name_ar'],"url":C['url'],"logo":C['logo'],"image":C['url']+"img/og.png","email":C['email'],"description":C['long_'+lang],"address":_addr(lang),"areaServed":{"@type":"Country","name":t("Saudi Arabia","المملكة العربية السعودية")},"inLanguage":lang,"parentOrganization":parent,
           "knowsAbout":C['services_'+lang],"sameAs":C['sameAs']}
    else:
        d={"@context":"https://schema.org","@type":"Organization","@id":site['url']+"#org","name":t("Calaverite "+site['name'][0],"كالافيريت — "+site['name'][1]),"url":site['url'],"logo":site['url']+"img/icon.png","description":t(*site['desc']),"email":site.get('mail') or H['email'],"address":_addr(lang),"inLanguage":lang,"parentOrganization":parent}
    return _j.dumps(d,ensure_ascii=False).replace('</','<\\/')
def page(site,fname,title,desc,active,body,nav):
    lang_attr='ar' if L=='ar' else 'en'; d='rtl' if L=='ar' else 'ltr'
    base=site['url']+('' if L=='ar' else 'en/')
    canon=base+('' if fname=='index.html' else fname.replace('.html',''))
    alt_ar=site['url']+('' if fname=='index.html' else fname.replace('.html',''))
    alt_en=site['url']+'en/'+('' if fname=='index.html' else fname.replace('.html',''))
    pre='' if L=='ar' else '../'
    ac=site['ac']; ac2=site['ac2']; acs=site['acs']
    html=f'''<!doctype html><html lang="{lang_attr}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="x-default" href="{alt_ar}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta name="theme-color" content="{ac}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{site['url']}img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'ar_SA' if L=='ar' else 'en_US'}"><meta property="og:site_name" content="CALAVERITE"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{site['url']}img/og.png"><link rel="apple-touch-icon" href="{pre}img/icon.png"><script type="application/ld+json">{ld_json(site)}</script>
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}styles.css?v=20261206a"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.css"><style>:root{{--ac:{ac};--ac2:{ac2};--acs:{acs}}}</style></head>
<body class="{('has-cine ' if '<section class="cine">' in body else '')+site.get('body_class','')}"><div class="progress" aria-hidden="true"></div>{header(site,nav,active,fname)}<main>{body}</main>{footer(site,nav)}<script defer src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script><script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script><script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script><script defer src="{pre}main.js?v=20261205a"></script>{site.get("extra_js","")}</body></html>'''
    sub='' if L=='ar' else 'en'
    p=os.path.join(OUT,site['key'],sub); os.makedirs(p,exist_ok=True)
    open(os.path.join(p,fname),'w',encoding='utf-8').write(html)
def finish(site,pages):
    root=os.path.join(OUT,site['key'])
    open(os.path.join(root,'styles.css'),'w').write(CSS)
    open(os.path.join(root,'main.js'),'w').write(JS)
    fav=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{site["ac"]}"/><text x="32" y="44" font-family="Arial" font-weight="700" font-size="34" fill="#fff" text-anchor="middle">C</text></svg>'
    open(os.path.join(root,'favicon.svg'),'w').write(fav)
    imgd=os.path.join(root,'img'); os.makedirs(imgd,exist_ok=True)
    for im in site.get('images',[]): shutil.copy(os.path.join(SRC,'img',im),imgd)
    shutil.copy(os.path.join(SRC,'img','og-'+site['key']+'.png'),os.path.join(imgd,'og.png')); shutil.copy(os.path.join(SRC,'img','icon-'+site['key']+'.png'),os.path.join(imgd,'icon.png'))
    urls=[]
    for f in pages:
        slug='' if f=='index.html' else f.replace('.html','')
        urls+= [site['url']+slug, site['url']+'en/'+slug]
    # sitemap بروابط hreflang عربي/إنجليزي وx-default للعربي (webdev-20261207-presence-seo)
    def alts(slug): return (f'<xhtml:link rel="alternate" hreflang="ar" href="{site["url"]+slug}"/>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{site["url"]+"en/"+slug}"/>'
        f'<xhtml:link rel="alternate" hreflang="x-default" href="{site["url"]+slug}"/>')
    ents=''
    for f in pages:
        slug='' if f=='index.html' else f.replace('.html','')
        for u in (site['url']+slug, site['url']+'en/'+slug): ents+=f'<url><loc>{u}</loc>{alts(slug)}</url>\n'
    open(os.path.join(root,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+ents+'</urlset>\n')
    open(os.path.join(root,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {site["url"]}sitemap.xml\n')
    if site.get('redirects'): open(os.path.join(root,'_redirects'),'w').write(site['redirects'])
def md(txt):
    out=[];inlist=False
    for line in txt.strip().split('\n'):
        line=line.strip()
        if not line: continue
        line=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',line)
        if line.startswith('- '):
            if not inlist: out.append('<ul>');inlist=True
            out.append('<li>'+line[2:]+'</li>');continue
        if inlist: out.append('</ul>');inlist=False
        if line.startswith('## '): out.append('<h2>'+line[3:]+'</h2>')
        elif line.startswith('آخر تحديث') : out.append('<p class="meta">'+line+'</p>')
        else: out.append('<p>'+line+'</p>')
    if inlist: out.append('</ul>')
    return '\n'.join(out)
