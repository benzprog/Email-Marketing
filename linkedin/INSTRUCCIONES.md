# LinkedIn de Pana Iluminación · instrucciones para la tarea semanal

Este archivo es la referencia completa para armar y programar cada semana los posts de la
página de LinkedIn de Pana Iluminación. Lo lee la tarea programada de Claude de cada sábado.
Si Nicolás pide un cambio de criterio, se actualiza acá.

## 1. Cuentas y herramientas

- **Buffer** (conector de Claude). Organización `6adb923718fd4ea5a464763e`, canal LinkedIn Page
  "Pana Iluminacion" `6adb9293778b240e2f9fed7a`. Zona horaria America/Argentina/Buenos_Aires (UTC-3).
- **Plan gratis de Buffer: máximo 10 posts programados a la vez.** Por eso se arma de a una semana.
- **Imágenes:** este repo público `benzprog/Email-Marketing`, carpeta `linkedin/semana-AAAA-MM-DD`
  (fecha del lunes). Buffer toma cada imagen desde
  `https://raw.githubusercontent.com/benzprog/Email-Marketing/main/linkedin/<carpeta>/<archivo>.png`.
  El conector de Google Drive NO sirve para subir imágenes (son demasiado grandes para pasarlas por el conector).
- **Fotos reales de obras de clientes:** carpeta de Google Drive de Nicolás
  `14dcXGVUDvBmxAv_H66VJiVuu7jEBM7FL` (se lista con `search_files` y `parentId`, y se baja con
  `download_file_content`). Antes de publicar una: **tapar direcciones (calle y altura), apellidos, patentes y
  caras de particulares** (Nicolás, 9/11/2026: el número de departamento solo, sin dirección, se puede dejar), no inventar qué productos se usaron (describir solo lo que se ve) y
  guardar la pieza en `linkedin/obras/`. Anotar en `temas.md` qué fotos ya se usaron.
  Usadas: "Casa cliente de noche" (5/11/2026), "AER Av Cordoba" (hall con listones, 12/11/2026), "AER Julian Alvarez" (palier con jardín, 1/12/2026), "AER Pasaje1" (hall de doble altura, 8/12/2026), "Arquitecto Country" (techo de hormigón, 10/12/2026), "Arquitecto Country3" (otra vista de la misma obra, 17/12/2026).
- **Fotos de productos Tenaruz:** carpeta de Google Drive de Nicolás `1ftdxxme5BlmFje06BQVHOMcohV5OSUS4`
  (subcarpetas "Lamparas Led", "Fuentes Switching TZ", "Apliques y Estacas", "Proyectos Clientes").
  Las ya recortadas y listas para usar están en `linkedin/kit/productos/` (GU10 7 W, MR16 5 W en
  tarjeta blanca, fuente TZ-FSLIM24-5A). Si se usa un producto nuevo, bajar la foto del Drive,
  recortarla (fondo transparente, o tarjeta blanca si el fondo es blanco y el producto también) y
  sumarla a `kit/productos/`. No usar fotos de menos de 1000 px.
- **Fotos de producto en sus temperaturas de color (Nicolás, 9/11/2026):** en la raíz de "Fotos TENARUZ" hay
  fotos de cada lámpara en 3000, 4000 y 6000 K, más fichas nuevas. Ya están copiadas en `kit/productos/`:
  `TZ-G45E27-5W_3_temperaturas`, `TZ-MR11-3W-DIM_3_temperaturas`, `TZ-G412V-2W_3_temperaturas`,
  `TZ-APLRECN-2GU10_3000K / 4000K / 6000K` (aplique recto de dos luces con sus dicroicas),
  `TZ-GU10-7W-4K_caja`, `TZ-GU10-7W-6K_caja` y las fichas `TZ-GU10-7W-4K_ficha` y `TZ-SPOTFN-COB-3W-3K_ficha`. Sirven para los carruseles de
  producto y como imagen en los técnicos. Ojo: el tema "luz cálida, neutra o fría" básico sigue prohibido; las
  fotos de tres temperaturas se usan para mostrar la línea o para temas de nicho (consistencia de color,
  qué temperatura pide cada uso según una norma, cómo se ve el mismo aplique en cada una), no para explicar
  qué es cálido o frío. Algunas imágenes del Drive están generadas con IA (nombre "Imagen de ChatGPT"):
  revisar que el producto y los rótulos coincidan con la ficha antes de usarlas.
- **Artefactos y lámparas Tenaruz con SKU (Nicolás, 10/11/2026):** carpeta de Drive
  `1F5i03qSXerH_Tu96_MIc8ITXot9XBLV2`, una imagen por producto con sus temperaturas de color y el modelo o
  SKU escrito. Es la fuente preferida de fotos de producto. Las ya revisadas están en `kit/productos/` con el
  SKU en el nombre; la lista completa, con las que **no** se pueden usar, está en la tabla "Fotos de producto
  por SKU" de `temas.md`. Son imágenes generadas: antes de usar una nueva, ampliar el rótulo de la lámpara y
  los sellos. Si la marca no dice TENARUZ (aparecieron "TEKAMEX" y "TERRAZE") o hay un sello de certificación
  que no es real (aparecieron "LENOR" y "LETRON"), no se usa y se avisa en el resumen. Los SKU que se leen en
  las imágenes sirven para nombrar el producto, pero los datos técnicos salen solo de las fichas.
- **Carpetas autorizadas por Nicolás (6/11/2026):** "Fotos TENARUZ" con todas sus subcarpetas (Lamparas
  Led, Fuentes Switching TZ, Apliques y Estacas, Catalogo Tenaruz Diseño, Proyectos Clientes) y
  "Proyectos clientes" (`14dcXGVUDvBmxAv_H66VJiVuu7jEBM7FL`). Los clientes van siempre como "obra de un
  cliente" hasta que Nicolás autorice nombrar alguno.
  Autorizados a nombrar: **Teatro San Martín (Buenos Aires), obra de Pana** (13/11/2026; sus 4 fotos de la
  sala ya se usaron en el carrusel del 17/11, `semana-2026-11-16/02_obra_teatro_san_martin.pdf`).
  Formato de referencia para obras con varias fotos: ese carrusel (portada con nombre y ciudad, una foto por
  lámina con una línea concreta en franja negra, cierre "Mandanos tus planos").
- **Nunca usar** las planillas internas que se ven en el Drive (saldos de clientes, costos de envíos,
  cálculo de publicaciones de Mercado Libre) ni la lista mayorista en el repo.
- **Fichas técnicas de Tenaruz:** las láminas de "Catalogo Tenaruz Diseño" tienen las especificaciones
  de cada producto y Nicolás confirmó que son correctas (6/11/2026). Son la fuente de datos para los
  posts de producto, junto con la descripción y el código de la lista mayorista vigente. Si una lámina
  y la lista no coinciden, gana la lista y se anota la diferencia en el resumen.
- **Videos de Pana:** dos carpetas compartidas de Google Drive, las dos se usan (Nicolás, 16/11/2026):
  "videos de Pana" `1liY7xWxTytcmyQZ-hR2rYvwPTUAtoN6L` (acceso de editor desde el 9/11/2026) y
  "Producción septiembre" `1VcWZn0jAh3qzQ6K5EW7VtcOIIy3phP-L` (compartida el 16/11/2026) y
  "Producción noviembre" `1Mr4WjpbUydBycjjOIsrrIW49jm1hnx3u` (compartida el 9/12/2026; Nicolás la llamó "videos nuevos de diciembre"). Ver la sección 7 bis.
- **Kit visual:** `linkedin/kit/` (`html_kit.py`, logos, tipografía Archivo, fotos y piezas de ejemplo).

## 2. Calendario

- **Desde la semana del 9/11/2026: 5 posts por semana, uno por día de lunes a viernes, a las 11:00**
  (hora de Argentina, `-03:00`). Se decidió el 5/11/2026 con los datos de la sección 8:
  publicar dos veces por día en una página de empresa le resta alcance a cada post (lo recomendado
  son 3 a 5 por semana con 24 h de diferencia) y la franja de 9 a 12 es la que mejor rinde en LinkedIn.
  Historial: 9:00 y 18:00 hasta el 27/10; 8:00 y 15:30 hasta el 6/11.
- **Mezcla semanal: video primero, siempre (Nicolás, 16/11/2026: "la idea es que uses todos los videos de
  ambas carpetas, prioriza siempre video antes que texto").**
  · **Todos los días que se puedan van con video**, mientras haya videos sin usar en cualquiera de las dos
    carpetas de la sección 7 bis (hasta 5 por semana). **Cada video se publica una sola vez**: antes de
    elegir, mirar la tabla "Videos" de `temas.md` y descartar los que ya tienen fecha.
  · Lo que pida Nicolás para un día puntual (como el carrusel del Teatro San Martín) se respeta.
  · Solo cuando no quedan videos sin usar, los días que falten se cubren en este orden:
    1. **Foto real** de una obra de cliente o de un producto Tenaruz (carpetas de la sección 1), sin
       repetir fotos ya usadas (columna "Publicado" de las tablas de `temas.md`).
    2. **Carrusel informativo de productos Tenaruz** (familia o producto puntual, ver sección 4).
    3. Carrusel técnico o infografía (solo si no queda nada de lo anterior).
  · Al menos 1 post por semana tiene que ser de producto Tenaruz (puede ser un video donde se vea stock
    o producto, una foto o un carrusel).
  · (Hasta el 15/11 la regla era 3 videos por semana, lunes, miércoles y viernes.)
  · Por qué: el primer video ("Acompáñanos al depósito", 9/11) tuvo la tasa de interacción más alta de
    la página (26 %, 2 reacciones y 1 compartido con muy poco alcance) y los estudios de páginas de
    empresa ponen al video entre los formatos de más interacción. Revisar cada sábado con la sección 8:
    si los videos quedan abajo dos semanas seguidas, avisarle a Nicolás en el resumen (no cambiar la
    mezcla sin que él lo diga).
  · **Avisar en el resumen cuántos videos sin usar quedan.** Si no alcanzan para la semana siguiente
    completa (menos de 5), pedirle al equipo más videos en "Datos que necesito".
- Antes de cargar, revisar la cola (`list_posts` con status `scheduled`). Si quedan posts de la
  semana siguiente ya programados, completar solo los huecos y no pasar de 5.
- **Si la semana siguiente ya tiene sus 5 posts programados, no armar nada:** terminar con un
  resumen de una línea ("La semana del … ya estaba completa") y no adelantar la semana posterior.

## 3. Público, tono y lenguaje

- Público: arquitectos y estudios, instaladores y electricistas, constructoras, casas de
  electricidad y comercios, municipios (alumbrado público). Clientes finales en segundo plano.
- **Español rioplatense** (vos: "pedí", "consultanos", "fijate"). Profesional y directo, sin
  exagerar ni vender humo.
- **Términos que se usan en Argentina.** Sí: dicroica, tira LED, fuente switching, buña,
  cielorraso, dimmer para LED, titilar, parpadeo, perfil de aluminio, difusor, plafón, aplique.
  No: tecnicismos en inglés cuando hay palabra de acá ("flicker", "trailing edge", "wall washer",
  "downlight" sin explicar), ni nombres raros como "aplique bidireccional que lava hacia arriba".
  Si una métrica solo existe en inglés o con sigla (IRC, PstLM, SVM, L70), se explica en castellano.
- **Textos concretos, nada librado a interpretación (pedido de Nicolás, 12/11/2026).** Nicolás rechazó
  "Se ve la luz, casi no se ven las luces" y "baña la pared": son frases poéticas que el mercado no usa.
  · Títulos que digan qué es, con datos: "Un hall, 4 luces", "IP65 no es sumergible", "Fuente 24 V 5 A:
    para qué tiras sirve". No metáforas, no juegos de palabras, no frases que haya que pensar.
  · Nombrar el producto con el término de mostrador: tira LED (oculta), perfil de aluminio, mini spot,
    spot embutido, aplique, plafón, dicroica, reflector, estaca, fuente switching.
  · **Prohibido:** "en buña" y "balizas embutidas" (Nicolás, 12/11: las luces chicas de pared o escalera son
    "mini spots"), "baña / lava la pared", "luz rasante", "rozando la superficie", "capas de luz",
    "la luz acompaña", "se lee como textura", "luz que dibuja", "wall washer", "downlight", "grazing".
    En su lugar: "ilumina la pared de arriba hacia abajo", "marca el relieve", "luz general", "luz de acento".
  · En fotos de obra: numerar en la imagen cada luz que se ve (círculos amarillos) y explicar cada una en
    una línea con el nombre del producto. Ejemplo: `kit/ejemplos/foto_obra_numerada.py` y la pieza
    `semana-2026-11-09/04_obra_hall_v4.png` (aprobada por Nicolás: "mucho mejor").
  · **Estética "tipo Apple" para números y marcadores (Nicolás, 12/11/2026):** los círculos numerados van
    chicos y finos (40 px, blanco al 92 %, número en Inter 500 de 20 px, sombra suave), no amarillos
    gruesos; en la lista, el número dentro de un círculo de línea fina gris. Tipografía Inter / Inter
    Display (instaladas en `/usr/share/fonts/opentype/inter`), fondo negro puro y grises de Apple
    (#f5f5f7, #a1a1a6), con amarillo Pana (#ffce1f) en el antetítulo y en "Consultanos". Hasta que Nicolás diga lo contrario, aplicarlo a las fotos de obra y a las
    piezas con números; el resto del kit sigue con Archivo.

## 4. Qué temas sí y qué temas no

- **Prohibido lo trillado**, lo que sabe todo el mundo: luz cálida/neutra/fría básica, "el LED
  ahorra energía", "cambiá tus lámparas por LED", tips genéricos de decoración.
- **Sí:** temas de nicho, técnicos y accionables, que un profesional guarde o comparta.
  Ejemplos de nivel: IRC y R9, PstLM y SVM, L70/B50, carga mínima de transformadores y dimmers,
  ángulo de apertura, código IP, cálculo de fuentes, caída de tensión en tiras.
- Mirar `linkedin/temas.md`: **no repetir** temas ya publicados y tomar ideas del banco de temas.
- Pilares para variar: educación técnica, producto (solo con datos reales), obra y proyecto,
  venta a comercios y obra (cotizaciones). Ojo: la lista mayorista de Tenaruz dice **venta por bulto
  cerrado** ("para fraccionar, consultar"); no escribir "sin mínimo" hasta que Nicolás lo aclare.

### Productos Tenaruz (pedido de Nicolás, 6/11/2026)

- **Mostrar con el tiempo todos los productos Tenaruz.** Al menos 1 post de producto por semana, y
  2 si la semana anterior el de producto rindió igual o mejor que el resto.
- Formato a criterio: un carrusel de una familia y lo que resuelve (por ejemplo, todas las fuentes
  switching y cuál va con cada tira), o una sola pieza de un producto puntual.
- Estructura que funciona: el problema de obra que resuelve → el producto con su foto (de
  `kit/productos/` o del Drive) → 2 o 3 datos de la ficha que importan → dónde se usa → error común
  que evita → cierre "Escribinos por WhatsApp al 11 6288-3659 con la palabra LINKEDIN y te mandamos
  la lista" (la palabra sirve para que Pana cuente cuántas consultas llegan desde LinkedIn).
- **No publicar precios mayoristas** hasta que Nicolás lo autorice por escrito (el repo es público).
- Llevar la cuenta en la tabla "Rotación de productos Tenaruz" de `temas.md`: elegir primero las
  familias que nunca salieron.

## 5. Exactitud (lo más importante)

- Cada dato técnico tiene que ser correcto y verificable. Ante la duda, buscar en la web y usar
  fuentes serias (normas, fabricantes, organismos). Si no se puede verificar, no se publica.
- Valores normativos: aclarar de dónde salen (por ejemplo "referencia de la Unión Europea").
- **No inventar especificaciones de productos.** Datos confirmados de Pana:
  - Tenaruz: Bipin LED G9 6 W (3000/4000/6000 K); MR16 LED 12 V 5 W; dicroica GU10 dimerizable;
    Stick LED T45 E27; fuentes switching 12 V y 24 V; fuente TZ-FSLIM24-5A (entrada 175–250 V,
    salida 24 Vcc 5 A); amplificador para tiras DC 5–24 V con salida pico 12 A; estaca de aluminio GU10; apliques de exterior curvo y recto GU10 (IP65, clase I, hasta 7 W por lámpara),
    que se venden solos o con lámparas, como prefiera el cliente (Nicolás, 9/11/2026).
  - Dicroica LED GU10 7 W 4000 K (ficha del 9/11/2026): reemplaza halógena de 50 W, 100–240 V, 50/60 Hz,
    IRC 80, 38°, 25.000 h, LED SMD 2835, trabaja de -20 a +45 °C, Ø 50 × 54 mm, no dimerizable, IP20 (rótulo),
    garantía 6 meses.
  - Minispot fijo LED COB redondo negro 3 W 3000 K (TZ-SPOTFN-COB-3W-3K): 250 lm, 32 mA, 220–240 V, clase II,
    IP20, aluminio, 38°, 30.000 h, Ø 38 × 30 mm, hueco de 28 mm, incluye driver de 4,2 × 2,7 × 1,9 cm,
    garantía 6 meses.
  - TREFI (lámparas LED), TBCIN (tubos LED T8), Vonderk (spots empotrables, ej. SCL210 con fuente
    incluida), MAXILED (alumbrado público, líneas Eco 3 Flex y Eco Flex Pro).
  - Contacto de Pana para cierres de venta: 11 6288-3659 (usar con moderación).
- Si un post de producto necesita datos que no están acá (potencias, lúmenes, IP, precios), **no
  se arma**: se anota en el resumen final como "datos que necesito" para que Nicolás los pase.

## 6. Formato de los textos

- **Las dos primeras líneas son el gancho**: es lo único que se ve antes de "…ver más". Tienen que
  plantear un problema concreto de obra o un dato que sorprenda ("IP65 no es sumergible").
  Nada de arranques genéricos ("Hoy queremos contarte…").
- Largo: entre 1000 y 1500 caracteres en los posts técnicos (es la franja que más interacción
  junta); debates y fotos, más cortos. Párrafos cortos. Viñetas con "·".
- **3 hashtags** al final (ya no suman alcance, pero ayudan a ordenar). Sin emojis, o como mucho uno.
- **Sin links en el cuerpo del post** (en páginas de empresa pierden entre 25 y 40 % de alcance).
  Si hace falta un link, va en el primer comentario (`metadata.linkedin.firstComment`).
- Cierre con una pregunta concreta que se pueda contestar en una línea (los comentarios en la
  primera hora son lo que más empuja el alcance) o con "Guardalo para la próxima obra" en los
  carruseles (lo guardado pesa más que un "me gusta"). "Consultanos" cuando hay producto.
- **Ojo con los links automáticos de Buffer:** cualquier "palabra.palabra" pegada (como "1.er" o
  "2.º") se convierte en link. Escribir "primer", "segundo", etc. Después de crear cada post,
  revisar que en `metadata.annotations` no aparezca ningún `type: "url"` que no sea un link real.

## 7. Diseño de las infografías

### Cómo se arman (kit HTML, máxima calidad)

- **Desde el 5/11/2026 todas las piezas se arman con `kit/html_kit.py`.** Cada lámina es HTML de
  1080 × 1350 y Chromium la imprime a PDF con el **texto vectorial** (nítido a cualquier zoom; con el
  kit viejo de PIL el texto se veía "mordido"). También saca cada lámina en PNG a 2160 × 2700 y la
  portada en JPG. Ejemplo completo: `kit/ejemplos/carrusel_margenes_tenaruz.py`.
- `pana_style.py` y `carrusel.py` quedan solo como referencia de las piezas viejas: no usarlos.
- Tipografía Archivo en pesos fijos (`kit/fonts/Archivo-400.ttf` a `Archivo-800.ttf`); no usar la
  variable, porque Chrome la embebe como Type 3 y algunos visores la muestran mal.
- Revisar el resultado mirando el PDF (por ejemplo `pdftoppm -r 72`) y un recorte ampliado a 300 ppp.

### Carruseles PDF (formato principal)

- `render([láminas], "semana-AAAA-MM-DD/01_tema")` genera `01_tema.pdf`, los PNG y `01_tema_portada.jpg`.
  Subir al repo solo el PDF y la portada.
- 6 a 9 láminas, **una idea por lámina** y letra grande (se leen en el celular).
  · Lámina 1: el gancho, una frase grande y una imagen o número. Tiene que dar ganas de deslizar.
  · Láminas del medio: un paso, un dato o un error por lámina. Numeradas ("2/7") en una esquina.
  · Última: resumen en una línea + "Guardalo para la próxima obra" + CONSULTANOS.
- Temas que rinden en carrusel: paso a paso de cálculo, "5 errores en obra", checklists,
  comparaciones antes/después, cómo leer una ficha técnica.
- En Buffer va como documento: `assets: [{document: {url, title, thumbnailUrl}}]` con el PDF desde
  raw.githubusercontent y la portada JPG como `thumbnailUrl`. El `title` es lo que LinkedIn muestra
  arriba del carrusel: corto y claro. Confirmar en la respuesta `metadata.type: "carousel"` y
  `mimeType: "application/pdf"` (Buffer muestra `numPages: 0` hasta publicar; es normal).
- Después de que se publique el primer carrusel, revisar con `get_post` que haya quedado `sent` y
  sin `error`. Si falló, volver a infografías de una imagen y avisarle a Nicolás.

### Infografías de una imagen

- Misma lámina de `html_kit.py`, subida como el PNG de 2160 × 2700 (formato 4:5, doble resolución).
- Estilo: logo arriba a la izquierda, número o etiqueta arriba a la derecha, antetítulo, título de
  64–72 px, los 8 puntos del logo como recurso, contenido, pie con "Pana Iluminación" y
  "CONSULTANOS →".
- Alternar fondo hueso y fondo negro. Amarillo solo como acento.
- Gráficos y diagramas a escala real (si hay números, la ilustración tiene que respetarlos).
- **Revisar cada imagen mirándola** antes de subirla: nada superpuesto, nada cortado.
- Productos: usar las fotos de `kit/productos/` (ver sección 1). Ambientes: `kit/fotos/` con un velo
  oscuro para que el texto se lea.

### Que no parezca hecho por IA (pedido de Nicolás)

Nicolás marcó que una pieza "se sentía muy de IA". Lo que delata eso: listas con rayitas
divisorias en todas las piezas, etiquetas en mayúsculas espaciadas por todos lados, dos columnas
iguales, demasiado texto y ninguna imagen. Para que parezca de diseño:
- Una idea por pieza y poco texto. Si hay que explicar mucho, va en el texto del post.
- Variar la composición de semana a semana: foto a sangre con frase grande, número gigante,
  diagrama protagonista, comparación lado a lado. No repetir la misma grilla en todas.
- Usar las fotos de ambientes de `kit/fotos/` cuando el tema lo permita (siempre con un velo
  oscuro para que el texto se lea). Ejemplo: `kit/ejemplos/pieza_quienes_somos.py`.
- Usar los 8 puntos del logo como recurso gráfico (con el último en amarillo) en vez de la raya.
- Etiquetas en mayúsculas espaciadas: como mucho una por pieza.

## 7 bis. Videos (pedido de Nicolás, 9/11/2026)

- **De dónde salen:** carpetas de Drive "videos de Pana" `1liY7xWxTytcmyQZ-hR2rYvwPTUAtoN6L`,
  "Producción septiembre" `1VcWZn0jAh3qzQ6K5EW7VtcOIIy3phP-L` y "Producción noviembre" `1Mr4WjpbUydBycjjOIsrrIW49jm1hnx3u`. Se listan con `search_files` y `parentId`
  (paginar con `pageToken`) y hay que revisar las tres cada sábado por si el equipo sumó videos.
  "TENARUZ- versión larga" y "TENARUZ- versión corta" son el mismo video: se publica **solo la corta**
  (Nicolás, 16/11/2026). Son videos hechos por el equipo para LinkedIn (.mov de 20 a 40 MB). Se pueden
  publicar tal cual; no hace falta tapar nada que el equipo haya filmado a propósito.
- **Cómo se suben a Buffer:** el conector de Drive no baja archivos de más de 10 MB y este entorno no llega a
  los servidores de descarga de Drive, así que los videos **no pasan por el repo**. Buffer los toma directo
  del Drive con este link (el archivo tiene que estar compartido como "cualquier persona con el link"):
  `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`
  Desde el 12/12/2026 `create_post` toma los archivos por id: primero `upload_asset` con esa url (y `name` terminado en .mov),
  después `assets: [{video: {id, metadata: {title}}}]`. Lo mismo para las imágenes (url de raw.githubusercontent). Buffer guarda su copia. Confirmar en la respuesta que el asset
  figura como `video` con `durationMs` mayor que 0; si no, Buffer no pudo leerlo y no se programa.
- **No mover, renombrar ni borrar** un video de la carpeta hasta que su post figure `sent`: Buffer lo baja al
  publicar. Después de la hora de publicación, revisar con `get_post` que haya quedado `sent` y sin `error`.
- **Texto:** como la tarea no puede ver el video, el texto se basa en el nombre del archivo y en datos ya
  confirmados de Pana; no describir escenas, personas ni productos que no consten. Si el equipo deja en la
  carpeta un documento con una línea por video (qué se ve y qué producto aparece), usarlo para el texto.
  Si además deja una copia comprimida de menos de 10 MB, bajarla, mirar algunos cuadros (`ffmpeg`) y recién
  ahí escribir un texto más preciso.
- Formato del texto: corto (300 a 700 caracteres), gancho en la primera línea, sin links, 3 hashtags y cierre
  con la palabra LINKEDIN por WhatsApp cuando haya producto o stock.
- **Variar el ángulo del texto** entre videos aunque se parezcan (dos del depósito, por ejemplo): uno sobre
  stock y entregas, otro sobre el equipo, otro sobre un producto. Nunca copiar el texto de un video anterior.
- **Pedidos al equipo para que los videos rindan más** (repetirlos en el resumen mientras falten):
  · Una línea por video en un documento dentro de la carpeta: qué se ve y qué producto aparece.
  · Videos verticales u horizontales de 15 a 60 s, con lo más llamativo en los primeros 3 s.
  · Subtítulos o texto en pantalla si hablan: en LinkedIn casi todos los videos se ven sin sonido.
- Llevar la cuenta en la tabla "Videos" de `temas.md` (cuál se usó, fecha e id de Buffer). Elegir primero los
  que se relacionan con lo que mejor rindió (el depósito fue el mejor post de la página).

## 8. Medición: qué funciona en la página de Pana

Cada sábado, antes de elegir temas:
1. `list_posts` con status `sent`, `includeMetrics: true`, de las últimas dos semanas.
2. Anotar en `temas.md`, en la tabla de resultados, impresiones, alcance, reacciones,
   comentarios y compartidos de cada post (los de la semana anterior ya tienen datos firmes).
3. Repetir lo que funcionó: más del formato y del tipo de tema con más alcance e interacción;
   dejar de lado lo que quede abajo dos semanas seguidas. Contarlo en el resumen en una línea.

Ojo con sacar conclusiones con números chicos: con menos de 100 impresiones por post, una
diferencia de 10 o 20 es ruido. Mirar tendencias de varias semanas, no un post suelto.

Lo que dicen los estudios (resumen del 5/11/2026, ver detalle en `temas.md`):
- En páginas de empresa, los carruseles PDF tienen la mayor tasa de interacción (7 % contra 5,3 % de
  una imagen sola y 4,5 % de solo texto; Socialinsider 2026, 2,45 millones de posts de páginas).
- Las fotos con caras de personas rinden más que las piezas gráficas. El mejor post de Pana hasta
  ahora fue una foto real del depósito (91 impresiones, 2 compartidos).
- Los comentarios en la primera hora y que el equipo de Pana comparta el post desde su perfil
  personal multiplican el alcance: una página de empresa sola llega a muy poca gente.

## 8 bis. Lista semanal de prospectos

- Cada sábado, armar una lista de 15 a 20 casas de electricidad, distribuidores o instaladores de
  **una provincia o zona por semana** (rotar: CABA, GBA norte, GBA sur, GBA oeste, Córdoba, Santa Fe,
  Mendoza, Tucumán, etc.), sacada solo de datos públicos de la web (sitio propio, Google Maps,
  página de empresa en LinkedIn). Para cada uno: nombre, ciudad, rubro, web o página de LinkedIn y un
  primer mensaje sugerido, corto y sin vender (ver la sección "Prospección" del plan comercial).
- Guardarla como planilla de Google en el Drive de la cuenta ("Prospectos LinkedIn AAAA-MM-DD") con
  `create_file` y poner el link en el resumen. **No va al repo** (es público).
- El contacto lo hacen Nicolás o el equipo a mano desde su perfil: la tarea no escribe ni invita a nadie.

## 9. Paso a paso de cada sábado

1. Leer este archivo y `linkedin/temas.md`. Medir la semana anterior (sección 8).
2. Revisar la cola de Buffer y calcular las 5 fechas de la semana siguiente (lunes a viernes,
   11:00).
3. Elegir los temas, investigar y verificar los datos.
4. Escribir los textos y diseñar las infografías con el kit. Revisar cada imagen.
4 bis. Elegir el video de la semana (sección 7 bis) y armar su texto.
5. Subir las imágenes al repo: `add_repo benzprog/Email-Marketing` con acceso push, clonar,
   copiar a `linkedin/semana-AAAA-MM-DD/`, commit y push a `main`.
6. Programar en Buffer con `create_post`: `mode: customScheduled`, `schedulingType: automatic`,
   `dueAt` como `AAAA-MM-DDT11:00:00-03:00`, y la imagen en `assets` con su `altText` (o el carrusel
   como `document`, ver sección 7). Confirmar en la respuesta que la imagen figura en formato 4:5
   (`width: 2160` y `height: 2700`, o 1080 × 1350 en piezas viejas), o que el carrusel figura como `carousel` con `application/pdf`.
   Si la imagen no se lee, no programar ese post sin imagen: reintentar o reemplazarlo.
   **Confirmar también `status: "scheduled"`** en la respuesta: el 28/11 dos posts quedaron como `draft` al crearlos
   y no salieron (se detectó el 5/12).
7. Anotar la semana en `linkedin/temas.md` (fecha, hora, tema, formato, id de Buffer) y hacer push.
8. Terminar con un resumen corto: tabla de la semana (día, hora, tema, formato), qué rindió mejor la
   semana anterior, qué se verificó, y "datos que necesito" si hubo temas de producto que quedaron
   afuera o si hacen falta fotos reales.

## 10. Qué no hacer

- No publicar nada al instante (`shareNow`) salvo que Nicolás lo pida.
- No comentar, reaccionar ni interactuar con otras cuentas: eso va contra las reglas de LinkedIn.
- No borrar ni editar posts ya publicados.
- Si algo falla (Buffer desconectado, push rechazado), no dejar la semana a medias en silencio:
  programar lo que esté completo y explicar en el resumen qué faltó y por qué.
