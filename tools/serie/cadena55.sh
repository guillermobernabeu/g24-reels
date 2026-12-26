P=1136
while kill -0 $P 2>/dev/null; do sleep 8; done
exec bash /tmp/auto.sh stops pitcairn atado
