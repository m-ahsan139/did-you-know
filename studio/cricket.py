"""Cricket drawing kit for Daily Cricket. Use with engine.py. Every function draws around (0,0) or in the 400-1240 band."""
from engine import *
import engine
PALETTES.update(
 night_lime=dict(BG=0xFF0C1B17,CARD=0xFF15302A,LINE=0xFF2F5A4D,MUTE=0xFF9CC2B4,ACC=0xFFD3F25A),
 ink_pink=dict(BG=0xFF17132B,CARD=0xFF272044,LINE=0xFF4A3F78,MUTE=0xFFB3A9D6,ACC=0xFFFF7FA8),
 clay_cream=dict(BG=0xFF241310,CARD=0xFF3B211C,LINE=0xFF6B4038,MUTE=0xFFCFA99F,ACC=0xFFFFCF6B),
 steel_aqua=dict(BG=0xFF0B1B2B,CARD=0xFF14304A,LINE=0xFF2C5578,MUTE=0xFF9FC0DB,ACC=0xFF5FE0E6))
RED=0xFFC9342B;WOOD=0xFFE3B778;WOOD2=0xFFB98848
def path(*pts,close=True):
    p=skia.Path();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    if close:p.close()
    return p
def stadium(c,t):
    """Night ground behind everything: lights, crowd and pitch."""
    for x in(110,970):
        c.drawLine(x,430,x,1180,paint(C.LINE,10,.45));box(c,x-95,350,190,90,14,C.LINE,a=.5)
        for i in range(4):
            for j in range(2):c.drawCircle(x-63+i*42,374+j*42,13,paint(WHITE,a=.30+.08*math.sin(t*3+i+j)))
    for i in range(27):
        for j in range(3):c.drawCircle(i*42-4+(j%2)*21,1205+j*26+4*math.sin(t*5+i*1.7+j),9,paint(C.LINE,a=.5))
    c.drawPath(path((0,1290),(1080,1290),(1080,1920),(0,1920)),paint(C.CARD,a=.55))
    c.drawPath(path((430,1290),(650,1290),(900,1920),(180,1920)),paint(C.LINE,a=.35))
engine_backdrop=engine._backdrop
def _bd(c,t,kind):stadium(c,t) if kind=='stadium' else engine_backdrop(c,t,kind)
engine._backdrop=_bd
def ball(c,r=60,rot=0,col=RED):
    c.save();c.rotate(rot);c.drawCircle(0,0,r,paint(col));c.drawCircle(-r*.3,-r*.35,r*.22,paint(WHITE,a=.28))
    for s in(-1,1):
        c.drawLine(s*r*.13,-r*.96,s*r*.13,r*.96,paint(WHITE,max(2,r*.05),.9))
    for i in range(-4,5):c.drawLine(-r*.3,i*r*.2,-r*.17,i*r*.2,paint(WHITE,max(2,r*.05),.8));c.drawLine(r*.3,i*r*.2,r*.17,i*r*.2,paint(WHITE,max(2,r*.05),.8))
    c.restore()
def stumps(c,h=420,hit=0):
    """hit: seconds since the ball struck (0 = standing). Outer stumps lean and stay, the middle one flies off."""
    for i,x in enumerate((-80,0,80)):
        if i==1 and hit>1.1:continue
        c.save();e=ease(hit*3) if hit>0 else 0
        if i==1:c.translate(x+260*hit,-(1100*hit-700*hit*hit)*min(1,h/420));c.rotate(330*hit)
        else:c.translate(x,0);c.rotate((i-1)*15*e)
        box(c,-17,-h,34,h,15,WOOD);box(c,5,-h,12,h,6,WOOD2);c.restore()
    a=1 if hit<=0 else max(0,1-hit*1.3)
    for i,x in enumerate((-41,41)):
        c.save();f=max(0,hit);c.translate(x+(i*2-1)*300*f,-h-10-620*f+500*f*f);c.rotate((i*2-1)*500*f);box(c,-38,-9,76,18,9,C.ACC,a=a);c.restore()
def bat(c,k=1):
    c.save();c.scale(k,k);box(c,-15,-330,30,150,12,C.ACC)
    for i in range(5):c.drawLine(-15,-315+i*27,15,-303+i*27,paint(C.BG,5,.6))
    c.drawPath(path((-20,-185),(20,-185),(48,-140),(48,150),(30,180),(-30,180),(-48,150),(-48,-140)),paint(WOOD));c.drawPath(path((8,-185),(20,-185),(48,-140),(48,150),(30,180),(8,180)),paint(WOOD2,a=.7));c.restore()
def player(c,swing=0,col=None,k=1):
    """Faceless batter. swing 0 to 1 plays the shot."""
    col=C.ACC if col is None else col;c.save();c.scale(k,k)
    for x in(-62,46):c.drawLine(x*.4,40,x,250,paint(WHITE,58));c.drawLine(x-22,150,x+22,150,paint(C.LINE,6));c.drawLine(x-22,195,x+22,195,paint(C.LINE,6));box(c,x-34,250,86,34,16,C.MUTE)
    c.drawLine(-6,-130,0,40,paint(col,104));c.save();c.translate(28,-80);c.rotate(135-235*ease(swing))
    c.drawLine(0,0,0,110,paint(col,42));c.translate(0,112);c.scale(.62,.62);c.translate(0,300);bat(c,1);c.restore()
    c.drawCircle(6,-238,58,paint(WHITE));c.save();c.clipRect(skia.Rect.MakeLTRB(-80,-320,90,-236));c.drawCircle(6,-240,64,paint(col));c.restore();box(c,20,-250,74,18,9,col)
    for i in range(3):c.drawLine(34,-226+i*16,72,-226+i*16,paint(C.LINE,6))
    c.restore()
def shirt(c,label='',col=None,k=1,ink=None,a=1):
    col=C.ACC if col is None else col;c.save();c.scale(k,k)
    c.drawPath(path((-46,-92),(-112,-58),(-90,-2),(-64,-14),(-64,96),(64,96),(64,-14),(90,-2),(112,-58),(46,-92),(0,-66)),paint(col,a=a))
    if label:text(c,str(label),0,48,82,C.BG if ink is None else ink,a=a)
    c.restore()
def board(c,rows,y=470,title='',u=9):
    """Scoreboard: rows of (name, score, highlighted). Scores are revealed one by one."""
    h=130+len(rows)*190;box(c,80,y,920,h,36,C.CARD);box(c,80,y,920,h,36,C.LINE,5);text(c,title,540,y+82,44,C.MUTE)
    for i,(n,s,on) in enumerate(rows):
        g=ease((u-.25-i*.5)*3);yy=y+120+i*190
        if g<=0:continue
        box(c,110,yy,860*g,160,26,C.ACC if on else C.BG)
        if g>.6:text(c,n,145,yy+100,54,C.BG if on else WHITE,'l',maxw=500);text(c,s,940,yy+108,84,C.BG if on else WHITE,'r',maxw=300)
def calendar(c,month,day,u=9,k=1):
    c.save();c.scale(k,k);box(c,-260,-280,520,580,44,WHITE);c.save();c.clipRect(skia.Rect.MakeLTRB(-260,-280,260,-130));box(c,-260,-280,520,300,44,C.ACC);c.restore()
    text(c,month,0,-162,78,C.BG);g=pop((u-.35)*3) if u>.35 else 0;at(c,0,80,g,lambda:text(c,str(day),0,110,320,C.BG))
    for x in(-140,140):box(c,x-14,-330,28,72,14,C.LINE)
    c.restore()
def fixture(c,y,when_,teams,sub,g,on=False):
    """One schedule card. g is 0 to 1."""
    if g<=0:return
    x=90+(1-g)*400;box(c,x,y,900,230,34,C.CARD,a=g);box(c,x,y,900,230,34,C.ACC if on else C.LINE,5,a=g);box(c,x+22,y+22,226,186,24,C.ACC if on else C.BG,a=g)
    d,tm=when_;k=C.BG if on else WHITE;text(c,d,x+135,y+100,58,k,a=g,maxw=205);text(c,tm,x+135,y+168,42,k,a=g,maxw=205)
    text(c,teams,x+280,y+108,56,align='l',a=g,maxw=590);text(c,sub,x+280,y+176,40,C.MUTE,'l',g,maxw=590)
