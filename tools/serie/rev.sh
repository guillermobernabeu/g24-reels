cd /home/user/g24-reels; bash /tmp/ver.sh $1 3.2 | head -3 & (~/.voz-g24/bin/python /tmp/oir.py v3/$1.mp4 2>&1 | tail -22) & wait; python3 /tmp/entrega.py $1 $2 | grep "MEDIOS\|Fuentes"
python3 -c "
from PIL import Image,ImageChops
import sys
p='/tmp/ver_$1.jpg'; i=Image.open(p).convert('RGB'); b=i.convert('L').point(lambda v:255 if v>12 else 0).getbbox(); i=i.crop((0,0,i.width,b[3])); i.resize((1500,int(i.height*1500/i.width))).save(p,quality=88)"
