# espera a que no haya render y renderiza los nombres dados
while pgrep -f "engine7.py specs/.* \(part\|final\)" >/dev/null; do sleep 3; done
for n in "$@"; do bash /tmp/rend.sh extra_$n; echo "LISTO $n"; done
