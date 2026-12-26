gcc -O3 -march=native -ffast-math b.c -o b -lm && ./b && python3 -c "
from PIL import Image
for n,w,h in(('gerbe',3072,1024),('tache',1024,512)):
    im=Image.frombytes('RGBA',(w,h),open(n+'.raw','rb').read());im.save(n+'.webp',quality=86,alpha_quality=88,method=6);b=Image.new('RGBA',(w,h),(150,160,180,255));b.alpha_composite(im);b.convert('RGB').save(n+'.jpg',quality=88)
b=Image.open('gerbe.jpg');c=Image.new('RGB',(2048,1024))
for i,(x,y) in enumerate([(1,0),(3,0),(5,0),(8,0),(2,2),(5,2),(3,3),(6,3)]):c.paste(b.crop((x*256,y*256,x*256+256,y*256+256)).resize((512,512)),((i%4)*512,i//4*512))
c.save('zoom.jpg')
";ls -la *.webp
