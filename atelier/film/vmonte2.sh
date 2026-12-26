# montage de la vitrine : deux parties coupées sur la mesure (avant la glace), et le film entier pour partager
cd /tmp/vt2; python3 -c "import sys;sys.path.insert(0,'/home/claude/perso');from plans2 import PLANS;print('\n'.join(f\"file '{n}.mp4'\" for n in PLANS))" > l.txt; O=/home/claude/perso/jeu/video; C=$(grep -n "'e1.mp4'" l.txt | cut -d: -f1); head -$((C-1)) l.txt > l1.txt; tail -n +$C l.txt > l2.txt
T=$(for n in $(cut -d"'" -f2 l1.txt); do ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $n; done | tr -d , | awk '{s+=$1}END{printf "%.6f",s/30}'); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 /tmp/vitrine.wav)
part(){ # n liste débit filtre
 V="-vf $4 -c:v libx264 -preset slow -b:v $3k -maxrate 11000k -bufsize 16000k -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -g 60 -passlogfile /tmp/pl$1"
 ffmpeg -v error -y -f concat -i $2 $V -pass 1 -an -f null /dev/null && ffmpeg -v error -y -f concat -i $2 $V -pass 2 -an /tmp/v$1.part.mp4 && mv /tmp/v$1.part.mp4 /tmp/v$1.mp4; }
part 1 l1.txt 4700 "fade=t=in:d=0.25"; part 2 l2.txt 4700 "fade=t=out:st=$(python3 -c "print($D-$T-.9)"):d=0.85"
ffmpeg -v error -y -i /tmp/v1.mp4 -t $T -i /tmp/vitrine.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "afade=t=out:st=$(python3 -c "print($T-.02)"):d=0.02" -movflags +faststart $O/vitrine-1.mp4
ffmpeg -v error -y -i /tmp/v2.mp4 -ss $T -i /tmp/vitrine.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart $O/vitrine-2.mp4
printf "file '/tmp/v1.mp4'\nfile '/tmp/v2.mp4'\n" > /tmp/vv.txt; ffmpeg -v error -y -f concat -safe 0 -i /tmp/vv.txt -i /tmp/vitrine.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart /tmp/Ruins-Wrath-bande-annonce.mp4
echo coupe $T fin $D; ls -la $O /tmp/Ruins*.mp4
