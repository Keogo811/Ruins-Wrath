# planche de vraies images du film : ps.py sortie fraction plans...
import subprocess,sys
o,k,*L=sys.argv[1:];fs=[]
for n in L:
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/tmp/vt/{n}.mp4'],capture_output=True,text=True).stdout)
    f=f'/tmp/s_{n}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(d*float(k)),'-i',f'/tmp/vt/{n}.mp4','-frames:v','1','-vf','scale=960:-1',f]);fs.append(f)
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f] for f in fs],[])+['-filter_complex',''.join(f'[{i}]' for i in range(len(fs)))+f'xstack=fill=black:inputs={len(fs)}:layout='+'|'.join(f'{(i%3)*960}_{(i//3)*540}' for i in range(len(fs))),o])
