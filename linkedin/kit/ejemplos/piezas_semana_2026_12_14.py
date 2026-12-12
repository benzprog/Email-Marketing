"""Piezas de la semana del 14/12/2026 (estética Inter, fondo negro).
Uso: python3 piezas_semana_2026_12_14.py  -> semana-2026-12-14/02_pld_g24d, 04_obra_techo_hormigon_vista2
Lunes, miércoles y viernes van con video (no pasan por el repo).
"""
import os, sys
sys.path.insert(0, "/home/claude/email-marketing/linkedin/kit")
from html_kit import lamina, cabecera, render
BASE = "/home/claude/email-marketing/linkedin"
OUT = os.path.join(BASE, "semana-2026-12-14")
os.makedirs(OUT, exist_ok=True)
FD = "/usr/share/fonts/opentype/inter"
fonts = "".join(f'@font-face{{font-family:Inter;src:url("file://{FD}/Inter-{n}.otf");font-weight:{w}}}' for n, w in [("Regular",400),("Medium",500),("SemiBold",600)]) \
      + "".join(f'@font-face{{font-family:InterD;src:url("file://{FD}/InterDisplay-{n}.otf");font-weight:{w}}}' for n, w in [("Medium",500),("SemiBold",600),("Bold",700)])
CSS = fonts + """
section, section * { font-family: Inter, sans-serif; }
section.oscuro { background:#000; }
.mk { width:40px; height:40px; border-radius:50%; background:rgba(255,255,255,.92); color:#1d1d1f;
      font-size:20px; font-weight:500; display:flex; align-items:center; justify-content:center;
      box-shadow:0 2px 10px rgba(0,0,0,.35); }
.lst div { display:flex; gap:14px; align-items:flex-start; font-size:26px; line-height:34px; font-weight:400; color:#f5f5f7; }
.lst i { flex:0 0 30px; height:30px; border-radius:50%; border:1.5px solid #a1a1a6; color:#f5f5f7; font-style:normal;
         font-size:16px; font-weight:500; display:flex; align-items:center; justify-content:center; margin-top:2px; }
.pie2 { top:1262px; width:920px; display:flex; justify-content:space-between; border-top:1px solid #333336; padding-top:26px; font-size:20px; color:#a1a1a6; }
.pie2 b { font-weight:500; color:#ffce1f; }
.eyebrow { font-size:24px; font-weight:500; color:#ffce1f; }
.tit { font-family:InterD, Inter, sans-serif; font-weight:600; letter-spacing:-0.02em; color:#f5f5f7; }
.nota { font-size:22px; line-height:30px; color:#a1a1a6; }
"""
mk = lambda n, x, y: f'<div class="mk" style="left:{x - 20}px;top:{y - 20}px">{n}</div>'
lista = lambda items: "".join(f'<div><i>{i + 1}</i><span>{t}</span></div>' for i, t in enumerate(items))
PIE = '<div class="pie2"><span>Pana Iluminación</span><b>Consultanos</b></div>'

# --- Martes: producto Tenaruz, PL-D LED G24D 9 W (datos de la ficha del catálogo) ---
F1 = os.path.join(BASE, "kit/productos/TZ-PLDG24D-9W-4K-6K_recorte.jpg")  # 794 x 930 (solo 4000 y 6000 K, sin sellos)
dato = lambda big, small: (f'<div><b class="tit" style="display:block;font-size:60px;line-height:66px">{big}</b>'
                           f'<span class="nota" style="display:block;margin-top:6px">{small}</span></div>')
s1 = lamina(
    cabecera(None, None, True)
    + '<div class="eyebrow" style="top:182px">Producto Tenaruz</div>'
    + '<div class="tit" style="top:222px;width:920px;font-size:62px;line-height:70px">PL-D LED G24D 9 W: va directo a 220 V, sin balasto.</div>'
    + f'<div style="left:60px;top:420px;width:480px;height:562px;background:url(\'file://{F1}\') center/cover no-repeat"></div>'
    + '<div style="left:60px;top:420px;width:480px;height:562px;background:linear-gradient(180deg,#000 0%,rgba(0,0,0,0) 8%,rgba(0,0,0,0) 90%,#000 100%),linear-gradient(90deg,#000 0%,rgba(0,0,0,0) 6%,rgba(0,0,0,0) 92%,#000 100%)"></div>'
    + '<div style="left:600px;top:440px;width:420px;display:grid;row-gap:40px">'
    + dato("1280 lm", "con 9 W de consumo")
    + dato("142 lm/W", "eficacia, según la ficha")
    + dato("50.000 h", "de vida útil")
    + '</div>'
    + '<div class="nota" style="top:1040px;width:920px">Base G24D · AC 220–240 V · IP20, uso interior · 168 × 34 × 35 mm<br>TZ-PLDG24D-9W-4K (4000 K) y TZ-PLDG24D-9W-6K (6000 K)</div>'
    + PIE, True)
render([s1], os.path.join(OUT, "02_pld_g24d"), css_extra=CSS)

# --- Jueves: otra vista de la obra del techo de hormigón (foto horizontal arriba) ---
F2 = os.path.join(BASE, "obras/2026-12-17_techo_hormigon_vista2.jpg")  # 1672 x 941, escala 0.680 -> 1137 x 640, corrida 30, desde y=170 (debajo del logo)
s2 = lamina(
    f'<div style="left:0;top:170px;width:1080px;height:640px;background:url(\'file://{F2}\') -30px 0/1137px 640px no-repeat"></div>'
    + '<div style="left:0;top:170px;width:1080px;height:640px;background:linear-gradient(180deg,#000 0%,rgba(0,0,0,0) 10%,rgba(0,0,0,0) 86%,#000 100%)"></div>'
    + cabecera(None, None, True)
    + mk(1, 205, 228) + mk(1, 441, 352) + mk(1, 592, 439) + mk(1, 871, 226) + mk(1, 930, 388)
    + '<div class="eyebrow" style="top:850px">Obra de un cliente de Pana, otra vista</div>'
    + '<div class="tit" style="top:890px;width:920px;font-size:62px;line-height:70px">Techo de hormigón: 5 plafones de aplicar, 4 luces cada uno.</div>'
    + '<div class="lst" style="top:1058px;width:920px;display:grid;row-gap:18px">'
    + lista(["Plafón de aplicar negro, 4 luces cada uno"]) + '</div>'
    + '<div class="nota" style="top:1120px;width:920px">Los dos más cercanos a la pared la iluminan de arriba hacia abajo<br>y marcan el relieve del hormigón.</div>'
    + PIE, True)
render([s2], os.path.join(OUT, "04_obra_techo_hormigon_vista2"), css_extra=CSS)
