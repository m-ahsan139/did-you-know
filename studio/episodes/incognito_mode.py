import sys,os,math,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from engine import *
LINES=["Incognito mode does not hide you.",
"Here's what it really does. When you close the window, your browser forgets your history and your cookies.",
"That's it. It only cleans up this one device.",
"Your internet provider can usually still see which sites you visit. So can the school or office running the Wi-Fi.",
"The website still sees your IP address.",
"And if you log in to Google, Google knows it's you.",
"So use incognito on a shared computer. Just don't use it to disappear."]
def eye(c,o=1,look=0,col=WHITE,k=1):
    h=170*o*k;w=300*k;p=skia.Path();p.moveTo(-w,0);p.quadTo(0,-2*h,w,0);p.quadTo(0,2*h,-w,0);p.close()
    c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawPath(p,paint(WHITE));c.drawCircle(look*k,0,115*k,paint(C.ACC));c.drawCircle(look*k,0,55*k,paint(C.BG));c.restore();c.drawPath(p,paint(col,16*k))
def s0(c,u,q):
    fall=max(0,u-1.15);o=.12+.88*ease((u-1.1)*3)
    at(c,540,760,pop(u*4+.4),lambda:eye(c,o,60*math.sin(u*3)))
    if fall<1.2:
        c.save();c.translate(540,760+1700*fall**2);c.rotate(-32+fall*70);box(c,-370,-22,740,44,22,WHITE);c.restore()
def s1(c,u,q):
    d=q['e']-q['s'];y0=430+(1-ease(u*3))*300
    box(c,110,y0,860,700,36,C.CARD);box(c,110,y0,860,700,36,C.LINE,4)
    for i in range(3):c.drawCircle(165+i*44,y0+52,13,paint(C.LINE))
    box(c,320,y0+24,600,56,28,C.BG);text(c,'Private window',620,y0+63,30,C.MUTE)
    st=2.6
    for i,n in enumerate(['History','Searches','Cookies','Form entries']):
        g=ease((u-st-i*.55)*2.5);x=150+g*900;a=1-g;y=y0+125+i*138
        box(c,x,y,780,112,24,C.BG,a=a);c.drawCircle(x+62,y+56,24,paint(C.ACC,a=a));text(c,n,x+115,y+71,44,align='l',a=a)
    g=ease((u-st-2.6)*3)
    if g>0:text(c,'Forgotten',540,y0+410,96,C.ACC,a=g)
def s2(c,u,q):
    s=pop(u*3+.3)
    def f():
        box(c,-330,-250,660,430,32,C.CARD);box(c,-330,-250,660,430,32,WHITE,14);box(c,-430,200,860,44,22,WHITE)
        k=pop((u-.7)*3) if u>.7 else 0
        at(c,0,-35,k,lambda:(c.drawCircle(0,0,110,paint(C.ACC)),check(c,1.4)))
    at(c,540,760,s,f)
    text(c,'This device only',540,1140,64,a=ease((u-.9)*3))
def s3(c,u,q):
    Y=[480,780,1080];N=['You','Wi-Fi owner','Internet provider']
    c.drawLine(250,Y[0],250,Y[2],paint(C.LINE,12))
    for j in range(5):
        p=(u*.45+j/5)%1;c.drawCircle(250,Y[0]+(Y[2]-Y[0])*p,15,paint(C.ACC))
    for i in range(3):
        k=pop((u-i*.18)*3.5)
        def f(i=i):
            c.drawCircle(0,0,92,paint(C.CARD));c.drawCircle(0,0,92,paint(WHITE,9))
            if i==0:box(c,-28,-48,56,96,12,WHITE);box(c,-20,-36,40,66,3,C.BG)
            elif i==1:
                for r in (22,44,66):c.drawArc(skia.Rect.MakeLTRB(-r,-r+28,r,r+28),225,90,False,paint(WHITE,10))
                c.drawCircle(0,30,9,paint(WHITE))
            else:
                c.drawLine(0,-30,-32,50,paint(WHITE,10));c.drawLine(0,-30,32,50,paint(WHITE,10));c.drawLine(-18,16,18,16,paint(WHITE,9));c.drawCircle(0,-38,13,paint(C.ACC))
        at(c,250,Y[i],k,f);text(c,N[i],385,Y[i]-8 if i else Y[i]+18,56,align='l',a=ease((u-i*.18)*3))
    L=q['w'];b=next(w[1] for w in L if w[0]=='So')-q['s']
    for i,s in ((2,1.0),(1,b)):
        g=ease((u-s)*3)
        if g>0:
            box(c,385,Y[i]+18,500*g,72,36,C.ACC)
            if g>.8:text(c,'sees example.com',635,Y[i]+67,40,C.BG)
def s4(c,u,q):
    y=440+(1-ease(u*3))*300
    box(c,110,y,860,640,36,C.CARD);box(c,110,y,860,640,36,C.LINE,4)
    text(c,'example.com',540,y+100,48,C.MUTE);c.drawLine(160,y+140,920,y+140,paint(C.LINE,4))
    c.save();c.translate(540,y+290);eye(c,1,50*math.sin(u*3),k=.42);c.restore()
    text(c,'Visitor IP address',540,y+450,44,C.MUTE)
    s='203.0.113.7';n=int(max(0,u-.5)*14);text(c,s[:n],540,y+555,92,C.ACC)
def s5(c,u,q):
    y=430+(1-ease(u*3))*300
    box(c,150,y,780,700,40,C.CARD);box(c,150,y,780,700,40,C.LINE,4)
    on=u>1.35;k=pop((u-1.35)*4) if on else 1
    def f():
        c.drawCircle(0,0,120,paint(C.ACC if on else C.LINE));c.drawCircle(0,-32,42,paint(C.BG))
        c.save();c.clipPath(skia.Path.Circle(0,0,120),skia.ClipOp.kIntersect,True);c.drawCircle(0,110,86,paint(C.BG));c.restore()
    at(c,540,y+190,k,f)
    text(c,"Hello, it's you" if on else 'Private window',540,y+415,60,WHITE if on else C.MUTE)
    box(c,250,y+500,580,120,60,C.ACC if on else C.BG);text(c,'Signed in' if on else 'Sign in',540,y+577,50,C.BG if on else WHITE)
def s6(c,u,q):
    b=next(w[1] for w in q['w'] if w[0]=='Just')-q['s']
    for i,(s,n,m) in enumerate(((.2,'Shared computer','Good use'),(b,'Disappearing','Will not work'))):
        g=ease((u-s)*3);y=450+i*340
        if g<=0:continue
        x=90+(1-g)*300;box(c,x,y,900,290,40,C.CARD,a=g);box(c,x,y,900,290,40,C.LINE if i else C.ACC,6,a=g)
        c.save();c.translate(x+150,y+145);c.drawCircle(0,0,86,paint(C.LINE if i else C.ACC,a=g));(cross if i else check)(c,1.1);c.restore()
        text(c,n,x+275,y+132,62,align='l',a=g);text(c,m,x+275,y+208,44,C.MUTE,'l',g)
run(LINES,[s0,s1,s2,s3,s4,s5,s6],palette='navy_amber',backdrop='dots')
