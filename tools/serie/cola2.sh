cd /home/user/g24-reels
while pgrep -x -f "bash /tmp/voces.sh bomba_franco perejil frontera_corta sahara guinea hendaya bases" >/dev/null; do sleep 3; done
# lee cola.txt cada vez: se pueden añadir nombres mientras corre
while [ ! -f /tmp/para ]; do
  n=$(while read x; do [ -n "$x" ] && ! grep -qx "$x" /tmp/cola_hecho.txt 2>/dev/null && echo $x && break; done < /tmp/cola.txt)
  [ -z "$n" ] && { sleep 10; continue; }
  ~/.voz-g24/bin/python tools/voz_propia.py specs/extra_$n.json </dev/null 2>&1 | grep -v pad_token; echo $n >> /tmp/cola_hecho.txt
done
