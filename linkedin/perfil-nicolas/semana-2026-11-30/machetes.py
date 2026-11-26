"""Machetes de imagen fija (Prueba 1, lado A: imagen fija). Formato inspirado en lo que mejor le funcionó a
Nicolás (la "Tabla periódica logística", julio 2026: 9.448 impresiones). Ejecutar: python3 machetes.py
Genera 07_tabla_periodica_ecommerce.jpg, 08_tabla_periodica_ia.jpg y 09_12_cuentas_tienda.jpg en esta carpeta.
Cada pieza tiene su propia composición (regla de variedad, 17/11/2026)."""
import os
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
KITF = os.path.join(os.path.dirname(os.path.dirname(AQUI)), "kit", "fonts")
FUENTES = "".join(f'@font-face{{font-family:Archivo;src:url("file://{KITF}/Archivo-{w}.ttf");font-weight:{w}}}'
                  for w in (500, 600, 700, 800))
BASE = FUENTES + "*{margin:0;padding:0;box-sizing:border-box} html,body{width:1080px;height:1350px}" \
       "body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased} #pz{position:relative;width:1080px;height:1350px;overflow:hidden}"


def tabla(titulo, bajada, grupos, estilo):
    """grupos: [(nombre, color, [(simbolo, nombre), ...6])] -> grilla de 6 x 5"""
    celdas, n, ley = "", 0, ""
    for g, col, items in grupos:
        ley += f'<span><i style="background:{col}"></i>{g}</span>'
        for sim, nom in items:
            n += 1
            celdas += (f'<div class="el" style="--c:{col}"><b>{n}</b><div class="s">{sim}</div>'
                       f'<div class="nm">{nom}</div></div>')
    return f'<style>{estilo}</style><div id="pz"><div class="t">{titulo}</div><div class="b">{bajada}</div>' \
           f'<div class="g">{celdas}</div><div class="ley">{ley}</div><div class="pie">Nicolás Benítez · guardalo</div></div>'


TABLA_CSS = """
.t{position:absolute;left:60px;right:40px;top:62px;font:800 62px/1 Archivo;letter-spacing:-.04em;white-space:nowrap}
.t em{font-style:normal}
.b{position:absolute;left:62px;right:60px;top:146px;font:600 27px/1.3 Inter}
.g{position:absolute;left:48px;right:48px;top:222px;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.el{position:relative;height:166px;border-radius:14px;padding:12px 12px 10px;display:flex;flex-direction:column}
.el b{font:700 17px Inter;opacity:.75}
.el .s{margin-top:4px;font:800 50px/1 Archivo;letter-spacing:-.03em}
.el .nm{margin-top:auto;font:700 18px/1.15 Inter}
.ley{position:absolute;left:52px;right:52px;top:1130px;display:flex;flex-wrap:wrap;gap:12px 26px;font:700 23px Inter}
.ley span{display:flex;align-items:center;gap:10px} .ley i{width:24px;height:24px;border-radius:6px}
.pie{position:absolute;left:60px;right:60px;bottom:44px;font:800 24px Inter}
"""

ECO = [
    ("Métricas", "#4c8dff", [("Cv", "Tasa de conversión"), ("Tp", "Ticket promedio"), ("Tr", "Tráfico"),
                             ("Ca", "Carrito abandonado"), ("Ctr", "Clics ÷ vistas"), ("Ft", "Facturación")]),
    ("Precio y margen", "#2fd27a", [("Mg", "Margen"), ("Mk", "Markup"), ("Pe", "Punto de equilibrio"),
                                    ("Dc", "Descuento"), ("Cm", "Comisión de cobro"), ("Cu", "Cuotas")]),
    ("Stock y logística", "#ffa53d", [("Sku", "Código de producto"), ("Pp", "Punto de pedido"),
                                      ("Ss", "Stock de seguridad"), ("Ms", "Meses de stock"),
                                      ("Um", "Última milla"), ("Dv", "Devoluciones")]),
    ("Marketing", "#ff5c8a", [("Roas", "Ventas ÷ publicidad"), ("Cac", "Costo por cliente nuevo"), ("Seo", "Buscadores"),
                              ("Em", "Mails automáticos"), ("Rm", "Remarketing"), ("Ugc", "Fotos y videos de clientes")]),
    ("Cliente", "#b58cff", [("Ltv", "Valor del cliente en el tiempo"), ("Rc", "Recompra"), ("Rs", "Reseñas"),
                            ("Ck", "Checkout"), ("Inv", "Compra sin cuenta"), ("Nps", "¿Nos recomendarías?")]),
]
ECO_CSS = BASE + TABLA_CSS + """
#pz{background:radial-gradient(1100px 700px at 50% -10%,#1b2234 0%,#0d0f14 60%);color:#fff}
.t em{color:#ffd23f} .b{color:#aab3c5}
.el{background:#151a24;border:3px solid var(--c)} .el .s{color:var(--c)} .el b{color:#aab3c5} .el .nm{color:#e8ecf3}
.ley{color:#cfd5e2} .pie{color:#ffd23f}
"""

IA = [
    ("Pedir bien", "#2457ff", [("Pd", "Pedido (prompt)"), ("Ctx", "Contexto"), ("Rol", "Rol"), ("Ej", "Ejemplos"),
                               ("Fmt", "Formato de salida"), ("It", "Iterar")]),
    ("Qué le podés pedir", "#0f9d58", [("Rs", "Resumir"), ("Rd", "Redactar"), ("Cl", "Clasificar"),
                                       ("Ex", "Extraer datos"), ("Tr", "Traducir"), ("Fx", "Fórmulas")]),
    ("Herramientas", "#e8710a", [("Ch", "Chat"), ("Adj", "Adjuntar archivos"), ("Pl", "Plantillas guardadas"),
                                 ("Au", "Automatización"), ("Ag", "Agente"), ("Int", "Integraciones")]),
    ("Cuidados", "#d93025", [("Al", "Alucinación (inventa)"), ("Rv", "Revisar siempre"), ("Pv", "Datos privados"),
                             ("Fu", "Pedir fuentes"), ("Sg", "Sesgo"), ("Lim", "Límites")]),
    ("Conceptos", "#7b3fe4", [("Mod", "Modelo"), ("Llm", "Modelo de lenguaje"), ("Tk", "Token"),
                              ("Vc", "Ventana de contexto"), ("Mm", "Multimodal"), ("Api", "Conexión entre sistemas")]),
]
IA_CSS = BASE + TABLA_CSS + """
#pz{background:#f6f1e7;color:#16130f}
.t em{color:#2457ff} .b{color:#5d574d}
.el{background:#fffdf8;border:3px solid #16130f;box-shadow:6px 6px 0 var(--c)} .el .s{color:var(--c)} .el .nm{color:#16130f}
.ley{color:#16130f} .pie{color:#16130f}
"""

CUENTAS = [
    ("Conversión", "ventas ÷ visitas", "15 ÷ 1.000 = 1,5 %"),
    ("Ticket promedio", "facturación ÷ pedidos", "$450.000 ÷ 15 = $30.000"),
    ("Margen", "(precio − costo) ÷ precio", "$4.000 ÷ $10.000 = 40 %"),
    ("Markup", "(precio − costo) ÷ costo", "$4.000 ÷ $6.000 = 67 %"),
    ("Precio desde el margen", "costo ÷ (1 − margen)", "$6.000 ÷ 0,6 = $10.000"),
    ("Punto de equilibrio", "gastos fijos ÷ ganancia por venta", "$600.000 ÷ $4.000 = 150"),
    ("ROAS", "ventas ÷ publicidad", "$300.000 ÷ $60.000 = 5"),
    ("ROAS mínimo", "1 ÷ margen", "1 ÷ 0,4 = 2,5"),
    ("Costo por cliente nuevo", "publicidad ÷ clientes nuevos", "$90.000 ÷ 10 = $9.000"),
    ("Carritos abandonados", "1 − compras ÷ carritos", "1 − 25 ÷ 100 = 75 %"),
    ("Punto de pedido", "venta diaria × demora + reserva", "5 × 10 + 20 = 70"),
    ("Meses de stock", "stock ÷ ventas por mes", "40 ÷ 2 = 20"),
]
CU_CSS = BASE + """
#pz{background:#ffd23f;color:#111}
.t{position:absolute;left:60px;right:60px;top:56px;font:800 76px/.98 Archivo;letter-spacing:-.045em}
.b{position:absolute;left:62px;top:224px;font:700 27px Inter}
.g{position:absolute;left:48px;right:48px;top:282px;display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.c{background:#111;color:#fff;border-radius:16px;padding:14px 18px 13px;height:139px;display:flex;flex-direction:column}
.c .h{display:flex;gap:12px;align-items:center;font:800 25px Inter}
.c .h i{font-style:normal;width:36px;height:36px;border-radius:50%;background:#ffd23f;color:#111;font:800 19px Inter;
        display:flex;align-items:center;justify-content:center;flex:none}
.c .f{margin-top:9px;font:700 23px Inter;color:#ffd23f}
.c .e{margin-top:auto;font:600 21px Inter;color:#b9bcc4}
.pie{position:absolute;left:60px;right:60px;bottom:36px;display:flex;justify-content:space-between;font:800 24px Inter}
"""


def cuentas():
    cs = "".join(f'<div class="c"><div class="h"><i>{i + 1}</i>{n}</div><div class="f">= {f}</div><div class="e">Ej.: {e}</div></div>'
                 for i, (n, f, e) in enumerate(CUENTAS))
    return (f'<style>{CU_CSS}</style><div id="pz"><div class="t">12 cuentas que tenés que<br>saber si vendés online</div>'
            f'<div class="b">La fórmula y un ejemplo de cada una.</div><div class="g">{cs}</div>'
            f'<div class="pie"><span>Nicolás Benítez</span><span>Números de ejemplo · guardalo</span></div></div>')


PIEZAS = {
    "07_tabla_periodica_ecommerce": tabla("La tabla periódica <em>del ecommerce</em>",
                                          "30 conceptos que tiene que manejar cualquiera que venda online.", ECO, ECO_CSS),
    "08_tabla_periodica_ia": tabla("La tabla periódica <em>de la IA</em>",
                                   "30 palabras para usar la IA en el trabajo sin perderte.", IA, IA_CSS),
    "09_12_cuentas_tienda": cuentas(),
}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    for nombre, html in PIEZAS.items():
        hp = os.path.join(AQUI, "_tmp.html")
        open(hp, "w").write(f'<!doctype html><html><head><meta charset="utf-8"></head><body>{html}</body></html>')
        pg.goto("file://" + hp)   # con file:// carga Archivo (con set_content no)
        pg.wait_for_timeout(400)
        os.remove(hp)
        desb = pg.evaluate("""() => [...document.querySelectorAll('#pz *')].filter(e => {
            const r = e.getBoundingClientRect(); return r.right > 1081 || r.bottom > 1351 ||
            e.scrollWidth > e.clientWidth + 1 }).map(e => e.className + ':' + e.textContent.slice(0, 30))""")
        if desb: print(nombre, "desborda:", desb)
        png = os.path.join(AQUI, nombre + ".png")
        pg.query_selector("#pz").screenshot(path=png)
        from PIL import Image
        Image.open(png).convert("RGB").save(os.path.join(AQUI, nombre + ".jpg"), "JPEG", quality=92)
        os.remove(png)
        print(nombre + ".jpg")
    b.close()
