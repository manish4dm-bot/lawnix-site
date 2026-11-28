"""Wrap the label's back-side artwork around the pole in the image-2 photo.
The band follows the pole's measured edges, with rounded ends and cylinder shading."""
import cv2, numpy as np
S='/private/tmp/claude-501/-Users-manishkumar/57d51a6e-0e14-47f3-8cf2-99191a948ccc/scratchpad/'
orig=cv2.imread('approved/03-hero-man-heavyduty.png').astype(np.float32); H,W=orig.shape[:2]
art=cv2.imread('.work/label-back.png'); art[167:212]=art[2,2]; art=art[8:192]
art=cv2.resize(art,(1900,int(184*1900/2364)),interpolation=cv2.INTER_AREA).astype(np.float32); ah,aw=art.shape[:2]
Mb=np.float32([1038.5,1163.5]); Mt=np.float32([1208,839]); d=(Mt-Mb)/np.linalg.norm(Mt-Mb); n=np.float32([-d[1],d[0]])
A0,A1=-45.0,571.0
up=lambda a:-34.8+0.0228*a          # measured pole/label edges (px across, along a)
lo=lambda a:33.8-0.0337*a
SS=4; x0,y0,x1,y1=960,560,1360,1260
xs,ys=np.meshgrid((np.arange((x1-x0)*SS)+0.5)/SS+x0,(np.arange((y1-y0)*SS)+0.5)/SS+y0)
a=(xs-Mb[0])*d[0]+(ys-Mb[1])*d[1]; off=(xs-Mb[0])*n[0]+(ys-Mb[1])*n[1]
hw=(lo(a)-up(a))/2; v=(off-(lo(a)+up(a))/2)/hw
arc=np.sqrt(np.clip(1-v*v,0,1)); b=0.34*hw                      # end caps bulge up the pole
inside=(np.abs(v)<=1)&(a>=A0+b*arc)&(a<=A1+b*arc)
# artwork coordinates (text follows the wrap curve)
aa=a-b*(arc-0.85); m0,m1=22.0,10.0
tx=(aa-(A0+m0))/((A1-m1)-(A0+m0))*aw; ty=(v/0.84*0.5+0.5)*ah
col=cv2.remap(art,tx.astype(np.float32),ty.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(18,19,19))
# cylinder shading: darker toward the edges, soft sun highlight on the upper-left side
k=0.42+0.62*arc; spec=np.exp(-((v+0.30)/0.17)**2)
col=col*k[...,None]*0.95+spec[...,None]*np.float32([46,44,42])
col=np.clip(col,0,255)
al=inside.astype(np.float32)
sm=lambda z:cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
col=sm(col); al=sm(al)
rng=np.random.default_rng(3); col+=rng.normal(0,2.2,col.shape[:2])[...,None]
col=cv2.GaussianBlur(col,(0,0),0.75); al=cv2.GaussianBlur(al,(0,0),0.7)
out=orig.copy(); roi=out[y0:y1,x0:x1]
# thin contact shadow on the steel just past each end of the label
sh=cv2.GaussianBlur(al,(0,0),2.5); roi*= (1-0.22*np.clip(sh-al,0,1))[...,None]
roi[:]=roi*(1-al[...,None])+col*al[...,None]
hero=np.clip(out,0,255)
# re-apply the approved hinge fix (no outside welds, shorter plates), keeping the label
ed=cv2.imread('photoreal/img3/weld/w-a.png').astype(np.float32)
wm=np.zeros((H,W),np.uint8); cv2.rectangle(wm,(500,1215),(1310,1740),255,-1); wm=cv2.GaussianBlur(wm,(0,0),22).astype(np.float32)/255
prot=np.zeros((H,W),np.float32); prot[y0:y1,x0:x1]=al; prot=cv2.GaussianBlur(cv2.dilate(prot,np.ones((25,25),np.uint8)),(0,0),4)
wm*=1-np.clip(prot,0,1)
res=np.clip(hero*(1-wm[...,None])+ed*wm[...,None],0,255).astype(np.uint8)
cv2.imwrite('approved/03-hero-man.png',res)
cv2.imwrite(S+'pole.jpg',res[540:1300,900:1420])
