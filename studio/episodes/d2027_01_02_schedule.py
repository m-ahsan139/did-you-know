import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["Six big cricket matches in four days, in Pakistan time.",
"Sunday, January 3. Sydney Sixers play the Adelaide Strikers at 1:15 pm.",
"At 1:30, South Africa and England start their deciding Test.",
"Also at 1:30, India play Zimbabwe, with Kohli and Rohit in the squad.",
"Monday, January 4. Australia face New Zealand at 4:30 in the morning.",
"Later on Monday, it's Melbourne Stars against Melbourne Renegades, at 12:05 pm.",
"And on Wednesday, India and Zimbabwe meet again at 1:30 pm."]
F=[(('Sun 3','1:15 pm'),'Sixers v Strikers','Big Bash, Canberra'),(('Sun 3','1:30 pm'),'South Africa v England','3rd Test, Cape Town'),(('Sun 3','1:30 pm'),'India v Zimbabwe','1st ODI, Kolkata'),(('Mon 4','4:30 am'),'Australia v New Zealand','4th Test, Sydney'),(('Mon 4','12:05 pm'),'Stars v Renegades','Big Bash, Melbourne'),(('Wed 6','1:30 pm'),'India v Zimbabwe','2nd ODI, Hyderabad')]
def s0(c,u,q):
    at(c,540,710,pop(u*3.5+.3),lambda:text(c,'6',0,150,460,C.ACC))
    for i in range(6):
        a=i*math.pi/3+u*.9;at(c,540+math.cos(a)*310,700+math.sin(a)*240,pop((u-i*.08)*4) if u>i*.08 else 0,lambda:ball(c,48,u*200))
    g=ease((u-.9)*3);box(c,160,1050,760,150,75,C.ACC,a=g);text(c,'3 to 6 January',540,1150,82,C.BG,a=g)
def card(c,u,i,extra):fixture(c,440,*F[i],g=ease(u*2.5),on=True);c.save();extra();c.restore()
def s1(c,u,q):
    def e():
        v=(u*.7)%1.7;c.save();c.translate(360,990);player(c,max(0,min(1,(v-.25)*2.6)),k=.82);c.restore()
        if v>.4:w=v-.4;at(c,480+560*w,900-420*w+200*w*w,1,lambda:ball(c,34,u*700))
    card(c,u,0,e)
def s2(c,u,q):
    def e():
        for i,(n,x) in enumerate((('South Africa',300),('England',780))):at(c,x,920,pop((u-i*.2)*3) if u>i*.2 else 0,lambda n=n:(box(c,-200,-170,400,350,44,C.CARD),text(c,'1',0,70,240,C.ACC),text(c,n,0,145,50,maxw=360)))
        text(c,'Winner takes the series',540,1200,64,a=ease((u-1)*3))
    card(c,u,1,e)
def s3(c,u,q):
    def e():
        for i,n in enumerate(('Kohli','Rohit')):
            g=u-when(q,n)+.2;at(c,310+i*460,900+10*math.sin(u*4+i*2),pop(g*3)*1.6 if g>0 else 0,lambda:shirt(c,''));text(c,n,310+i*460,1160,84,a=ease(g*3))
    card(c,u,2,e)
def clock(c,x,y,r,h,m,u):
    g=ease(u/1.2);c.drawCircle(x,y,r,paint(C.CARD));c.drawCircle(x,y,r,paint(C.ACC,14))
    for i in range(12):a=i*math.pi/6;c.drawLine(x+math.sin(a)*r*.82,y-math.cos(a)*r*.82,x+math.sin(a)*r*.9,y-math.cos(a)*r*.9,paint(C.MUTE,7))
    a=(h%12+m/60)*math.pi/6*g;b=m*math.pi/30*g+(1-g)*6;c.drawLine(x,y,x+math.sin(a)*r*.5,y-math.cos(a)*r*.5,paint(WHITE,16));c.drawLine(x,y,x+math.sin(b)*r*.72,y-math.cos(b)*r*.72,paint(C.ACC,11));c.drawCircle(x,y,13,paint(WHITE))
def s4(c,u,q):
    def e():
        w=8*math.sin(u*45) if (u%1.2)<.6 else 0;clock(c,340+w,960,200,4,30,u)
        c.drawCircle(780,930+20*math.sin(u*2),125,paint(WHITE));c.drawCircle(835,890+20*math.sin(u*2),115,paint(C.BG));text(c,'Early start!',780,1180,64,C.ACC,a=ease((u-.8)*3))
    card(c,u,3,e)
def s5(c,u,q):
    def e():
        for i,n in enumerate(('Stars','Renegades')):
            v=ease(u*2);at(c,(310 if i==0 else 770)+(1-v)*(-400 if i==0 else 400),930+12*math.sin(u*4+i*3),1.6,lambda i=i:shirt(c,'',C.ACC if i else C.LINE));text(c,n,310+i*460,1180,66,a=ease((u-.5)*3),maxw=400)
        text(c,'v',540,960,100)
    card(c,u,4,e)
def s6(c,u,q):
    for i,f in enumerate(F):
        y=415+i*138;g=ease((u+.1-i*.12)*4);x=90+(1-g)*300;k=i==5
        if g>0:box(c,x,y,900,124,28,C.CARD,a=g);box(c,x,y,900,124,28,C.ACC if k else C.LINE,5 if k else 2,a=g);box(c,x+14,y+14,270,96,20,C.ACC,a=g);text(c,f[0][0],x+149,y+55,40,C.BG,a=g);text(c,f[0][1],x+149,y+98,36,C.BG,a=g);text(c,f[1],x+315,y+80,50,align='l',a=g,maxw=560)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='slate_sky',backdrop='dots',voice='bm_george',speed=1.1,root=110,beat=.5,show='DAILY CRICKET')
