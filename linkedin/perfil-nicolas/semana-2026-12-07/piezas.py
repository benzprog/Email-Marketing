"""Piezas del replanteo del 9/12/2026 (prueba 2: logística vs ecommerce + IA). Imagen fija, 1080 x 1350.
Ejecutar: python3 piezas.py  ->  10_arlog_ia_logistica.jpg y 11_kpis_deposito.jpg en esta carpeta."""
import os
from playwright.sync_api import sync_playwright
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
KITF = os.path.join(os.path.dirname(os.path.dirname(AQUI)), "kit", "fonts")
FUENTES = "".join(f'@font-face{{font-family:Archivo;src:url("file://{KITF}/Archivo-{w}.ttf");font-weight:{w}}}'
                  for w in (500, 600, 700, 800))
BASE = FUENTES + "*{margin:0;padding:0;box-sizing:border-box} html,body{width:1080px;height:1350px}" \
       "body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased} #pz{position:relative;width:1080px;height:1350px;overflow:hidden}"

# ---------- 10 · Barómetro ARLOG 2026 (fuente: ARLOG vía Noticias Argentinas 7/12 y Mercado 1/12) ----------
BARRAS = [("La usa en procesos críticos", 6, "#ff7a1a"), ("La usa en áreas puntuales", 29, "#6b7280"),
          ("Está haciendo pruebas piloto", 18, "#6b7280"), ("Está analizando dónde usarla", 29, "#6b7280"),
          ("Todavía no la evalúa", 14, "#6b7280")]
ARLOG_CSS = BASE + """
#pz{background:#0b1220;color:#fff}
.ant{position:absolute;left:72px;top:70px;font:700 26px Inter;letter-spacing:.12em;color:#ff7a1a}
.big{position:absolute;left:66px;top:118px;font:800 300px/1 Archivo;letter-spacing:-.06em;color:#ff7a1a}
.big small{font-size:150px;letter-spacing:-.02em}
.t{position:absolute;left:72px;right:60px;top:430px;font:800 54px/1.08 Archivo;letter-spacing:-.03em}
.bars{position:absolute;left:72px;right:72px;top:672px}
.r{margin-bottom:22px}
.r .l{display:flex;justify-content:space-between;font:600 29px Inter;color:#d6dbe6;margin-bottom:10px}
.r .l b{font:800 31px Inter;color:#fff}
.r .tr{height:22px;border-radius:11px;background:#1c2536;overflow:hidden}
.r .tr i{display:block;height:100%;border-radius:11px}
.tra{position:absolute;left:72px;right:72px;top:1140px;font:600 27px/1.35 Inter;color:#aeb6c6}
.tra b{color:#fff}
.pie{position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;font:700 22px Inter;color:#7d8698}
.pie span:first-child{color:#fff;font-weight:800}
"""


def arlog():
    bs = "".join(f'<div class="r"><div class="l"><span>{n}</span><b>{v} %</b></div>'
                 f'<div class="tr"><i style="width:{v / 30 * 100:.1f}%;background:{c}"></i></div></div>' for n, v, c in BARRAS)
    return (f'<style>{ARLOG_CSS}</style><div id="pz"><div class="ant">LOGÍSTICA ARGENTINA · 2026</div>'
            f'<div class="big">6<small>%</small></div>'
            f'<div class="t">de las empresas logísticas consultadas usa IA en procesos críticos.</div>'
            f'<div class="bars">{bs}</div>'
            f'<div class="tra"><b>Lo que las frena:</b> falta de personal capacitado, calidad de los datos e integración de sistemas.</div>'
            f'<div class="pie"><span>Nicolás Benítez</span><span>Fuente: Barómetro ARLOG 2026 · 100 ejecutivos</span></div></div>')


# ---------- 11 · Los 12 KPIs del depósito (números de ejemplo) ----------
KPIS = [
    ("Pedidos", "#2457ff", [
        ("OTIF", "a tiempo y completos ÷ pedidos totales", "460 ÷ 500 = 92 %"),
        ("Fill rate", "unidades entregadas ÷ unidades pedidas", "9.700 ÷ 10.000 = 97 %"),
        ("Tiempo de ciclo", "hora de despacho − hora del pedido", "15:00 − 9:00 = 6 h"),
        ("Costo por pedido", "costo logístico ÷ pedidos", "$3.000.000 ÷ 1.500 = $2.000")]),
    ("Depósito", "#0f9d58", [
        ("Exactitud de inventario", "ubicaciones sin diferencia ÷ contadas", "490 ÷ 500 = 98 %"),
        ("Rotación", "costo de lo vendido ÷ stock promedio", "$12 M ÷ $2 M = 6 veces al año"),
        ("Días de inventario", "365 ÷ rotación", "365 ÷ 6 = 61 días"),
        ("Ocupación", "posiciones ocupadas ÷ posiciones totales", "850 ÷ 1.000 = 85 %")]),
    ("Entrega", "#e8710a", [
        ("Productividad de picking", "líneas preparadas ÷ horas trabajadas", "1.200 ÷ 40 = 30 por hora"),
        ("Error de picking", "pedidos con error ÷ despachados", "15 ÷ 1.500 = 1 %"),
        ("Entrega al primer intento", "entregados al primer intento ÷ salidas", "940 ÷ 1.000 = 94 %"),
        ("Devoluciones", "unidades devueltas ÷ vendidas", "30 ÷ 1.000 = 3 %")]),
]
KPI_CSS = BASE + """
#pz{background:#f4efe6;color:#15130f}
.t{position:absolute;left:64px;right:60px;top:58px;font:800 78px/.98 Archivo;letter-spacing:-.045em}
.t em{font-style:normal;color:#2457ff}
.b{position:absolute;left:66px;top:150px;font:600 27px Inter;color:#5d574d}
.tab{position:absolute;left:48px;right:48px;top:212px}
.gr{display:flex;margin-bottom:16px;background:#fffdf8;border:2px solid #15130f;border-radius:16px;overflow:hidden}
.gr .lab{width:54px;flex:none;display:flex;align-items:center;justify-content:center}
.gr .lab span{transform:rotate(-90deg);white-space:nowrap;font:800 19px Inter;letter-spacing:.08em;color:#fff}
.rows{flex:1}
.row{display:grid;grid-template-columns:40px 1fr;padding:10px 20px 9px 14px;border-bottom:1.5px solid #e4dccd}
.row:last-child{border-bottom:none}
.row i{font-style:normal;font:800 21px Inter;color:#9a917f;padding-top:3px}
.row .n{font:800 27px Inter;letter-spacing:-.01em}
.row .n{font:800 25px Inter}
.row .fe{display:flex;justify-content:space-between;gap:16px;margin-top:3px;font:600 20px Inter;color:#4a453c}
.row .fe b{font-weight:800;white-space:nowrap}
.pie{position:absolute;left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;font:800 23px Inter}
"""


def kpis():
    n, gs = 0, ""
    for g, col, filas in KPIS:
        rs = ""
        for nom, f, e in filas:
            n += 1
            rs += (f'<div class="row"><i>{n:02d}</i><div><div class="n">{nom}</div>'
                   f'<div class="fe"><span>= {f}</span><b style="color:{col}">{e}</b></div></div></div>')
        gs += f'<div class="gr"><div class="lab" style="background:{col}"><span>{g.upper()}</span></div><div class="rows">{rs}</div></div>'
    return (f'<style>{KPI_CSS}</style><div id="pz"><div class="t">Los 12 KPIs <em>del depósito</em></div>'
            f'<div class="b">La fórmula y, a la derecha, un ejemplo con números.</div><div class="tab">{gs}</div>'
            f'<div class="pie"><span>Nicolás Benítez</span><span>Números de ejemplo · guardalo</span></div></div>')


# ---------- 12 · Mis sistemas: 2 tareas de IA que corren solas cada sábado (hechos del repo) ----------
FLUJOS = [
    ("LinkedIn de la empresa", "#7c5cff", ["Mide cómo rindió la semana", "Elige qué publicar", "Arma las piezas", "Deja 5 posts programados"]),
    ("Posibles clientes", "#19c37d", ["Elige una zona nueva", "Busca negocios con datos públicos", "Arma una planilla de 15 a 20", "El mensaje lo mando yo, a mano"]),
]
SIS_CSS = BASE + """
#pz{background:#0e0e12;color:#fff}
.ant{position:absolute;left:70px;top:70px;font:700 25px Inter;letter-spacing:.12em;color:#9b9bab}
.t{position:absolute;left:68px;right:60px;top:112px;font:800 76px/1 Archivo;letter-spacing:-.045em}
.t em{font-style:normal;color:#ffd23f}
.fl{position:absolute;left:60px;right:60px}
.fl .h{display:flex;align-items:center;gap:14px;font:800 34px Inter;margin-bottom:18px}
.fl .h i{width:18px;height:18px;border-radius:50%}
.pasos{display:flex;align-items:stretch;gap:0}
.p{flex:1;background:#191921;border:2px solid #2a2a35;border-radius:16px;padding:16px 14px;font:700 24px/1.2 Inter;color:#e9e9f0;min-height:150px;display:flex;flex-direction:column}
.p b{font:800 20px Inter;margin-bottom:10px}
.ar{width:26px;flex:none;display:flex;align-items:center;justify-content:center;font:800 26px Inter;color:#55556a}
.p.yo{background:transparent;border-style:dashed}
.reg{position:absolute;left:60px;right:60px;top:1010px;border-radius:20px;background:#ffd23f;color:#111;padding:28px 32px}
.reg .k{font:800 22px Inter;letter-spacing:.1em}
.reg .v{margin-top:8px;font:800 40px/1.12 Archivo;letter-spacing:-.025em}
.pie{position:absolute;left:68px;right:68px;bottom:40px;display:flex;justify-content:space-between;font:700 22px Inter;color:#8a8a9a}
.pie span:first-child{color:#fff;font-weight:800}
"""


def sistemas():
    tops, html = (370, 690), ""
    for (nom, col, pasos), top in zip(FLUJOS, tops):
        ps = ""
        for i, p in enumerate(pasos):
            yo = " yo" if " yo" in p else ""
            ps += (f'<div class="p{yo}"><b style="color:{col}">{i + 1}</b>{p}</div>'
                   + ('<div class="ar">→</div>' if i < len(pasos) - 1 else ""))
        html += f'<div class="fl" style="top:{top}px"><div class="h"><i style="background:{col}"></i>{nom}</div><div class="pasos">{ps}</div></div>'
    return (f'<style>{SIS_CSS}</style><div id="pz"><div class="ant">CADA SÁBADO, SIN QUE YO ABRA LA COMPU</div>'
            f'<div class="t">2 tareas de IA<br>que <em>corren solas</em></div>{html}'
            f'<div class="reg"><div class="k">LO QUE MÁS SIRVIÓ</div><div class="v">Reglas escritas. Cada error se convierte en una regla nueva.</div></div>'
            f'<div class="pie"><span>Nicolás Benítez</span><span>Sistemas reales, armados con Claude</span></div></div>')


# ---------- 13 · Humor: jefe de envíos, el CV vs diciembre (formato "job description reality check") ----------
CV = [("Coordinación de la distribución", "Explicar por qué “llega hoy” puede ser a las 21:58"),
      ("Gestión de transportistas", "Llamar cuatro veces al fletero que “ya está saliendo”"),
      ("Optimización de rutas", "Rearmar todo porque cortaron una calle"),
      ("Control de inventario", "Buscar la caja que el sistema jura que existe"),
      ("Atención de reclamos", "Contestar “¿y mi pedido?” todo el día"),
      ("Trabajo bajo presión", "Diciembre")]
CV_CSS = BASE + """
#pz{background:#f2ede4;color:#141414}
.ant{position:absolute;left:66px;top:66px;font:700 25px Inter;letter-spacing:.12em;color:#8a8273}
.t{position:absolute;left:62px;right:60px;top:106px;font:800 80px/.98 Archivo;letter-spacing:-.045em}
.t em{font-style:normal;color:#e8461b}
.cols{position:absolute;left:60px;right:60px;top:318px;display:grid;grid-template-columns:1fr 1fr;gap:0 18px;
      font:800 22px Inter;letter-spacing:.1em;color:#8a8273}
.l{position:absolute;left:60px;right:60px;top:362px}
.f{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:14px}
.a{background:#fff;border:2px solid #d9d1c2;border-radius:16px;padding:20px 22px;font:600 29px/1.2 Inter;color:#6d675c;
   text-decoration:line-through;text-decoration-color:#e8461b;text-decoration-thickness:3px;display:flex;align-items:center}
.b{background:#141414;color:#fff;border-radius:16px;padding:20px 22px;font:800 29px/1.2 Inter;display:flex;align-items:center}
.f:last-child .b{background:#e8461b;font-size:44px}
.pie{position:absolute;left:66px;right:66px;bottom:40px;display:flex;justify-content:space-between;font:800 23px Inter}
"""


def cv():
    fs = "".join(f'<div class="f"><div class="a">{a}</div><div class="b">{b}</div></div>' for a, b in CV)
    return (f'<style>{CV_CSS}</style><div id="pz"><div class="ant">JEFE DE ENVÍOS · EDICIÓN DICIEMBRE</div>'
            f'<div class="t">Lo que dice el CV.<br><em>Lo que es en realidad.</em></div>'
            f'<div class="cols"><span>EL CV</span><span>LA REALIDAD</span></div><div class="l">{fs}</div>'
            f'<div class="pie"><span>Nicolás Benítez</span><span>Fui jefe de envíos. Doy fe.</span></div></div>')


PIEZAS = {"10_arlog_ia_logistica": arlog(), "11_kpis_deposito": kpis(), "12_mis_sistemas": sistemas(), "13_cv_vs_diciembre": cv()}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for nombre, html in PIEZAS.items():
        hp = os.path.join(AQUI, "_tmp.html")
        open(hp, "w").write(f'<!doctype html><html><head><meta charset="utf-8"></head><body>{html}</body></html>')
        pg.goto("file://" + hp)
        pg.wait_for_timeout(400)
        os.remove(hp)
        desb = pg.evaluate("""() => [...document.querySelectorAll('#pz *')].filter(e => {
            const r = e.getBoundingClientRect(); return r.right > 1081 || r.bottom > 1351 ||
            e.scrollWidth > e.clientWidth + 1 }).map(e => e.className + ':' + e.textContent.slice(0, 30))""")
        if desb: print(nombre, "desborda:", desb)
        png = os.path.join(AQUI, nombre + ".png")
        pg.query_selector("#pz").screenshot(path=png)
        Image.open(png).convert("RGB").save(os.path.join(AQUI, nombre + ".jpg"), "JPEG", quality=92)
        os.remove(png)
        print(nombre + ".jpg")
    b.close()
