"""Piezas de la semana del 7/12/2026 (estética Inter, fondo negro).
Uso: python3 piezas_semana_2026_12_07.py  -> semana-2026-12-07/02_obra_hall_doble_altura, 04_obra_techo_hormigon, 05_stick_t45
"""
import os, sys
sys.path.insert(0, "/home/claude/email-marketing/linkedin/kit")
from html_kit import lamina, cabecera, render
BASE = "/home/claude/email-marketing/linkedin"
OUT = os.path.join(BASE, "semana-2026-12-07")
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

# --- Martes: hall de doble altura (foto vertical a la izquierda, texto a la derecha) ---
F1 = os.path.join(BASE, "obras/2026-12-08_hall_doble_altura.jpg")   # 941 x 1672, escala 0.807 -> 760 x 1350
s1 = lamina(
    f'<div style="left:0;top:0;width:640px;height:1350px;background:url(\'file://{F1}\') 0 0/760px 1350px no-repeat"></div>'
    + '<div style="left:0;top:0;width:640px;height:230px;background:linear-gradient(180deg,rgba(0,0,0,.65),rgba(0,0,0,0))"></div>'
    + '<div style="left:560px;top:0;width:80px;height:1350px;background:linear-gradient(90deg,rgba(0,0,0,0),#000)"></div>'
    + cabecera(None, None, True)
    + mk(1, 350, 250) + mk(1, 300, 630) + mk(2, 363, 818) + mk(3, 60, 1205)
    + '<div class="eyebrow" style="left:688px;top:300px">Obra de un cliente de Pana</div>'
    + '<div class="tit" style="left:688px;top:344px;width:330px;font-size:56px;line-height:64px">Un hall de doble altura, 3 luces.</div>'
    + '<div class="lst" style="left:688px;top:620px;width:330px;display:grid;row-gap:26px">'
    + lista(["Colgantes lineales, armados en cruz", "Luz lineal oculta arriba del revestimiento gris", "Luz en la maceta, hacia las plantas"])
    + '</div>'
    + '<div class="pie2" style="left:688px;width:312px"><span>Pana Iluminación</span><b>Consultanos</b></div>', True)
render([s1], os.path.join(OUT, "02_obra_hall_doble_altura"), css_extra=CSS)

# --- Jueves: techo de hormigón con plafones de aplicar (foto horizontal arriba) ---
F2 = os.path.join(BASE, "obras/2026-12-10_techo_hormigon.jpg")      # 1672 x 941, escala 0.893 -> 1493 x 840, corrida 206
s2 = lamina(
    f'<div style="left:0;top:0;width:1080px;height:840px;background:url(\'file://{F2}\') -206px 0/1493px 840px no-repeat"></div>'
    + '<div style="left:0;top:0;width:1080px;height:840px;background:linear-gradient(180deg,rgba(0,0,0,.7) 0%,rgba(0,0,0,.3) 14%,rgba(0,0,0,0) 26%,rgba(0,0,0,0) 88%,#000 100%)"></div>'
    + '<div style="left:0;top:0;width:560px;height:260px;background:radial-gradient(ellipse at 20% 30%,rgba(0,0,0,.85) 0%,rgba(0,0,0,.55) 45%,rgba(0,0,0,0) 75%)"></div>'
    + cabecera(None, None, True)
    + mk(1, 214, 432) + mk(1, 653, 395) + mk(1, 970, 235)
    + '<div class="eyebrow" style="top:890px">Obra de un cliente de Pana, todavía en curso</div>'
    + '<div class="tit" style="top:930px;width:920px;font-size:64px;line-height:72px">Techo de hormigón, luces de aplicar.</div>'
    + '<div class="lst" style="top:1100px;width:920px;display:grid;row-gap:18px">'
    + lista(["Plafón de aplicar negro, 4 luces cada uno"]) + '</div>'
    + '<div class="nota" style="top:1160px;width:920px">Sin cielorraso no hay dónde embutir: el artefacto va sobre la losa<br>y la pared de hormigón queda iluminada de arriba hacia abajo.</div>'
    + PIE, True)
render([s2], os.path.join(OUT, "04_obra_techo_hormigon"), css_extra=CSS)

# --- Viernes: producto Tenaruz, LED Stick T45 E27 12 W (datos de la ficha del catálogo) ---
F3 = os.path.join(BASE, "kit/productos/TZ-STICKE27-12W-6K_recorte.jpg")  # 350 x 600
s3 = lamina(
    cabecera(None, None, True)
    + '<div class="eyebrow" style="top:182px">Producto Tenaruz</div>'
    + '<div class="tit" style="top:222px;width:920px;font-size:66px;line-height:74px">LED Stick T45: 45 mm de diámetro, rosca E27.</div>'
    + f'<div style="left:80px;top:420px;width:400px;height:686px;background:url(\'file://{F3}\') center/cover no-repeat;border-radius:6px"></div>'
    + '<div style="left:80px;top:420px;width:400px;height:686px;background:linear-gradient(180deg,rgba(0,0,0,0) 80%,#000 100%),linear-gradient(90deg,rgba(0,0,0,0) 80%,#000 100%)"></div>'
    + '<div style="left:540px;top:430px;width:460px;display:grid;row-gap:44px">'
    + '<div><b class="tit" style="display:block;font-size:64px;line-height:70px">950 lm</b><span class="nota" style="display:block;margin-top:6px">12 W · 6000 K</span></div>'
    + '<div><b class="tit" style="display:block;font-size:64px;line-height:70px">270°</b><span class="nota" style="display:block;margin-top:6px">Apertura del haz</span></div>'
    + '<div><b class="tit" style="display:block;font-size:64px;line-height:70px">130 mm</b><span class="nota" style="display:block;margin-top:6px">de largo × 45 mm de diámetro</span></div>'
    + '</div>'
    + '<div class="nota" style="top:1150px;width:920px">220 V · No dimerizable · Uso interior · TZ-STICKE27-12W-6K</div>'
    + PIE, True)
render([s3], os.path.join(OUT, "05_stick_t45"), css_extra=CSS)
