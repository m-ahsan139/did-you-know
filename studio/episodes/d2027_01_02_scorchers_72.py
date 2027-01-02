import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["72 all out! Sydney Thunder flattened the Perth Scorchers.",
"On January 2, the Thunder batted first and made 160 for 8.",
"Chris Green hit 44 runs off just 25 balls.",
"Then the Scorchers crashed to 17 for 3.",
"Lockie Ferguson and Tanveer Sangha took three wickets each.",
"Perth were all out in 13 overs, for their second-lowest total ever.",
"The Thunder won by 88 runs, and went top of the Big Bash table."]
def s0(c,u,q):
    at(c,540,760,pop(u*3.5+.3),lambda:text(c,'72',0,150,480,C.ACC));text(c,'ALL OUT',540,1040,150,a=ease((u-.4)*4))
    for i in range(3):
        v=(u*.5+i*.33)%1;at(c,100+880*v,1215-80*abs(math.sin(v*9)),1,lambda:ball(c,30,u*500))
def s1(c,u,q):board(c,[('Sydney Thunder','160/8',1),('Perth Scorchers','to bat',0)],500,'Big Bash League',u)
def s2(c,u,q):
    v=(u*.8)%1.9;at(c,250,960,1,lambda:player(c,max(0,min(1,v*2.5)),k=.9))
    if v>.2:w=v-.2;at(c,380+620*w,850-640*w+200*w*w,max(.3,1-w*.4),lambda:ball(c,36,u*700))
    g=ease(u/1.2);text(c,str(int(44*g)),740,660,250,C.ACC);text(c,'off 25 balls',750,1010,62,a=ease((u-.8)*3),maxw=440);text(c,'Chris Green',750,1100,64,C.MUTE)
def s3(c,u,q):
    for i in range(3):
        b=.35+i*.5;c.save();c.translate(230+i*310,930);c.scale(.72,.72);stumps(c,400,max(0,u-b));c.restore()
    at(c,540,1150,pop((u-1.3)*3) if u>1.3 else 0,lambda:text(c,'17/3',0,30,200,C.ACC))
def s4(c,u,q):
    for i,(n,s,f) in enumerate((('Ferguson',0,'3/13'),('Sangha',when(q,'Sangha')-.5,'3/9'))):
        g=ease((u-s)*3);x=90+(1-g)*(-500 if i==0 else 500);y=450+i*380
        if g>0:
            box(c,x,y,900,330,44,C.CARD,a=g);box(c,x,y,900,330,44,C.ACC,5,a=g);text(c,n,x+50,y+130,76,align='l',a=g,maxw=430);text(c,f,x+850,y+150,150,C.ACC,'r',g,maxw=380)
            for k in range(3):at(c,x+95+k*105,y+235,pop((u-s-.4-k*.2)*4) if u>s+.4+k*.2 else 0,lambda:ball(c,40,u*200))
def s5(c,u,q):
    g=ease((u-.1)/1.3);n=int(round(13*g))
    for i in range(20):
        x=165+(i%5)*187;y=500+(i//5)*125;on=i<n;c.drawCircle(x,y,50,paint(C.ACC if on else C.CARD));c.drawCircle(x,y,50,paint(C.LINE,4));text(c,str(i+1),x,y+17,46,C.BG if on else C.MUTE)
    a=ease((u-when(q,'second-lowest'))*3);box(c,130,1000,820,190,50,C.ACC,a=a);text(c,'2nd lowest total',540,1085,70,C.BG,a=a);text(c,'in Scorchers history',540,1155,52,C.BG,a=a)
def s6(c,u,q):
    b=when(q,'top');g=ease(u/1);text(c,str(int(88*g)),540,660,270,C.ACC);text(c,'runs',540,735,64)
    for i in range(4):
        up=ease((u-b+.2)*2.2);y=800+i*108;box(c,140,y,800,92,22,C.CARD);text(c,str(i+1),195,y+65,52,C.MUTE)
        if i==0:continue
    y=800+108*3*(1-ease((u-b+.2)*2));box(c,140,y,800,92,22,C.ACC);text(c,'Sydney Thunder',270,y+66,56,C.BG,'l')
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='charcoal_coral',backdrop='stadium',voice='am_michael',speed=1.1,root=100,beat=.46,show='DAILY CRICKET')
