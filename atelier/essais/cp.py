import sys
from PIL import Image
L=sys.argv[2:];I=[Image.open(f'/home/claude/perso/out/ca_{x}.jpg') for x in L];w=2340;I=[i.resize((w,i.height*w//i.width)) for i in I];o=Image.new('RGB',(w,sum(i.height for i in I)));y=0
for i in I:o.paste(i,(0,y));y+=i.height
o.save(f'/home/claude/perso/out/caa_{sys.argv[1]}.jpg',quality=88)
