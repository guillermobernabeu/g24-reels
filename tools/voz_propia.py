"""Voz de Lucía, la voz propia de G24 (elegida por el usuario el 24-12-2026). Sin ElevenLabs, sin créditos ni límite.

La voz es una muestra de ~11 s, assets/voz/lucia.flac, creada desde una descripción (no imita a nadie).
Qwen3-TTS (Apache 2.0) la repite en cada frase y Whisper comprueba que se entiende; lo que falla se regraba solo.

  bash tools/instalar_voz.sh                                        # una vez por sesión
  ~/.voz-g24/bin/python tools/voz_propia.py specs/X.json            # todas las frases que falten
  ~/.voz-g24/bin/python tools/voz_propia.py specs/X.json fi1 kie2   # regraba solo esas

Deja los mp3 en v3/X/voz/ y en voz/X/ (para el commit) y pone "tempo": 1.0 en el spec: Lucía ya habla rápido.
Las frases que ya están en voz/X/ no se repiten. Sale con error si alguna frase no se entiende tras 6 intentos, o si acaba cortada (voz aún sonando al final).
No la ejecutes a la vez que un render: se frenan mucho entre sí.
"""
import difflib, json, os, re, shutil, subprocess, sys, tempfile, time, unicodedata

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, B)
VOZ, LOTE, INTENTOS, MINIMO = "lucia", 6, 6, 0.80

UNI = "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte".split()
UNI += ["veintiuno", "veintidos", "veintitres", "veinticuatro", "veinticinco", "veintiseis", "veintisiete", "veintiocho", "veintinueve"]
DEC = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
CEN = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos", 7: "setecientos",
       8: "ochocientos", 9: "novecientos"}


def letras(n):
    if n < 30:
        return UNI[n]
    if n < 100:
        return DEC[n // 10] + (" y " + UNI[n % 10] if n % 10 else "")
    if n < 1000:
        return "cien" if n == 100 else CEN[n // 100] + (" " + letras(n % 100) if n % 100 else "")
    if n < 10 ** 6:
        return (letras(n // 1000) + " " if n // 1000 > 1 else "") + "mil" + (" " + letras(n % 1000) if n % 1000 else "")
    m = n // 10 ** 6
    return ("un millon" if m == 1 else letras(m) + " millones") + (" " + letras(n % 10 ** 6) if n % 10 ** 6 else "")


ROMANOS = {"ii": "segundo", "iii": "tercero", "iv": "cuarto", "v": "quinto", "vi": "sexto", "vii": "séptimo", "xiv": "catorce", "xv": "quince", "xvi": "dieciséis", "xvii": "diecisiete", "xviii": "dieciocho", "xix": "diecinueve", "xx": "veinte", "xxi": "veintiuno"}


def limpio(s):
    """Texto comparable: sin tildes ni signos y con las cifras en letras (Whisper escribe «1.340»)."""
    s = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", s.lower()).replace("%", " por ciento ")
    s = re.sub(r"\b(ii|iii|iv|v|vi|vii|xiv|xv|xvi|xvii|xviii|xix|xx|xxi)\b", lambda m: ROMANOS[m.group()], s)      # Whisper escribe «Felipe II»
    s = re.sub(r"\d{1,9}", lambda m: " " + letras(int(m.group())) + " ", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z ]", " ", s).split())


def parecido(a, b):
    return difflib.SequenceMatcher(None, limpio(a), limpio(b), autojunk=False).ratio()


def main(path, only):
    import numpy as np
    import soundfile as sf
    import torch
    from voz_corte import final_cortado
    from faster_whisper import WhisperModel
    from qwen_tts import Qwen3TTSModel
    spec = json.load(open(path))
    out, keep = os.path.join(B, "v3", spec["name"], "voz"), os.path.join(B, "voz", spec["name"])
    os.makedirs(out, exist_ok=True)
    os.makedirs(keep, exist_ok=True)
    texts = {l["id"]: l.get("say", l["text"]) for s in spec["stories"] for l in s["lines"]}
    unknown = [i for i in only if i not in texts]
    if unknown:
        sys.exit(f"No existen estas frases en el guion: {', '.join(unknown)}")
    todo = [i for i in texts if i in only or not os.path.exists(f"{keep}/{i}.mp3")]
    if todo:
        ref, sr = sf.read(f"{B}/assets/voz/{VOZ}.flac", dtype="float32")
        ref_text = open(f"{B}/assets/voz/texto.txt").read().strip()
        tts = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.bfloat16)
        voice = tts.create_voice_clone_prompt(ref_audio=(ref, sr), ref_text=ref_text)
        asr = WhisperModel("small", device="cpu", compute_type="int8")
    for n in range(INTENTOS):
        fail = []
        todo.sort(key=lambda i: len(texts[i]))                       # lotes de frases de largo parecido: menos espera
        for k in range(0, len(todo), LOTE):
            ids = todo[k:k + LOTE]
            t0 = time.time()
            torch.manual_seed(24 + n + (int(t0) if only else 0))      # al regrabar a mano tiene que salir otra toma
            wavs, sr = tts.generate_voice_clone(text=[texts[i] for i in ids], language=["Spanish"] * len(ids),
                                                voice_clone_prompt=voice * len(ids),
                                                # tope: ~12,5 códigos por segundo; sin él, una toma que no termina frena el lote varios minutos
                                                max_new_tokens=60 + int(1.6 * max(len(texts[i]) for i in ids)))
            for i, w in zip(ids, wavs):
                with tempfile.NamedTemporaryFile(suffix=".wav") as f:
                    sf.write(f.name, w, sr)
                    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f.name, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                         capture_output=True, check=True).stdout
                    segs, _ = asr.transcribe(np.frombuffer(raw, np.float32), language="es")
                    heard = " ".join(s.text.strip() for s in segs)
                    ok = parecido(texts[i], heard)
                    fin = parecido(limpio(texts[i]).split()[-1], (limpio(heard).split() or [""])[-1]) >= 0.75   # «1963» se compara como «…tres»
                    quiere, oye = limpio(texts[i]).split()[-1], (limpio(heard).split() or [""])[-1]
                    if len(oye) > 2 and quiere != oye and quiere.startswith(oye) and re.search("[aeiouáéíóú]", quiere[len(oye):]):
                        fin = False                                                                             # «vací» por «vacía»: falta la última sílaba
                    corte = final_cortado(np.asarray(w, np.float32), sr)
                    if ok >= MINIMO and fin and not corte:
                        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f.name, "-b:a", "192k", f"{keep}/{i}.mp3"], check=True)
                    else:
                        fail.append(i)
                print(f"{i}: {len(w) / sr:.1f} s, se entiende {ok:.0%}" + (" | FINAL CORTADO, se regraba" if corte else "") + ("" if ok >= 0.93 and fin else f" | oído: {heard}"), flush=True)
            print(f"  lote en {time.time() - t0:.0f} s", flush=True)
        todo = fail
        if not todo:
            break
    for i in texts:
        if os.path.exists(f"{keep}/{i}.mp3"):
            shutil.copy(f"{keep}/{i}.mp3", f"{out}/{i}.mp3")
    spec["voz"], spec["tempo"] = VOZ, 1.0
    json.dump(spec, open(path, "w"), ensure_ascii=False, indent=1)
    if todo:
        sys.exit(f"NO SE ENTIENDEN O ACABAN CORTADAS tras {INTENTOS} intentos: {', '.join(todo)}. Reescribe esas frases y vuelve a ejecutar.")
    print("VOZ COMPLETA")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
