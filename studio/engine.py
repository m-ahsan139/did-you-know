"""Shared engine for Tech in 30 Seconds. See GUIDE.md and episodes/incognito_mode.py."""
import json,math,os,subprocess,sys
import numpy as np,soundfile as sf,skia
W,H,FPS,SR=1080,1920,30,24000
WHITE=0xFFF4F1EA
# Each palette is one dark base plus one accent. Rotate between episodes.
PALETTES={
 'navy_amber':dict(BG=0xFF0E1726,CARD=0xFF1B283D,LINE=0xFF3A4C69,MUTE=0xFF9FB0C8,ACC=0xFFFFB545),
 'forest_mint':dict(BG=0xFF0D1F1A,CARD=0xFF18332B,LINE=0xFF35584C,MUTE=0xFF9DBDB1,ACC=0xFF7BE0B5),
 'charcoal_coral':dict(BG=0xFF191717,CARD=0xFF2A2726,LINE=0xFF4E4846,MUTE=0xFFB8AEA9,ACC=0xFFFF8066),
 'plum_cream':dict(BG=0xFF21142A,CARD=0xFF342241,LINE=0xFF594067,MUTE=0xFFBBA7C6,ACC=0xFFF6D9A8),
 'slate_sky':dict(BG=0xFF111A22,CARD=0xFF1E2C38,LINE=0xFF3D5264,MUTE=0xFFA0B4C4,ACC=0xFF7CC7F2)}
class C:pass          # current colours: C.BG C.CARD C.LINE C.MUTE C.ACC
def _font():
    for p in ('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(p):return skia.Typeface.MakeFromFile(p)
TF=_font()
def paint(c,sw=0,a=1):
    p=skia.Paint(AntiAlias=True,Color=c);p.setAlphaf(max(0,min(1,a)))
    if sw:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(sw);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def ease(x):x=max(0,min(1,x));return 1-(1-x)**3
def pop(x):x=max(0,min(1,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2
def text(c,s,x,y,size,col=WHITE,align='c',a=1,maxw=960):
    f=skia.Font(TF,size)
    while f.measureText(s)>maxw:size-=2;f=skia.Font(TF,size)
    w=f.measureText(s);x-=w/2 if align=='c' else w if align=='r' else 0
    c.drawString(s,x,y,f,paint(col,a=a));return w
def box(c,x,y,w,h,r,col,sw=0,a=1):c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,paint(col,sw,a))
def at(c,x,y,scale,fn,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(max(scale,.001),max(scale,.001));fn();c.restore()
def check(c,k=1,col=None):
    p=skia.Path();p.moveTo(-40*k,0);p.lineTo(-10*k,30*k);p.lineTo(45*k,-35*k);c.drawPath(p,paint(C.BG if col is None else col,16*k))
def cross(c,k=1,col=WHITE):
    for s in(1,-1):c.drawLine(-32*k,-32*k*s,32*k,32*k*s,paint(col,16*k))
def when(q,word,n=0):
    """Seconds after the scene starts at which the nth use of a word is spoken."""
    m=[w[1] for w in q['w'] if w[0].strip('.,!?').lower()==word.lower()];return m[n]-q['s']+.15
def _voice(lines,voice,speed):
    from kokoro_onnx import Kokoro
    k=Kokoro('/tmp/tts/kokoro-v1.0.int8.onnx','/tmp/tts/voices-v1.0.bin')
    out=[np.zeros(int(.15*SR))];t=.15;meta=[]
    for l in lines:
        a,_=k.create(l,voice=voice,speed=speed,lang='en-us')
        nz=np.where(abs(a)>.01)[0];a=a[nz[0]:nz[-1]+800];d=len(a)/SR
        ws=l.split();w=[len(x)+2+(5 if x[-1] in '.,!?' else 0) for x in ws];n=0;L=[]
        for x,z in zip(ws,w):L.append([x,t+d*n/sum(w)]);n+=z
        meta.append(dict(s=t,e=t+d,w=L));g=int(.28*SR);out+=[a,np.zeros(g)];t+=d+g/SR
    out.append(np.zeros(int(.7*SR)));return np.concatenate(out),meta
def _music(n,meta,root,beat):
    tt=np.arange(n)/SR;m=np.zeros(n);T=n/SR
    for i,sh in enumerate([0,-4,-2,-5]*(int(T/16)+1)):
        s=(tt>=i*4)&(tt<i*4+4);x=tt[s]-i*4
        for iv in(0,7,12,15):m[s]+=np.sin(2*np.pi*root*2**((sh+iv)/12)*x)*np.minimum(1,x/.5)*np.minimum(1,(4-x)/.5)*.012
    for b in np.arange(0,T-.2,beat):
        i=int(b*SR);k=int(.18*SR);x=np.arange(k)/SR;m[i:i+k]+=np.sin(2*np.pi*(48*x+1-np.exp(-x*30)))[:n-i]*np.exp(-x*22)[:n-i]*.07
    for q in meta[1:]:
        i=int((q['s']-.2)*SR);k=int(.22*SR);x=np.arange(k)/k;m[i:i+k]+=np.random.default_rng(1).normal(size=k)*np.sin(np.pi*x)**2*.03
    return m
def _caption(c,q,t):
    ch=[];cur=[]
    for w in q['w']:
        cur.append(w)
        if len(cur)==4 or w[0][-1] in '.,!?':ch.append(cur);cur=[]
    if cur:ch.append(cur)
    k=max([i for i,x in enumerate(ch) if x[0][1]<=t+.05] or [0]);g=ch[k];z=84;f=skia.Font(TF,z)
    wd=lambda:sum(f.measureText(w[0]) for w in g)+f.measureText(' ')*(len(g)-1)
    while wd()>940:z-=2;f=skia.Font(TF,z)
    x=540-wd()/2;now=max([i for i,w in enumerate(g) if w[1]<=t+.05] or [0])
    for i,w in enumerate(g):c.drawString(w[0],x,1375,f,paint(C.ACC if i==now else WHITE));x+=f.measureText(w[0]+' ')
def _backdrop(c,t,kind):
    o=(t*14)%90
    if kind=='dots':
        for i in range(14):
            for j in range(23):c.drawCircle(i*90-o+20,j*90-o+20,3,paint(C.LINE,a=.55))
    elif kind=='lines':
        for i in range(-22,14):c.drawLine(i*90+o,0,i*90+o+1920,1920,paint(C.LINE,2,.28))
    elif kind=='rings':
        for i in range(12):c.drawCircle(540,760,i*130+t*20%130,paint(C.LINE,2,.3))
def run(lines,scenes,palette='navy_amber',backdrop='dots',voice='am_michael',speed=1.12,root=110,beat=.5,show='TECH IN 30 SECONDS'):
    """Command line: `still` writes sheet.png, `full` writes <episode>.mp4."""
    assert len(lines)==len(scenes)
    for k,v in PALETTES[palette].items():setattr(C,k,v)
    name=os.path.splitext(os.path.basename(sys.argv[0]))[0];od='/tmp/shorts';os.makedirs(od,exist_ok=True)
    v,S=_voice(lines,voice,speed);T=len(v)/SR;v=v/abs(v).max()*.85+_music(len(v),S,root,beat)
    sf.write(f'{od}/{name}.wav',v/max(1,abs(v).max()),SR)
    print(f'{T:.1f} seconds');assert T<58,'Too long for this format: shorten the script'
    def frame(t):
        s=skia.Surface(W,H);c=s.getCanvas();c.clear(C.BG);_backdrop(c,t,backdrop)
        i=max([n for n,q in enumerate(S) if q['s']-.15<=t] or [0]);q=S[i]
        c.save();scenes[i](c,t-q['s']+.15,q);c.restore();_caption(c,q,t)
        text(c,show,540,300,38,C.MUTE);box(c,90,215,900,10,5,C.CARD);box(c,90,215,max(10,900*t/T),10,5,C.ACC)
        return s.makeImageSnapshot()
    if sys.argv[1]=='still':
        ts=[x for q in S for x in((q['s']+q['e'])/2,q['e'])];rows=-(-len(ts)//6)
        sh=skia.Surface(300*6,534*rows);k=sh.getCanvas()
        for n,t in enumerate(ts):k.drawImageRect(frame(t),skia.Rect.MakeXYWH(n%6*300,n//6*534,300,533),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        sh.makeImageSnapshot().save(f'{od}/{name}.png');print(f'{od}/{name}.png')
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -i {od}/{name}.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {od}/{name}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(int(T*FPS)):p.stdin.write(frame(n/FPS).toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'{od}/{name}.tmp.mp4',f'{od}/{name}.mp4');print(f'{od}/{name}.mp4')
