"""v4 BORRADOR: igual que paquetes_v3/armar.py a escala 1.5 (3300x5100, 11x17 in a 300 dpi); solo cambia el teléfono del pie.
El +52 631 320 7673 NO está confirmado por Carlos (fuente: directorio TripTap)."""
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
K=1.5
def E(v): return round(v*K)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,CX=E(2200),E(3400),E(1400)
def F(n,s,w=None):
    f=ImageFont.truetype("../paquetes_v3/ref/"+n,E(s))
    if w: f.set_variation_by_axes([w])
    return f
PIE=["*MÍNIMO DE 10 PERSONAS. APLICAN RESTRICCIONES.","RESERVACIONES VÍA BUSINESS WHATSAPP +52 631 320 7673","RRVARESTAURANTES@YAHOO.COM.MX"]
BEB=["+","29 LT O 60 MEDIAS DE","TU BEBIDA FAVORITA"]
P=[("PA’BOTANEAR",["QUESADILLAS ESTILO IMURIS,","GUACAMOLE Y CARNE SECA"],"$279","07","pabotanear"),
   ("LO DE SIEMPRE",["2 KG ALITAS + 2 KG BONELESS"],"$389","08","lo_de_siempre"),
   ("DE TODO UN POCO",["BABY NACHOS, QUESADILLAS DE TU","ELECCIÓN, BABY BURGERS Y PAPAS","FRANCESAS O SAZONADAS"],"$405","09","de_todo_un_poco"),
   ("ALGO BIEN",["RIBEYE O ARRACHERA"],"$550","10","algo_bien")]
def texto(d,y,t,f,track=0,fill="white"):
    y,track=E(y),E(track)
    w=sum(d.textlength(c,font=f)+track for c in t)-track; x=CX-w/2
    assert x>E(600) and x+w<W-E(20),(t,x,w)
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor="ls"); x+=d.textlength(c,font=f)+track
for i,(tit,items,precio,base,slug) in enumerate(P,1):
    ref=Image.open(f"../paquetes_v3/ref/{base}_carlos.jpeg").convert("RGB")
    s=W/ref.width
    big=ref.resize((W,int(ref.height*s)),Image.LANCZOS)
    fondo=Image.new("RGB",(W,H),(28,28,28))
    # decoración: a la izquierda en 07... según el original (izquierda en 08-10, derecha en 07)
    der = base in ("07","09")
    ancho=E(610)
    tira=big.crop((W-ancho,0,W,H) if der else (0,0,ancho,H))
    mask=Image.new("L",(ancho,H),255); md=ImageDraw.Draw(mask)
    for k in range(E(70)):
        x = k if der else ancho-1-k
        md.line([(x,0),(x,H)],fill=int(255*k/E(70)))
    if der: tira=tira.transpose(Image.FLIP_LEFT_RIGHT); mask=mask.transpose(Image.FLIP_LEFT_RIGHT)
    fondo.paste(tira,(0,0),mask)
    # platillos: fundido suave contra el fondo
    foto=Image.open(f"../paquetes_v3/platillos/p{i}.png").convert("RGB")
    fw=E(1560); fh=int(foto.height*fw/foto.width); foto=foto.resize((fw,fh),Image.LANCZOS)
    m=Image.new("L",(fw,fh),0); ImageDraw.Draw(m).rectangle([E(90),E(90),fw-E(90),fh-E(90)],fill=255); m=m.filter(ImageFilter.GaussianBlur(E(45)))
    fondo.paste(foto,(CX-fw//2,E(790)),m)
    # logo del flyer: solo lo que brilla sobre el fondo
    lg=Image.open("../paquetes_v3/ref/10_carlos.jpeg").convert("RGB").crop((490,55,765,265)); r,g,b=lg.split()
    lm=ImageChops.lighter(ImageChops.lighter(r,g),b).point(lambda v:0 if v<55 else min(255,(v-55)*8)).filter(ImageFilter.MaxFilter(3))
    lw,lh=E(600),int(210*E(600)/275)
    fondo.paste(lg.resize((lw,lh),Image.LANCZOS),(CX-lw//2,E(90)),lm.resize((lw,lh),Image.LANCZOS))
    d=ImageDraw.Draw(fondo)
    texto(d,800,tit,F("BebasNeue-Regular.ttf",230),10)
    y=2150
    for t in items+BEB:
        texto(d,y,t,F("Montserrat.ttf",66,500),4); y+=100
    texto(d,2910,precio,F("BebasNeue-Regular.ttf",270),8,(255,205,70))
    texto(d,3040,"POR PERSONA",F("BebasNeue-Regular.ttf",110),8)
    y=3170
    for t in PIE: texto(d,y,t,F("Montserrat.ttf",40,500),2); y+=64
    fondo.save(f"BORRADOR_{i}_{slug}_11x17_300dpi.png",dpi=(300,300),optimize=True)
import glob
pags=[Image.open(p).convert("RGB") for p in sorted(glob.glob("BORRADOR_[1-4]_*.png"))]
assert len(pags)==4
pags[0].save("BORRADOR_chiltepinos_paquetes_11x17.pdf",save_all=True,append_images=pags[1:],resolution=300,quality=88,subsampling=0)
h=Image.new("RGB",(2200,880),"white")
for k,p in enumerate(pags): h.paste(p.resize((550,850),Image.LANCZOS),(k*550,15))
h.save("BORRADOR_contact_sheet.jpg",quality=92)
