cd /home/user/g24-reels
for n in "$@"; do
  e=extra_$n
  until python3 - $e <<'P'
import json,sys,os
s=json.load(open(f"specs/{sys.argv[1]}.json")); L=[]
def f(o):
    if isinstance(o,dict):
        if "lines" in o:
            for i,l in enumerate(o["lines"]): L.append(l.get("id") or None)
        [f(v) for v in o.values()]
    elif isinstance(o,list): [f(v) for v in o]
f(s); sys.exit(0 if all(L) and all(os.path.exists(f"voz/{sys.argv[1]}/{i}.mp3") for i in L) and L else 1)
P
  do sleep 6; done
  sleep 2
  bash /tmp/monta.sh $e > /tmp/m_$n.log 2>&1
  if grep -q "VOZ COMPLETA" /tmp/m_$n.log && ! grep -q " dura \|Error" /tmp/m_$n.log && ! grep "no se ve" /tmp/m_$n.log | grep -qv "no se ve \(S[UQ]\|RU\) " ; then
    bash /tmp/rend.sh $e; tail -3 /tmp/auto.log | grep -q "FALLO $e" && echo "REVISAR $n: fallo al exportar" || echo "LISTO $n"
  else echo "REVISAR $n: $(tail -2 /tmp/m_$n.log)"; fi
done
