import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["One run. That's all the Sydney Sixers won by on New Year's Day.",
"The Sixers made 164 for 5 against the Melbourne Renegades in the Big Bash.",
"The Renegades raced to 73 without loss after just five overs.",
"Then they lost wicket after wicket.",
"Last ball. Two runs to win. Chris Jordan has the ball.",
"Bowled him! Jordan finished with 3 wickets for 26 runs.",
"Brisbane Heat won as well, beating the Hobart Hurricanes by 8 wickets."]
def s0(c,u,q):
    at(c,540,800,pop(u*3.5+.3),lambda:text(c,'1',0,170,620,C.ACC))
    text(c,'RUN',540,1110,150,a=ease((u-.35)*4))
    p=(u*.55)%1;at(c,120+840*p,560-190*math.sin(p*math.pi),1,lambda:ball(c,52,u*500,WHITE if 0 else RED))
def s1(c,u,q):board(c,[('Sydney Sixers','164/5',1),('Melbourne Renegades','to bat',0)],500,'Big Bash League',u)
def s2(c,u,q):
    g=ease(u/2.6);n=int(73*g);text(c,f'{n}/0',540,760,300,C.ACC);text(c,'after 5 overs',540,890,60,C.MUTE,a=ease(u*3))
    for i in range(5):
        h=ease((u-.3-i*.35)*3);box(c,120+i*175,980,140,140,28,C.CARD);box(c,120+i*175,980+140*(1-h),140,140*h,28,C.ACC);text(c,str(i+1),190+i*175,1074,70,C.BG if h>.6 else C.MUTE)
def s3(c,u,q):
    d=max(.5,q['e']-q['s']-.5);n=min(8,int(max(0,u-.15)/d*8.2));
    for i in range(8):
        x=190+(i%4)*233;y=700+(i//4)*330;h=max(0,u-.15-(i)*d/8.2)
        c.save();c.translate(x,y);c.scale(.5,.5);stumps(c,400,h if i<n else 0);c.restore()
    text(c,f'{n} wickets down',540,1180,80,C.ACC)
def s4(c,u,q):
    b=when(q,'Two');j=when(q,'Chris')
    for i,(s,a,l) in enumerate(((0,'1','ball left'),(b,'2','runs to win'))):
        g=pop((u-s)*3.5) if u>s else 0
        def f(a=a,l=l,i=i):box(c,-205,-190,410,400,44,C.ACC if i else C.CARD);box(c,-205,-190,410,400,44,C.ACC,6);text(c,a,0,70,260,C.BG if i else C.ACC);text(c,l,0,160,56,C.BG if i else WHITE)
        at(c,315+i*450,660,g,f)
    g=ease((u-j)*1.1)
    if u>j:c.drawLine(140,1060,140+800*g,1060,paint(C.LINE,8));at(c,140+800*g,1060,1,lambda:ball(c,62,u*700))
def s5(c,u,q):
    c.save();c.translate(540,1120);stumps(c,520,max(0,u-.28));c.restore()
    if u<.28:at(c,-60+600*u/.28,900,1,lambda:ball(c,62,u*900))
    else:
        v=u-.28;at(c,540+500*v,900-700*v+1100*v*v,1,lambda:ball(c,62,u*900))
    b=when(q,'finished')
    if u>b:
        g=ease((u-b)*3);box(c,130,560+(1-g)*120,820,330,44,C.CARD,a=g);box(c,130,560+(1-g)*120,820,330,44,C.ACC,6,a=g);text(c,'3/26',540,770+(1-g)*120,210,C.ACC,a=g);text(c,'Chris Jordan',540,850+(1-g)*120,56,a=g)
    else:text(c,'BOWLED',540,540,150,C.ACC,a=ease((u-.28)*5))
def s6(c,u,q):board(c,[('Hobart Hurricanes','155/7',0),('Brisbane Heat','159/2',1)],500,'Also on January 1',u)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='night_lime',backdrop='stadium',voice='am_fenrir',speed=1.12,root=98,beat=.46,show='DAILY CRICKET')
