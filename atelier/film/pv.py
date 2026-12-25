import cv2,numpy as np,sys
o,*L=sys.argv[1:]
R=[]
for n in L:
    x=cv2.imread(f'out/vt_{n}.jpg');w=x.shape[1]//6;h=x.shape[0]//3;R.append(np.hstack([cv2.resize(x[(k//6)*h:(k//6+1)*h,(k%6)*w:(k%6+1)*w],(480,270),interpolation=cv2.INTER_AREA) for k in(0,3,6,10,14,17)]))
cv2.imwrite(o,np.vstack(R))
