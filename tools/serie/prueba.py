"""Va cargado: con la voz grabando, usar OMP_NUM_THREADS=1 y nice. Dibuja cada escena de unos guiones en 60 momentos para cazar fallos antes de exportar: python3 tools/serie/prueba.py nombre…"""
import importlib.util, os, sys
sys.path.insert(0, os.getcwd())
import engine7, escenas as es
bad = 0
for n in sys.argv[1:]:
    s = importlib.util.spec_from_file_location(n, f"guiones/extra_{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    for b in [m.GUION["hook"]] + m.GUION["stories"]:
        for a in b["media"]:
            for i in range(60):
                try: es.scene(a, i * .055 if i < 50 else 3 + (i - 50) * .4, 840, 506)
                except Exception as e: bad += 1; print(n, a.get("scene"), i, e); break
print("fallos", bad)
