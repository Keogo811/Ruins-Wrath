from PIL import Image,ImageDraw,ImageFont
import os
os.makedirs('/home/claude/perso/out/envoi',exist_ok=True);F=lambda s,w=800:ImageFont.truetype(f'/tmp/saira-{w}.ttf',s)
L=[('1','La Victoire','fw_0','fw_1','victoire'),('2','La Voilée','fv_0','fv_2','voilee'),('3','Le Temple','fc_0','fc_1','temple'),('4','Le Taureau d’airain','ft_0','ft2_0','taureau'),('5','Saturne','fs_0','fs_1','saturne')]
for n,t,a,b,f in L:
    W=Image.new('RGB',(1600,1812),'#0b0d10')
    for i,q in enumerate((a,b)):W.paste(Image.open(f'/home/claude/perso/out/{q}.jpg').resize((1600,900)),(0,i*912))
    d=ImageDraw.Draw(W);w=d.textlength(t,font=F(76))+150;d.polygon([(0,0),(w+30,0),(w,104),(0,104)],fill='#0b0d10');d.text((34,2),n,font=F(76),fill='#e3202c');d.text((96,2),t,font=F(76),fill='#ffffff');W.save(f'/home/claude/perso/out/envoi/geant-{n}-{f}.jpg',quality=90)
