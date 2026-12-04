"""Escena 1 '¿GASOLINA CARA?' (0.00-1.75 s) — 100% CPU en el box (Modal charlyfavela5 en pausa).
Base: foto nueva 1080x1920 (calidad META). Capas: placa (inpaint OpenCV) + carro (hull de pixeles lima) animado 2.5D
(se acerca y frena con distancia) + Rafael recortado (rembg u2net_human_seg) encima + banner + subtítulo.
Uso: python build_escena1.py VERSION S0 FRENO_T"""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rembg import remove, new_session
V=sys.argv[1]; S0=float(sys.argv[2]); TSTOP=float(sys.argv[3]); SF=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
W,H,FPS,DUR=1080,1920,30,1.75
src=np.array(Image.open('foto_nueva_1080x1920.png').convert('RGB'))
import os
if not os.path.exists('mask_rafael.png'):
    m=remove(Image.fromarray(src),session=new_session('u2net_human_seg'),only_mask=True); m.save('mask_rafael.png')
hm=np.array(Image.open('mask_rafael.png').convert('L')).astype(np.float32)/255
fg=hm.copy(); fg[1305:,:]=1.0                     # piso, silla, piernas: estáticos
# carro: hull de pixeles lima + llantas
hsv=cv2.cvtColor(src,cv2.COLOR_RGB2HSV)
lime=((hsv[...,0]>25)&(hsv[...,0]<45)&(hsv[...,1]>120)&(hsv[...,2]>90)).astype(np.uint8)
lime[:760]=0; lime[1310:]=0; lime[:, :250]=0; lime[:, 950:]=0
n,lab,st,_=cv2.connectedComponentsWithStats(lime); big=np.zeros_like(lime)
for i in range(1,n):
    if st[i,4]>400: big[lab==i]=1
pts=np.column_stack(np.where(big>0))[:,::-1]
pts=np.vstack([pts,[[292,1300],[908,1300]]]).astype(np.int32)
car=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(car,cv2.convexHull(pts),255)
car=cv2.GaussianBlur(car,(7,7),0).astype(np.float32)/255
ys,xs=np.where(car>0.5); top,bot,cx=ys.min(),ys.max(),(xs.min()+xs.max())/2
# placa sin carro ni Rafael
hole=((car>0.05)|(hm>0.05)).astype(np.uint8)*255; hole=cv2.dilate(hole,np.ones((15,15),np.uint8))
hole[1305:]=0
plate=cv2.inpaint(src,hole,25,cv2.INPAINT_TELEA)
if os.environ.get('PLATE')=='mirror':   # relleno espejo por fila desde los bordes del hueco
    for y in range(H):
        xs_=np.where(hole[y]>0)[0]
        if len(xs_)==0: continue
        xl,xr=xs_.min(),xs_.max(); mid=(xl+xr)//2
        for x in range(xl,mid+1):
            sx=xl-(x-xl)-1
            if sx>=0: plate[y,x]=src[y,sx]
        for x in range(mid+1,xr+1):
            sx=xr+(xr-x)+1
            if sx<W: plate[y,x]=src[y,sx]
plate=cv2.GaussianBlur(plate,(0,0),2)*(hole[...,None]>0)+plate*(hole[...,None]==0)
plate=plate.astype(np.uint8)
if os.environ.get('PLACAS')=='qwen':   # placas Qwen-Image-Edit-2511: A = sin Rafael (con carro), B = sin Rafael ni carro
    pa=np.array(Image.open('placa_A.png').convert('RGB')); pb=np.array(Image.open('placa_B.png').convert('RGB'))
    plate=pb; src_car=pa
    hsvA=cv2.cvtColor(pa,cv2.COLOR_RGB2HSV)
    limeA=((hsvA[...,0]>25)&(hsvA[...,0]<45)&(hsvA[...,1]>120)&(hsvA[...,2]>90)).astype(np.uint8)
    limeA[:600]=0; limeA[1500:]=0
    n,lab,st,_=cv2.connectedComponentsWithStats(limeA); k=1+np.argmax(st[1:,4])
    x0,y0,ww,hh=st[k,0],st[k,1],st[k,2],st[k,3]
    bigA=((lab==k)|((lab>0)&(np.abs(lab-k)>=0))).astype(np.uint8)
    bigA[:y0]=0; bigA[:, :x0]=0; bigA[:, x0+ww:]=0
    pts=np.column_stack(np.where(bigA>0))[:,::-1]
    TB=int(os.environ.get('TIRE_BOTTOM', y0+hh+40))
    pts=np.vstack([pts,[[x0+15,TB],[x0+ww-15,TB]]]).astype(np.int32)
    cm_=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(cm_,cv2.convexHull(pts),255)
    car=cv2.GaussianBlur(cm_,(5,5),0).astype(np.float32)/255
    ys,xs=np.where(car>0.5); top,bot,cx=ys.min(),ys.max(),(xs.min()+xs.max())/2
    d2=np.abs(src.astype(np.int16)-pb.astype(np.int16)).sum(2)
    low=((d2>90).astype(np.uint8)); low[:1312]=0; low=cv2.morphologyEx(low,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(low); keep=np.zeros_like(low)
    for j in range(1,n):
        if st[j,4]>3000: keep[lab==j]=1
    hx=np.where(hm[1300:1750].max(0)>0.5)[0]; keep[:, :max(hx.min()-25,0)]=0; keep[:, hx.max()+25:]=0
    ramp=np.clip((np.arange(H)-1335)/40.0,0,1)[:,None]*np.ones((1,W),np.float32)
    fg=np.maximum(hm,ramp)
    print('car bbox',xs.min(),xs.max(),top,bot)
else:
    src_car=src
HOR=905.0
def ease(t):
    u=min(max(t/TSTOP,0),1); return 1-(1-u)**3
font=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Montserrat Alternates/MontserratAlternates-Bold.ttf',s)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
def box(cy,txt,fs,bg,fgc,padx=34,pady=16):
    f=font(fs); bb=d.textbbox((0,0),txt,font=f); w,h=bb[2]-bb[0],bb[3]-bb[1]
    x0=(W-w)//2-padx; y0=cy-h//2-pady
    d.rounded_rectangle([x0,y0,x0+w+2*padx,y0+h+2*pady],radius=22,fill=bg)
    d.text(((W-w)//2-bb[0],y0+pady-bb[1]),txt,font=f,fill=fgc)
box(98,'BONO $30,000',84,(18,18,18,235),(190,240,40,255))
box(212,'DEL 1 AL 31 DE DICIEMBRE',50,(190,240,40,255),(15,15,15,255))
box(300,'Dolphin Mini 380 km · A crédito · Aplican restricciones',34,(18,18,18,235),(255,255,255,255),padx=26,pady=14)
sub=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sub); f=font(90); t='¿GASOLINA CARA?'
bb=ds.textbbox((0,0),t,font=f,stroke_width=8); ds.text(((W-(bb[2]-bb[0]))//2-bb[0],1500),t,font=f,fill=(190,240,40,255),stroke_width=8,stroke_fill=(10,10,10,255))
os.makedirs(f'fr_{V}',exist_ok=True)
N=int(DUR*FPS)
mouth=np.zeros((512,512),np.float32); cv2.ellipse(mouth,(255,322),(78,52),0,0,360,1.0,-1); mouth=cv2.GaussianBlur(mouth,(0,0),12)[...,None]
for i in range(N):
    t=i/FPS; e=ease(t); s=S0+(SF-S0)*e
    dip=0.0
    if t>TSTOP: dip=float(os.environ.get('DIP','0.012'))*np.exp(-(t-TSTOP)*7)*np.sin((t-TSTOP)*22)
    bot_s=HOR+(bot-HOR)*s
    M=np.float32([[s,0,cx-s*cx],[0,s*(1-dip),bot_s-s*(1-dip)*bot]])
    cimg=cv2.warpAffine(src_car,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    cm=cv2.warpAffine(car,M,(W,H),flags=cv2.INTER_LINEAR)
    DOF=float(os.environ.get('DOF','0'))
    if DOF>0:
        cimg=cv2.GaussianBlur(cimg,(0,0),DOF); cm=cv2.GaussianBlur(cm,(0,0),DOF+1)
    cm=cm[...,None]
    fr=plate.astype(np.float32)
    # sombra bajo el carro
    sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(int(cx),int(bot_s-4)),(int(330*s),int(22*s)),0,0,360,1.0,-1)
    sh=cv2.GaussianBlur(sh,(0,0),12)[...,None]; fr=fr*(1-0.45*sh)
    fr=fr*(1-cm)+cimg*cm
    br=1+0.004*np.sin(2*np.pi*t/1.6)   # respiración leve
    Mf=np.float32([[1,0,0],[0,br,1305-br*1305]])
    base=src
    LS=os.environ.get('LSDIR')
    if LS:
        k=min(i+1,len(os.listdir(LS)))
        lf=np.array(Image.open(f'{LS}/{k:03d}.png').convert('RGB')).astype(np.float32)
        base=src.copy().astype(np.float32); X0,Y0=371,571
        base[Y0:Y0+512,X0:X0+512]=base[Y0:Y0+512,X0:X0+512]*(1-mouth)+lf*mouth
        base=base.astype(np.uint8)
    simg=cv2.warpAffine(base,Mf,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    sfg=cv2.warpAffine(fg,Mf,(W,H))[...,None]
    fr=fr*(1-sfg)+simg*sfg
    im=Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).convert('RGBA')
    im.alpha_composite(ov)
    if t<1.40: im.alpha_composite(sub)
    im.convert('RGB').save(f'fr_{V}/{i:03d}.png')
out=f'escena1_{V}.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'fr_{V}/%03d.png','-ss','0','-t',str(DUR),'-i','audio_full.wav',
 '-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out],check=True)
for k,tt in enumerate([0.0,0.5,1.0,1.6]):
    pass
subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-vf','select=eq(n\\,0)+eq(n\\,15)+eq(n\\,30)+eq(n\\,48),scale=540:960,tile=4x1','-frames:v','1','-vsync','0',f'hoja_{V}.jpg'],check=True)
print(out)
