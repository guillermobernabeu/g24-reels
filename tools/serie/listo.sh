# espera a que auto.log tenga una línea nueva LISTO/REVISAR con el nombre dado: listo.sh nombre líneas_ya_vistas
for i in $(seq 70); do [ $(grep -c "^\(LISTO\|REVISAR\) $1" /tmp/auto.log) -gt ${2:-0} ] && break; sleep 8; done
date +%H:%M; grep "^\(LISTO\|REVISAR\) $1" /tmp/auto.log | tail -1
