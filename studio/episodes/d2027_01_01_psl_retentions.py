import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["Every PSL team can keep only seven players.",
"The deadline to name them for PSL 12 is January 13.",
"And there's a catch. Keep all seven, and you must let go of the top-priced player from the last auction.",
"Each team gets a salary cap of 45 crore rupees.",
"And it must spend at least 36 and a half crore.",
"Then comes the player auction, on January 23.",
"So who should your team keep? Tell us in the comments."]
def s0(c,u,q):
    for i in range(7):
        x,y=((195+i*230,640) if i<4 else (310+(i-4)*230,920));at(c,x,y,pop((u-i*.16)*3.5+.0) if u>i*.16 else 0,lambda i=i:shirt(c,i+1,k=.95))
    text(c,'7 players, no more',540,1160,70,a=ease((u-1.2)*3))
def s1(c,u,q):
    at(c,540,800,pop(u*3+.3),lambda:calendar(c,'January',13,u,1.05));text(c,'Retention deadline',540,1200,64,a=ease((u-.7)*3))
def s2(c,u,q):
    b=when(q,'let')
    for i in range(7):
        x,y=(195+i*230,1000) if i<4 else (310+(i-4)*230,760)
        if i==5:continue
        at(c,x,y,.9,lambda i=i:shirt(c,'',C.LINE))
    v=max(0,u-b);x=540+700*v*v;y=760-360*math.sin(min(1,v)*math.pi)*.6
    at(c,x,y,1.05+.05*math.sin(u*6),lambda:shirt(c,'1',k=1),rot=v*50)
    if v>.35:text(c,'Must go',540,560,110,C.ACC,a=ease((v-.35)*4))
    elif u>1:text(c,'Top price',540,560,90,C.ACC,a=ease((u-1)*3))
def money(c,x,base,n,u,t0,col):
    for i in range(n):
        g=ease((u-t0-i*.09)*4)
        if g>0:
            y=base-i*44-(1-g)*300;c.drawOval(skia.Rect.MakeXYWH(x-120,y-28+14,240,64),paint(C.BG));c.drawOval(skia.Rect.MakeXYWH(x-120,y-28,240,64),paint(col,a=g));c.drawOval(skia.Rect.MakeXYWH(x-84,y-16,168,40),paint(C.BG,5,.5*g))
def s3(c,u,q):
    money(c,300,1160,13,u,.1,C.ACC);g=ease(u/1.6);text(c,f'{int(45*g)}',710,860,300,C.ACC);text(c,'crore rupees',710,945,62);text(c,'Salary cap',710,1010,50,C.MUTE)
def s4(c,u,q):
    box(c,120,700,840,150,75,C.CARD);g=ease((u-.2)/1.3);box(c,120,700,max(150,840*g*36.5/45),150,75,C.ACC);X=120+840*36.5/45
    text(c,'Must spend',540,640,64,C.MUTE);text(c,'36.5 crore',120+420*36.5/45,798,80,C.BG,a=g);c.drawLine(X,880,X,960,paint(C.ACC,8));text(c,'Minimum',X,1030,56,C.ACC,a=g);text(c,'Cap 45',900,1100,48,C.MUTE)
def s5(c,u,q):
    at(c,350,760,pop(u*3+.3)*.82,lambda:calendar(c,'January',23,u));h=abs(math.sin(max(0,u-.4)*4.5))*-62
    c.save();c.translate(800,1010);box(c,-130,40,260,46,16,C.LINE);c.translate(110,30);c.rotate(h*-1 if 0 else -h*.9);c.drawLine(0,-20,-190,-60,paint(WOOD2,28));c.translate(-190,-60);c.rotate(12);box(c,-58,-84,116,168,20,WOOD);box(c,-58,-50,116,16,0,WOOD2);box(c,-58,34,116,16,0,WOOD2);c.restore()
    text(c,'Player auction',540,1200,72,C.ACC,a=ease((u-.6)*3))
def s6(c,u,q):
    for i in range(3):at(c,250+i*290,690+18*math.sin(u*4+i),pop((u-i*.15)*3) if u>i*.15 else 0,lambda i=i:shirt(c,'?',k=1.15,col=C.ACC if i==1 else C.LINE,ink=C.BG if i==1 else WHITE))
    g=pop((u-.9)*3) if u>.9 else 0
    def f():box(c,-360,-110,720,210,60,WHITE);c.drawPath(path((-200,90),(-90,90),(-220,170)),paint(WHITE));text(c,'Keep or let go?',0,20,76,C.BG)
    at(c,540,1010,g,f)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='ink_pink',backdrop='lines',voice='af_heart',speed=1.1,root=116,beat=.5,show='DAILY CRICKET')
