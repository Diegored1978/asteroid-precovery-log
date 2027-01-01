"""validador_v3.py - primer filtro (apilador.py, sin cambios) + control A5 de reparto entre fotos,
medido con trayectorias falsas paralelas a la real sobre CCD completos y con asteroides inyectados."""
import os, sys, glob, json, numpy as np
W = os.environ["CS_WORKDIR"]; sys.path.insert(0, W)
import apilador as ap, medidor3 as m
from apilador import EE, NN
from scipy import ndimage as nd
from scipy.signal import fftconvolve
from scipy.stats import chi2
from astropy.wcs import WCS
m.CT = (np.radians(289.19358), 0.865572, -0.499793)
N = W + "/.cache/noche1"
GRUPOS = ["2017 VV12","2018 CN","2018 MC5","2021 US1","2022 RJ2","2023 KZ2","2023 VV1","2023 XQ16","2024 CJ1"]
SEMILLA = 20270104; N_PISTAS = 200; N_INY = 100; SN_INY = (6, 8, 10, 15, 30)
DIST_MIN = 112.0      # arcsec: el recorte no comparte ni un pixel con el ya mirado
MARGEN = 0.30; P_MIN = 0.01

def fotos(a):
    return sorted([np.load(p) for p in glob.glob(f"{N}/{a.replace(' ','')}_*.npz")], key=lambda z: float(z["ut"]))
def a5(v, w):
    """p de que el reparto entre fotos sea el de una fuente de brillo constante (+-30 %) que viaja con la trayectoria."""
    v, w = np.array(v), np.array(w); F = (v*w).sum()/(w*w).sum(); e = F*w
    for _ in range(10):
        s2 = 1 + (MARGEN*e)**2; F = (v*w/s2).sum()/(w*w/s2).sum(); e = F*w
    return float(chi2.sf(((v-e)**2/(1+(MARGEN*e)**2)).sum(), len(v)-1))
def cabecera(z):
    h0, h1, im = m.foto(str(z["md"]), int(z["k"])); return h1, im, dict(w=WCS(h1), ra=float(z["ra"]), de=float(z["de"]), fw=float(z["fw"]), forma=im.shape)
def prepara(z, js):
    h1, S, f = cabecera(z); w, ra, de = f["w"], f["ra"], f["de"]
    mv = m.topo(js, float(z["ut"]))[3]; L = mv*float(z["ex"]); c = np.cos(np.radians(de))
    X, Y = w.all_world2pix([[ra, de]], 0)[0]; p = w.all_world2pix([[ra+L[0]/3600/c, de+L[1]/3600]], 0)[0]
    fw = float(h1.get("FWHM") or 4.); fw = fw if 2 < fw < 15 else 4.; K = m.nucleo(fw, p[0]-X, p[1]-Y)
    S[~np.isfinite(S)] = np.nanmedian(S); q = nd.median_filter(S[::8, ::8], 15)
    S = S - nd.zoom(q, (S.shape[0]/q.shape[0], S.shape[1]/q.shape[1]), order=1)[:S.shape[0], :S.shape[1]]
    sg = 1.4826*np.median(abs(S-np.median(S))); S = np.clip(S, -6*sg, 200*sg)
    C = fftconvolve(S, K[::-1, ::-1], "same"); C -= np.median(C); f["C"] = (C/(1.4826*np.median(abs(C)))).astype("f4"); return f
def pix(f, dE, dN):
    return f["w"].all_world2pix(np.c_[np.ravel(f["ra"]+np.asarray(dE)/3600/np.cos(np.radians(f["de"]))), np.ravel(f["de"]+np.asarray(dN)/3600)], 0).T
def desplazamientos(F, rg, n):
    O = rg.uniform(-540, 540, (20000, 2)); ok = np.hypot(*O.T) >= DIST_MIN
    for f in F:
        x, y = pix(f, O[:, 0], O[:, 1]); ny, nx = f["forma"]; ok &= (x > 165) & (x < nx-165) & (y > 165) & (y < ny-165)
    return O[ok][:n]
gx, gy = [v.ravel() for v in np.meshgrid([-39, 0, 39], [-39, 0, 39])]
M9 = np.c_[np.ones(9), gx, gy]; GG = np.c_[np.ones(EE.size), EE.ravel(), NN.ravel()]
def recorte(f, dE, dN):
    x, y = pix(f, dE+gx, dN+gy); P = GG @ np.linalg.lstsq(M9, np.c_[x, y], rcond=None)[0]
    return nd.map_coordinates(f["C"], [P[:, 1], P[:, 0]], order=1, cval=np.nan).reshape(EE.shape)
def juzga(Q, w, R, rg):
    sn, sm, i, A = ap.evalua(Q, w, R); r = int(R/.263); yy, xx = np.mgrid[-r:r+1, -r:r+1]
    Mx = nd.maximum_filter(np.nan_to_num(A, nan=-99), footprint=(xx**2+yy**2)*.263**2 <= R*R)
    t, d = rg.uniform(0, 2*np.pi, ap.PISTAS_FALSAS), rg.uniform(R+4, 36-R, ap.PISTAS_FALSAS)
    sup = int((Mx[np.round(150+d*np.sin(t)/.263).astype(int), np.round(150-d*np.cos(t)/.263).astype(int)] >= sn).sum())
    v = [float(np.nan_to_num(q[i])) for q in Q]; e1 = bool(ap.aviso(sn, sm) and sup <= ap.SUPERAN_MAX); p = a5(v, w)
    return dict(sn=sn, sm=sm, sup=sup, v=v, p=p, e1=e1, final=bool(e1 and p >= P_MIN))
def corre(a, clave, n=N_PISTAS, niny=N_INY):
    g = fotos(a); js = m.fichas({a})[a]; F = [prepara(z, js) for z in g]; w = [ap.peso(z["lim"], z["V"]) for z in g]
    R = ap.radio(max(float(z["s95"]) for z in g)); rg = np.random.default_rng([SEMILLA, clave]); wa = np.array(w)
    for j, (dE, dN) in enumerate(desplazamientos(F, rg, n)):
        Q = [ap.normaliza(recorte(f, dE, dN)) for f in F]; r = dict(grupo=a, j=j, dE=float(dE), dN=float(dN), w=[float(u) for u in w], **juzga(Q, w, R, rg), iny={})
        if j < niny:
            for S in SN_INY:
                amp = S*wa/np.sqrt((wa**2).sum())*np.clip(1+.2*rg.standard_normal(len(w)), .2, None)
                r["iny"][str(S)] = juzga([u+am*np.exp(-(EE**2+NN**2)/(2*(1.414*f["fw"]/2.355)**2)) for u, am, f in zip(Q, amp, F)], w, R, rg)
        yield r
