cd /home/user/g24-reels
V=$(pgrep -f "tools/voz_propia.py specs")
for n in "$@"; do
s=$(date +%s)
for i in 0 1 2 3; do python3 engine7.py specs/$n.json part $i 4 & done; wait
python3 engine7.py specs/$n.json final 4; echo FIN $n $(( $(date +%s)-s )) s
done
[ -n "$V" ] && kill -CONT $V
