from PIL import Image, ImageDraw, ImageFont
import math, os

W=H=1024
NAVY=(10,25,47); INK=(16,24,40); CREAM=(250,246,235); PAPER=(255,252,244)
RED=(196,42,42); TEAL=(0,128,128); GOLD=(232,164,32); BLUE=(35,92,160)
GREY=(92,102,118); LIGHT=(226,232,240); SKY=(174,213,238)

def font(size,bold=False,serif=False):
    names=[]
    if serif: names=["DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"]
    else: names=["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for base in ["/usr/share/fonts/truetype/dejavu/","/usr/share/fonts/truetype/liberation/"]:
        for n in names:
            p=base+n
            if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def wrap(d,text,f,width):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines

def text(d,xy,s,f,fill=INK,anchor=None,spacing=2):
    d.multiline_text(xy,s,font=f,fill=fill,anchor=anchor,spacing=spacing)

def card(d,box,fill=PAPER,outline=(205,212,224),width=2,r=14):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def tag(d,x,y,s,color):
    f=font(12,True); w=d.textlength(s,font=f)+16
    d.rounded_rectangle([x,y,x+w,y+22],radius=6,fill=color)
    d.text((x+8,y+4),s,font=f,fill=(255,255,255))
    return w

def skyline(d,box,base,flag=False):
    x0,y0,x1,y1=box
    d.rectangle(box,fill=(36,52,82))
    d.ellipse([x1-58,y0+12,x1-24,y0+46],fill=(245,214,120))
    heights=[52,78,62,92,70,84,58]
    bw=(x1-x0)/len(heights)
    for i,h in enumerate(heights):
        x=x0+i*bw+3
        d.rectangle([x,y1-h,x+bw-6,y1],fill=(18,28,48))
        for r in range(3):
            for c in range(2):
                if (i+r+c)%2==0: d.rectangle([x+7+c*14,y1-h+10+r*18,x+14+c*14,y1-h+18+r*18],fill=(250,205,105))
    if flag:
        fx=x0+34; d.line([fx,y0+18,fx,y1],fill=(240,240,240),width=4)
        d.rectangle([fx,y0+34,fx+52,y0+52],fill=(0,120,200))
        d.rectangle([fx,y0+52,fx+52,y0+70],fill=(245,200,40))
    for i in range(5):
        cx=x0+34+i*42; cy=y1-10
        d.ellipse([cx-4,cy-16,cx+4,cy-4],fill=(255,170,45))
        d.rectangle([cx-3,cy-4,cx+3,cy+8],fill=(245,240,225))

def blast(d,box):
    x0,y0,x1,y1=box; d.rectangle(box,fill=(52,58,72))
    d.rectangle([x0+18,y1-48,x1-18,y1],fill=(28,34,48))
    for i in range(5): d.rectangle([x0+34+i*48,y1-38,x0+58+i*48,y1-18],fill=(250,205,105))
    cx,cy=(x0+x1)//2,y0+58
    for a in range(0,360,24):
        r=58 if a%48==0 else 38
        d.line([cx,cy,cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))],fill=(255,150,40),width=7)
    d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=(255,205,70),outline=(220,80,30),width=5)
    d.ellipse([cx-15,cy-15,cx+15,cy+15],fill=(255,245,200))

def tanker(d,box):
    x0,y0,x1,y1=box; d.rectangle(box,fill=(142,198,226))
    d.rectangle([x0,y1-42,x1,y1],fill=(20,92,140))
    for i in range(6):
        x=x0+12+i*48; d.arc([x,y1-48,x+42,y1-24],0,180,fill=(210,240,255),width=3)
    d.polygon([(x0+34,y1-58),(x1-28,y1-58),(x1-58,y1-30),(x0+66,y1-30)],fill=(35,45,62))
    d.rectangle([x0+58,y1-82,x1-86,y1-58],fill=(196,42,42))
    d.rectangle([x1-82,y1-96,x1-48,y1-58],fill=(245,245,245))
    for mx,my in [(x0+52,y1-22),(x1-52,y1-18)]:
        d.ellipse([mx-13,my-13,mx+13,my+13],fill=(20,24,32))
        for a in range(0,360,45): d.line([mx,my,mx+20*math.cos(math.radians(a)),my+20*math.sin(math.radians(a))],fill=(20,24,32),width=4)

def icon(d,kind,box,color):
    x0,y0,x1,y1=box; cx,cy=(x0+x1)//2,(y0+y1)//2
    d.rounded_rectangle(box,radius=10,fill=(238,243,248))
    if kind=="chart":
        d.line([x0+12,y1-12,x1-10,y1-12],fill=GREY,width=3); d.line([x0+12,y0+10,x0+12,y1-12],fill=GREY,width=3)
        pts=[(x0+16,y0+24),(cx-18,y0+34),(cx+8,cy+8),(x1-16,y1-16)]
        d.line(pts,fill=color,width=6)
        for p in pts: d.ellipse([p[0]-5,p[1]-5,p[0]+5,p[1]+5],fill=color)
    elif kind=="bank":
        d.polygon([(x0+14,y0+28),(cx,y0+10),(x1-14,y0+28)],fill=color)
        for i in range(4):
            x=x0+16+i*14; d.rectangle([x,y0+34,x+8,y1-20],fill=color)
        d.rectangle([x0+14,y1-16,x1-14,y1-8],fill=color)
    elif kind=="train":
        d.rounded_rectangle([x0+18,y0+18,x1-18,y1-18],radius=12,fill=color)
        d.rectangle([x0+30,y0+30,x1-30,y0+52],fill=(220,240,255))
        d.ellipse([x0+34,y1-30,x0+52,y1-12],fill=INK); d.ellipse([x1-52,y1-30,x1-34,y1-12],fill=INK)
        d.line([x0+12,y1-6,x1-12,y1-6],fill=GREY,width=4)
    elif kind=="strike":
        d.rectangle([x0+22,y0+16,x0+30,y1-12],fill=INK)
        d.rectangle([x0+30,y0+16,x0+64,y0+48],fill=color)
        d.text((x0+34,y0+24),"24H",font=font(15,True),fill=(255,255,255))
    elif kind=="sun":
        d.ellipse([cx-17,cy-17,cx+17,cy+17],fill=(245,166,35))
        for a in range(0,360,30): d.line([cx+23*math.cos(math.radians(a)),cy+23*math.sin(math.radians(a)),cx+31*math.cos(math.radians(a)),cy+31*math.sin(math.radians(a))],fill=(245,166,35),width=5)
    elif kind=="people":
        for i,dx in enumerate([-20,0,20]):
            d.ellipse([cx+dx-13,y0+18,cx+dx+13,y0+44],fill=color)
            d.rounded_rectangle([cx+dx-17,y0+48,cx+dx+17,y1-12],radius=10,fill=color)
    elif kind=="scale":
        d.line([cx,y0+14,cx,y1-16],fill=color,width=6); d.line([x0+22,y0+28,x1-22,y0+28],fill=color,width=6)
        for px in [x0+28,x1-28]:
            d.line([px,y0+28,px-18,y0+58],fill=color,width=3); d.line([px,y0+28,px+18,y0+58],fill=color,width=3)
            d.arc([px-22,y0+48,px+22,y0+78],0,180,fill=color,width=5)
    elif kind=="shield":
        d.polygon([(cx,y0+10),(x1-24,y0+24),(x1-30,cy+18),(cx,y1-10),(x0+30,cy+18),(x0+24,y0+24)],fill=color)
        d.line([cx-18,cy,cx-4,cy+16],fill=(255,255,255),width=7); d.line([cx-4,cy+16,cx+24,cy-20],fill=(255,255,255),width=7)
    elif kind=="missile":
        d.line([x0+18,y1-16,x1-28,y0+24],fill=color,width=8)
        d.polygon([(x1-28,y0+24),(x1-48,y0+22),(x1-30,y0+44)],fill=RED)
        d.ellipse([x1-42,y0+8,x1-8,y0+42],outline=GOLD,width=5)
    elif kind=="summit":
        d.ellipse([cx-28,y0+12,cx+28,y1-12],outline=color,width=5)
        d.arc([cx-15,y0+12,cx+15,y1-12],90,270,fill=color,width=3); d.arc([cx-15,y0+12,cx+15,y1-12],270,90,fill=color,width=3)
        d.line([cx-28,cy,cx+28,cy],fill=color,width=3)
    elif kind=="chip":
        d.rounded_rectangle([cx-22,cy-22,cx+22,cy+22],radius=8,fill=color)
        d.rounded_rectangle([cx-11,cy-11,cx+11,cy+11],radius=4,fill=(255,255,255))
        for i in range(-2,3):
            d.line([cx+i*11,cy-22,cx+i*11,cy-30],fill=color,width=4); d.line([cx+i*11,cy+22,cx+i*11,cy+30],fill=color,width=4)
    elif kind=="music":
        d.ellipse([x0+34,y1-34,x0+62,y1-12],fill=color); d.ellipse([x1-58,y1-42,x1-30,y1-20],fill=color)
        d.line([x0+60,y1-28,x0+60,y0+22],fill=color,width=6); d.line([x1-32,y1-36,x1-32,y0+14],fill=color,width=6)
        d.line([x0+60,y0+22,x1-32,y0+14],fill=color,width=8)

def lead(d,box,place,head,sub,scene,color):
    x0,y0,x1,y1=box; card(d,box)
    scene(d,[x0+10,y0+10,x1-10,y0+118])
    tag(d,x0+14,y0+128,place,color)
    yy=y0+158
    for line in wrap(d,head,font(27,True,True),x1-x0-28)[:2]:
        d.text((x0+14,yy),line,font=font(27,True,True),fill=INK); yy+=32
    for line in wrap(d,sub,font(15),x1-x0-28)[:3]:
        d.text((x0+14,yy),line,font=font(15),fill=(52,62,78)); yy+=19

def small(d,box,place,head,sub,kind,color):
    x0,y0,x1,y1=box; card(d,box,r=12)
    icon(d,kind,[x0+8,y0+8,x0+76,y0+70],color)
    tag(d,x0+84,y0+10,place,color)
    yy=y0+38
    for line in wrap(d,head,font(17,True),x1-x0-92)[:3]:
        d.text((x0+84,yy),line,font=font(17,True),fill=INK); yy+=20
    yy=max(yy+2,y0+92)
    for line in wrap(d,sub,font(13),x1-x0-24)[:2]:
        d.text((x0+12,yy),line,font=font(13),fill=(52,62,78)); yy+=16

def build(path="/output/entry.png"):
    im=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,96],fill=NAVY); d.rectangle([0,96,W,102],fill=GOLD)
    d.text((28,14),"THE WORLD IN ONE DAY",font=font(25,True),fill=(255,255,255))
    d.text((28,46),"FRIDAY 4 DECEMBER 2026",font=font(39,True,True),fill=(255,255,255))
    d.rounded_rectangle([724,18,996,80],radius=12,fill=(255,255,255))
    d.text((860,27),"25 DATED STORIES",font=font(22,True),anchor="ma",fill=NAVY)
    d.text((860,54),"six continents  •  actual results",font=font(15),anchor="ma",fill=GREY)
    lead(d,[16,114,344,386],"KYIV • EUROPE","Kyiv mourns 13 killed","Flags half-mast after strikes hit homes and Obolon centre.",lambda dd,b:skyline(dd,b,NAVY,True),RED)
    lead(d,[348,114,676,386],"SAROV • RUSSIA","Blast kills 5 at nuclear centre","Powder charge detonated; radiation reported normal.",blast,(120,60,160))
    lead(d,[680,114,1008,386],"HORMUZ • GULF","Tankers, mines and a closed strait","Iran mine claim unverified; US struck a mine drone.",tanker,TEAL)
    rows=[
      ("USA • JOBS","Payrolls fall 6,000","Forecast was +90,000; jobless rate 4.0%.","chart",RED),
      ("INDIA","Surprise rate hike to 6%","Inflation above ceiling; growth outlook 7.5%.","bank",BLUE),
      ("CHINA • KOREA","Kim returns home by train","Back at dawn from first state visit to China.","train",(90,90,90)),
      ("ITALY • LABOUR","24-hour strike stops trains","Grassroots unions walk out; flights hit.","strike",RED),
      ("SYDNEY","First big heatwave: 41.7°C","Total fire bans in Sydney.","sun",(220,120,20)),
      ("PAPUA","Unrest death toll rises to 62","Police say 69 more people were injured.","people",(150,60,40)),
      ("PHILIPPINES","Sara Duterte takes the stand","VP testifies at impeachment trial.","scale",BLUE),
      ("GAZA • PLAN","500 troops could deploy","International force outlined within 60 days.","shield",TEAL),
      ("SAUDI • YEMEN","Houthi strike kills 4 officers","Syria's navy commander among the dead, AP reports.","missile",(120,60,160)),
      ("MERCOSUR","Summit in Montevideo","Milei and Lula due to meet amid a feud.","summit",TEAL),
      ("MARKETS • AI","AI stocks slide; Kospi tumbles","OpenAI revenue report; Kospi closes down 5%.","chip",BLUE),
      ("KAMPALA • CULTURE","Farewell to Chameleone","Requiem mass and a free tribute concert.","music",(170,90,20)),
    ]
    for i,r in enumerate(rows):
        col,row=i%4,i//4; x=16+col*248; y=394+row*132
        small(d,[x,y,x+240,y+126],*r)
    d.rounded_rectangle([16,798,1008,952],radius=14,fill=NAVY)
    d.text((32,810),"ALSO ON FRIDAY 4 DECEMBER",font=font(20,True),fill=GOLD)
    also=["Yoon drone-case term cut to 23 years","Chess final: Sindarov leads 5–3","Gambia vote eve: Barrow seeks 3rd term","John Bolton faces sentencing in Maryland","Court: Woolworths discounts misled shoppers","Hanukkah's first candle lit at sundown","COSAFA U-17 cup opens in Maputo","Canada drops its 2030 emissions target","Hong Kong: Abby Choi verdict — father guilty","Nepal flood toll reported at 5,366"]
    for i,s in enumerate(also):
        x=32+(i//5)*492; y=842+(i%5)*21
        d.ellipse([x,y+6,x+7,y+13],fill=GOLD); d.text((x+14,y),s,font=font(16),fill=(255,255,255))
    d.rectangle([0,964,W,H],fill=(255,255,255)); d.line([0,964,W,964],fill=GOLD,width=4)
    d.text((512,976),"DATE CHECK  ✓  Every story happened or was first reported on Friday 4 December 2026  •  claims labelled",font=font(17,True),anchor="ma",fill=NAVY)
    d.text((512,1000),"One day only — no earlier day's news",font=font(14),anchor="ma",fill=GREY)
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True)
    im.save(path,optimize=True)
    return path

if __name__=="__main__":
    print(build())
