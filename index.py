from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase.pdfmetrics import stringWidth
W,H=landscape(A4); M=24; G=14
cw=(W-2*M-4*G)/5; ch=(H-2*M-3*G)/4
c=canvas.Canvas("/mnt/user-data/outputs/funcoes-organicas.pdf",pagesize=(W,H))
c.setTitle("Funções Orgânicas - Mapa Mental")

def parse(s):
    out=[];i=0
    while i<len(s):
        if s[i] in "_^" and i+1<len(s): out.append((s[i],s[i+1]));i+=2
        else: out.append(("n",s[i]));i+=1
    return out
def width(s,f,sz):
    w=0
    for k,ch_ in parse(s):
        if ch_=="#" : w+=sz*0.75
        elif k=="n": w+=stringWidth(ch_,f,sz)
        else: w+=stringWidth(ch_,f,sz*0.65)
    return w
def draw(s,cx,y,f,sz,color):
    x=cx-width(s,f,sz)/2; c.setFillColor(color); c.setStrokeColor(color)
    for k,ch_ in parse(s):
        if ch_=="#":
            c.setLineWidth(.7)
            for d in (-2,0,2): c.line(x+1,y+sz*.3+d*sz/10*1.6,x+sz*.7,y+sz*.3+d*sz/10*1.6)
            x+=sz*.75
        elif k=="n":
            c.setFont(f,sz);c.drawString(x,y,ch_);x+=stringWidth(ch_,f,sz)
        else:
            s2=sz*.65;c.setFont(f,s2);c.drawString(x,y+(-sz*.18 if k=="_" else sz*.4),ch_);x+=stringWidth(ch_,f,s2)

# background
c.setFillColor(HexColor("#eaf3ff"));c.rect(0,0,W,H,fill=1,stroke=0)
for r,col in ((420,"#f1f7ff"),(300,"#f7fbff"),(180,"#ffffff")):
    c.setFillColor(HexColor(col));c.circle(W/2,H/2,r,fill=1,stroke=0)

def cell(col,row,cs=1,rs=1):
    x=M+col*(cw+G); w=cw*cs+G*(cs-1); h=ch*rs+G*(rs-1)
    y=H-M-(row+rs)*ch-(row+rs-1)*G
    return x,y,w,h
cards=[
("Álcool","R-OH","carbono saturado","H_3C-OH","Metanol",0,0),
("Enol","R-OH","carbono com dupla","H_2C=CH-OH","Etenol",1,0),
("Fenol","Ar-OH","carbono aromático","C_6H_5-OH","Hidroxibenzeno",2,0),
("Cetona","R-CO-R","carbonila entre carbonos","H_3C-CO-CH_3","Propanona",3,0),
("Aldeído","R-CHO","carbonila na ponta","H-CHO","Metanal",4,0),
("Nitrocomposto","R-NO_2","","C_6H_5-NO_2","Nitrobenzeno",0,1),
("Ácido carboxílico","R-COOH","","H_3C-COOH","Ácido etanoico",4,1),
("Nitrila","R-C#N","","H_3C-C#N","Etanonitrila",0,2),
("Éster","R-COO-R","","H_3C-COO-CH_3","Etanoato de metila",4,2),
("Haleto orgânico","R-X","X = F, Cl, Br, I","H_3C-Cl","Clorometano",0,3),
("Sal orgânico","R-COO^-  M^+","","H_3C-COO^-Na^+","Acetato de sódio",1,3),
("Amida","R-CONH_2","","H-CONH_2","Metanamida",2,3),
("Amina","R-NH_2 | R_2NH | R_3N","","H_3C-NH_2","Metilamina",3,3),
("Éter","R-O-R","","H_3C-O-CH_2CH_3","Metoxietano",4,3),
]
hx,hy,hw,hh=cell(1,1,3,2); hcx,hcy=hx+hw/2,hy+hh/2
# connectors
c.setStrokeColor(HexColor("#3b82f6"));c.setLineWidth(2);c.setDash(1,6);c.setLineCap(1)
for t,fg,no,ex,nm,col,row in cards:
    x,y,w,h=cell(col,row); c.line(hcx,hcy,x+w/2,y+h/2)
c.setDash();c.setLineCap(0)
# hub with gradient bands
c.saveState();p=c.beginPath();p.roundRect(hx,hy,hw,hh,26);c.clipPath(p,stroke=0,fill=0)
n=40
a=(0x1e,0x40,0xaf);b=(0x38,0xbd,0xf8)
for i in range(n):
    t=i/(n-1);c.setFillColorRGB(*[(a[j]+(b[j]-a[j])*t)/255 for j in range(3)])
    c.rect(hx,hy+hh*(1-(i+1)/n),hw,hh/n+1,fill=1,stroke=0)
c.restoreState()
c.setStrokeColor(white);c.setLineWidth(2);c.roundRect(hx+6,hy+6,hw-12,hh-12,21,fill=0,stroke=1)
c.setFillColor(white);c.setFont("Helvetica-Bold",46)
c.drawCentredString(hcx,hcy+14,"FUNÇÕES")
c.drawCentredString(hcx,hcy-34,"ORGÂNICAS")
c.setFont("Helvetica",11);c.setFillColor(HexColor("#dbeafe"))
c.drawCentredString(hcx,hcy-62,"12 grupos funcionais da Química Orgânica")
# cards
for t,fg,no,ex,nm,col,row in cards:
    x,y,w,h=cell(col,row)
    c.setFillColor(HexColor("#c3d9ff"));c.roundRect(x+3,y-3,w,h,14,fill=1,stroke=0)
    c.setFillColor(white);c.setStrokeColor(HexColor("#93c0ff"));c.setLineWidth(1.5);c.roundRect(x,y,w,h,14,fill=1,stroke=1)
    cx=x+w/2
    c.setFont("Helvetica-Bold",11.5);c.setFillColor(HexColor("#1d4ed8"));c.drawCentredString(cx,y+h-22,t)
    fw=min(width(fg,"Courier-Bold",10)+16,w-10)
    c.setFillColor(HexColor("#e0edff"));c.roundRect(cx-fw/2,y+h-52,fw,22,8,fill=1,stroke=0)
    draw(fg,cx,y+h-45,"Courier-Bold",10,HexColor("#0b2a5b"))
    if no:
        c.setFont("Helvetica-Oblique",7.5);c.setFillColor(HexColor("#4a6a9c"));c.drawCentredString(cx,y+h-66,no)
    draw(ex,cx,y+36,"Courier",10,HexColor("#0b2a5b"))
    c.setFont("Helvetica-Bold",7.5);c.setFillColor(HexColor("#4a6a9c"));c.drawCentredString(cx,y+16,nm.upper())
c.save()
