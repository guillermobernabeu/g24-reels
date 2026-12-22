"""Voz propia de G24: locuta los guiones en esta máquina, sin ElevenLabs ni límite de caracteres.

La voz es una muestra de ~12 s en assets/voz/<voz>.flac, creada desde una descripción (no imita a nadie).
Qwen3-TTS (Apache 2.0) la repite en cada frase. Tarda unos 5 s por segundo de audio en 4 núcleos con AMX.

  pip install qwen-tts soundfile              # mejor en un venv aparte
  pip install faster-whisper                  # solo para «palabras»; en otro venv si chocan versiones
  python3 tools/voz_propia.py specs/X.json voz [g24_a]    # -> v3/X/voz/<id>.mp3 (no repite las que ya existen)
  python3 engine6.py specs/X.json audio
  python3 tools/voz_propia.py specs/X.json palabras       # -> v3/X/words.json (subtítulos clavados a la voz)

Descarga los modelos de huggingface.co y us.aws.cdn.hf.co (hay que permitirlos en la red del entorno).
"""
import difflib, json, os, re, subprocess, sys, tempfile, unicodedata

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")


def lines(spec):
    return {l["id"]: l for s in spec["stories"] for l in s["lines"]}


def voz(spec, out, name):
    todo = {i: l.get("say", l["text"]) for i, l in lines(spec).items() if not os.path.exists(f"{out}/voz/{i}.mp3")}
    if not todo:
        return print("todas las frases ya tienen voz")
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.bfloat16)
    ref, sr = sf.read(f"{B}/assets/voz/{name}.flac", dtype="float32")
    p = m.create_voice_clone_prompt(ref_audio=(ref, sr), ref_text=open(f"{B}/assets/voz/texto.txt").read().strip())
    os.makedirs(f"{out}/voz", exist_ok=True)
    for i, text in todo.items():
        torch.manual_seed(24)
        w, sr = m.generate_voice_clone(text=text, language="Spanish", voice_clone_prompt=p)
        with tempfile.NamedTemporaryFile(suffix=".wav") as t:
            sf.write(t.name, w[0], sr)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", t.name, "-b:a", "192k", f"{out}/voz/{i}.mp3"], check=True)
        print(i, round(len(w[0]) / sr, 1), "s", flush=True)


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", w)


def align(cap, heard, dur):
    """Inicio de cada palabra del subtítulo a partir de lo que oye Whisper; lo que no casa se interpola por longitud."""
    words = cap.split()
    pos = [0.0]
    for w in words:
        pos.append(pos[-1] + len(w) + 1)
    known = {0.0: 0.0, pos[-1]: dur}
    sm = difflib.SequenceMatcher(None, [norm(w) for w in words], [norm(w) for w, _ in heard], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for j in range(n):
            known[pos[a + j]] = heard[b + j][1]
    xs = sorted(known)
    out, last = [], 0.0
    for x in pos[:-1]:
        k = max(i for i, v in enumerate(xs) if v <= x)
        a, b = xs[k], xs[min(k + 1, len(xs) - 1)]
        t = known[a] if a == b else known[a] + (known[b] - known[a]) * (x - a) / (b - a)
        last = max(last, t)
        out.append(round(last, 3))
    return out, sum(n for _, _, n in sm.get_matching_blocks()) / len(words)


def palabras(spec, out):
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    dur, res = json.load(open(f"{out}/timing.json")), {}
    for i, l in lines(spec).items():
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{out}/{i}.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        segs, _ = m.transcribe(np.frombuffer(raw, np.float32), language="es", word_timestamps=True)
        heard = [(w.word.strip(), w.start) for s in segs for w in s.words]
        res[i], ok = align(l.get("caption", l["text"]), heard, dur[i])
        # aviso: si casa poco, la frase puede estar mal pronunciada y conviene escucharla
        print(f"{i}: {ok:.0%} reconocido" + ("  <- ESCUCHAR: " + " ".join(w for w, _ in heard) if ok < 0.75 else ""), flush=True)
    json.dump(res, open(f"{out}/words.json", "w"))


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = os.path.join(B, "v3", spec["name"])
    os.makedirs(out, exist_ok=True)
    if sys.argv[2] == "voz":
        voz(spec, out, sys.argv[3] if len(sys.argv) > 3 else "g24_a")
    else:
        palabras(spec, out)
