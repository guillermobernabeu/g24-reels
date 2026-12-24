"""Recorte de silencios para la voz de Lucía, sin comerse el final de las palabras.

El recorte antiguo (engine3.trim_silence) usa un umbral fijo de 0,012 y deja solo 40 ms: Lucía baja mucho la voz
al acabar la frase y se perdía la última sílaba. Aquí el umbral depende del volumen de cada frase.
"""
import numpy as np

BAJO, COLA, PAUSA = -46, 0.13, 0.30      # dB bajo la voz que ya es silencio; margen final; pausa interna máxima (s)


def nivel(a, sr, ms=10):
    n = max(1, int(sr * ms / 1000))
    return 20 * np.log10(np.sqrt(np.convolve(a * a, np.ones(n) / n, "same").clip(0)) + 1e-7)


def voz_db(a, sr):
    v = nivel(a, sr)
    return float(np.percentile(v[v > v.max() - 40], 60))


def final_cortado(a, sr):
    """True si la toma acaba de golpe, con la voz todavía sonando (le falta el final)."""
    return float(nivel(a, sr)[-int(0.03 * sr):].mean()) > voz_db(a, sr) - 34


def recorta(a, sr):
    a = np.asarray(a, np.float32)
    on = nivel(a, sr) > voz_db(a, sr) + BAJO
    if not on.any():
        return a
    # un chasquido suelto de menos de 25 ms no cuenta como voz
    d = np.diff(np.concatenate([[0], on.astype(np.int8), [0]]))
    runs = [(i, j) for i, j in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if j - i > 0.025 * sr]
    if not runs:
        return a
    cola, fin = int(COLA * sr), int(0.03 * sr)
    trozos, i0 = [], max(0, runs[0][0] - int(0.03 * sr))
    for (_, e), (b, _) in zip(runs, runs[1:]):
        if b - e > PAUSA * sr:                                 # pausa larga: se acorta por el centro, donde ya no hay voz
            trozos.append(a[i0:e + cola])
            i0 = b - int((PAUSA - COLA) * sr)
    trozos.append(a[i0:runs[-1][1] + cola])
    out = []
    for k, x in enumerate(trozos):
        x = x.copy()
        n = min(fin, len(x) // 2)
        x[-n:] *= np.linspace(1, 0, n) ** 0.7
        if k:
            x[:n] *= np.linspace(0, 1, n)
        out.append(x)
    x = np.concatenate(out)
    falta = cola - max(0, len(a) - runs[-1][1])
    return np.concatenate([x, np.zeros(falta, np.float32)]) if falta > 0 else x
