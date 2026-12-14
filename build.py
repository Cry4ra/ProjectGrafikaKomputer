import cairo, math, random, os, csv, json
os.makedirs("assets", exist_ok=True); os.makedirs("data", exist_ok=True)
G,DG,O,R,B,DB,CR,W='#8aa861','#3d5a3a','#d9a441','#c25b3a','#a5774f','#6e452c','#f8f3e6','#fffdf6'

def col(c,h): c.set_source_rgb(*(int(h[i:i+2],16)/255 for i in (1,3,5)))
def rect(c,x,y,w,h,f): col(c,f); c.rectangle(x,y,w,h); c.fill()
def circ(c,x,y,r,f): col(c,f); c.arc(x,y,r,0,7); c.fill()
def poly(c,pts,f):
    col(c,f); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.fill()
def line(c,pts,f,w):
    col(c,f); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
def label(c,t,x,y,s,f):
    col(c,f); c.select_font_face("sans-serif",0,cairo.FONT_WEIGHT_BOLD); c.set_font_size(s)
    c.move_to(x-c.text_extents(t).width/2,y); c.show_text(t)


def sprite(name,w,h,fn,*a):
    s=cairo.SVGSurface(f"assets/{name}.svg",w,h); fn(cairo.Context(s),*a); s.finish(); return (name,w,h)
def sky(c):
    g=cairo.LinearGradient(0,0,0,440); g.add_color_stop_rgb(0,.87,.92,.86); g.add_color_stop_rgb(1,.98,.94,.83)
    c.set_source(g); c.paint()
def hills(c):
    for y,f in ((60,'#b3c48c'),(105,G)):
        col(c,f); c.move_to(0,y); c.curve_to(200,y-70,340,y+40,540,y-20); c.curve_to(660,y-55,740,y,800,y-25)
        c.line_to(800,240); c.line_to(0,240); c.fill()
def sun(c):
    for i in range(12):
        a=i*math.pi/6; line(c,[(50+33*math.cos(a),50+33*math.sin(a)),(50+45*math.cos(a),50+45*math.sin(a))],'#ecd07a',4)
    circ(c,50,50,26,O)
def cloud(c):
    for x,y,r in ((30,32,17),(55,23,22),(80,33,16)): circ(c,x,y,r,W)
    rect(c,30,30,50,19,W)
def stalk(c,bend=10,h=60):
    col(c,'#8f9d3f'); c.set_line_width(2.5); c.move_to(20,70); c.curve_to(20,45,20+bend/2,25,20+bend,70-h); c.stroke()
    for i in range(5):
        c.save(); c.translate(20+bend-i*1.5+(4 if i%2 else -4),72-h+i*6); c.rotate(.6 if i%2 else -.6); c.scale(3,6)
        col(c,O); c.arc(0,0,1,0,7); c.fill(); c.restore()
    line(c,[(20,68),(6,42)],G,3)
def farmer(c):
    line(c,[(38,90),(32,125)],DB,9); line(c,[(52,90),(58,125)],DB,9)
    rect(c,30,48,30,46,R); circ(c,45,37,13,B); line(c,[(32,56),(16,82)],B,8)
    poly(c,[(16,34),(45,10),(74,34)],'#f1cf73')
def arm(c):
    line(c,[(6,10),(32,34)],B,8); col(c,'#666666'); c.set_line_width(4); c.arc(40,28,13,-.3,3); c.stroke()
def sack(c,t,f=W):
    col(c,f); c.move_to(10,8); c.line_to(50,8); c.curve_to(62,30,58,60,54,68); c.line_to(6,68); c.curve_to(2,60,-2,30,10,8)
    c.fill_preserve(); col(c,DB); c.set_line_width(2); c.stroke(); line(c,[(12,18),(48,18)],DB,2)
    rect(c,10,32,40,17,DG); label(c,t,30,45,11,W)
def gear(c,teeth,r,f):
    c.translate(r*1.35,r*1.35)
    for i in range(teeth):
        c.save(); c.rotate(2*math.pi*i/teeth); rect(c,-r*.17,-r*1.3,r*.34,r*.45,f); c.restore()
    circ(c,0,0,r,f); circ(c,0,0,r*.4,CR)
def mill(c):
    rect(c,190,10,22,75,B); rect(c,20,90,200,140,CR); poly(c,[(0,95),(120,20),(240,95)],R)
    rect(c,95,158,50,72,DB); rect(c,72,65,96,22,DG); label(c,"PENGGILINGAN",120,80,11,W)
def hopper(c): poly(c,[(0,0),(80,0),(56,70),(24,70)],O); rect(c,30,70,20,30,B)
def grain(c,f,n=14):
    rnd=random.Random(7)
    for _ in range(n):
        c.save(); c.translate(rnd.uniform(4,26),rnd.uniform(4,56)); c.rotate(rnd.uniform(0,3)); c.scale(4,2)
        col(c,f); c.arc(0,0,1,0,7); c.fill(); c.restore()
def belt(c,w=600):
    rect(c,0,0,w,22,DB)
    for i in range(int(w//26)): circ(c,15+i*26,11,6,B)
    for x in (30,w-40): rect(c,x,22,10,50,DB)
def sealer(c): rect(c,0,0,60,14,DG); rect(c,20,14,20,32,DG)
def pack(c):
    rect(c,2,2,46,52,W); col(c,DB); c.set_line_width(2); c.rectangle(2,2,46,52); c.stroke(); rect(c,8,22,34,18,DG); label(c,"5 KG",25,35,11,W)
def shelf(c): rect(c,0,0,200,10,DB)
def house(c):
    rect(c,10,60,120,110,CR); poly(c,[(0,65),(70,5),(140,65)],B); rect(c,42,95,56,75,DB)
    for y in range(108,170,14): line(c,[(42,y),(98,y)],B,2)
    label(c,"GUDANG",70,85,12,DB)
def shop(c):
    rect(c,8,40,144,130,CR); rect(c,100,100,36,70,DB); rect(c,20,100,66,50,'#dcebd8')
    for i in range(8): rect(c,i*20,40,20,30,R if i%2==0 else W); circ(c,10+i*20,70,10,R if i%2==0 else W)
    rect(c,35,10,90,24,DG); label(c,"TOKO BERAS",80,27,12,W)
def road(c):
    rect(c,0,0,800,110,'#8c7e6d')
    for x in range(10,800,70): rect(c,x,52,38,7,W)
def body(c): rect(c,0,40,140,70,R); poly(c,[(146,55),(190,55),(215,85),(215,120),(146,120)],DG); poly(c,[(156,64),(185,64),(201,84),(156,84)],'#dcebd8'); rect(c,0,110,215,12,'#2e241c')
def wheel(c):
    circ(c,22,22,22,'#2e241c'); circ(c,22,22,9,CR)
    for a in (0,1.57): line(c,[(22-16*math.cos(a),22-16*math.sin(a)),(22+16*math.cos(a),22+16*math.sin(a))],CR,3)
def ground(c,f): rect(c,0,0,800,200,f)
def icon(c,i,f):
    circ(c,24,24,22,f); circ(c,24,24,19,W); col(c,f)
    if i==0: line(c,[(24,34),(24,20)],f,3); circ(c,18,19,5,f); circ(c,30,19,5,f)
    elif i==1: poly(c,[(24,12),(16,28),(32,28)],f); circ(c,24,28,8,f)
    elif i==2:
        for x in (16,24,32): line(c,[(24,35),(x,14)],f,3)
    elif i==3: poly(c,[(18,15),(30,15),(36,35),(12,35)],f)
    elif i==4: c.save(); c.translate(10,10); gear(c,8,10.4,f); c.restore()
    elif i==5: poly(c,[(24,12),(34,18),(34,30),(24,36),(14,30),(14,18)],f)
    elif i==6: rect(c,11,17,17,13,f); rect(c,29,21,8,9,f); circ(c,17,33,3,f); circ(c,32,33,3,f)
    elif i==7: rect(c,13,15,22,7,f); rect(c,15,24,18,11,f)
    else: circ(c,24,18,6,f); c.arc(24,37,11,math.pi,2*math.pi); c.fill()

def person(c,shirt):
    line(c,[(38,90),(34,125)],'#2e241c',9); line(c,[(52,90),(56,125)],'#2e241c',9)
    rect(c,29,48,32,48,shirt); circ(c,45,34,14,B); rect(c,31,17,28,10,'#2e241c'); line(c,[(56,58),(76,78)],B,8)
def money(c): rect(c,0,0,36,20,DG); circ(c,18,10,6,CR)
def pipe(c): rect(c,0,0,62,16,B)
def spout(c): rect(c,0,0,74,16,B); rect(c,52,0,22,34,B)
def bag(c): rect(c,2,8,46,46,CR); col(c,DB); c.set_line_width(2); c.rectangle(2,8,46,46); c.stroke()

def cross(c): circ(c,25,25,23,R); line(c,[(16,16),(34,34)],W,6); line(c,[(34,16),(16,34)],W,6)
def stall(c):
    rect(c,15,30,8,105,DB); rect(c,197,30,8,105,DB); rect(c,0,80,220,55,B); label(c,"BERAS",110,115,16,W)
    for i in range(11): rect(c,i*20,8,20,28,R if i%2==0 else W)

def icon_alt(c,i):
    circ(c,24,24,22,R); circ(c,24,24,19,W)
    if i==0: line(c,[(17,17),(31,31)],R,4); line(c,[(31,17),(17,31)],R,4)
    elif i==1: c.save(); c.translate(10,10); gear(c,8,10.4,R); c.restore()
    elif i==2: poly(c,[(16,14),(32,14),(36,36),(12,36)],R); line(c,[(18,22),(30,22)],W,3)
    else: rect(c,11,17,26,15,R); circ(c,24,24.5,5,W)

def paddy(c):   
    rect(c,0,0,800,200,'#7fa352')
    for y in (8,42,80,122): rect(c,0,y,800,12,'#93b766')
    line(c,[(0,3),(800,3)],'#8a6a45',6)

def sprout(c):  
    for x,y in ((6,38),(13,22),(20,14),(28,24),(34,40)): line(c,[(20,68),((20+x)/2,48),(x,y)],'#3f7d32',3)

def room(c):    
    rect(c,0,0,800,440,'#e8d9bb')
    for x in range(0,801,80): line(c,[(x,0),(x,335)],'#ddcba8',3)
    rect(c,0,0,800,18,DB)
    for x in range(0,800,100): line(c,[(x,18),(x+50,46),(x+100,18)],B,5)
    line(c,[(0,48),(800,48)],DB,6)
    for x in (262,478):
        rect(c,x,70,60,48,DB); rect(c,x+4,74,52,40,'#cfe6e2'); line(c,[(x+30,74),(x+30,114)],DB,3)
    for x in (150,650): line(c,[(x,48),(x,70)],'#2e241c',2); poly(c,[(x-18,84),(x-8,68),(x+8,68),(x+18,84)],O)
    rect(c,0,335,800,105,'#b7a58a'); rect(c,0,335,800,6,'#8c7a62')
    for x in range(-40,801,110): line(c,[(x+50,341),(x,440)],'#a8967b',2)

def machine(c): 
    for x in (35,188): rect(c,x,210,18,20,'#2e241c')
    rect(c,20,70,200,145,'#6f8a68'); rect(c,20,70,200,14,DG)
    for x in (32,208):
        for y in (96,204): circ(c,x,y,4,CR)
    rect(c,55,180,130,22,CR); label(c,"MESIN GILING",120,196,13,DG)

def chute(c): rect(c,4,0,16,60,B); rect(c,0,50,24,10,DB)

def N(s,x,y,anim="",delay=0,kids=(),go=None,scale=1):
    return dict(img=s and s[0],w=s[1] if s else 0,h=s[2] if s else 0,x=x,y=y,a=anim,d=delay,k=list(kids),go=go,s=scale)

S=sprite
SKY,HILL,SUN,CL=S("sky",800,440,sky),S("hills",800,240,hills),S("sun",100,100,sun),S("cloud",100,55,cloud)
ST=[S(f"stalk{i}",40,70,stalk,b,h) for i,(b,h) in enumerate(((8,55),(12,62),(6,58)))]
FA,AR=S("farmer",90,130,farmer),S("arm",60,50,arm)
GAB,BER=S("sack_gabah",60,70,sack,"GABAH",'#f1d27a'),S("sack_beras",60,70,sack,"BERAS")
MI,HO,GE=S("mill",240,230,mill),S("hopper",80,100,hopper),S("gear",54,54,gear,10,20,B)
GR,RI=S("grain",30,60,grain,O),S("rice",30,60,grain,'#ffffff')
BE,SE,PK,SH=S("belt",600,72,belt),S("sealer",60,46,sealer),S("pack",50,56,pack),S("shelf",200,10,shelf)
HS,SP,RD,TB,WH=S("house",140,170,house),S("shop",160,170,shop),S("road",800,110,road),S("truck",215,122,body),S("wheel",44,44,wheel)

def back(): return [N(SKY,0,0),N(SUN,650,25,"pulse"),N(CL,70,40,"cloud"),N(CL,420,25,"cloud",-6),N(HILL,0,130)]
def field(rows=4,per_row=24):
    out=[N(S("soil",800,200,ground,'#d8c077'),0,260)]
    for r in range(rows):
        sc=.7+.15*r
        out+=[N(ST[(i+r)%3],i*34+(r%2)*17-10,235+r*40,"sway",-(i%5)*.3-r*.2,scale=sc) for i in range(per_row)]
    return out
def truck(load=3): return [N(TB,0,0)]+[N(BER,8+i*43,0,scale=.75) for i in range(load)]+[N(WH,x,100,"spin") for x in (18,75,160)]

def build_scenes():
    def floor(n,f,y): return N(S(n,800,200,ground,f),0,y)
    soil=floor("floor",'#c9b48d',335); mud=floor("mud",'#8a6a45',310); sawah,SPR=N(S("paddy",800,200,paddy),0,300),S("sprout",40,70,sprout)
    DG_,BL=S("buyer",90,130,person,R),S("collector",90,130,person,'#4a6d8c')
    MN,PI,SO,BG=S("money",36,20,money),S("pipe",62,16,pipe),S("spout",74,34,spout),S("bag",50,56,bag)
    ROOM=[N(S("room",800,440,room),0,0)]
    MC,CH=S("machine",240,230,machine),S("chute",24,60,chute)
    shopfront=[N(SP,590,190),N(BL,515,245)]
    rnd=random.Random(3)
    bibit=back()+[mud,*[N(GR,rnd.randint(300,520),rnd.randint(330,370),scale=.4) for i in range(14)],N(FA,200,215),
        *[N(GR,268,265,f"sow{i%3+1}",-i*.2,scale=.5) for i in range(9)]]
    tanam=back()+[sawah,*[N(SPR,165+i*84,300,"plant",i) for i in range(6)],N(None,0,0,"walk",kids=[N(FA,110,235)])]
    panen=back()+field()+[N(FA,350,250,kids=[N(AR,50,48,"cut")]),N(None,0,0,"rise",kids=[N(ST[1],520+i*14,340) for i in range(5)])]
    pengepul=back()+[soil,N(BL,480,245),*[N(GAB,610+i*50,305) for i in range(3)],
        N(None,0,0,"fwalk",kids=[N(FA,120,245)]),N(None,0,0,"give",kids=[N(GAB,165,295,scale=.8)]),N(None,0,0,"pay",kids=[N(MN,470,300)])]
    giling=ROOM+[N(CH,228,0),N(PI,240,205),N(MC,270,130,kids=[N(GE,93,100,"spin")]),
        *[N(GR,225,55,"pour",-i*.4) for i in range(3)],N(HO,200,120),N(SO,488,240),
        *[N(RI,536,270,"out",-i*.4) for i in range(3)],N(BER,520,305),N(GAB,110,305)]
    items=[N(None,0,0,"item",-2*i,kids=[N(BG,90,284,"empty",-2*i),N(PK,90,284,"full",-2*i)]) for i in range(4)]
    kemas=ROOM+[N(GAB,15,290),N(BER,708,290),N(BER,740,322),N(SH,40,153),N(SH,560,153)]+[N(BER,x+i*48,100,scale=.75) for x in (45,565) for i in range(4)]+[
        N(BE,100,340),*[N(RI,400,232,"fill",-i*.3,scale=.8) for i in range(3)],N(HO,375,150),*items,N(SE,535,215,"press")]
    kirim=back()+[floor("floor3",'#c9b48d',300),N(HS,30,160),N(SP,610,165),N(RD,0,330),
        N(None,0,0,"load",kids=[N(BER,140,300,scale=.75)]),N(None,220,268,"drive",kids=truck())]
    pasar=back()+[soil,N(RD,0,350),*shopfront,N(None,150,268,"arrive",kids=truck(2)),
        *[N(None,0,0,"unload",i*.7,kids=[N(BER,370,290,scale=.75)]) for i in range(2)]]
    beli=back()+[soil,*shopfront,N(None,0,0,"buyer",kids=[N(DG_,180,245)]),
        N(None,0,0,"money",kids=[N(MN,460,300)]),N(None,0,0,"take",kids=[N(BER,450,295,scale=.75)])]
    beranda=back()+[floor("floor2",'#d8c384',290),
        N(None,0,0,go=2,kids=[N(ST[i%3],30+i*18,270+(i%2)*14,"sway",-i*.2) for i in range(9)]+[N(FA,85,255,scale=.8)]),
        N(MI,255,150,go=4,scale=.75,kids=[N(GE,93,100,"spin")]),N(None,465,290,go=5,kids=[N(BER,0,0),N(GAB,55,0)]),
        N(SP,625,200,go=7,scale=.9),N(None,330,335,"cruise",go=6,scale=.65,kids=truck())]
    X,ST_=S("cross",50,50,cross),S("stall",220,135,stall)
    tolak=back()+[soil,N(BL,500,245),N(None,0,0,"tolak",kids=[N(FA,150,245),N(GAB,200,295,scale=.8)]),N(None,0,0,"no",kids=[N(X,500,185)])]
    jasa=ROOM+[N(HO,545,135),N(MC,480,150,scale=.9,kids=[N(GE,93,100,"spin")]),N(BL,440,245),N(None,0,0,"antar",kids=[N(FA,80,245),N(GAB,130,295,scale=.8)]),
        N(None,0,0,"bayar",kids=[N(MN,375,300)])]
    jadi=giling+[N(FA,660,245)]
    jual=back()+[soil,N(FA,610,185),N(ST_,530,230),N(BER,660,262,scale=.75),N(None,0,0,"buyer",kids=[N(DG_,180,245)]),
        N(None,0,0,"money",kids=[N(MN,460,300)]),N(None,0,0,"take",kids=[N(BER,450,295,scale=.75)])]
    return [beranda,bibit,tanam,panen,pengepul,giling,kemas,kirim,pasar,beli,tolak,jasa,jadi,jual]

def data():
    with open("data/produksi.csv",newline="") as f: return list(csv.DictReader(f))

icons=[S(f"icon{i}",48,48,icon,i,f) for i,f in enumerate([DG]*3+[B]*2+[O]+[R]*3)]
for i in range(4): S(f"alt{i}",48,48,icon_alt,i)
with open("data.js","w") as f: f.write("const SCENES=%s;\nconst DATA=%s;\n"%(json.dumps(build_scenes()),json.dumps(data())))
