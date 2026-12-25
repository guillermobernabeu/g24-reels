# relanza.sh: si la voz o la exportación se pararon, sigue por donde iban (todo lo de /tmp/cola.txt sin LISTO en /tmp/auto.log)
cd /home/user/g24-reels
pgrep -x -f "bash /tmp/cola2.sh" >/dev/null || (setsid nohup bash /tmp/cola2.sh >> /tmp/voz2.log 2>&1 &)
pgrep -f "bash /tmp/auto.sh" >/dev/null && { echo "la exportación sigue viva"; exit; }
L=$(while read -r x; do [ -n "$x" ] && ! grep -qE "^LISTO $x$" /tmp/auto.log && echo $x; done < /tmp/cola.txt)
L=$(echo "$L" | sed -n "/^${1:-tranvias}\$/,\$p" | tr '\n' ' ')
(setsid nohup bash /tmp/auto.sh $L >> /tmp/auto.log 2>&1 &); echo "exportando: $L"
