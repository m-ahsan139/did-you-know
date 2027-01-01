import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["Five big matches in four days. Here's your cricket schedule, in Pakistan time.",
"Saturday, January 2. Sydney Thunder play the Perth Scorchers in the Big Bash, at 1:15 pm.",
"Sunday is a double. South Africa meet England in the third Test at 1:30 pm.",
"At the same time, India and Zimbabwe start their one-day series.",
"Set an alarm for Monday. Australia face New Zealand in Sydney at 4:30 in the morning.",
"And on Tuesday, the Hobart Hurricanes host Sydney Thunder at 1:15 pm.",
"Which one are you watching?"]
F=[(('Sat 2','1:15 pm'),'Thunder v Scorchers','Big Bash League'),(('Sun 3','1:30 pm'),'South Africa v England','3rd Test, Cape Town'),(('Sun 3','1:30 pm'),'India v Zimbabwe','1st ODI, Kolkata'),(('Mon 4','4:30 am'),'Australia v New Zealand','Test match, Sydney'),(('Tue 5','1:15 pm'),'Hurricanes v Thunder','Big Bash League')]
def s0(c,u,q):
    for i in range(5):
        k=pop((u-.1-i*.17)*3.5) if u>.1+i*.17 else 0;x=[270,540,810,405,675][i];y=560 if i<3 else 800
        at(c,x,y,k,lambda i=i:(box(c,-118,-105,236,210,34,C.CARD),box(c,-118,-105,236,210,34,C.LINE,5),ball(c,62,u*120+i*50,RED if i in(1,3) else WHITE if 0 else C.ACC)))
    g=ease((u-when(q,"Here's"))*3);box(c,160,980,760,170,85,C.ACC,a=g);text(c,'2 to 5 January',540,1090,84,C.BG,a=g)
def two(c,u,i,extra):
    fixture(c,440,*F[i],g=ease(u*2.5),on=True);c.save();c.clipRect(skia.Rect.MakeLTRB(90,700,990,1240));extra();c.restore()
def s1(c,u,q):
    def e():c.translate(540,1010);v=max(0,(u*.7)%1.6-.35);player(c,min(1,max(0,v*2.4)),k=.82)
    two(c,u,0,e)
def clock(c,x,y,r,h,m,u,col):
    g=ease(u/1.2);c.drawCircle(x,y,r,paint(C.CARD));c.drawCircle(x,y,r,paint(col,14))
    for i in range(12):a=i*math.pi/6;c.drawLine(x+math.sin(a)*r*.82,y-math.cos(a)*r*.82,x+math.sin(a)*r*.9,y-math.cos(a)*r*.9,paint(C.MUTE,7))
    a=(h%12+m/60)*math.pi/6*g;b=m*math.pi/30*g+(1-g)*6;c.drawLine(x,y,x+math.sin(a)*r*.5,y-math.cos(a)*r*.5,paint(WHITE,16));c.drawLine(x,y,x+math.sin(b)*r*.72,y-math.cos(b)*r*.72,paint(col,11));c.drawCircle(x,y,13,paint(WHITE))
def s2(c,u,q):two(c,u,1,lambda:(stump(c,u),clock(c,760,975,190,13,30,u,C.ACC)))
def stump(c,u):
    c.save();c.translate(330,1170);stumps(c,360,0);c.restore();at(c,330+math.sin(u*2.5)*150,800+30*abs(math.cos(u*2.5)),1,lambda:ball(c,46,u*300))
def s3(c,u,q):fixture(c,440,*F[1],g=1);fixture(c,700,*F[2],g=ease(u*2.5),on=True);text(c,'Both at 1:30 pm',540,1080,84,C.ACC,a=ease((u-.6)*3));text(c,'Sunday, January 3',540,1160,52,C.MUTE,a=ease((u-.8)*3))
def s4(c,u,q):
    def e():
        w=10*math.sin(u*45) if (u%1.2)<.6 else 0;c.save();c.translate(540+w,980)
        for s in(-1,1):c.save();c.rotate(s*38);box(c,-75,-262,150,80,40,C.ACC);c.restore();c.drawLine(s*120,150,s*165,215,paint(C.LINE,26))
        clock(c,0,0,200,4,30,u,C.ACC);c.restore()
    two(c,u,3,e)
def s5(c,u,q):
    def e():
        for i in range(2):
            c.save();c.translate(330+i*420,980+14*math.sin(u*4+i*2));shirt(c,'',C.ACC if i else C.LINE,1.7);c.restore()
        text(c,'v',540,1010,110)
    two(c,u,4,e)
def s6(c,u,q):
    for i,f in enumerate(F):
        y=430+i*162;g=ease((u+.1-i*.12)*4);x=90+(1-g)*300
        if g>0:box(c,x,y,900,140,28,C.CARD,a=g);box(c,x+16,y+16,270,108,20,C.ACC,a=g);text(c,f[0][0],x+151,y+64,42,C.BG,a=g);text(c,f[0][1],x+151,y+110,36,C.BG,a=g);text(c,f[1],x+315,y+88,50,align='l',a=g,maxw=560)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='steel_aqua',backdrop='dots',voice='am_michael',speed=1.1,root=110,beat=.5,show='DAILY CRICKET')
