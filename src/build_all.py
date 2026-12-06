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
print('built')
