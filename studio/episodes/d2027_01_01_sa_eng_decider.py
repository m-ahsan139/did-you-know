import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["One Test match left, and the whole series is on the line.",
"England won the first Test in Johannesburg by 218 runs.",
"South Africa hit back at Centurion, and won by 191.",
"So it's one each, with one to play.",
"England have added 22 year old James Rew to the squad as batting cover.",
"He made a century for England Lions against South Africa's A team last month.",
"The decider starts on January 3, at Newlands in Cape Town."]
def s0(c,u,q):
    at(c,400,880,1,lambda:player(c,max(0,min(1,(u-.75)*3.2)),k=1.25))
    if u<.95:at(c,1080-430*(u/.95),760+90*u,1,lambda:ball(c,44,u*800))
    else:v=u-.95;at(c,650+560*v,845-900*v+260*v*v,max(.3,1-v*.35),lambda:ball(c,44,u*800))
def bar(c,y,n,v,u,t0,on):
    g=ease((u-t0)*1.3);box(c,90,y,900,170,40,C.CARD);box(c,90,y,max(80,900*g*v/240),170,40,C.ACC if on else C.LINE);text(c,f'{int(v*g)} runs',130,y+112,86,C.BG if on else WHITE,'l');text(c,n,90,y-28,54,align='l',a=ease((u-t0)*3))
def s1(c,u,q):bar(c,600,'England, 1st Test',218,u,.15,1);text(c,'1 - 0',540,1120,200,a=ease((u-1)*3));text(c,'England lead',540,1200,50,C.MUTE,a=ease((u-1)*3))
def s2(c,u,q):bar(c,560,'England, 1st Test',218,9,0,0);bar(c,860,'South Africa, 2nd Test',191,u,.15,1);text(c,'Level',540,1190,120,C.ACC,a=ease((u-1.2)*3))
def s3(c,u,q):
    for i,(n,s) in enumerate((('England',0),('South Africa',.25))):
        at(c,300+i*480,720,pop((u-s)*3) if u>s else 0,lambda n=n:(box(c,-205,-210,410,440,50,C.CARD),box(c,-205,-210,410,440,50,C.LINE,5),text(c,'1',0,100,300,C.ACC),text(c,n,0,190,56,maxw=360)))
    for i in range(3):
        x=340+i*200;g=i<2;k=1+.14*math.sin(u*7) if i==2 else 1;at(c,x,1080,k,lambda g=g:(c.drawCircle(0,0,62,paint(C.LINE if g else C.ACC)),check(c,.8,WHITE) if g else text(c,'3',0,28,80,C.BG)))
def s4(c,u,q):
    at(c,330,800,pop(u*3+.2),lambda:shirt(c,'',k=2.0));g=ease((u-when(q,'James'))*3);text(c,'James',570,740,110,align='l',a=g,maxw=420);text(c,'Rew',570,860,130,C.ACC,'l',g);text(c,'Age 22',570,950,54,C.MUTE,'l',g)
    g=ease((u-when(q,'batting'))*3);box(c,240,1070,600,120,60,C.ACC,a=g);text(c,'Batting cover',540,1150,66,C.BG,a=g)
def s5(c,u,q):
    g=ease((u-.2)/1.5);n=int(100*g);r=250
    c.drawCircle(540,790,r,paint(C.LINE,34));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(540-r,790-r,540+r,790+r),-90,359.9*g);c.drawPath(p,paint(C.ACC,34));text(c,f'{n}' if n<100 else '100',540,860,200);text(c,'England Lions v South Africa A',540,1170,52,C.MUTE,a=ease((u-.8)*3))
def s6(c,u,q):
    for i in range(1):c.drawPath(path((60,1000),(250,720),(330,690),(760,690),(840,730),(1020,1000)),paint(C.LINE,a=.9));c.drawPath(path((60,1000),(250,720),(330,690),(400,1000)),paint(C.CARD,a=.8))
    box(c,60,995,960,16,8,C.ACC);at(c,540,790,pop(u*3+.2)*.78,lambda:calendar(c,'January',3,u))
    text(c,'Newlands, Cape Town',540,1120,76,a=ease((u-when(q,'Newlands'))*3));text(c,'1:30 pm Pakistan time',540,1200,50,C.MUTE,a=ease((u-when(q,'Newlands')-.3)*3))
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='clay_cream',backdrop='rings',voice='bm_george',speed=1.1,root=104,beat=.54,show='DAILY CRICKET')
