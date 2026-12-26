import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
S='jeu/video/maitrise.mp4';c=cv2.VideoCapture(S);W,H=1280,720
fb='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';fi=fb.replace('-Bold','-BoldItalic')
def mot(t,f,s,col):
    F=ImageFont.truetype(f,s);w=int(F.getlength(t))+12;a=Image.new('L',(w,s+14));ImageDraw.Draw(a).text((4,4),t,font=F,fill=255);m=np.asarray(a,np.float32)/255;o=cv2.GaussianBlur(np.roll(m,1,0),(0,0),2)*.75;return m[...,None],o[...,None],np.array(col[::-1],np.float32)
def pose(f,x1,y,M):
    m,o,col=M;h,w=m.shape[:2];r=f[y:y+h,x1-w:x1].astype(np.float32);r=r*(1-o);r=r*(1-m)+col*m;f[y:y+h,x1-w:x1]=r.astype(np.uint8)
HI=mot('hits',fb,18,(255,255,255));TE=mot('Tempo',fi,30,(255,201,60))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','30','-i','-','-i',S,'-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','jeu/video/maitrise-en.mp4'],stdin=subprocess.PIPE)
def efface(f,x0,y0,x1,y1,seuil):
    a,b,c_,d=y0-5,min(720,y1+5),x0-6,min(1280,x1+6);r=f[a:b,c_:d].copy();m=np.zeros(r.shape[:2],np.uint8);m[5:5+y1-y0,6:6+x1-x0]=255;f[a:b,c_:d]=cv2.inpaint(r,m,4,cv2.INPAINT_TELEA)
n=0
while 1:
    ok,f=c.read()
    if not ok:break
    j=f[353:384,1100:1226].astype(int);yel=((j[...,2]>215)&(j[...,1]>150)&(j[...,0]<120)).sum();w=f[328:349,1192:1256].astype(int).min(2);bl=(w>215).sum();ref=f[285:320,1215:1256].astype(int).min(2)
    if yel>250:efface(f,1096,352,1229,384,lambda r:np.ones(r.shape[:2],bool));pose(f,1230,349,TE)
    if bl>90 and (ref>215).sum()>60:efface(f,1192,327,1256,350,lambda r:np.ones(r.shape[:2],bool));pose(f,1258,325,HI)
    if n in(60,180,360,480,630,780):cv2.imwrite(f'out/c{n}.png',f[280:420,1020:1280])
    p.stdin.write(f.tobytes());n+=1
p.stdin.close();p.wait();print(n)
