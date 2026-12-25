# encola.sh N A B C "mensaje": encadena la exportación tras la última cadena, añade a la voz y sube
cd /home/user/g24-reels; N=$1; shift; M="${@: -1}"; set -- "${@:1:$#-1}"
P=$(pgrep -f "bash /tmp/cadena$((N-1)).sh"|head -1); [ -z "$P" ] && P=$(pgrep -f "bash /tmp/auto.sh"|tail -1)
printf 'P=%s\nwhile kill -0 $P 2>/dev/null; do sleep 8; done\nexec bash /tmp/auto.sh %s\n' "$P" "$*" > /tmp/cadena$N.sh
(setsid nohup bash /tmp/cadena$N.sh >> /tmp/auto.log 2>&1 &)
cp /tmp/cadena$N.sh /tmp/encola.sh tools/serie/; for x in "$@"; do echo $x >> /tmp/cola.txt; sed -i "3s/\$/ $x/" tools/serie/NOTAS.md; done
git add -A; git commit -qm "$M

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Wv1mYchVxio17w1vduRTET"; git push -q origin HEAD; echo "cadena$N tras $P: $*"
