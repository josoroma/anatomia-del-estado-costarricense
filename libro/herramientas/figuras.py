#!/usr/bin/env python3
"""Portada y láminas de «Anatomía del Estado costarricense» en SVG isométrico, con volumen y animación.

El motor de dibujo (escena, cajas, sombras, tema) es el mismo de «Traición Intelectual».
Las láminas de este archivo son propias de este libro.

Uso:  python3 herramientas/figuras.py      (escribe en libro/img/)

Cada lámina es un SVG autónomo: geometría isométrica entintada, tres tonos
por material, sombra arrojada de color y animación CSS en bucle. Sin
dependencias ni scripts, de modo que se anima también dentro de un <img>.
Quien pida menos movimiento al sistema (prefers-reduced-motion) ve la
lámina quieta en su estado base.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "img"
OUT.mkdir(exist_ok=True)

C30, S30 = math.cos(math.radians(30)), 0.5
W, H = 1200, 750
TINTA, ROJO, GRIS, SOMBRA = "var(--tinta)", "var(--rojo)", "var(--gris)", "var(--sombra)"
MONO = "'Geist Mono', ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, monospace"
SANS = "Geist, Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
LUZ = (-0.18, 0.6)  # desplazamiento de la sombra por unidad de altura

# Paleta del tema Luma de shadcn: neutros, primario azul y rojo «destructive».
# Son los equivalentes en hexadecimal de los tokens oklch de la guía de diseño.
CLARO = {
    "papel0": "#FFFFFF", "papel1": "#F5F5F5", "tinta": "#0A0A0A", "rojo": "#E7000B", "gris": "#737373",
    "sombra": "#1447E6", "som-op": ".6", "primario": "#1447E6", "tarjeta": "#FFFFFF", "borde": "#E5E5E5",
    "linea": "#262626", "hueco": "#262626", "vidrio": "#E5E5E5",
    "hueso-t0": "#FFFFFF", "hueso-t1": "#F5F5F5", "hueso-d0": "#EDEDED", "hueso-d1": "#D4D4D4",
    "hueso-i0": "#D4D4D4", "hueso-i1": "#ADADAD", "hueso-pl": "#A1A1A1", "hueso-br": "#FFFFFF",
    "gris-t0": "#D4D4D4", "gris-t1": "#BFBFBF", "gris-d0": "#B0B0B0", "gris-d1": "#969696",
    "gris-i0": "#8F8F8F", "gris-i1": "#737373", "gris-pl": "#6B6B6B", "gris-br": "#EDEDED",
    "tinta-t0": "#5C5C5C", "tinta-t1": "#383838", "tinta-d0": "#303030", "tinta-d1": "#171717",
    "tinta-i0": "#171717", "tinta-i1": "#0A0A0A", "tinta-pl": "#5C5C5C", "tinta-br": "#A1A1A1",
    "rojo-t0": "#FF8A7A", "rojo-t1": "#F2473A", "rojo-d0": "#E7000B", "rojo-d1": "#B8000A",
    "rojo-i0": "#A50009", "rojo-i1": "#780006", "rojo-pl": "#780006", "rojo-br": "#FFC9C2",
    "ac0": "#08080A", "ac1": "#2E2E34", "ac2": "#6A6B75", "ac3": "#3A3A41", "ac4": "#1B1B1F",
    "ac5": "#121215", "ac6": "#2A2A30", "ac7": "#050506", "ac-borde": "#050506", "ac-graba": "#FFFFFF",
    "josoroma-primary": "#bd2458", "josoroma-accent": "#087fa9",
}
OSCURO = {
    "papel0": "#171717", "papel1": "#0A0A0A", "tinta": "#FAFAFA", "rojo": "#FF6467", "gris": "#A1A1A1",
    "sombra": "#155DFC", "som-op": ".55", "primario": "#2B7FFF", "tarjeta": "#171717", "borde": "#2E2E2E",
    "linea": "#E5E5E5", "hueco": "#050505", "vidrio": "#262626",
    "hueso-t0": "#3D3D3D", "hueso-t1": "#2F2F2F", "hueso-d0": "#2B2B2B", "hueso-d1": "#1F1F1F",
    "hueso-i0": "#1E1E1E", "hueso-i1": "#121212", "hueso-pl": "#525252", "hueso-br": "#737373",
    "gris-t0": "#5E5E5E", "gris-t1": "#4D4D4D", "gris-d0": "#474747", "gris-d1": "#363636",
    "gris-i0": "#323232", "gris-i1": "#232323", "gris-pl": "#737373", "gris-br": "#8F8F8F",
    "tinta-t0": "#FFFFFF", "tinta-t1": "#EDEDED", "tinta-d0": "#DBDBDB", "tinta-d1": "#B5B5B5",
    "tinta-i0": "#A8A8A8", "tinta-i1": "#7A7A7A", "tinta-pl": "#8F8F8F", "tinta-br": "#FFFFFF",
    "rojo-t0": "#FFA29A", "rojo-t1": "#FF6467", "rojo-d0": "#F2473A", "rojo-d1": "#C4161C",
    "rojo-i0": "#B01218", "rojo-i1": "#7A0A0F", "rojo-pl": "#7A0A0F", "rojo-br": "#FFD5D0",
    "ac0": "#34353B", "ac1": "#8E9099", "ac2": "#F1F2F6", "ac3": "#B4B7C0", "ac4": "#7B7E88",
    "ac5": "#56585F", "ac6": "#9799A2", "ac7": "#2C2D32", "ac-borde": "#D4D4D8", "ac-graba": "#17171A",
    "josoroma-primary": "#f36b99", "josoroma-accent": "#51c8e7",
}

MAT = {k: dict(top=(f"var(--{k}-t0)", f"var(--{k}-t1)"), der=(f"var(--{k}-d0)", f"var(--{k}-d1)"),
               izq=(f"var(--{k}-i0)", f"var(--{k}-i1)"), pliegue=f"var(--{k}-pl)", brillo=f"var(--{k}-br)")
       for k in ("hueso", "gris", "tinta", "rojo")}


def n(v):
    return f"{v:.1f}"


def pts(ps):
    return " ".join(f"{n(x)},{n(y)}" for x, y in ps)


def variables(d):
    return "".join(f"--{k}:{v};" for k, v in d.items())


def tema(modo="auto"):
    """Bloque de variables de color. «auto» sigue el modo claro u oscuro del sistema."""
    if modo == "light":
        css = f":root{{{variables(CLARO)}}}"
    elif modo == "dark":
        css = f":root{{{variables(OSCURO)}}}"
    else:
        css = f":root{{{variables(CLARO)}}}@media (prefers-color-scheme:dark){{:root{{{variables(OSCURO)}}}}}"
    return f"/*tema*/{css}/*fin-tema*/"


def parada(pos, color):
    return f'<stop offset="{pos}" style="stop-color:{color}"/>'


def defs():
    d = [
        f'<radialGradient id="papel" cx="50%" cy="42%" r="75%">{parada(0, "var(--papel0)")}{parada(1, "var(--papel1)")}</radialGradient>',
        '<filter id="suave" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.2"/></filter>',
        '<filter id="difusa" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9"/></filter>',
    ]
    for k, m in MAT.items():
        d.append(f'<linearGradient id="{k}-top" x1="1" y1="0" x2="0" y2="1">{parada(0, m["top"][0])}{parada(1, m["top"][1])}</linearGradient>')
        for c in ("der", "izq"):
            d.append(f'<linearGradient id="{k}-{c}" x1="0" y1="0" x2="0" y2="1">{parada(0, m[c][0])}{parada(1, m[c][1])}</linearGradient>')
        d.append(f'<linearGradient id="{k}-cil" x1="0" y1="0" x2="1" y2="0">{parada(0, m["izq"][1])}{parada(.34, m["izq"][0])}'
                 f'{parada(.66, m["der"][0])}{parada(.8, m["top"][1])}{parada(1, m["der"][1])}</linearGradient>')
        d.append(f'<radialGradient id="{k}-esf" cx=".64" cy=".3" r=".8">{parada(0, m["top"][0])}{parada(.42, m["der"][0])}'
                 f'{parada(1, m["izq"][1])}</radialGradient>')
    return "".join(d)


CSS = """
.a{animation-timing-function:ease-in-out;animation-iteration-count:infinite;animation-direction:alternate;
animation-duration:var(--t,3.4s);animation-delay:var(--d,0s)}
.flota{animation-name:flota}.sombra{animation-name:sombra}.pulso{animation-name:pulso}.marcha{animation-name:marcha}
@keyframes flota{to{transform:translate(var(--dx,0px),var(--dy,-9px))}}
@keyframes sombra{to{transform:translate(var(--sx,-5px),var(--sy,4px));opacity:var(--so,.42)}}
@keyframes pulso{to{opacity:var(--o,.2)}}
@keyframes marcha{to{stroke-dashoffset:-56}}
.ciclo{animation-direction:normal;animation-timing-function:cubic-bezier(0.32,0.72,0,1)}
@media (prefers-reduced-motion:reduce){.a{animation:none!important}}
"""


class Escena:
    """Proyección isométrica con origen en pantalla (ox, oy)."""

    def __init__(self, ox, oy, semilla=1, k=1.0):
        self.ox, self.oy, self.k = ox, oy, k
        self.r = random.Random(semilla)

    def p(self, x, y, z=0.0):
        return (self.ox + (x - y) * C30 * self.k, self.oy + (x + y) * S30 * self.k - z * self.k)


def pol(ps, fill, extra=""):
    return f'<polygon points="{pts(ps)}" fill="{fill}" {extra}/>'


def trazo(e, ps, cerrado=True, w=2.5, color=TINTA, extra=""):
    """Línea entintada con un pulso leve, como hecha a mano."""
    q = [(x + e.r.uniform(-0.5, 0.5), y + e.r.uniform(-0.5, 0.5)) for x, y in ps]
    seg = q + ([q[0]] if cerrado else [])
    d = f"M{n(seg[0][0])} {n(seg[0][1])}"
    for (x1, y1), (x2, y2) in zip(seg, seg[1:]):
        largo = math.hypot(x2 - x1, y2 - y1) or 1
        o = e.r.uniform(-1, 1) * min(1.5, largo * 0.012)
        cx, cy = (x1 + x2) / 2 - (y2 - y1) / largo * o, (y1 + y2) / 2 + (x2 - x1) / largo * o
        d += f" Q{n(cx)} {n(cy)} {n(x2)} {n(y2)}"
    return (f'<path d="{d}{"Z" if cerrado else ""}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round" {extra}/>')


def rect(x, y, w, d):
    return [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]


def circ(cx, cy, r, m=20):
    return [(cx + r * math.cos(2 * math.pi * i / m), cy + r * math.sin(2 * math.pi * i / m)) for i in range(m)]


def girado(cx, cy, w, d, grados):
    a = math.radians(grados)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + u * ca - v * sa, cy + u * sa + v * ca) for u, v in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]


def caja(e, x, y, z, w, d, h, mat, fino=False):
    m = MAT[mat]
    A, B, C, D = e.p(x, y, z + h), e.p(x + w, y, z + h), e.p(x + w, y + d, z + h), e.p(x, y + d, z + h)
    B0, C0, D0 = e.p(x + w, y, z), e.p(x + w, y + d, z), e.p(x, y + d, z)
    s = pol([A, B, C, D], f"url(#{mat}-top)") + pol([B, C, C0, B0], f"url(#{mat}-der)") + pol([D, C, C0, D0], f"url(#{mat}-izq)")
    s += trazo(e, [C, C0], False, 1.0, m["pliegue"])
    s += trazo(e, [D, C, B], False, 1.1 if fino else 1.3, m["brillo"])
    return s + trazo(e, [A, B, B0, C0, D0, D], w=1.7 if fino else 2.5)


def prisma(e, poly, z, h, mat, fino=False):
    """Polígono cualquiera del plano del suelo, levantado h."""
    area = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))
    if area < 0:
        poly = poly[::-1]
    caras = []
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        nx, ny = y2 - y1, -(x2 - x1)
        if nx + ny <= 1e-6:
            continue
        caras.append(((x1 + x2 + y1 + y2) / 2, (x1, y1), (x2, y2), "der" if nx >= ny else "izq"))
    caras.sort(key=lambda c: c[0])
    s = ""
    for _, p1, p2, tono in caras:
        q = [e.p(*p1, z + h), e.p(*p2, z + h), e.p(*p2, z), e.p(*p1, z)]
        s += pol(q, f"url(#{mat}-{tono})") + trazo(e, [q[1], q[2], q[3], q[0]], False, 1.2 if fino else 1.7)
    top = [e.p(px, py, z + h) for px, py in poly]
    return s + pol(top, f"url(#{mat}-top)") + trazo(e, top, w=1.6 if fino else 2.4)


def cilindro(e, cx, cy, z, r, h, mat, fino=False):
    bx, by = e.p(cx, cy, z)
    _, ty = e.p(cx, cy, z + h)
    rx, ry = r * C30 * math.sqrt(2) * e.k, r * S30 * math.sqrt(2) * e.k
    w = 1.6 if fino else 2.4
    lado = f"M{n(bx - rx)} {n(ty)} L{n(bx - rx)} {n(by)} A{n(rx)} {n(ry)} 0 0 0 {n(bx + rx)} {n(by)} L{n(bx + rx)} {n(ty)}"
    s = f'<path d="{lado} Z" fill="url(#{mat}-cil)"/>'
    s += f'<ellipse cx="{n(bx)}" cy="{n(ty)}" rx="{n(rx)}" ry="{n(ry)}" fill="url(#{mat}-top)"/>'
    s += f'<path d="{lado}" fill="none" stroke="{TINTA}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
    return s + f'<ellipse cx="{n(bx)}" cy="{n(ty)}" rx="{n(rx)}" ry="{n(ry)}" fill="none" stroke="{TINTA}" stroke-width="{w}"/>'


def esfera(e, cx, cy, z, r, mat, fino=False):
    """z es la altura del centro."""
    x, y = e.p(cx, cy, z)
    R = r * e.k
    s = f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(R)}" fill="url(#{mat}-esf)"/>'
    s += (f'<ellipse cx="{n(x + R * 0.34)}" cy="{n(y - R * 0.44)}" rx="{n(R * 0.2)}" ry="{n(R * 0.11)}" fill="#FFFFFF" '
          f'opacity="{0.75 if mat != "tinta" else 0.45}" transform="rotate(38 {n(x + R * 0.34)} {n(y - R * 0.44)})"/>')
    return s + f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(R)}" fill="none" stroke="{TINTA}" stroke-width="{1.6 if fino else 2.4}"/>'


def piramide(e, cx, cy, z, a, h, mat):
    m, u = MAT[mat], a / 2
    D0, C0, B0, Ap = e.p(cx - u, cy + u, z), e.p(cx + u, cy + u, z), e.p(cx + u, cy - u, z), e.p(cx, cy, z + h)
    s = pol([D0, C0, Ap], f"url(#{mat}-izq)") + pol([B0, C0, Ap], f"url(#{mat}-der)")
    return s + trazo(e, [C0, Ap], False, 1.1, m["brillo"]) + trazo(e, [D0, C0, B0, Ap])


def casco(ps):
    ps = sorted(set((round(x, 1), round(y, 1)) for x, y in ps))
    if len(ps) < 3:
        return ps

    def cruz(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    inf, sup = [], []
    for p in ps:
        while len(inf) >= 2 and cruz(inf[-2], inf[-1], p) <= 0:
            inf.pop()
        inf.append(p)
    for p in reversed(ps):
        while len(sup) >= 2 and cruz(sup[-2], sup[-1], p) <= 0:
            sup.pop()
        sup.append(p)
    return inf[:-1] + sup[:-1]


def sombra(e, poly, z, h, zp=0.0, op=0.78, clase="", **v):
    """Sombra de un prisma (base poly, de z a z+h) sobre el plano zp."""
    q = []
    for dz in (max(z - zp, 0), z + h - zp):
        q += [e.p(x + LUZ[0] * dz, y + LUZ[1] * dz, zp) for x, y in poly]
    st = ";".join(f"--{k}:{val}" for k, val in v.items())
    return f'<polygon points="{pts(casco(q))}" opacity="{op}"' + (f' class="a {clase}"' if clase else "") + (f' style="{st}"' if st else "") + "/>"


_RECORTES = [0]


def sombras(items, filtro="suave", recorte=None):
    g = f'<g filter="url(#{filtro})" fill="{SOMBRA}" style="opacity:var(--som-op)">{"".join(items)}</g>'
    if recorte is None:
        return g
    _RECORTES[0] += 1
    cid = f"rec{_RECORTES[0]}"
    return f'<clipPath id="{cid}"><polygon points="{pts(recorte)}"/></clipPath><g clip-path="url(#{cid})">{g}</g>'


def cara_top(e, x, y, w, d, z):
    return [e.p(x, y, z), e.p(x + w, y, z), e.p(x + w, y + d, z), e.p(x, y + d, z)]


def anim(svg, clase, **v):
    st = ";".join(f"--{k}:{val}" for k, val in v.items())
    return f'<g class="a {clase}"' + (f' style="{st}"' if st else "") + f">{svg}</g>"


def texto(x, y, s, size=20, color=TINTA, peso=500, ancla="start", fuente=MONO, extra=""):
    return (f'<text x="{n(x)}" y="{n(y)}" font-family="{fuente}" font-size="{size}" font-weight="{peso}" '
            f'fill="{color}" text-anchor="{ancla}" {extra}>{s}</text>')


def texto_plano(e, x, y, z, s, size, color, cara="top", peso=700, ancla="middle"):
    px, py = e.p(x, y, z)
    m = {"top": (C30, S30, -C30, S30), "izq": (C30, S30, 0, 1), "der": (C30, -S30, 0, 1)}[cara]
    return (f'<text transform="matrix({m[0]:.3f} {m[1]:.3f} {m[2]:.3f} {m[3]:.3f} {n(px)} {n(py)})" font-family="{MONO}" '
            f'font-size="{size}" font-weight="{peso}" fill="{color}" text-anchor="{ancla}">{s}</text>')


def pastilla(x, y, s, size=19, color=TINTA, ancla="middle", relleno="var(--tarjeta)"):
    w, h = len(s) * size * 0.602 + 28, size + 17
    x0 = {"middle": x - w / 2, "start": x, "end": x - w}[ancla]
    return (f'<rect x="{n(x0)}" y="{n(y - h / 2)}" width="{n(w)}" height="{n(h)}" rx="{n(h / 2)}" fill="{relleno}" '
            f'stroke="{color}" stroke-width="1.6"/>' + texto(x0 + w / 2, y + size * 0.345, s, size, color, 500, "middle"))


def guia(x1, y1, x2, y2, color=GRIS):
    return (f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{color}" stroke-width="1.5" '
            f'stroke-dasharray="1 5" stroke-linecap="round"/>')


def flecha(x1, y, x2, color=TINTA):
    return (f'<line x1="{n(x1)}" y1="{n(y)}" x2="{n(x2 - 8)}" y2="{n(y)}" stroke="{color}" stroke-width="1.6" stroke-dasharray="1 5" '
            f'stroke-linecap="round"/><path d="M{n(x2 - 14)} {n(y - 8)} L{n(x2)} {n(y)} L{n(x2 - 14)} {n(y + 8)}" fill="none" '
            f'stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')



JOSOROMA_CUERPO = [
    "M26.8 5.8C26.8 5.3 26.4 5.1 25.9 5.3C22.3 6.5 20.8 9.1 20.8 12.8V21.2C20.8 26.3 17.8 29.1 12.8 29.1H9.1C6.2 29.1 4.3 31.0 4.1 33.7C4.1 34.0 4.3 34.2 4.7 34.2H12.9C21.6 34.2 26.8 29.2 26.8 21.1Z",
    "M40.4 12.5C33.9 12.5 29.3 17.2 29.3 23.5C29.3 29.8 33.9 34.5 40.4 34.5C46.9 34.5 51.5 29.8 51.5 23.5C51.5 17.2 46.9 12.5 40.4 12.5ZM40.4 18.0C43.6 18.0 45.9 20.3 45.9 23.5C45.9 26.7 43.6 29.0 40.4 29.0C37.2 29.0 34.9 26.7 34.9 23.5C34.9 20.3 37.2 18.0 40.4 18.0Z",
    "M68.0 14.4C65.8 13.1 63.6 12.5 61.0 12.5C55.9 12.5 52.4 15.2 52.4 19.3C52.4 23.2 55.3 24.7 59.4 25.7L61.4 26.2C63.1 26.6 63.8 27.1 63.8 27.9C63.8 28.9 62.8 29.5 61.1 29.5C58.5 29.5 56.0 28.5 53.8 26.9C53.5 26.7 53.2 26.8 53.0 27.1L51.1 30.4C50.9 30.7 51.0 31.0 51.3 31.2C54.0 33.4 57.5 34.5 61.0 34.5C66.3 34.5 69.7 31.8 69.7 27.5C69.7 23.7 67.0 22.1 62.8 21.1L60.6 20.6C58.9 20.2 58.2 19.7 58.2 18.9C58.2 18.0 59.2 17.5 60.8 17.5C62.7 17.5 64.4 18.0 66.2 19.0C66.5 19.2 66.8 19.1 67.0 18.8L68.2 15.1C68.4 14.8 68.3 14.6 68.0 14.4Z",
    "M81.8 12.5C75.3 12.5 70.7 17.2 70.7 23.5C70.7 29.8 75.3 34.5 81.8 34.5C88.3 34.5 92.9 29.8 92.9 23.5C92.9 17.2 88.3 12.5 81.8 12.5ZM81.8 18.0C85.0 18.0 87.3 20.3 87.3 23.5C87.3 26.7 85.0 29.0 81.8 29.0C78.6 29.0 76.3 26.7 76.3 23.5C76.3 20.3 78.6 18.0 81.8 18.0Z",
    "M100.2 33.4V23.5C100.2 20.3 102.1 18.4 105.4 18.4H107.4C107.7 18.4 107.9 18.2 107.9 17.9V13.4C107.9 13.1 107.7 12.9 107.4 12.9H105.1C98.5 12.9 94.5 16.9 94.5 23.4V33.4C94.5 33.8 94.7 34.0 95.1 34.0H99.6C100.0 34.0 100.2 33.8 100.2 33.4Z",
    "M119.4 12.5C112.9 12.5 108.3 17.2 108.3 23.5C108.3 29.8 112.9 34.5 119.4 34.5C125.9 34.5 130.5 29.8 130.5 23.5C130.5 17.2 125.9 12.5 119.4 12.5ZM119.4 18.0C122.6 18.0 124.9 20.3 124.9 23.5C124.9 26.7 122.6 29.0 119.4 29.0C116.2 29.0 113.9 26.7 113.9 23.5C113.9 20.3 116.2 18.0 119.4 18.0Z",
    "M133.0 33.4V22.9C133.0 16.7 137.0 12.5 142.8 12.5C146.1 12.5 148.6 13.8 150.4 15.9C152.2 13.8 154.7 12.5 158.0 12.5C163.8 12.5 167.8 16.7 167.8 22.9V33.4C167.8 33.8 167.6 34.0 167.2 34.0H162.7C162.3 34.0 162.1 33.8 162.1 33.4V23.0C162.1 19.8 160.6 18.0 158.0 18.0C155.4 18.0 153.3 19.8 153.3 23.0V33.4C153.3 33.8 153.1 34.0 152.7 34.0H148.2C147.8 34.0 147.6 33.8 147.6 33.4V23.0C147.6 19.8 145.4 18.0 142.8 18.0C140.2 18.0 138.7 19.8 138.7 23.0V33.4C138.7 33.8 138.5 34.0 138.1 34.0H133.6C133.2 34.0 133.0 33.8 133.0 33.4Z",
]
JOSOROMA_ACENTO = "M183.6 11.7C176.8 11.7 171.9 16.5 171.9 23.1C171.9 29.6 176.8 34.0 183.6 34.0H194.6C195.0 34.0 195.2 33.8 195.2 33.4V23.1C195.2 16.5 190.3 11.7 183.6 11.7ZM183.6 17.3C187.1 17.3 189.5 19.7 189.5 23.1V28.5H183.6C180.1 28.5 177.6 26.3 177.6 23.1C177.6 19.7 180.1 17.3 183.6 17.3Z"


def logo_josoroma(x, y, escala):
    """Logotipo Josoroma (edición 2026), en un sistema de 200 x 40 unidades."""
    cuerpo = "".join(f'<path d="{d}"/>' for d in JOSOROMA_CUERPO)
    return (f'<g transform="translate({x} {y}) scale({escala})" fill-rule="evenodd">'
            f'<g fill="var(--josoroma-primary,#c92b60)">{cuerpo}</g>'
            f'<path fill="var(--josoroma-accent,#087fa9)" d="{JOSOROMA_ACENTO}"/></g>')




def lamina(nombre, numero, pie, cuerpo, css=""):
    doc = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{pie}">
<defs>{defs()}</defs>
<style>{tema("auto")}{CSS}{css}</style>
<rect width="{W}" height="{H}" fill="url(#papel)"/>
{cuerpo}
<line x1="80" y1="652" x2="1120" y2="652" stroke="var(--borde)" stroke-width="1.5"/>
{texto(80, 698, f"fig. {numero:02d}", 17, "var(--primario)", 600, extra='letter-spacing="1.5"')}
{texto(190, 698, pie, 21)}
</svg>
"""
    (OUT / nombre).write_text(doc, encoding="utf-8")


def bloque(ox, oy, lado, alto, mat, semilla=1, k=1.0):
    """Una caja centrada en (ox, oy) de la pantalla, con su propia escena."""
    e = Escena(ox, oy, semilla, k)
    u = lado / 2
    return e, caja(e, -u, -u, 0, lado, lado, alto, mat)


def sombra_bloque(ox, oy, lado, alto, k=1.0):
    e = Escena(ox, oy, 1, k)
    u = lado / 2
    return sombra(e, rect(-u, -u, lado, lado), 0, alto)


def cubito(e, x, y, z, s, mat):
    """Cubo mínimo, sin trazo: tres caras planas. Para rejillas de muchos elementos."""
    A, B, C, D = e.p(x, y, z + s), e.p(x + s, y, z + s), e.p(x + s, y + s, z + s), e.p(x, y + s, z + s)
    B0, C0, D0 = e.p(x + s, y, z), e.p(x + s, y + s, z), e.p(x, y + s, z)
    return (pol([A, B, C, D], f"var(--{mat}-t1)") + pol([B, C, C0, B0], f"var(--{mat}-d1)")
            + pol([D, C, C0, D0], f"var(--{mat}-i1)"))


CSS_CORRE = (".corre{animation-name:marcha;animation-direction:normal;animation-timing-function:linear;"
             "animation-duration:1.5s}")


def conducto(x1, y1, x2, y2, color=GRIS, grosor=3):
    xm = (x1 + x2) / 2
    return (f'<path class="a corre" d="M{n(x1)} {n(y1)} C{n(xm)} {n(y1)} {n(xm)} {n(y2)} {n(x2)} {n(y2)}" fill="none" '
            f'stroke="{color}" stroke-width="{grosor}" stroke-dasharray="10 18" stroke-linecap="round"/>')


# ------------------------------------------------------------------ láminas
def fig01():
    """De dónde sale el dinero: tres fuentes hacia una sola caja."""
    c = []
    fuentes = [(360, 200, "impuestos", "hueso"), (360, 370, "cargas de planilla", "hueso"), (360, 540, "deuda", "rojo")]
    c.append(sombras([sombra_bloque(x, y, 84, 56) for x, y, _, _ in fuentes] + [sombra_bloque(900, 430, 170, 150)]))
    for x, y, _, mat in fuentes:
        c.append(conducto(x + 80, y - 28, 752, 345, ROJO if mat == "rojo" else GRIS))
    for i, (x, y, nombre, mat) in enumerate(fuentes):
        _, b = bloque(x, y, 84, 56, mat, i + 2)
        c.append(b)
        c.append(pastilla(270, y - 28, nombre, 17, ROJO if mat == "rojo" else TINTA, "end"))
    _, b = bloque(900, 430, 170, 150, "tinta", 7)
    c.append(anim(b, "flota", dy="-5px", t="4s"))
    c.append(pastilla(900, 556, "presupuesto 2027", 18))
    c.append(texto(900, 600, "₡12,4 billones", 19, GRIS, 500, "middle"))
    c.append(texto(600, 150, "62 % ingresos", 22, TINTA, 600, "middle"))
    c.append(texto(600, 590, "38 % deuda", 22, ROJO, 600, "middle"))
    lamina("fig-01-fuentes.svg", 1, "tres entradas, una sola caja", "".join(c), CSS_CORRE)


def torre(nombre, numero, pie, segmentos, encabezado):
    """Columna de segmentos proporcionales. segmentos: (porcentaje, etiqueta, material, flota)."""
    e = Escena(400, 440, numero)
    lado, escala = 170, 2.6
    total = sum(s[0] for s in segmentos) * escala
    c = [sombras([sombra(e, rect(0, 0, lado, lado), 0, total)])]
    z, rotulos = 0, []
    for pct, etiqueta, mat, flota in segmentos:
        h = pct * escala
        b = caja(e, 0, 0, z, lado, lado, h, mat)
        c.append(anim(b, "flota", dy="-8px", t="3.2s") if flota else b)
        px, py = e.p(lado, 0, z + h / 2)
        rotulos.append([px, py, py, pct, etiqueta, mat])
        z += h
    for i in range(1, len(rotulos)):  # separa los rótulos que quedarían encimados
        rotulos[i][2] = min(rotulos[i][2], rotulos[i - 1][2] - 34)
    for px, py, ly, pct, etiqueta, mat in rotulos:
        color = ROJO if mat == "rojo" else TINTA
        c.append(f'<path d="M{n(px + 10)} {n(py)} L{n(px + 50)} {n(py)} L{n(600)} {n(ly)} L{n(640)} {n(ly)}" fill="none" stroke="{color}" '
                 f'stroke-width="1.5" stroke-dasharray="1 5" stroke-linecap="round"/>')
        c.append(texto(654, ly + 8, f"{str(pct).replace('.', ',')} %", 24, color, 700))
        c.append(texto(772, ly + 8, etiqueta, 20, color if mat == "rojo" else GRIS))
    c.append(texto(654, 110, encabezado, 19, GRIS, 500))
    lamina(nombre, numero, pie, "".join(c))


def fig02():
    torre("fig-02-presupuesto.svg", 2, "el presupuesto llega casi decidido",
          [(40, "servicio de la deuda", "tinta", False), (28.2, "transferencias", "gris", False),
           (24.7, "remuneraciones", "hueso", False), (7.1, "todo lo demás", "rojo", True)],
          "proyecto de presupuesto 2027")


def barras(nombre, numero, pie, datos, escala, leyenda, base=None, unidad="", paso=57):
    """Barras isométricas. datos: (etiqueta, valor, material). Con base, cada barra lleva un bloque base debajo."""
    e = Escena(150, 500, numero)
    lado = 46
    c, som, cuerpos = [], [], []
    for i, (etq, val, mat) in enumerate(datos):
        x, y = i * paso, -i * paso
        hb = base * escala if base else 0
        h = val * escala
        som.append(sombra(e, rect(x, y, lado, lado), 0, hb + h))
        if base:
            cuerpos.append(caja(e, x, y, 0, lado, lado, hb, "hueso"))
        barra = caja(e, x, y, hb, lado, lado, h, mat)
        cuerpos.append(anim(barra, "flota", dy="-5px", d=f"-{i * .35:.2f}s", t="3.6s") if base else barra)
        px, py = e.p(x + lado / 2, y + lado / 2, 0)
        tx, ty = e.p(x + lado / 2, y + lado / 2, hb + h)
        color = ROJO if mat == "rojo" else TINTA
        c.append(texto(px, ty - 34, f"{val:g}".replace(".", ",") + unidad, 19, color, 700, "middle"))
        c.append(texto(px, py + 70, etq, 17, TINTA, 500, "middle", extra='stroke="var(--papel0)" stroke-width="6" paint-order="stroke" stroke-linejoin="round"'))
    c = [sombras(som)] + cuerpos + c
    for j, (mat, s) in enumerate(leyenda):
        c.append(f'<rect x="{80 + j * 400}" y="88" width="22" height="22" rx="4" fill="var(--{mat}-d0)" stroke="{TINTA}" stroke-width="1.6"/>')
        c.append(texto(112 + j * 400, 106, s, 18, GRIS))
    lamina(nombre, numero, pie, "".join(c))


def fig03():
    """La rejilla de los 260 incentivos: 7 con evaluación."""
    e = Escena(533, 138, 3)
    cols, filas, paso, s = 20, 13, 22, 15
    marcados = {(2, 3), (5, 9), (8, 1), (11, 6), (14, 11), (16, 4), (18, 8)}
    celdas = sorted(((x, y) for x in range(cols) for y in range(filas)), key=lambda p: (p[0] + p[1], p[0]))
    c = []
    for x, y in celdas:
        if (x, y) in marcados:
            c.append(anim(cubito(e, x * paso, y * paso, 0, s, "rojo"), "flota", dy="-16px", d=f"-{(x % 5) * .4:.1f}s", t="2.6s"))
        else:
            c.append(cubito(e, x * paso, y * paso, 0, s, "gris" if (x * 7 + y * 3) % 4 else "hueso"))
    c.append(texto(80, 110, "260", 76, TINTA, 700, fuente=SANS))
    c.append(texto(84, 142, "incentivos salariales", 19, GRIS))
    c.append(texto(84, 168, "189 instituciones · 2018", 16, GRIS))
    c.append(pastilla(1120, 110, "7 dependen de una evaluación", 17, ROJO, "end"))
    c.append(pastilla(1120, 156, "253 se pagan sin evaluar", 17, TINTA, "end"))
    lamina("fig-03-rejilla.svg", 3, "cada cubo es un incentivo distinto", "".join(c))


def fig04():
    """Árbol de partidas: dónde se registra cada colón de la planilla."""
    c = []

    def caja_plana(x, y, w, cod, nom, viva=False):
        color = ROJO if viva else TINTA
        return (f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="12" fill="var(--tarjeta)" stroke="{color}" stroke-width="{2.4 if viva else 1.6}"/>'
                + texto(x + 16, y + 25, cod, 16, color, 700) + texto(x + 16, y + 46, nom, 15, GRIS))

    c.append(caja_plana(470, 70, 260, "0", "remuneraciones", False))
    grupos = [("0.01", "básicas"), ("0.02", "eventuales"), ("0.03", "incentivos"), ("0.04", "seg. social"),
              ("0.05", "pensiones"), ("0.99", "diversas")]
    for i, (cod, nom) in enumerate(grupos):
        x = 80 + i * 176
        viva = cod == "0.03"
        c.append(f'<path {"class=\"a pulso\" style=\"--o:.25;--t:1.4s\"" if viva else ""} d="M600 128 C600 170 {x + 80} 160 {x + 80} 200" fill="none" '
                 f'stroke="{ROJO if viva else GRIS}" stroke-width="{2.6 if viva else 1.5}" stroke-linecap="round"/>')
        c.append(caja_plana(x, 200, 160, cod, nom, viva))
    hojas = [("0.03.01", "años servidos"), ("0.03.02", "restricción"), ("0.03.03", "decimotercer mes"),
             ("0.03.04", "salario escolar"), ("0.03.99", "otros incentivos")]
    for i, (cod, nom) in enumerate(hojas):
        x = 80 + i * 211
        c.append(f'<path class="a pulso" style="--o:.25;--t:1.4s;--d:-{i * .2:.1f}s" d="M512 258 C512 320 {x + 96} 300 {x + 96} 360" fill="none" '
                 f'stroke="{ROJO}" stroke-width="2" stroke-linecap="round"/>')
        c.append(caja_plana(x, 360, 192, cod, nom, True))
    notas = ["anualidades, quinquenios", "prohibición, dedicación", "aguinaldo", "pago de enero", "zonaje, riesgo, carrera…"]
    for i, s in enumerate(notas):
        c.append(texto(80 + i * 211 + 96, 452, s, 14, GRIS, 500, "middle"))
    c.append(texto(600, 540, "en 0.03.99 caben los incentivos que cada institución creó para sí", 19, TINTA, 500, "middle"))
    lamina("fig-04-partidas.svg", 4, "la partida 0.03 del clasificador del gasto", "".join(c))


def fig05():
    barras("fig-05-pluses.svg", 5, "colones de incentivos por cada 100 de salario base",
           [("ICT", 205, "rojo"), ("UCR", 202, "rojo"), ("Recope", 201, "rojo"), ("Conare", 200, "rojo"),
            ("Defensoría", 190, "rojo"), ("Asamblea", 158, "rojo"), ("P. Judicial", 152, "rojo"), ("promedio", 101, "gris")],
           0.9, [("hueso", "salario base = 100"), ("rojo", "incentivos, primer semestre de 2021")], base=100, paso=60)


def fig06():
    barras("fig-06-pensiones.svg", 6, "pensión máxima por régimen, en millones de colones",
           [("tope IVM", 1.7, "hueso"), ("P. Judicial", 10.7, "tinta"), ("Hacienda", 13.9, "tinta"), ("Magisterio", 15.0, "rojo")],
           21, [("hueso", "régimen general"), ("tinta", "regímenes alternos")], paso=118)


def fig07():
    """Capas de pensión: dos para el empleo privado, tres en cinco instituciones."""
    c = []
    pilas = [(330, ["hueso", "gris"], "empleo privado"), (840, ["hueso", "gris", "rojo"], "BN · BCR · ICE · ICT · CCSS")]
    nombres = {"hueso": "IVM", "gris": "ROP", "rojo": "tercera pensión"}
    lado, alto = 190, 46
    c.append(sombras([sombra(Escena(x, 500, 1), rect(-lado / 2, -lado / 2, lado, lado), 0, alto * len(m)) for x, m, _ in pilas]))
    for x, mats, titulo in pilas:
        e = Escena(x, 500, x)
        for i, mat in enumerate(mats):
            b = caja(e, -lado / 2, -lado / 2, i * (alto + 6), lado, lado, alto, mat)
            c.append(anim(b, "flota", dy="-14px", t="2.8s") if mat == "rojo" else b)
            px, py = e.p(lado / 2, -lado / 2, i * (alto + 6) + alto / 2)
            c.append(texto(px + 18, py + 6, nombres[mat], 18, ROJO if mat == "rojo" else TINTA, 600))
        c.append(pastilla(x, 610, titulo, 17))
    c.append(texto(840, 150, "aporte patronal: 3 % a 10 % del salario", 18, ROJO, 500, "middle"))
    c.append(texto(840, 176, "con cargo al presupuesto de la institución", 16, GRIS, 500, "middle"))
    lamina("fig-07-capas.svg", 7, "la tercera pensión", "".join(c))


def fig08():
    torre("fig-08-gasolina.svg", 8, "qué se paga en un litro de gasolina súper",
          [(49, "costo internacional", "hueso", False), (36, "impuesto único", "rojo", False),
           (10.6, "resto del precio", "gris", False), (4.4, "margen de Recope", "tinta", True)],
          "₡764 por litro · octubre de 2026")


# ------------------------------------------------------------------ portada y marca
def edificio(e):
    """El motivo del libro: una torre de bloques sobre una losa; el bloque rojo flota arriba."""
    s = sombras([sombra(e, rect(-150, -150, 300, 300), 0, 26), sombra(e, rect(-105, -105, 210, 210), 26, 300)], "difusa")
    s += caja(e, -150, -150, 0, 300, 300, 26, "hueso")
    s += caja(e, -105, -105, 26, 210, 210, 130, "tinta")
    s += caja(e, -75, -75, 156, 150, 150, 96, "gris")
    s += anim(caja(e, -45, -45, 262, 90, 90, 64, "rojo"), "flota", dy="-16px", t="3.4s")
    return s


def portada():
    def doc(modo):
        e = Escena(600, 1150, 11, 1.4)
        return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1800" width="1200" height="1800" role="img" aria-label="Portada de Anatomía del Estado costarricense: una torre de bloques apilados sobre una losa; el bloque superior, rojo, flota. Por Josoroma.">
<defs>{defs()}</defs>
<style>{tema(modo)}{CSS}</style>
<rect width="1200" height="1800" fill="url(#papel)"/>
{texto(90, 150, "ANATOMÍA", 30, "var(--primario)", 700, extra='letter-spacing="8"')}
<text x="90" y="290" font-family="{SANS}" font-size="118" font-weight="700" fill="{TINTA}" letter-spacing="-4">Anatomía</text>
<text x="90" y="408" font-family="{SANS}" font-size="118" font-weight="700" fill="{TINTA}" letter-spacing="-4">del Estado</text>
<text x="90" y="526" font-family="{SANS}" font-size="118" font-weight="700" fill="{ROJO}" letter-spacing="-4">costarricense</text>
{edificio(e)}
<text x="90" y="1520" font-family="{SANS}" font-size="40" font-weight="500" fill="{GRIS}">Cómo se financia, por qué crece</text>
<text x="90" y="1572" font-family="{SANS}" font-size="40" font-weight="500" fill="{GRIS}">y quién recibe qué</text>
<line x1="90" y1="1650" x2="1110" y2="1650" stroke="var(--borde)" stroke-width="3"/>
{logo_josoroma(90, 1690, 1.6)}
<text x="1110" y="1744" font-family="{MONO}" font-size="22" font-weight="700" fill="var(--primario)" text-anchor="end" letter-spacing="1">2026</text>
</svg>
'''
    for modo, nombre in (("auto", "portada.svg"), ("light", "portada-light.svg"), ("dark", "portada-dark.svg")):
        (OUT / nombre).write_text(doc(modo), encoding="utf-8")


def logo():
    def doc(modo):
        e = Escena(256, 372, 5, 0.72)
        cuerpo = (caja(e, -150, -150, 0, 300, 300, 26, "hueso") + caja(e, -105, -105, 26, 210, 210, 130, "tinta")
                  + caja(e, -75, -75, 156, 150, 150, 96, "gris") + caja(e, -45, -45, 268, 90, 90, 64, "rojo"))
        return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-label="Anatomía del Estado costarricense">
<defs>{defs()}<clipPath id="m-marco"><rect x="16" y="16" width="480" height="480" rx="112"/></clipPath></defs>
<style>{tema(modo)}</style>
<rect x="16" y="16" width="480" height="480" rx="112" fill="url(#papel)"/>
<g clip-path="url(#m-marco)">{cuerpo}</g>
<rect x="16" y="16" width="480" height="480" rx="112" fill="none" stroke="var(--borde)" stroke-width="4"/>
</svg>
'''
    for modo, nombre in (("auto", "logo.svg"), ("light", "logo-light.svg"), ("dark", "logo-dark.svg")):
        (OUT / nombre).write_text(doc(modo), encoding="utf-8")


def josoroma():
    """Logotipo Josoroma en archivo propio, con variante clara, oscura y automática."""
    colores = {"light": (CLARO["josoroma-primary"], CLARO["josoroma-accent"]), "dark": (OSCURO["josoroma-primary"], OSCURO["josoroma-accent"])}

    def doc(modo):
        if modo == "auto":
            css = (f":root{{--josoroma-primary:{colores['light'][0]};--josoroma-accent:{colores['light'][1]}}}"
                   f"@media (prefers-color-scheme:dark){{:root{{--josoroma-primary:{colores['dark'][0]};--josoroma-accent:{colores['dark'][1]}}}}}")
        else:
            css = f":root{{--josoroma-primary:{colores[modo][0]};--josoroma-accent:{colores[modo][1]}}}"
        return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="200" viewBox="0 0 1000 200" class="josoroma-logo author-wordmark" role="img" aria-labelledby="author-logo-title author-logo-desc">
<title id="author-logo-title">Josoroma</title>
<desc id="author-logo-desc">Logotipo Josoroma, edición 2026. Letras redondeadas, una J ascendente y una a final distintiva. Fondo transparente.</desc>
<style>{css}</style>
{logo_josoroma(0, 0, 5)}
</svg>
'''
    for modo, nombre in (("auto", "josoroma.svg"), ("light", "josoroma-light.svg"), ("dark", "josoroma-dark.svg")):
        (OUT / nombre).write_text(doc(modo), encoding="utf-8")


# ── láminas de datos (partes sexta a octava) ────────────────────────────────

HALO = 'stroke="var(--papel0)" stroke-width="6" paint-order="stroke" stroke-linejoin="round"'


def fig09():
    """Años entre el inicio de cada caso y su cierre (o diciembre de 2026 si sigue abierto)."""
    datos = [("Reaseguros", 25, "tinta"), ("Crucitas", 15, "tinta"), ("Trocha", 14, "rojo"), ("Alcatel", 12, "tinta"),
             ("Soresco", 10, "tinta"), ("Cemento", 9, "rojo"), ("Fischel", 7, "gris"), ("Anglo", 7, "gris"),
             ("Cochinilla", 5, "rojo")]
    barras("fig-09-duracion.svg", 9, "años de proceso en nueve casos", datos, 9.5,
           [("gris", "terminó en condena"), ("tinta", "absolutoria o cierre sin condena"), ("rojo", "sin sentencia a 2026")],
           paso=60)


def linea(nombre, numero, pie, puntos, ymin, ymax, pasos, titulo, sub, marca=None, sufijo="", t0=None, t1=None, rojo_desde=None):
    """Gráfico de línea plano. puntos: (x, valor, etiqueta_x)."""
    x0, x1, y0, y1 = 130, 1090, 560, 170
    t0 = puntos[0][0] if t0 is None else t0
    t1 = puntos[-1][0] if t1 is None else t1
    fx = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    fy = lambda v: y0 - (v - ymin) / (ymax - ymin) * (y0 - y1)
    c = [texto(80, 84, titulo, 30, TINTA, 700, fuente=SANS), texto(80, 116, sub, 17, GRIS)]
    for v in pasos:
        c.append(f'<line x1="{x0}" y1="{n(fy(v))}" x2="{x1}" y2="{n(fy(v))}" stroke="var(--borde)" stroke-width="1.2"/>')
        c.append(texto(x0 - 14, fy(v) + 6, f"{v:g}".replace(".", ",") + sufijo, 15, GRIS, 500, "end"))
    if marca:
        v, s = marca
        c.append(f'<line class="a marcha" style="--t:2.4s;animation-direction:normal;animation-timing-function:linear" x1="{x0}" y1="{n(fy(v))}" x2="{x1}" y2="{n(fy(v))}" stroke="{ROJO}" stroke-width="2" stroke-dasharray="8 6"/>')
        c.append(texto(x0 + 12, fy(v) - 10, s, 15, ROJO, 600, "start", extra=HALO))
    ps = [(fx(q[0]), fy(q[1])) for q in puntos]
    largo = sum(((ps[i + 1][0] - ps[i][0]) ** 2 + (ps[i + 1][1] - ps[i][1]) ** 2) ** .5 for i in range(len(ps) - 1))
    area = f"M{n(ps[0][0])} {y0} " + " ".join(f"L{n(x)} {n(y)}" for x, y in ps) + f" L{n(ps[-1][0])} {y0} Z"
    c.append(f'<path d="{area}" fill="{TINTA}" opacity=".07"/>')
    c.append(f'<polyline class="traza" points="{pts(ps)}" fill="none" stroke="{TINTA}" stroke-width="3.4" '
             f'stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{n(largo)}" stroke-dashoffset="{n(largo)}"/>')
    for i, ((x, y), (t, v, etq)) in enumerate(zip(ps, [q[:3] for q in puntos])):
        vivo = rojo_desde is not None and i >= rojo_desde
        color = ROJO if vivo else TINTA
        punto = f'<circle cx="{n(x)}" cy="{n(y)}" r="6.5" fill="var(--papel0)" stroke="{color}" stroke-width="3"/>'
        c.append(anim(punto, "pulso", o=".35", t="1.6s", d=f"-{i * .2:.1f}s") if vivo else punto)
        pos = puntos[i][3] if len(puntos[i]) > 3 else ("a" if (i % 2 == 0 or len(puntos) <= 10) else "b")
        if pos != "n":
            c.append(texto(x, y - 16 if pos == "a" else y + 30, f"{v:g}".replace(".", ",") + sufijo, 16, color, 700, "middle", extra=HALO))
        if etq:
            c.append(texto(x, y0 + 32, etq, 15, GRIS, 500, "middle"))
    c.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{TINTA}" stroke-width="2"/>')
    css = (f".traza{{animation:traza 2.6s cubic-bezier(0.32,0.72,0,1) forwards}}"
           f"@keyframes traza{{to{{stroke-dashoffset:0}}}}"
           f"@media (prefers-reduced-motion:reduce){{.traza{{animation:none;stroke-dashoffset:0}}}}")
    lamina(nombre, numero, pie, "".join(c), css)


def fig10():
    """Deuda del Gobierno Central como % del PIB."""
    puntos = [(1998, 32.5, "1998"), (2002, 41.0, "2002"), (2006, 33.2, "2006"), (2008, 24.1, "2008"),
              (2018, 51.6, "2018"), (2021, 68.0, "2021", "a"), (2022, 63.0, "", "n"), (2023, 61.1, "2023", "b"),
              (2024.9, 59.9, "", "n"), (2026.6, 61.1, "2026", "a")]
    linea("fig-10-deuda.svg", 10, "deuda del Gobierno Central, 1998 a 2026", puntos, 0, 80, [0, 20, 40, 60, 80],
          "Deuda del Gobierno Central", "porcentaje del PIB · Hacienda y Asamblea Legislativa", marca=(60, "límite de la regla fiscal: 60 %"),
          sufijo="", t0=1997, t1=2027.4, rojo_desde=5)


def columnas(nombre, numero, pie, datos, vmin, vmax, pasos, titulo, sub, sufijo="", signo=True):
    """Columnas planas con valores positivos y negativos. datos: (etiqueta, valor)."""
    x0, x1, y0, y1 = 130, 1090, 580, 170
    fy = lambda v: y0 - (v - vmin) / (vmax - vmin) * (y0 - y1)
    c = [texto(80, 84, titulo, 30, TINTA, 700, fuente=SANS), texto(80, 116, sub, 17, GRIS)]
    for v in pasos:
        c.append(f'<line x1="{x0}" y1="{n(fy(v))}" x2="{x1}" y2="{n(fy(v))}" stroke="var(--borde)" stroke-width="1.2"/>')
        c.append(texto(x0 - 14, fy(v) + 6, f"{v:g}".replace(".", ",") + sufijo, 15, GRIS, 500, "end"))
    ancho = (x1 - x0) / len(datos)
    for i, (etq, v) in enumerate(datos):
        cx = x0 + ancho * (i + .5)
        a, b = sorted((fy(0), fy(v)))
        color = ROJO if v < 0 else TINTA
        barra = (f'<rect x="{n(cx - 46)}" y="{n(a)}" width="92" height="{n(max(b - a, 2))}" rx="8" fill="{color}" '
                 f'style="transform-origin:{n(cx)}px {n(fy(0))}px;animation-delay:{i * .12:.2f}s" class="crece"/>')
        c.append(barra)
        c.append(texto(cx, (b + 26) if v < 0 else (a - 12), ("+" if v > 0 and signo else "") + f"{v:g}".replace(".", ",").replace("-", "−") + sufijo, 18, color, 700, "middle", extra=HALO))
        c.append(texto(cx, (fy(0) - 12) if v < 0 else (fy(0) + 26), etq, 16, GRIS, 500, "middle"))
    c.append(f'<line x1="{x0}" y1="{n(fy(0))}" x2="{x1}" y2="{n(fy(0))}" stroke="{TINTA}" stroke-width="2"/>')
    css = (".crece{animation:crece .9s cubic-bezier(0.32,0.72,0,1) both}@keyframes crece{from{transform:scaleY(0)}}"
           "@media (prefers-reduced-motion:reduce){.crece{animation:none}}")
    lamina(nombre, numero, pie, "".join(c), css)


def fig11():
    """Balance financiero del Gobierno Central, % del PIB."""
    columnas("fig-11-balance.svg", 11, "de superávit en 2008 al mayor déficit desde 1980",
             [("2008", 0.2), ("2018", -5.9), ("2019", -6.96), ("2021", -5.0), ("2022", -2.5)], -8, 1, [0, -2, -4, -6, -8],
             "Balance financiero del Gobierno Central", "porcentaje del PIB · años con dato publicado")


def fig12():
    """Tres pares antes y después."""
    grupos = [("deuda del Gobierno Central", "% del PIB", [("2008", 24.1), ("2026", 61.1)], 70, True),
              ("deuda del Estado con la CCSS", "billones de colones", [("2020", 2.0), ("2026", 4.67)], 5.4, True),
              ("remuneraciones públicas", "% del PIB", [("2016", 18.0), ("2024", 13.4)], 20.6, False)]
    c = [texto(80, 84, "Lo que creció y lo que bajó", 30, TINTA, 700, fuente=SANS), texto(80, 116, "tres medidas, antes y después", 17, GRIS)]
    base, alto = 560, 330
    for g, (nom, uni, pares, tope, sube) in enumerate(grupos):
        gx = 110 + g * 340
        c.append(texto(gx + 130, 176, nom, 17, TINTA, 600, "middle"))
        c.append(texto(gx + 130, 198, uni, 14, GRIS, 500, "middle"))
        for j, (etq, v) in enumerate(pares):
            x = gx + 30 + j * 120
            h = v / tope * alto
            color = (ROJO if sube else TINTA) if j else GRIS
            c.append(f'<rect x="{x}" y="{n(base - h)}" width="88" height="{n(h)}" rx="8" fill="{color}" class="crece" '
                     f'style="transform-origin:{x + 44}px {base}px;animation-delay:{(g * 2 + j) * .12:.2f}s"/>')
            c.append(texto(x + 44, base - h - 12, f"{v:g}".replace(".", ","), 20, color if j else TINTA, 700, "middle", extra=HALO))
            c.append(texto(x + 44, base + 28, etq, 16, GRIS, 500, "middle"))
        c.append(f'<line x1="{gx}" y1="{base}" x2="{gx + 260}" y2="{base}" stroke="{TINTA}" stroke-width="2"/>')
    css = (".crece{animation:crece .9s cubic-bezier(0.32,0.72,0,1) both}@keyframes crece{from{transform:scaleY(0)}}"
           "@media (prefers-reduced-motion:reduce){.crece{animation:none}}")
    lamina("fig-12-pares.svg", 12, "crecen las obligaciones; baja la planilla", "".join(c), css)


def fig13():
    """Índice de Percepción de la Corrupción, Costa Rica."""
    vals = [54, 53, 54, 55, 58, 59, 56, 56, 57, 58, 54, 55, 58, 56]
    puntos = [(2012 + i, v, str(2012 + i) if i % 2 == 0 or i == 13 else "") for i, v in enumerate(vals)]
    linea("fig-13-ipc.svg", 13, "percepción de la corrupción, 2012 a 2025", puntos, 50, 62, [50, 54, 58, 62],
          "Índice de Percepción de la Corrupción", "0 = muy corrupto · 100 = muy limpio · Transparencia Internacional",
          marca=(60, "nunca superó los 60 puntos"), t0=2011.4, t1=2025.6)


def fig14():
    """Causas ingresadas a la Fiscalía Anticorrupción."""
    columnas("fig-14-fapta.svg", 14, "causas que entran a la Fiscalía Anticorrupción",
             [("2023", 1537), ("2024", 1504), ("2025", 1589), ("ene–nov 2026", 2010)], 0, 2400, [0, 600, 1200, 1800, 2400],
             "Causas ingresadas a la FAPTA", "expedientes por año · Fiscalía Adjunta de Probidad, Transparencia y Anticorrupción", signo=False)


def fig15():
    """FEES como % del PIB."""
    puntos = [(2015, 1.36, "2015"), (2017, 1.49, "2017"), (2018, 1.38, "2018"), (2020, 1.29, "2020"),
              (2025, 1.14, "2025"), (2026, 1.09, "2026")]
    linea("fig-15-fees.svg", 15, "el FEES frente al tamaño de la economía", puntos, 0.8, 1.6, [0.8, 1.0, 1.2, 1.4, 1.6],
          "Fondo Especial para la Educación Superior", "porcentaje del PIB · Conare · 2026 es proyección", t0=2014.4, t1=2026.6, rojo_desde=4)


def fig16():
    """Presupuesto del Poder Judicial como % de los ingresos."""
    puntos = [(2022, 7.8, "2022"), (2024, 6.5, "2024"), (2025, 6.84, "2025"), (2026, 6.82, "2026"), (2027, 6.84, "2027")]
    linea("fig-16-judicial.svg", 16, "el Poder Judicial frente a su piso constitucional", puntos, 5, 8.5, [5, 6, 7, 8],
          "Presupuesto del Poder Judicial", "porcentaje de los ingresos ordinarios · Poder Judicial y Doble Check",
          marca=(6, "mínimo constitucional: 6 %"), t0=2021.5, t1=2027.5)


def fig17():
    """Presupuesto del Poder Judicial en miles de millones de colones."""
    columnas("fig-17-judicial-monto.svg", 17, "en colones sube hasta 2026 y baja en 2027",
             [("2021", 458), ("2022", 471), ("2024", 507), ("2025", 529), ("2026", 540), ("2027", 531)], 0, 600, [0, 200, 400, 600],
             "Presupuesto del Poder Judicial", "miles de millones de colones corrientes · 2027 es el proyecto de ley", signo=False)


def fig18():
    """Índice de Transparencia del Sector Público, medición de 2019."""
    columnas("fig-18-transparencia.svg", 18, "transparencia en sitios web: nota sobre 100",
             [("Poder Judicial", 100), ("UCR", 96.81), ("UNA", 91.36), ("Asamblea", 90.46), ("Contraloría", 86.86), ("promedio", 56.92)],
             0, 110, [0, 25, 50, 75, 100], "Índice de Transparencia del Sector Público", "medición de 2019 · Defensoría y CICAP-UCR", signo=False)


def fig19():
    """Aranceles de importación por producto."""
    columnas("fig-19-aranceles.svg", 19, "los picos del arancel están en la comida",
             [("lácteos", 66), ("papa y cebolla", 46), ("azúcar", 45), ("arroz, a 2022", 35), ("agro, promedio", 14.1), ("industria", 5.6)],
             0, 80, [0, 20, 40, 60, 80], "Aranceles de importación", "porcentaje sobre el valor importado · Banco Central, Coprocom y OMC", signo=False)


if __name__ == "__main__":
    portada()
    logo()
    josoroma()
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13, fig14, fig15, fig16, fig17, fig18, fig19):
        f()
    print(f"{len(list(OUT.glob('*.svg')))} archivos SVG en {OUT}")
