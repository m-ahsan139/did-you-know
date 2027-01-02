import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
from cricket import *
LINES=["New Zealand are one draw away from history in Australia.",
"Their only Test series win there came way back in 1985.",
"This time they lead one nil, after winning the second Test by 77 runs.",
"The other two were drawn, and rain helped save Australia in Melbourne.",
"So Australia must win the last Test, just to level the series.",
"Mitchell Starc is bowling again, after missing the Melbourne Test.",
"It starts on January 4 in Sydney, at 4:30 am Pakistan time."]
def cup(c,k=1,col=None):
    col=C.ACC if col is None else col;c.save();c.scale(k,k)
    for s in(-1,1):c.drawArc(skia.Rect.MakeXYWH(s*120-65,-170,130,150),0,360,False,paint(col,22))
    p=skia.Path();p.moveTo(-130,-200);p.lineTo(130,-200);p.cubicTo(125,0,60,60,0,70);p.cubicTo(-60,60,-125,0,-130,-200);p.close();c.drawPath(p,paint(col))
    box(c,-18,50,36,110,8,col);box(c,-100,150,200,60,14,col);box(c,-90,-185,34,110,17,WHITE,a=.35);c.restore()
def s0(c,u,q):
    at(c,540,760,pop(u*3+.3)*(1.3+.03*math.sin(u*4)),lambda:cup(c));text(c,'One draw away',540,1160,100,a=ease((u-.5)*3))
    for i in range(10):
        a=i*math.pi/5+u*.5
        if math.sin(a)>.55:continue
        c.drawLine(540+math.cos(a)*330,740+math.sin(a)*330,540+math.cos(a)*380,740+math.sin(a)*380,paint(C.LINE,12))
def s1(c,u,q):
    g=ease((u-.2)/1.8);text(c,str(int(round(2027-42*g))),540,800,330,C.ACC);c.drawLine(140,960,940,960,paint(C.LINE,12));x=940-800*g;c.drawLine(x,960,940,960,paint(C.ACC,12));at(c,x,960,1,lambda:ball(c,40,-u*400))
    text(c,'1985',140,1060,50,C.MUTE);text(c,'2027',940,1060,50,C.MUTE);text(c,'Only series win there',540,1170,70,a=ease((u-1.2)*3))
R=[('1st Test','Drawn',0),('2nd Test','NZ won by 77',1),('3rd Test','Drawn',0),('4th Test','?',2)]
def rows(c,g,pulse=0,u=0):
    for i,(a,b,k) in enumerate(R):
        h=ease(g(i));y=440+i*195
        if h<=0:continue
        x=90+(1-h)*300;on=k==1 or (k==2 and pulse);box(c,x,y,900,165,34,C.ACC if on else C.CARD,a=h);box(c,x,y,900,165,34,C.ACC if k==2 else C.LINE,5,a=h*(.6+.4*math.sin(u*6) if k==2 else 1))
        text(c,a,x+45,y+103,60,C.BG if on else C.MUTE,'l',h);text(c,b,x+855,y+105,66,C.BG if on else WHITE,'r',h,maxw=520)
def s2(c,u,q):
    for i,(n,s) in enumerate((('New Zealand','1'),('Australia','0'))):
        at(c,300+i*480,660,pop((u-i*.25)*3) if u>i*.25 else 0,lambda n=n,s=s,i=i:(box(c,-210,-210,420,430,50,C.ACC if i==0 else C.CARD),text(c,s,0,90,290,C.BG if i==0 else WHITE),text(c,n,0,180,54,C.BG if i==0 else C.MUTE,maxw=380)))
    b=when(q,'winning');g=ease((u-b)/1.2);box(c,90,980,900,170,40,C.CARD);box(c,90,980,max(90,900*g),170,40,C.ACC,a=ease((u-b)*4));text(c,f'Won by {int(77*g)} runs',540,1095,84,C.BG if g>.75 else WHITE)
def s3(c,u,q):
    rows(c,lambda i:(u-i*.3)*3 if i<3 else 0);b=when(q,'rain')
    if u>b:
        for i in range(34):
            x=70+i*29;y=1020+((u*520+i*97)%210);c.drawLine(x,y,x-8,y+34,paint(C.ACC,6,ease((u-b)*3)*.8))
def s4(c,u,q):rows(c,lambda i:9,0,u);text(c,'Must win',945 if 0 else 540,1262,10,C.BG,a=0)
def s5(c,u,q):
    v=(u*.75)%1;c.save();c.translate(880,1160);stumps(c,330,0);c.restore()
    at(c,270,900,1,lambda:shirt(c,'',k=1.7));x=420+380*v;at(c,x,1130-250*abs(math.cos(v*math.pi*1.3)),1,lambda:ball(c,40,u*700))
    text(c,'Mitchell Starc',540,560,110,a=ease(u*3));text(c,'bowling again',540,650,64,C.ACC,a=ease((u-.5)*3))
def s6(c,u,q):
    at(c,540,760,pop(u*3+.2)*.95,lambda:calendar(c,'January',4,u));b=when(q,'4:30')-.2;g=ease((u-b)*3);box(c,160,1080,760,130,65,C.ACC,a=g);text(c,'4:30 am Pakistan',540,1168,72,C.BG,a=g)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='plum_cream',backdrop='rings',voice='bf_emma',speed=1.1,root=106,beat=.54,show='DAILY CRICKET')
