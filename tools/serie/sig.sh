# espera (máx. ~270 s) a que esté el vídeo y, solo si está, lo revisa: sig.sh NOMBRE NN_titulo
r=$(bash /tmp/espera.sh $1); echo "$r"
case "$r" in *"aún no"*) exit 0;; esac
bash /tmp/rev.sh extra_$1 $2 2>&1 | tail -15
ffprobe -v error -show_entries format=duration -of csv=p=0 /mnt/project-files/franco-y-fronteras/$2.mp4
