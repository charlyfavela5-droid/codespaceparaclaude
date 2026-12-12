"""Arma los 4 flyers tabloide (2200x3400): decoración y logo del flyer aprobado + platillos + texto compuesto."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,CX=2200,3400,1400
def F(n,s,w=None):
    f=ImageFont.truetype("ref/"+n,s)
    if w: f.set_variation_by_axes([w])
    return f
PIE=["*MÍNIMO DE 10 PERSONAS. APLICAN RESTRICCIONES.","RESERVACIONES VÍA BUSINESS WHATSAPP +51 81 4134 0539 0","RRVARESTAURANTES@YAHOO.COM.MX"]
BEB=["+","29 LT O 60 MEDIAS DE","TU BEBIDA FAVORITA"]
P=[("PA’BOTANEAR",["QUESADILLAS ESTILO IMURIS,","GUACAMOLE Y CARNE SECA"],"$279","07","pabotanear"),
   ("LO DE SIEMPRE",["2 KG ALITAS + 2 KG BONELESS"],"$389","08","lo_de_siempre"),
   ("DE TODO UN POCO",["BABY NACHOS, QUESADILLAS DE TU","ELECCIÓN, BABY BURGERS Y PAPAS","FRANCESAS O SAZONADAS"],"$405","09","de_todo_un_poco"),
   ("ALGO BIEN",["RIBEYE O ARRACHERA"],"$550","10","algo_bien")]
def texto(d,y,t,f,track=0,fill="white"):
    w=sum(d.textlength(c,font=f)+track for c in t)-track; x=CX-w/2
    assert x>600 and x+w<W-20,(t,x,w)
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor="ls"); x+=d.textlength(c,font=f)+track
for i,(tit,items,precio,base,slug) in enumerate(P,1):
    ref=Image.open(f"ref/{base}_carlos.jpeg").convert("RGB")
    s=W/ref.width
    big=ref.resize((W,int(ref.height*s)),Image.LANCZOS)
    fondo=Image.new("RGB",(W,H),(28,28,28))
    # decoración: a la izquierda en 07... según el original (izquierda en 08-10, derecha en 07)
    der = base in ("07","09")
    ancho=610
    tira=big.crop((W-ancho,0,W,H) if der else (0,0,ancho,H))
    mask=Image.new("L",(ancho,H),255); md=ImageDraw.Draw(mask)
    for k in range(70):
        x = k if der else ancho-1-k
        md.line([(x,0),(x,H)],fill=int(255*k/70))
    fondo.paste(tira,(0,0) if not der else (0,0),None) if False else None
    if der: tira=tira.transpose(Image.FLIP_LEFT_RIGHT); mask=mask.transpose(Image.FLIP_LEFT_RIGHT)
    fondo.paste(tira,(0,0),mask)
    # platillos: fundido suave contra el fondo
    foto=Image.open(f"platillos/p{i}.png").convert("RGB")
    fw=1560; fh=int(foto.height*fw/foto.width); foto=foto.resize((fw,fh),Image.LANCZOS)
    m=Image.new("L",(fw,fh),0); ImageDraw.Draw(m).rectangle([90,90,fw-90,fh-90],fill=255); m=m.filter(ImageFilter.GaussianBlur(45))
    fondo.paste(foto,(CX-fw//2,790),m)
    # logo del flyer: solo lo que brilla sobre el fondo
    lg=Image.open("ref/10_carlos.jpeg").convert("RGB").crop((490,55,765,265)); r,g,b=lg.split()
    lm=ImageChops.lighter(ImageChops.lighter(r,g),b).point(lambda v:0 if v<55 else min(255,(v-55)*8)).filter(ImageFilter.MaxFilter(3))
    lw,lh=600,int(210*600/275)
    fondo.paste(lg.resize((lw,lh),Image.LANCZOS),(CX-lw//2,90),lm.resize((lw,lh),Image.LANCZOS))
    d=ImageDraw.Draw(fondo)
    texto(d,800,tit,F("BebasNeue-Regular.ttf",230),10)
    y=2150
    for t in items+BEB:
        texto(d,y,t,F("Montserrat.ttf",66,500),4); y+=100
    texto(d,2910,precio,F("BebasNeue-Regular.ttf",270),8,(255,205,70))
    texto(d,3040,"POR PERSONA",F("BebasNeue-Regular.ttf",110),8)
    y=3170
    for t in PIE: texto(d,y,t,F("Montserrat.ttf",40,500),2); y+=64
    fondo.save(f"{i}_{slug}_tabloide.jpg",quality=93,dpi=(200,200))
h=Image.new("RGB",(2200,880),"white")
import glob
for k,p in enumerate(sorted(glob.glob("*_tabloide.jpg"))): h.paste(Image.open(p).resize((550,850),Image.LANCZOS),(k*550,15))
h.save("contact_sheet.jpg",quality=92)
