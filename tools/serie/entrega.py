# entrega.py spec "N_nombre": copia mp4 y post con creditos reales
import json,sys,re,shutil,os
sp=json.load(open(f"specs/{sys.argv[1]}.json")); D="/mnt/project-files/franco-y-fronteras/"
fs=set(re.findall(r'media/(?:extra|clips)/([\w.]+)',json.dumps(sp)))
cr={}
for f in ("media/extra/creditos.txt",):
    for l in open(f):
        a=[x.strip() for x in l.split("|")]
        if len(a)>3 and a[0] in fs: cr[a[0]]=f"{a[2]} ({a[3].split(',')[0]})"
print("MEDIOS",fs,"SIN CREDITO",fs-set(cr))
extra={"rota.mp4":"U.S. Navy/DVIDS (dominio público)","b52_repostaje.mp4":"U.S. Air Force/DVIDS (dominio público)"}
for f in fs-set(cr): cr[f]=extra[f]
p=sp["post"]
if cr: p=p.replace("@CRED@"," · ".join(sorted(set(cr.values()))))
else: p=re.sub(r' (Fotos?|Fotos y clips|Clips?)[^:.]*: @CRED@\.','',p)
assert "@" not in re.sub("@geo24","",p),p
open(D+sys.argv[2]+".txt","w").write(p); shutil.copy(f"v3/{sys.argv[1]}.mp4",D+sys.argv[2]+".mp4"); print(p)
