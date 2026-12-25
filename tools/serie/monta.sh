set -e
n=$1; cd /home/user/g24-reels
python3 g24v7.py guiones/$n.py | tail -3
~/.voz-g24/bin/python tools/voz_propia.py specs/$n.json 2>/dev/null | tail -1
python3 engine7.py specs/$n.json audio | tail -3
python3 engine7.py specs/$n.json check | tail -8
