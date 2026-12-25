cd /home/user/g24-reels; bash /tmp/ver.sh $1 3.2 | head -3 & (~/.voz-g24/bin/python /tmp/oir.py v3/$1.mp4 2>&1 | tail -22) & wait; python3 /tmp/entrega.py $1 $2 | grep "MEDIOS\|Fuentes"
