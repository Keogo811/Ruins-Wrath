# monte les boucles de l'accueil : les 14 dernières images se fondent dans les premières
import cv2,subprocess,os
os.makedirs('jeu/video',exist_ok=True)
for n in('histoire','traverse','arene','duel'):
    I=[cv2.imread(f'out/av/{n}/{i:03d}.jpg') for i in range(206)];N=192;X=14
    for i in range(X):
        k=(i+.5)/X;I[i]=cv2.addWeighted(I[i],k,I[N+i],1-k,0)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','27' if n in('arene','traverse') else '25','-tune','animation','-pix_fmt','yuv420p','-movflags','+faststart','-g','96',f'jeu/video/accueil-{n}.mp4'],stdin=subprocess.PIPE)
    for f in I[:N]:p.stdin.write(cv2.cvtColor(f,cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();p.wait();cv2.imwrite(f'jeu/img/m-{n}.webp',I[0],[cv2.IMWRITE_WEBP_QUALITY,78])
