import sys; sys.path.insert(0,'/home/user/g24-reels')
import engine7, escenas as es, importlib.util, json
vis=set(); bad=0                      # solo las escenas nuevas, una vez cada una, a tamaño pequeño de pasos
for n in sys.argv[1:]:
    s=json.load(open(f"/home/user/g24-reels/specs/extra_{n}.json")); T=[]
    def f(o):
        if isinstance(o,dict):
            if "scene" in o: T.append(o)
            [f(v) for v in o.values()]
        elif isinstance(o,list): [f(v) for v in o]
    f(s)
    for a in T:
        k=json.dumps({x:y for x,y in a.items() if x not in("label","at","t")},sort_keys=True,default=str)
        if k in vis: continue
        vis.add(k)
        for i in range(34):
            try: es.scene(a, i*.1 if i<30 else 3.5+(i-30), 840, 506)
            except Exception as e: bad+=1; print(n,a["scene"],i,e,flush=True); break
import munecos as mu
for n in sys.argv[1:]:
    for c in json.load(open(f"/home/user/g24-reels/specs/extra_{n}.json")).get("cover_cast") or []:
        if c.get("gest","quieto") not in mu.GEST: bad+=1; print(n,"portada",c)

import engine3
for n in sys.argv[1:]:
    def g(o):
        if isinstance(o,dict):
            c=o.get("code")
            if isinstance(c,str) and len(c)==2 and c.upper() not in engine3.COUNTRIES: M.add(c)
            [g(v) for v in o.values()]
        elif isinstance(o,list): [g(v) for v in o]
    M=set(); g(json.load(open(f"/home/user/g24-reels/specs/extra_{n}.json")))
    if M: print(n,"países sin mapa",M)
print("fallos",bad)
