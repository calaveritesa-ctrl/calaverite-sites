import os, shutil, holding, consulting, sectors_sites
holding.build(); consulting.build(); sectors_sites.build()
# شعارات تواقيع البريد لكل القطاعات تُستضاف على موقع القابضة: calaverite.sa/img/mail/<key>.png
_src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img','mail')
_dst=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build','holding','img','mail')
os.makedirs(_dst,exist_ok=True)
for f in os.listdir(_src): shutil.copy(os.path.join(_src,f),_dst)
# وسائط التجزئة (تصاميم فيريت): src/media/retail/** -> build/retail/media/** (retail.calaverite.sa/media/...)
_ms=os.path.join(os.path.dirname(os.path.abspath(__file__)),'media','retail')
if os.path.isdir(_ms):
    shutil.copytree(_ms,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build','retail','media'),dirs_exist_ok=True)

# الصفحات الرئيسية الجديدة (approvals/design-20261217-sites-rebuild، اعتماد سلطان للنشر 17/12): src/home/** تحل محل الصفحات المولّدة
_home=os.path.join(os.path.dirname(os.path.abspath(__file__)),'home')
_build=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build')
if os.path.isdir(_home):
    for _site,_pages in {'holding':[('holding','index.html'),('realestate','sectors/real-estate.html'),('leadership','leadership.html'),('construction','sectors/construction.html'),('events','sectors/events.html'),('culture','sectors/culture.html')],'consulting':[('consulting','index.html')],'retail':[('retail','index.html')]}.items():
        for _srcdir,_dst in _pages: shutil.copy(os.path.join(_home,_srcdir,'index.html'),os.path.join(_build,_site,_dst))
        shutil.copytree(os.path.join(_home,'i'),os.path.join(_build,_site,'i'),dirs_exist_ok=True)
        _h=os.path.join(_build,_site,'_headers')
        if os.path.exists(_h): open(_h,'a').write('\n/i/*\n  Cache-Control: public, max-age=2592000\n')
# الواجهة السينمائية للقابضة (approvals/design-20261217-holding-cinematic، «تمام وانشر» سلطان 17/12): أصول القابضة فقط في /h/ ولا تُنسخ إلى مواقع القطاعات
_hs=os.path.join(_home,'h')
if os.path.isdir(_hs):
    shutil.copytree(_hs,os.path.join(_build,'holding','h'),dirs_exist_ok=True)
    open(os.path.join(_build,'holding','_headers'),'a').write('\n/h/*\n  Cache-Control: public, max-age=2592000\n')
print('built')
