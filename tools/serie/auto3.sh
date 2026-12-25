while pgrep -fE "^bash /tmp/auto(2)?.sh" >/dev/null; do sleep 5; done
bash /tmp/auto.sh "$@" >> /tmp/auto.log 2>&1
