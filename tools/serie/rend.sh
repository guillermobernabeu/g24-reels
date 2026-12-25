cd /home/user/g24-reels
V=$(pgrep -f "tools/voz_propia.py specs")
[ -n "$V" ] && kill -STOP $V
for n in "$@"; do
s=$(date +%s)
rm -f v3/$n/part?.mp4
for i in 0 1 2 3; do python3 engine7.py specs/$n.json part $i 4 & done; wait
[ $(ls v3/$n/part?.mp4 | wc -l) = 4 ] || { echo "FALLO $n"; continue; }
python3 engine7.py specs/$n.json final 4; echo FIN $n $(( $(date +%s)-s )) s
done
[ -n "$V" ] && kill -CONT $V
