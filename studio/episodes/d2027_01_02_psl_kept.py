import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["Shadab Khan stays! Here's who PSL teams have kept.",
"Islamabad United kept him as captain, for 7 crore rupees.",
"He's the only player with over 1500 PSL runs and 100 wickets.",
"Karachi Kings have kept fast bowler Hasan Ali.",
"Peshawar Zalmi kept Aaron Hardie, also for 7 crore.",
"Multan Sultans kept Ashton Turner as captain. Quetta Gladiators kept Bevon Jacobs.",
"Teams have until January 13 to name the rest."]
def stamp(c,x,y,u,s='KEPT'):
    if u>0:at(c,x,y,1+1.2*(1-ease(u*5)),lambda:(box(c,-170,-62,340,124,22,C.ACC),text(c,s,0,32,88,C.BG)),rot=-9)
def s0(c,u,q):
    at(c,540,750,pop(u*3+.3)*2.3,lambda:shirt(c,'',C.LINE));text(c,'Shadab Khan',540,1120,110,a=ease((u-.2)*4));stamp(c,540,770+6*math.sin(u*5),u-.55,'STAYS')
def s1(c,u,q):
    b=when(q,'7')-.2;at(c,300,720,pop(u*3+.2)*1.7,lambda:shirt(c,'C'));text(c,'Captain',300,980,64,C.MUTE)
    g=ease((u-b)*1.5);text(c,str(int(round(7*g))),750,800,330,C.ACC,a=ease((u-b)*4));text(c,'crore rupees',750,900,60,a=ease((u-b)*4),maxw=420);text(c,'Islamabad United',540,1150,84)
def s2(c,u,q):
    b=when(q,'wickets')-.9
    for i,(n,l,s) in enumerate(((1500,'PSL runs',.5),(100,'PSL wickets',b))):
        g=ease((u-s)/.9);y=450+i*380;h=ease((u-s)*4)
        if h<=0:continue
        box(c,90,y,900,330,44,C.CARD,a=h);text(c,f'{int(n*g)}+',410,y+180,170,C.ACC,a=h,maxw=480);text(c,l,410,y+270,60,a=h)
        if i==0:c.save();c.translate(820,y+190);c.rotate(20+12*math.sin(u*4));c.scale(.62,.62);bat(c);c.restore()
        else:c.save();c.translate(820,y+290);c.scale(.6,.6);stumps(c,400,max(0,u-s-.8));c.restore()
def card(c,y,n,team,sub,g,u,k=0):
    if g<=0:return
    x=90-(1-g)*400;box(c,x,y,900,340,44,C.CARD,a=g);box(c,x,y,900,340,44,C.ACC,5,a=g);at(c,x+170,y+175,1.25+.04*math.sin(u*4+k),lambda:shirt(c,''));text(c,n,x+340,y+155,80,align='l',a=g,maxw=520);text(c,team,x+340,y+230,50,C.MUTE,'l',g,maxw=520)
    if sub:text(c,sub,x+340,y+298,50,C.ACC,'l',g,maxw=520)
def s3(c,u,q):
    card(c,470,'Hasan Ali','Karachi Kings','Fast bowler',ease(u*3),u);v=(u*.8)%1.1;at(c,150+700*v,1080-130*abs(math.sin(v*6)),1,lambda:ball(c,50,u*700));c.save();c.translate(900,1220);stumps(c,260,max(0,v-1) if 0 else 0);c.restore()
def s4(c,u,q):
    card(c,470,'Aaron Hardie','Peshawar Zalmi','',ease(u*3),u);b=when(q,'7')-.2
    for i in range(7):
        g=ease((u-b-i*.08)*4)
        if g>0:x=150+i*130;c.drawCircle(x,1000-(1-g)*200,56,paint(C.ACC,a=g));c.drawCircle(x,1000-(1-g)*200,40,paint(C.BG,5,.5*g))
    text(c,'7 crore rupees',540,1180,84,a=ease((u-b-.4)*3))
def s5(c,u,q):
    card(c,440,'Ashton Turner','Multan Sultans','Captain',ease(u*3),u);card(c,830,'Bevon Jacobs','Quetta Gladiators','',ease((u-when(q,'Quetta')+.1)*3),u,2)
def s6(c,u,q):at(c,540,770,pop(u*3+.2),lambda:calendar(c,'January',13,u));text(c,'Last day to keep players',540,1170,68,C.ACC,a=ease((u-.9)*3))
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='forest_mint',backdrop='lines',voice='af_heart',speed=1.08,root=116,beat=.5,show='DAILY CRICKET')
