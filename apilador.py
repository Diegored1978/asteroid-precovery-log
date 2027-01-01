"""apilador.py - el apilador del protocolo, extraido literalmente del cuaderno
de la busqueda original (celda que escribio .cache/noche1/sumas.jsonl).
No se modifica. Cualquier cambio exige una version nueva con huella nueva.
"""
import numpy as np

CLIP = (-4, 6)          # recorte por foto, en sigmas
SN_SUMA = 6.0           # umbral de la suma
SN_SIN_LA_MEJOR = 4.0   # umbral quitando la foto que mas aporta
SUPERAN_MAX = 1         # pistas falsas que pueden igualar o superar el SN
PISTAS_FALSAS = 200

G = np.arange(-150, 151) * 0.263
EE, NN = np.meshgrid(-G, G)

def normaliza(q):
    q = np.asarray(q, dtype=float)
    med = np.nanmedian(q)
    mad = 1.4826 * np.nanmedian(abs(q - med))
    return (q - med) / max(mad, .5)

def peso(lim, V):
    return 10 ** (.4 * (float(lim) - float(V)))

def radio(s95):
    return max(1.5, float(s95) + 1)

def suma(Q, W):
    return np.nansum([w * np.clip(q, *CLIP) for q, w in zip(Q, W)], 0) / np.sqrt(np.sum(np.square(W)))

def evalua(Q, W, R, de=0, dn=0):
    A = suma(Q, W)
    M = np.hypot(EE - de, NN - dn) <= R
    i = np.unravel_index(np.where(M, A, -99).argmax(), A.shape)
    s = [np.clip(np.nan_to_num(q[i]), *CLIP) for q in Q]
    b = int(np.argmax(np.array(s) * np.array(W)))
    r = [z for z in range(len(Q)) if z != b]
    sin_mejor = float(sum(W[z] * s[z] for z in r) / np.sqrt(sum(W[z] ** 2 for z in r)))
    return float(A[i]), sin_mejor, i, A

def aviso(sn, sin_mejor):
    return sn >= SN_SUMA and sin_mejor >= SN_SIN_LA_MEJOR

def previsto(W):
    return float(5 * np.sqrt(np.sum(np.square(W))))
