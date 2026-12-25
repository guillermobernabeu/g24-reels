# espera a que auto.log diga LISTO/REVISAR para un tema (máx. 280 s)
for i in $(seq 56); do r=$(grep -E "^(LISTO|REVISAR) $1\b" /tmp/auto.log); [ -n "$r" ] && { echo "$r"; exit; }; sleep 5; done; echo "aún no: $(tail -1 /tmp/voz2.log)"
