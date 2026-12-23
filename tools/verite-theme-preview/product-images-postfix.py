"""Committee cleanup of gallery PNGs (run after compose.py): light floor slivers under the base,
and the flat label overhang on the three-quarter view."""
import numpy as np
from PIL import Image
P='/mnt/user-data/outputs/verite/product-images/'
SHADOW=np.array([60,56,52],np.float32)
for n in ['SIGNATURE','NOIR','ONYX','AURUM','EMBER']:
    for v in ['01_main_bottle+sample','02_front','03_three-quarter','04_cap-detail']:
        if v.startswith('04'): continue
        f=f'{P}{n}/gallery/{n}_{v}'
        a=np.asarray(Image.open(f+'.png')).astype(np.float32).copy()
        rgb,al=a[...,:3],a[...,3]
        mn=rgb.min(2)
        dark=(mn<60)&(al>230)
        H,W=al.shape
        y0=1985
        for x in range(W):
            d=np.where(dark[y0-60:2110,x])[0]
            low=y0-60+d.max() if d.size else y0
            seg=slice(max(low+1,y0),2130)
            light=(mn[seg,x]>68)&(al[seg,x]>30)
            rgb[seg,x][light]=SHADOW
            al[seg,x][light]=np.minimum(al[seg,x][light],14)
        if v.startswith('03'):
            L=861                      # body edge of the cylinder between the rings
            y1,y2=1248,1850
            band=slice(y1,y2)
            rows=np.arange(y1,y2)
            al[band,780:L]=np.where((mn[band,780:L]>55),0,al[band,780:L])
            lab=np.percentile(mn[band,L+20:L+320],75,axis=1)>150   # rows where the label is
            for i,y in enumerate(rows):
                if not lab[i]: continue
                al[y,780:L]=0
                al[y,L]=170
                al[y,L+1:L+11]=255
                for k,x in enumerate(range(L,L+11)):
                    t=1.0 if k<5 else max(0,1-(k-4)/7)
                    rgb[y,x]=rgb[y,x]*(1-t)+np.array([14,13,13])*t
                rgb[y,L+2:L+3]=np.array([92,90,88])   # thin glass highlight
        a[...,:3]=rgb; a[...,3]=al
        Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA').save(f+'.png',optimize=True)
        A=al[...,None]/255
        Image.fromarray(np.clip(rgb*A+255*(1-A),0,255).astype(np.uint8)).save(f+'_white.jpg',quality=95,subsampling=0)
    print(n,'ok')

# Committee: the narrow "5" of the 50 ML line on the three-quarter view reads as "1" when downscaled; add weight.
import cv2
for n in ['SIGNATURE','NOIR','ONYX','AURUM','EMBER']:
    f=f'{P}{n}/gallery/{n}_03_three-quarter'
    a=np.asarray(Image.open(f+'.png')).copy()
    reg=a[1793:1850,915:1165,:3]
    a[1793:1850,915:1165,:3]=cv2.erode(reg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
    Image.fromarray(a,'RGBA').save(f+'.png',optimize=True)
    A=a[...,3:].astype(np.float32)/255
    Image.fromarray(np.clip(a[...,:3]*A+255*(1-A),0,255).astype(np.uint8)).save(f+'_white.jpg',quality=95,subsampling=0)
