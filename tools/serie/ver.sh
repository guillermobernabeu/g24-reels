# ver.sh nombre salida t1 t2 ... : hoja de fotogramas del mp4 final
n=$1; o=$2; cd /home/user/g24-reels; f=v3/$n.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $f; ls -la $f | awk '{print $5}'
ffmpeg -v error -y -i $f -vf "fps=1/$o,scale=360:-1,tile=6x3" -frames:v 1 /tmp/ver_$n.jpg
ffmpeg -hide_banner -i $f -af "silencedetect=n=-50dB:d=0.4,volumedetect" -vn -f null - 2>&1 | grep "silence_\|max_vol\|mean_vol"
