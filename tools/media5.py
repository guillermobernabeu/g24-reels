"""Descarga clips y retratos de Wikimedia Commons sin usar la API (que da 429 desde la nube).

  python3 tools/media5.py clip  <nombre> "<Archivo de Commons.webm>" <segundo_inicio> [duración=20]
      -> media/clips/<nombre>.mp4 (720p, sin sonido) y apunta el crédito en media/clips/creditos.txt
  python3 tools/media5.py face  <nombre_sin_tildes> "<Archivo de Commons.jpg>"
      -> media/people/<nombre_sin_tildes>.jpg (600 px)
El nombre del archivo es el título de la página de Commons sin «File:». Búscalo con WebSearch
(«site:commons.wikimedia.org <tema> webm») o con la API de Commons desde el Chrome del usuario.
Licencias válidas: dominio público, CC BY, CC BY-SA (kremlin.ru, president.gov.ua, Casa Blanca, DVIDS, Comisión Europea…).
"""
import hashlib, os, subprocess, sys, time, urllib.parse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "G24-reels/1.0 (proyecto personal)"
U = "https://upload.wikimedia.org/wikipedia/commons/"


def path(title):
    t = title.replace(" ", "_")
    h = hashlib.md5(t.encode()).hexdigest()
    return h, urllib.parse.quote(t)


def clip(name, title, ss, dur=20):
    h, q = path(title)
    out = os.path.join(BASE, "media", "clips", name + ".mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    urls = [f"{U}transcoded/{h[0]}/{h[:2]}/{q}/{q}.720p.vp9.webm", f"{U}transcoded/{h[0]}/{h[:2]}/{q}/{q}.480p.vp9.webm", f"{U}{h[0]}/{h[:2]}/{q}"]
    for url in urls:
        r = subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-user_agent", UA, "-ss", str(ss), "-i", url, "-t", str(dur), "-an",
                            "-vf", "scale=-2:720", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", out])
        if r.returncode == 0 and os.path.getsize(out) > 20000:
            with open(os.path.join(BASE, "media", "clips", "creditos.txt"), "a") as f:
                f.write(f"{name}.mp4    {title} (desde {ss} s) — Wikimedia Commons\n")
            print("ok", out)
            return
        time.sleep(3)
    print("FALLO", title)
    sys.exit(1)


def face(slug, title):
    h, q = path(title)
    out = os.path.join(BASE, "media", "people", slug + ".jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ext = ".png" if title.lower().endswith(".png") else ""
    for url in [f"{U}thumb/{h[0]}/{h[:2]}/{q}/600px-{q}{ext}", f"{U}{h[0]}/{h[:2]}/{q}"]:
        for _ in range(3):
            r = subprocess.run(["curl", "-s", "-A", UA, "-w", "%{http_code}", "-o", out + ".tmp", url], capture_output=True, text=True)
            if r.stdout == "200":
                subprocess.run(["python3", "-c", f"from PIL import Image; Image.open('{out}.tmp').convert('RGB').save('{out}', quality=90)"], check=True)
                os.remove(out + ".tmp")
                print("ok", out)
                return
            time.sleep(8)
    if os.path.exists(out + ".tmp"):
        os.remove(out + ".tmp")
    print("FALLO (429 o no existe):", title)
    sys.exit(1)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "clip":
        clip(sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]) if len(sys.argv) > 5 else 20)
    elif cmd == "face":
        face(sys.argv[2], sys.argv[3])
