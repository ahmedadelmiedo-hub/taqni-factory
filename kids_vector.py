"""Flat vector scenes for the mascots (Lulu fox, Bibo elephant) and word pictures. Pure PIL, no network, no AI images."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
OUT=(60,30,70)
def ell(d,cx,cy,rx,ry,fill,outline=None,w=0):
    d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=fill,outline=outline,width=w)
def fox(S=1.0, scarf=True):
    """fox head+body on transparent 1000x1100 canvas"""
    im=Image.new("RGBA",(1000,1100),(0,0,0,0)); d=ImageDraw.Draw(im)
    O=(255,140,40); D=(215,95,20); Wt=(255,246,232)
    # tail behind
    ell(d,820,930,150,95,O); ell(d,915,900,62,45,Wt)
    # body
    ell(d,500,930,260,230,O); ell(d,500,960,150,170,Wt)
    # ears
    d.polygon([(220,330),(250,40),(450,230)],fill=O); d.polygon([(780,330),(750,40),(550,230)],fill=O)
    d.polygon([(265,280),(280,120),(390,235)],fill=(255,190,170)); d.polygon([(735,280),(720,120),(610,235)],fill=(255,190,170))
    # head
    ell(d,500,440,370,320,O)
    # cheeks white
    ell(d,330,540,190,140,Wt); ell(d,670,540,190,140,Wt); ell(d,500,580,150,110,Wt)
    # eyes
    for x in (360,640):
        ell(d,x,430,62,78,(40,25,40)); ell(d,x+18,405,22,26,(255,255,255)); ell(d,x-14,450,10,10,(255,255,255))
    # blush
    ell(d,255,520,45,28,(255,150,140)); ell(d,745,520,45,28,(255,150,140))
    # nose + mouth
    ell(d,500,520,48,36,(40,25,40))
    d.arc((410,520,500,620),20,160,fill=(40,25,40),width=10); d.arc((500,520,590,620),20,160,fill=(40,25,40),width=10)
    d.pieslice((440,570,560,680),0,180,fill=(200,60,70))
    if not scarf: return im
    # scarf
    d.rounded_rectangle((250,740,750,850),radius=55,fill=(40,130,230)); d.rounded_rectangle((250,740,750,780),radius=20,fill=(90,170,250))
    d.rounded_rectangle((590,800,700,1010),radius=40,fill=(40,130,230))
    return im
def ele(S=1.0):
    im=Image.new("RGBA",(1000,1100),(0,0,0,0)); d=ImageDraw.Draw(im)
    B=(120,190,245); L=(175,220,255); P=(255,170,190)
    ell(d,500,930,250,230,B); ell(d,500,960,150,170,L)
    # ears
    ell(d,200,420,170,220,B); ell(d,200,420,105,150,P); ell(d,800,420,170,220,B); ell(d,800,420,105,150,P)
    # head
    ell(d,500,420,300,300,B)
    # trunk
    d.rounded_rectangle((430,480,570,880),radius=70,fill=B); ell(d,500,880,95,60,B)
    for y in (560,640,720,800): d.arc((430,y-30,570,y+30),0,180,fill=(90,160,220),width=7)
    # eyes
    for x in (390,610):
        ell(d,x,380,48,62,(40,25,40)); ell(d,x+14,360,17,20,(255,255,255))
    ell(d,300,480,38,24,(255,150,160)); ell(d,700,480,38,24,(255,150,160))
    # tusk-free smile
    d.arc((400,520,600,640),15,165,fill=(40,25,40),width=9)
    # bow
    d.polygon([(500,140),(380,60),(380,200)],fill=(255,215,40)); d.polygon([(500,140),(620,60),(620,200)],fill=(255,215,40)); ell(d,500,140,34,34,(240,180,20))
    return im
def outline(im,color=(255,255,255),px=14):
    a=im.split()[3].filter(ImageFilter.MaxFilter(px*2+1))
    bg=Image.new("RGBA",im.size,color+(0,)); bg.putalpha(a)
    o=Image.new("RGBA",im.size,(0,0,0,0)); o.alpha_composite(bg); o.alpha_composite(im); return o

def outline(im, color=(255, 255, 255), px=14):
    a = im.split()[3].filter(ImageFilter.MaxFilter(px * 2 + 1))
    bg = Image.new("RGBA", im.size, color + (0,)); bg.putalpha(a)
    o = Image.new("RGBA", im.size, (0, 0, 0, 0)); o.alpha_composite(bg); o.alpha_composite(im); return o

def _canvas(): 
    im = Image.new("RGBA", (800, 800), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
K = (40, 25, 40)
def _eye(d, x, y, r=26):
    ell(d, x, y, r, r * 1.2, K); ell(d, x + r * .3, y - r * .3, r * .38, r * .38, (255, 255, 255))

def o_rabbit():
    im, d = _canvas(); Wt = (250, 250, 255); P = (255, 175, 195)
    ell(d, 400, 600, 190, 160, Wt); ell(d, 560, 640, 45, 40, (255, 255, 255))
    ell(d, 300, 190, 60, 170, Wt); ell(d, 300, 200, 28, 130, P); ell(d, 500, 190, 60, 170, Wt); ell(d, 500, 200, 28, 130, P)
    ell(d, 400, 400, 190, 170, Wt)
    _eye(d, 335, 380); _eye(d, 465, 380)
    ell(d, 400, 440, 20, 15, (255, 120, 150)); d.arc((360, 440, 400, 490), 10, 150, fill=K, width=6); d.arc((400, 440, 440, 490), 30, 170, fill=K, width=6)
    ell(d, 285, 450, 28, 18, (255, 190, 200)); ell(d, 515, 450, 28, 18, (255, 190, 200))
    return im
def o_duck():
    im, d = _canvas(); Y = (255, 215, 50); Or = (255, 150, 40)
    ell(d, 400, 560, 250, 190, Y); ell(d, 330, 560, 120, 80, (255, 190, 30)); 
    ell(d, 470, 270, 150, 150, Y); d.polygon([(560, 300), (700, 330), (560, 380)], fill=Or)
    _eye(d, 490, 240, 22); ell(d, 440, 330, 28, 18, (255, 170, 120))
    d.polygon([(200, 560), (110, 480), (150, 600)], fill=Y)
    ell(d, 330, 760, 55, 22, Or); ell(d, 470, 760, 55, 22, Or)
    return im
def o_apple():
    im, d = _canvas(); R = (235, 45, 55)
    ell(d, 330, 450, 200, 220, R); ell(d, 470, 450, 200, 220, R); ell(d, 400, 560, 190, 170, R)
    ell(d, 330, 360, 40, 70, (255, 130, 140)); d.rectangle((388, 140, 412, 250), fill=(110, 70, 30))
    d.polygon([(412, 190), (520, 120), (540, 210), (430, 230)], fill=(90, 190, 70))
    return im
def o_banana():
    im, d = _canvas(); Y = (255, 225, 60)
    d.arc((100, 40, 700, 700), 20, 160, fill=Y, width=130); d.arc((100, 40, 700, 700), 20, 160, fill=(255, 205, 40), width=30)
    ell(d, 118, 420, 22, 22, (110, 70, 30)); ell(d, 640, 550, 22, 22, (110, 70, 30))
    return im
def o_star():
    im, d = _canvas(); pts = []
    for i in range(10):
        r = 330 if i % 2 == 0 else 150; a = -math.pi / 2 + i * math.pi / 5
        pts.append((400 + r * math.cos(a), 420 + r * math.sin(a)))
    d.polygon(pts, fill=(255, 215, 40)); _eye(d, 340, 420, 20); _eye(d, 460, 420, 20); d.arc((350, 450, 450, 530), 20, 160, fill=K, width=8)
    return im
def o_ball():
    im, d = _canvas(); ell(d, 400, 420, 300, 300, (255, 90, 90))
    d.pieslice((100, 120, 700, 720), 200, 260, fill=(255, 255, 255)); d.pieslice((100, 120, 700, 720), 20, 80, fill=(255, 255, 255))
    d.pieslice((100, 120, 700, 720), 290, 350, fill=(80, 170, 250)); d.pieslice((100, 120, 700, 720), 110, 170, fill=(80, 170, 250))
    return im
def o_flower():
    im, d = _canvas(); d.rectangle((388, 400, 412, 760), fill=(70, 170, 70)); ell(d, 470, 620, 80, 30, (90, 190, 80))
    for a in range(6): ell(d, 400 + 150 * math.cos(a * 1.047), 300 + 150 * math.sin(a * 1.047), 95, 95, (255, 120, 170))
    ell(d, 400, 300, 90, 90, (255, 215, 50)); _eye(d, 370, 290, 14); _eye(d, 430, 290, 14); d.arc((365, 310, 435, 350), 20, 160, fill=K, width=6)
    return im
def o_fish():
    im, d = _canvas(); B = (80, 170, 250)
    ell(d, 340, 400, 270, 190, B); d.polygon([(560, 400), (730, 250), (730, 550)], fill=(60, 140, 230)); ell(d, 300, 430, 120, 90, (140, 205, 255))
    _eye(d, 190, 360, 30); d.arc((120, 410, 220, 480), 20, 160, fill=K, width=8)
    return im
def o_cat():
    im, d = _canvas(); G = (150, 150, 170)
    d.polygon([(190, 300), (200, 80), (350, 220)], fill=G); d.polygon([(610, 300), (600, 80), (450, 220)], fill=G)
    ell(d, 400, 440, 250, 220, G); ell(d, 400, 520, 150, 110, (235, 235, 245))
    _eye(d, 315, 400); _eye(d, 485, 400); ell(d, 400, 470, 22, 16, (255, 130, 150))
    for y in (480, 510):
        d.line((250, y, 130, y - 20), fill=K, width=5); d.line((550, y, 670, y - 20), fill=K, width=5)
    d.arc((360, 480, 400, 530), 10, 150, fill=K, width=6); d.arc((400, 480, 440, 530), 30, 170, fill=K, width=6)
    return im
def o_tree():
    im, d = _canvas(); d.rectangle((350, 450, 450, 780), fill=(140, 90, 50))
    for (x, y, r) in [(400, 230, 190), (270, 360, 150), (530, 360, 150)]: ell(d, x, y, r, r, (70, 180, 80))
    return im
def o_sun():
    im, d = _canvas()
    for a in range(12): 
        x, y = 400 + 340 * math.cos(a * .5236), 400 + 340 * math.sin(a * .5236); ell(d, x, y, 28, 28, (255, 190, 40))
    ell(d, 400, 400, 230, 230, (255, 215, 50)); _eye(d, 330, 370, 22); _eye(d, 470, 370, 22); d.arc((330, 410, 470, 520), 20, 160, fill=K, width=9)
    return im
def o_house():
    im, d = _canvas(); d.rectangle((150, 360, 650, 740), fill=(255, 200, 120)); d.polygon([(100, 380), (400, 120), (700, 380)], fill=(220, 80, 70))
    d.rectangle((340, 520, 460, 740), fill=(120, 80, 50)); d.rectangle((190, 440, 290, 540), fill=(160, 215, 255)); d.rectangle((510, 440, 610, 540), fill=(160, 215, 255))
    return im
def o_heart():
    im, d = _canvas(); ell(d, 290, 300, 150, 150, (240, 70, 110)); ell(d, 510, 300, 150, 150, (240, 70, 110))
    d.polygon([(160, 370), (640, 370), (400, 700)], fill=(240, 70, 110)); _eye(d, 340, 400, 20); _eye(d, 460, 400, 20); d.arc((350, 430, 450, 500), 20, 160, fill=K, width=8)
    return im
def o_car():
    im, d = _canvas(); d.rounded_rectangle((70, 380, 730, 600), radius=60, fill=(235, 70, 70)); d.rounded_rectangle((200, 230, 600, 400), radius=70, fill=(235, 70, 70))
    d.rounded_rectangle((235, 260, 390, 385), radius=25, fill=(170, 220, 255)); d.rounded_rectangle((410, 260, 565, 385), radius=25, fill=(170, 220, 255))
    for x in (230, 570): ell(d, x, 610, 80, 80, K); ell(d, x, 610, 36, 36, (200, 200, 210))
    return im
def o_fox():
    im = fox(scarf=False); return im.resize((800, 880)).crop((0, 0, 800, 800)) if False else im.resize((730, 803))

def o_corn():
    im, d = _canvas(); Y = (255, 205, 45); G = (90, 180, 70); G2 = (70, 160, 55)
    d.polygon([(400, 770), (235, 570), (265, 290), (360, 430), (375, 700)], fill=G)
    d.polygon([(400, 770), (565, 570), (535, 290), (440, 430), (425, 700)], fill=G2)
    ell(d, 400, 420, 130, 270, Y)
    for yy in range(230, 640, 55): d.arc((285, yy - 25, 515, yy + 30), 0, 180, fill=(235, 175, 30), width=6)
    for xx in (355, 400, 445): d.line((xx, 185, xx, 640), fill=(235, 175, 30), width=5)
    d.polygon([(375, 150), (400, 80), (410, 150)], fill=(200, 150, 80)); d.polygon([(400, 150), (440, 90), (435, 155)], fill=(215, 165, 90))
    return im
def o_pomegranate():
    im, d = _canvas(); R = (225, 45, 60)
    ell(d, 400, 460, 235, 225, R)
    d.polygon([(340, 230), (360, 140), (395, 215), (430, 140), (455, 230)], fill=(190, 35, 50))
    ell(d, 320, 380, 60, 80, (245, 110, 115))
    d.ellipse((470, 520, 590, 640), fill=(150, 25, 40)); 
    for a in range(7): ell(d, 530 + 45 * math.cos(a * .897), 580 + 45 * math.sin(a * .897), 16, 16, (255, 120, 130))
    return im
def o_sand():
    im, d = _canvas(); S = (240, 205, 120); S2 = (225, 185, 100)
    d.pieslice((60, 280, 740, 900), 180, 360, fill=S)
    d.pieslice((300, 380, 900, 950), 180, 360, fill=S2)
    r = random.Random(7)
    for _ in range(18): ell(d, r.randint(150, 650), r.randint(520, 700), 7, 5, S2)
    d.polygon([(620, 300), (640, 220), (660, 300)], fill=(235, 70, 70)); d.line((640, 300, 640, 380), fill=K, width=6)
    return im
def o_camel():
    im, d = _canvas(); T = (230, 190, 120); T2 = (210, 170, 100)
    for x in (300, 510): d.rounded_rectangle((x - 25, 560, x + 25, 750), radius=20, fill=T2)
    ell(d, 400, 480, 230, 160, T); ell(d, 360, 330, 100, 95, T)
    d.rounded_rectangle((520, 200, 620, 460), radius=55, fill=T)
    ell(d, 590, 200, 85, 70, T); ell(d, 650, 215, 45, 35, T2)
    d.polygon([(545, 150), (555, 100), (585, 145)], fill=T2)
    _eye(d, 585, 185, 18); d.arc((600, 225, 660, 265), 20, 160, fill=K, width=6)
    d.polygon([(180, 470), (140, 540), (170, 560)], fill=T2)
    return im
def o_carrot():
    im, d = _canvas(); O = (255, 140, 40); G = (80, 180, 70)
    d.polygon([(330, 320), (470, 320), (410, 720)], fill=O)
    for yy in (400, 480, 560): d.line((345, yy, 440, yy + 15), fill=(230, 115, 25), width=7)
    for (dx, rr) in [(-70, 1.0), (0, 1.2), (70, 1.0)]: ell(d, 400 + dx, 250 - 40 * rr, 28, 110 * rr, G)
    return im
def o_horse():
    im, d = _canvas(); B = (185, 125, 65); B2 = (160, 105, 50)
    for x in (300, 520): d.rounded_rectangle((x - 25, 540, x + 25, 750), radius=20, fill=B2)
    ell(d, 410, 460, 220, 150, B)
    d.rounded_rectangle((530, 220, 630, 440), radius=50, fill=B)
    ell(d, 600, 230, 95, 70, B); ell(d, 670, 250, 45, 32, B2)
    d.polygon([(555, 175), (570, 115), (600, 170)], fill=B2)
    d.polygon([(520, 190), (480, 240), (530, 300), (560, 260)], fill=(120, 70, 30))
    _eye(d, 600, 215, 18); d.arc((620, 250, 680, 290), 20, 160, fill=K, width=6)
    d.polygon([(195, 430), (130, 520), (160, 570)], fill=(120, 70, 30))
    return im
def o_whale():
    im, d = _canvas(); B = (90, 160, 235); L = (160, 215, 255)
    ell(d, 400, 460, 270, 180, B); d.polygon([(620, 460), (770, 330), (760, 470), (790, 560), (630, 520)], fill=B)
    d.pieslice((200, 460, 620, 720), 0, 180, fill=L)
    _eye(d, 250, 420, 26); d.arc((200, 440, 330, 530), 20, 160, fill=K, width=8)
    for (x, y, r) in [(360, 210, 25), (410, 150, 32), (460, 200, 22)]: ell(d, x, y, r, r * 1.3, L)
    return im
def o_sheep():
    im, d = _canvas(); Wt = (245, 245, 250); G = (120, 110, 130)
    for x in (320, 480): d.rounded_rectangle((x - 22, 560, x + 22, 730), radius=18, fill=G)
    for (x, y, r) in [(280, 460, 120), (400, 420, 150), (520, 460, 120), (330, 540, 110), (470, 540, 110), (400, 500, 130)]: ell(d, x, y, r, r * .85, Wt)
    ell(d, 400, 330, 95, 85, G); ell(d, 310, 330, 40, 25, G); ell(d, 490, 330, 40, 25, G)
    for (x, y, r) in [(350, 260, 45), (400, 245, 50), (450, 260, 45)]: ell(d, x, y, r, r * .8, Wt)
    _eye(d, 365, 320, 16); _eye(d, 435, 320, 16)
    ell(d, 400, 355, 14, 10, (255, 150, 160)); d.arc((370, 355, 400, 390), 20, 150, fill=K, width=5); d.arc((400, 355, 430, 390), 30, 160, fill=K, width=5)
    return im
def o_bread():
    im, d = _canvas(); Br = (235, 180, 90); Br2 = (210, 150, 65)
    d.rounded_rectangle((130, 300, 670, 560), radius=110, fill=Br)
    for xx in (280, 400, 520): d.arc((xx - 45, 360, xx + 45, 480), 200, 340, fill=Br2, width=12)
    r = random.Random(4)
    for _ in range(14): ell(d, r.randint(180, 620), r.randint(340, 520), 6, 4, Br2)
    return im
def o_rooster():
    im, d = _canvas(); R = (220, 60, 50); O = (255, 150, 40); G = (60, 160, 90)
    d.polygon([(220, 500), (90, 350), (140, 520), (80, 480), (170, 580)], fill=G)
    ell(d, 380, 520, 200, 170, R)
    ell(d, 520, 320, 110, 100, R); d.polygon([(610, 320), (700, 345), (610, 375)], fill=O)
    for (x, y) in [(480, 200), (520, 180), (560, 200)]: ell(d, x, y, 32, 42, (235, 70, 60))
    d.pieslice((560, 370, 630, 440), 0, 180, fill=(235, 70, 60))
    _eye(d, 540, 300, 20)
    d.line((400, 670, 400, 740), fill=O, width=10); d.line((340, 740, 460, 740), fill=O, width=8)
    return im
def o_bear():
    im, d = _canvas(); B = (165, 115, 70); L = (225, 190, 150)
    ell(d, 400, 620, 220, 180, B)
    ell(d, 260, 220, 80, 80, B); ell(d, 260, 220, 42, 42, L); ell(d, 540, 220, 80, 80, B); ell(d, 540, 220, 42, 42, L)
    ell(d, 400, 420, 240, 220, B)
    ell(d, 400, 490, 120, 90, L)
    _eye(d, 320, 380); _eye(d, 480, 380)
    ell(d, 400, 460, 30, 22, K); d.arc((355, 480, 400, 540), 10, 150, fill=K, width=7); d.arc((400, 480, 445, 540), 30, 170, fill=K, width=7)
    return im
def o_giraffe():
    im, d = _canvas(); Y = (255, 210, 80); S = (200, 140, 60)
    d.rounded_rectangle((320, 220, 480, 780), radius=70, fill=Y)
    for (x, y, r) in [(360, 320, 30), (440, 380, 25), (370, 470, 28), (450, 560, 24), (360, 640, 26), (430, 700, 22)]: ell(d, x, y, r, r * 1.1, S)
    ell(d, 400, 180, 120, 90, Y)
    d.line((350, 110, 345, 55), fill=S, width=10); d.line((450, 110, 455, 55), fill=S, width=10)
    ell(d, 345, 50, 16, 16, S); ell(d, 455, 50, 16, 16, S)
    d.polygon([(290, 160), (230, 130), (285, 195)], fill=Y); d.polygon([(510, 160), (570, 130), (515, 195)], fill=Y)
    _eye(d, 350, 165, 20); _eye(d, 450, 165, 20)
    ell(d, 400, 225, 50, 30, Y); ell(d, 385, 225, 8, 8, K); ell(d, 415, 225, 8, 8, K)
    d.arc((360, 215, 440, 265), 20, 160, fill=K, width=6)
    return im

def o_soap():
    im, d = _canvas(); P = (255, 175, 205); B = (225, 242, 255)
    for (x, y, r) in [(300, 220, 45), (420, 160, 55), (530, 230, 40), (370, 260, 30)]: ell(d, x, y, r, r, B)
    d.rounded_rectangle((170, 330, 630, 570), radius=90, fill=P)
    d.rounded_rectangle((230, 380, 420, 430), radius=25, fill=(255, 210, 228))
    return im
def o_frog():
    im, d = _canvas(); G = (110, 200, 90); L = (200, 240, 170)
    d.polygon([(190, 560), (110, 640), (250, 640)], fill=G); d.polygon([(610, 560), (690, 640), (550, 640)], fill=G)
    ell(d, 400, 520, 230, 170, G)
    ell(d, 285, 310, 80, 85, G); ell(d, 515, 310, 80, 85, G)
    _eye(d, 285, 300, 30); _eye(d, 515, 300, 30)
    ell(d, 400, 560, 130, 90, L)
    d.arc((280, 450, 520, 610), 20, 160, fill=K, width=9)
    return im
def o_tomato():
    im, d = _canvas(); R = (240, 50, 45); G = (80, 170, 60)
    ell(d, 400, 460, 250, 230, R)
    for a in range(5): d.polygon([(400, 240), (400 + 130 * math.cos(a * 1.256 - .6), 240 + 110 * math.sin(a * 1.256 - .6)), (400 + 40 * math.cos(a * 1.256 + .7), 250 + 40 * math.sin(a * 1.256 + .7))], fill=G)
    d.rectangle((388, 140, 412, 235), fill=G)
    ell(d, 320, 380, 55, 75, (250, 120, 110))
    return im
def o_airplane():
    im, d = _canvas(); W = (245, 248, 252); B = (90, 160, 235); R = (240, 80, 70)
    d.rounded_rectangle((120, 380, 680, 480), radius=90, fill=W)
    d.polygon([(300, 430), (420, 220), (500, 230), (440, 430)], fill=B)
    d.polygon([(620, 400), (720, 300), (740, 330), (680, 430)], fill=R)
    d.polygon([(120, 430), (60, 500), (160, 490)], fill=R)
    for x in range(230, 560, 70): ell(d, x, 415, 20, 20, (150, 210, 250))
    ell(d, 620, 415, 24, 24, (150, 210, 250))
    return im
def o_envelope():
    im, d = _canvas(); W = (250, 250, 255); E = (150, 190, 240)
    d.rounded_rectangle((130, 250, 670, 590), radius=30, fill=W, outline=E, width=14)
    d.polygon([(140, 270), (400, 480), (660, 270), (660, 310), (400, 520), (140, 310)], fill=E)
    return im
def o_grapes():
    im, d = _canvas(); P = (150, 80, 190); G = (90, 180, 70)
    d.line((400, 130, 400, 220), fill=(110, 70, 30), width=12)
    d.polygon([(400, 160), (500, 100), (520, 190), (420, 200)], fill=G)
    for row, xs in enumerate([(280, 400, 520), (340, 460), (400,)]):
        for x in xs: ell(d, x, 300 + row * 130, 75, 75, P)
    ell(d, 330, 260, 25, 25, (200, 150, 220))
    return im
def o_gazelle():
    im, d = _canvas(); T = (225, 175, 105); T2 = (200, 150, 85)
    for x in (310, 510): d.rounded_rectangle((x - 20, 540, x + 20, 750), radius=16, fill=T2)
    ell(d, 410, 460, 210, 140, T)
    d.rounded_rectangle((540, 250, 630, 440), radius=45, fill=T)
    ell(d, 605, 260, 80, 62, T); ell(d, 665, 275, 38, 28, T2)
    d.line((575, 210, 545, 90), fill=(110, 75, 40), width=12); d.line((630, 205, 650, 85), fill=(110, 75, 40), width=12)
    d.polygon([(555, 215), (500, 180), (545, 250)], fill=T2)
    _eye(d, 600, 245, 16); d.arc((615, 275, 670, 310), 20, 160, fill=K, width=6)
    d.polygon([(205, 440), (160, 500), (185, 530)], fill=T2)
    ell(d, 380, 500, 120, 70, (250, 240, 225))
    return im
def o_strawberry():
    im, d = _canvas(); R = (240, 55, 75); G = (80, 180, 70)
    ell(d, 400, 430, 220, 200, R); d.polygon([(195, 480), (605, 480), (400, 720)], fill=R)
    for a in range(5): d.polygon([(400, 235), (400 + 120 * math.cos(a * 1.256 - .5), 235 + 100 * math.sin(a * 1.256 - .5)), (400 + 35 * math.cos(a * 1.256 + .8), 245 + 35 * math.sin(a * 1.256 + .8))], fill=G)
    d.rectangle((390, 150, 410, 230), fill=G)
    r = random.Random(9)
    for _ in range(16): ell(d, r.randint(260, 540), r.randint(320, 620), 8, 11, (255, 225, 90))
    return im
def o_butterfly():
    im, d = _canvas(); P = (255, 130, 180); B = (140, 190, 255)
    ell(d, 245, 330, 150, 130, P); ell(d, 555, 330, 150, 130, P)
    ell(d, 265, 520, 120, 100, B); ell(d, 535, 520, 120, 100, B)
    ell(d, 245, 330, 70, 60, (255, 200, 225)); ell(d, 555, 330, 70, 60, (255, 200, 225))
    ell(d, 400, 420, 45, 150, (60, 45, 60))
    ell(d, 400, 250, 42, 42, (60, 45, 60))
    d.arc((360, 170, 400, 240), 100, 200, fill=K, width=6); d.arc((400, 170, 440, 240), 340, 80, fill=K, width=6)
    ell(d, 355, 175, 8, 8, K); ell(d, 445, 175, 8, 8, K)
    return im
def o_moon():
    im, d = _canvas(); Y = (255, 220, 90)
    ell(d, 400, 400, 260, 260, Y)
    for (x, y, r) in [(300, 300, 40), (470, 380, 55), (350, 500, 35), (500, 530, 28)]: ell(d, x, y, r, r, (240, 195, 65))
    _eye(d, 340, 370, 22); _eye(d, 470, 370, 22); d.arc((340, 420, 470, 510), 20, 160, fill=K, width=8)
    return im
def o_crescent():
    im, d = _canvas(); Y = (255, 220, 90)
    mask = Image.new("L", (800, 800), 0); m = ImageDraw.Draw(mask)
    m.ellipse((170, 120, 630, 680), fill=255); m.ellipse((330, 60, 720, 620), fill=0)
    y = Image.new("RGBA", (800, 800), Y + (255,)); y.putalpha(mask)
    im.alpha_composite(y)
    for (x, y2, r) in [(620, 180, 14), (680, 300, 10), (180, 700, 12)]: ell(d, x, y2, r, r, (255, 240, 170))
    return im
def o_monkey():
    im, d = _canvas(); B = (150, 100, 60); L = (235, 200, 160)
    ell(d, 400, 640, 190, 150, B)
    ell(d, 165, 360, 70, 85, B); ell(d, 165, 360, 36, 48, L); ell(d, 635, 360, 70, 85, B); ell(d, 635, 360, 36, 48, L)
    ell(d, 400, 380, 220, 210, B)
    ell(d, 400, 430, 150, 130, L); ell(d, 400, 320, 130, 80, L)
    _eye(d, 330, 330); _eye(d, 470, 330)
    ell(d, 385, 410, 9, 9, K); ell(d, 415, 410, 9, 9, K)
    d.arc((350, 430, 450, 500), 20, 160, fill=K, width=7)
    return im
def o_book():
    im, d = _canvas(); R = (230, 80, 80); W = (252, 250, 240)
    d.rounded_rectangle((200, 160, 620, 640), radius=20, fill=R)
    d.rounded_rectangle((230, 190, 590, 610), radius=10, fill=W)
    d.rectangle((200, 160, 280, 640), fill=R)
    d.rectangle((330, 300, 570, 315), fill=(200, 200, 200)); d.rectangle((330, 360, 570, 375), fill=(200, 200, 200)); d.rectangle((330, 420, 500, 435), fill=(200, 200, 200))
    d.polygon([(480, 160), (530, 160), (530, 300), (505, 270), (480, 300)], fill=(255, 210, 60))
    return im
def o_dog():
    im, d = _canvas(); B = (200, 150, 95); L = (240, 215, 180)
    ell(d, 400, 620, 210, 170, B)
    ell(d, 190, 330, 65, 150, (150, 105, 55)); ell(d, 610, 330, 65, 150, (150, 105, 55))
    ell(d, 400, 400, 230, 210, B)
    ell(d, 400, 480, 130, 100, L)
    _eye(d, 320, 360); _eye(d, 480, 360)
    ell(d, 400, 450, 32, 24, K)
    d.arc((360, 480, 400, 540), 10, 150, fill=K, width=7); d.arc((400, 480, 440, 540), 30, 170, fill=K, width=7)
    d.pieslice((375, 500, 425, 580), 0, 180, fill=(255, 130, 140))
    return im
def o_lemon():
    im, d = _canvas(); Y = (255, 220, 50); G = (90, 180, 70)
    ell(d, 400, 430, 250, 190, Y); ell(d, 160, 430, 30, 25, Y); ell(d, 640, 430, 30, 25, Y)
    d.polygon([(560, 300), (680, 230), (690, 320), (580, 340)], fill=G)
    ell(d, 330, 370, 60, 40, (255, 240, 150))
    return im
def o_umbrella():
    im, d = _canvas(); cols = [(240, 80, 80), (255, 210, 60), (90, 170, 250), (255, 150, 190)]
    for i in range(4): d.pieslice((120, 160, 680, 720), 180 + i * 45, 225 + i * 45, fill=cols[i])
    for x in range(207, 700, 87): d.pieslice((x - 45, 470, x + 45, 560), 0, 180, fill=(245, 248, 255))
    d.line((400, 170, 400, 620), fill=K, width=10)
    d.arc((340, 580, 460, 700), 0, 180, fill=K, width=12)
    ell(d, 400, 155, 14, 14, K)
    return im
def o_bee():
    im, d = _canvas(); Y = (255, 210, 50)
    ell(d, 300, 260, 110, 80, (235, 245, 255, 220)); ell(d, 480, 260, 110, 80, (235, 245, 255, 220))
    ell(d, 400, 480, 220, 170, Y)
    for xx in (340, 460): d.pieslice((xx - 80, 320, xx + 80, 640), 270, 90, fill=K)
    ell(d, 260, 430, 80, 80, Y)
    _eye(d, 240, 420, 20); d.arc((220, 440, 290, 490), 20, 160, fill=K, width=6)
    d.line((240, 350, 220, 300), fill=K, width=6); d.line((280, 350, 300, 300), fill=K, width=6)
    ell(d, 218, 295, 8, 8, K); ell(d, 302, 295, 8, 8, K)
    d.polygon([(610, 470), (680, 490), (610, 510)], fill=K)
    return im
def o_pumpkin():
    im, d = _canvas(); O = (255, 145, 45); O2 = (235, 120, 30)
    ell(d, 400, 460, 250, 210, O)
    for xx in (280, 400, 520): d.arc((xx - 110, 270, xx + 110, 650), 270, 90, fill=O2, width=7)
    for xx in (280, 400, 520): d.arc((xx - 110, 270, xx + 110, 650), 90, 270, fill=O2, width=7)
    d.rounded_rectangle((385, 170, 415, 280), radius=12, fill=(110, 140, 60))
    d.polygon([(415, 230), (500, 180), (510, 250), (425, 270)], fill=(90, 180, 70))
    return im
def o_turtle():
    im, d = _canvas(); G = (100, 180, 90); G2 = (70, 150, 70); L = (220, 240, 180)
    ell(d, 400, 520, 250, 170, G); d.pieslice((160, 360, 640, 760), 180, 360, fill=G2)
    for (x, y) in [(330, 470), (470, 470), (400, 540)]:
        pts = [(x + 45 * math.cos(a * 1.047), y + 45 * math.sin(a * 1.047)) for a in range(6)]; d.polygon(pts, outline=L, width=6)
    ell(d, 640, 500, 75, 65, G); _eye(d, 655, 480, 16); d.arc((640, 505, 695, 545), 20, 160, fill=K, width=6)
    for x in (260, 480): ell(d, x, 660, 55, 35, G)
    d.polygon([(155, 520), (110, 550), (155, 565)], fill=G)
    return im
def o_bird():
    im, d = _canvas(); B = (120, 180, 250); L = (220, 240, 255); O = (255, 170, 50)
    ell(d, 400, 480, 210, 180, B); ell(d, 380, 530, 120, 90, L)
    ell(d, 340, 300, 120, 110, B)
    d.polygon([(220, 300), (120, 325), (220, 355)], fill=O)
    _eye(d, 330, 285, 22)
    d.polygon([(590, 450), (720, 380), (700, 500)], fill=B)
    d.arc((300, 460, 500, 580), 200, 340, fill=(90, 150, 220), width=10)
    d.line((380, 660, 380, 720), fill=O, width=8); d.line((430, 660, 430, 720), fill=O, width=8)
    return im

OBJ = {"rabbit": o_rabbit, "duck": o_duck, "apple": o_apple, "banana": o_banana, "star": o_star, "ball": o_ball, "flower": o_flower, "fish": o_fish,
       "cat": o_cat, "tree": o_tree, "sun": o_sun, "house": o_house, "heart": o_heart, "car": o_car, "fox": o_fox, "corn": o_corn, "pomegranate": o_pomegranate, "sand": o_sand, "camel": o_camel,
       "carrot": o_carrot, "horse": o_horse, "whale": o_whale, "sheep": o_sheep, "bread": o_bread, "rooster": o_rooster,
       "bear": o_bear, "giraffe": o_giraffe, "soap": o_soap, "frog": o_frog, "tomato": o_tomato, "airplane": o_airplane,
       "envelope": o_envelope, "grapes": o_grapes, "gazelle": o_gazelle, "strawberry": o_strawberry, "butterfly": o_butterfly,
       "moon": o_moon, "crescent": o_crescent, "monkey": o_monkey, "book": o_book, "dog": o_dog, "lemon": o_lemon,
       "umbrella": o_umbrella, "bee": o_bee, "pumpkin": o_pumpkin, "turtle": o_turtle, "bird": o_bird}
# Arabic word -> object (checked first, so the picture always matches the printed word)
AR = {"أرنب": "rabbit", "ارنب": "rabbit", "بطة": "duck", "بط": "duck", "تفاح": "apple", "تفاحة": "apple", "ثعلب": "fox", "موز": "banana", "نجمة": "star",
      "كرة": "ball", "زهرة": "flower", "وردة": "flower", "سمكة": "fish", "قطة": "cat", "شجرة": "tree", "شمس": "sun", "بيت": "house", "قلب": "heart", "سيارة": "car", "ذرة": "corn", "رمان": "pomegranate", "رمل": "sand", "جمل": "camel",
      "جزر": "carrot", "جزرة": "carrot", "حصان": "horse", "حوت": "whale", "خروف": "sheep", "خبز": "bread", "ديك": "rooster",
      "دب": "bear", "دبدوب": "bear", "زرافة": "giraffe", "صابون": "soap", "ضفدع": "frog", "طماطم": "tomato", "طائرة": "airplane",
      "ظرف": "envelope", "عنب": "grapes", "غزال": "gazelle", "غزالة": "gazelle", "فراولة": "strawberry", "فراشة": "butterfly",
      "قمر": "moon", "هلال": "crescent", "قرد": "monkey", "كتاب": "book", "كلب": "dog", "ليمون": "lemon", "مظلة": "umbrella",
      "نحلة": "bee", "يقطين": "pumpkin", "سلحفاة": "turtle", "عصفورة": "bird", "عصفور": "bird"}
def pick_obj(on_screen, obj=None):
    # forced match: the picture always follows the printed word first
    for w, k in AR.items():
        if w in (on_screen or ""): return k
    if obj in OBJ:
        print(f"[shape-guard] on_screen {on_screen!r} has no drawable word; using obj={obj}")
        return obj
    print(f"[shape-guard] no drawable match for on_screen={on_screen!r} obj={obj!r}; fallback star")
    return "star"

def _bg(idx, W, H):
    S = 2; w, h = W * S, H * S
    pal = [((120, 190, 255), (210, 240, 255)), ((255, 200, 220), (255, 240, 235)), ((150, 220, 200), (235, 255, 240)), ((255, 225, 150), (255, 248, 220))][idx % 4]
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line((0, y, w, y), fill=tuple(int(pal[0][i] + (pal[1][i] - pal[0][i]) * t) for i in range(3)))
    im = im.convert("RGBA"); d = ImageDraw.Draw(im)
    ell(d, w * (.15 + .7 * ((idx * 37) % 10) / 10), h * .17, 110, 110, (255, 225, 90))
    for (x, y, s) in [(.2, .2, 1.0), (.62, .12, .8), (.88, .3, .7)]:
        for dx, dy, r in [(0, 0, 60), (70, -25, 80), (150, 0, 60), (80, 25, 70)]:
            ell(d, w * x + dx * s * S / 1.5, h * y + dy * s * S / 1.5, r * s, r * s * .75, (255, 255, 255, 235))
    g = [(110, 205, 100), (90, 190, 90), (130, 215, 110)]
    d.ellipse((-w * .2, h * .72, w * .7, h * 1.5), fill=g[0]); d.ellipse((w * .4, h * .78, w * 1.3, h * 1.6), fill=g[1]); d.ellipse((w * .1, h * .86, w * .9, h * 1.7), fill=g[2])
    r = random.Random(idx + 3)
    for _ in range(26):
        x = r.randint(0, w); y = r.randint(int(h * .86), int(h * .98))
        for a in range(5): ell(d, x + 12 * math.cos(a * 1.256), y + 12 * math.sin(a * 1.256), 8, 8, r.choice([(255, 120, 160), (255, 255, 255), (255, 210, 60)]))
        ell(d, x, y, 6, 6, (255, 200, 40))
    return im

def _fit(im, height):
    return im.resize((int(im.width * height / im.height), height), Image.LANCZOS)

def vector_scene(idx, on_screen, obj, count, path, W=1280, H=720, who=None, big=False):
    """Writes path (composite jpg), path+'.bg.png', path+'.fg.png' (mascot+object layer, same size as bg)."""
    S = 2; w, h = W * S, H * S
    bg = _bg(idx, W, H)
    fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    key = pick_obj(on_screen, obj); n = max(1, min(int(count or 1), 5))
    who = who or ("fox" if idx % 2 == 0 else "ele")
    if key == "fox": who = "ele"  # word picture is a fox: Lulu (fox) must not appear too
    m = outline((fox() if who == "fox" else ele()), px=14)
    mh = int(h * (0.78 if big else 0.6)); m = _fit(m, mh)
    left = (idx % 3 != 1)
    mx = int(w * .03) if left else w - m.width - int(w * .03)
    fg.alpha_composite(m, (mx, h - mh - int(h * .12)))
    base = OBJ[key]()
    base = outline(base, px=12)
    oh = int(h * (0.6 if n == 1 else 0.36)); o = _fit(base, oh)
    area_x0 = mx + m.width + int(w * .03) if left else int(w * .04)
    area_x1 = w - int(w * .04) if left else mx - int(w * .03)
    step = (area_x1 - area_x0) / n if n > 1 else (area_x1 - area_x0)
    for i in range(n):
        cx = area_x0 + step * (i + .5)
        fg.alpha_composite(o, (int(cx - o.width / 2), int(h * (.62 if n == 1 else .6)) - o.height // 2))
    # keep everything inside the central 80% (the parallax camera zooms 1.25x) and above the caption bar
    inner = fg.resize((int(w * .76), int(h * .76)), Image.LANCZOS); fg = Image.new("RGBA", (w, h), (0, 0, 0, 0)); fg.alpha_composite(inner, (int(w * .12), int(h * .07)))
    comp = bg.copy(); comp.alpha_composite(fg)
    bgS = bg.resize((W, H), Image.LANCZOS); fgS = fg.resize((W, H), Image.LANCZOS); cS = comp.resize((W, H), Image.LANCZOS)
    cS.convert("RGB").save(path, quality=93); bgS.convert("RGB").save(path + ".bg.png"); fgS.save(path + ".fg.png")
    return path
