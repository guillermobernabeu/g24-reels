import sys,json; sys.path.insert(0,"/home/user/g24-reels")
import engine7, escenas as es
from PIL import Image
T=[]
for n in "evita maletin carnaval seiscientos groenlandia bunkeres".split():
    s=json.load(open(f"specs/extra_{n}.json"))
    def f(o):
        if isinstance(o,dict):
            if "scene" in o: T.append(o)
            [f(v) for v in o.values()]
        elif isinstance(o,list): [f(v) for v in o]
    f(s)
o=Image.new("RGB",(336*6,202*((len(T)+5)//6)))
for i,it in enumerate(T): o.paste(es.scene(it,3.2,840,506).resize((336,202)),(i%6*336,i//6*202))
o.save("/tmp/e7.jpg",quality=88); print(len(T))
