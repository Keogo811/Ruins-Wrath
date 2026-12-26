import cv2
for n in('histoire','traverse','arene','duel'):
    f=cv2.imread(f'out/ac/{n}-fond.png');p=cv2.imread(f'out/ac/{n}-pers.png',cv2.IMREAD_UNCHANGED);p[p[...,3]==0]=0
    cv2.imwrite(f'jeu/img/m-{n}.webp',cv2.resize(f,(1600,900),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,80]);cv2.imwrite(f'jeu/img/m-{n}-p.webp',cv2.resize(p,(1600,900),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
