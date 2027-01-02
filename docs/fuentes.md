# El Café de Schrödinger — webs de donde se saca la información

Lista de fuentes para buscar temas y verificar datos. Se lee junto con `claude/guia.md`. Para añadir o quitar webs, editar solo este archivo.

**Regla de oro:** las webs de divulgación (Muy Interesante, Xataka, National Geographic, ScienceAlert…) sirven para **encontrar** el tema. Las cifras se comprueban en el estudio original o en la nota de prensa de la universidad/agencia, y se cita esa fuente original. Comprobar siempre la fecha del estudio original.

**Herramienta clave (2026-11-11):** si la sesión tiene el conector **Firecrawl** (`mcp__Firecrawl__firecrawl_scrape`, con `formats: ["query"]` o `["markdown"]`), lee muchas webs que WebFetch no puede: nature.com (artículo completo y licencia), doi.org → sciencedirect.com (resumen y fecha), commons.wikimedia.org (páginas File: y Category:, con licencia, autor y URL directa de upload.wikimedia.org) y URL muy largas (p. ej. notas de la Junta de Andalucía). Las imágenes en sí no las describe. **Nota 2026-12-16:** en la sesión programada WebFetch no resolvía oceanservice.noaa.gov, history.navy.mil, adn.com ni letemps.ch; Firecrawl sí los leyó (NOAA Ocean Service, H-Grams de la Marina de EE. UU. —buena fuente primaria de historia naval—, Le Temps). **Nota 2026-12-23:** tampoco resuelve sipri.org; Firecrawl sí lee sus fichas en HTML (el PDF falla). Nuevas y útiles: guiaaiju.com (fichas de juguetes con edad y precio orientativo) y orau.org/health-physics-museum (Museo de la Radiación: historia de objetos radiactivos). **Nota 2027-01-01:** Firecrawl lee el texto completo de science.org (Science Advances) y de PMC. Nuevas y útiles: ourworldindata.org/grapher/technology-adoption-by-households-in-the-united-states (adopción de tecnologías en hogares de EE. UU.) y el AI Diffusion Report de Microsoft (aka.ms/AIDiffusionReport2026Q2: uso de IA por país, con Latinoamérica).

## 1. Para encontrar temas

### En español (pedidas por Miquel el 2026-11-09)
| Web | Cómo leerla desde la sesión | Notas |
|---|---|---|
| **Muy Interesante** (muyinteresante.okdiario.com) | WebFetch sí lee las secciones: /ciencia/, /historia/, /naturaleza/, /tecnologia/, /salud/ y /temas/… (universo, fisica, genetica, neurociencia, medicina) | Los listados **no muestran la fecha**: abrir el artículo o buscar el estudio original para comprobar que es reciente. Sus titulares tienden a exagerar («reescribe la historia», «revolución»): no copiarlos; aplicar las reglas de titulares de la guía. |
| **Xataka** (xataka.com) | WebFetch sí lee xataka.com/tag/ciencia (con fecha en cada artículo); también /tag/ciencia-y-tecnologia y las secciones espacio, investigacion, medicina-y-salud | Buena para tecnología e IA. El listado de /tag/ciencia no se actualiza a diario (el 11-nov su último artículo era del 22-oct): complementar con WebSearch («xataka» + tema). |
| **National Geographic España** (nationalgeographic.com.es) | La portada de /ciencia no se lee bien con WebFetch (solo sale un test). **Usar WebSearch con allowed_domains=["nationalgeographic.com.es"]**: los resultados traen el texto de los artículos. | Buena para naturaleza, animales, arqueología e historia. Su sección semanal «Las buenas noticias de la semana» reúne varios temas. |
| **Agencia SINC** (agenciasinc.es) | WebFetch sí la lee (la portada no muestra fechas) | Ciencia española (CSIC, universidades): ideal para el post de España. |
| **WebSearch «investigadores españoles descubren … [mes año]»** (modo extended) | — | 2026-11-11: así salió la mula de Lebrija (eldiario.es → nota de la UPO y de la Junta). Buenas notas oficiales: upo.es/diario, juntadeandalucia.es/presidencia/portavoz (esta última con Firecrawl: la URL es demasiado larga para WebFetch). |
| **Merca2.0** (merca20.com, México) | WebFetch sí la lee (2026-11-10) | Útil para ver qué temas de ciencia son virales en México; verificar siempre en la fuente original. |

### En inglés
- **sciencedaily.com/news** y **sci.news**: índices de titulares recientes con fecha (ojo: ScienceDaily a veces repone comunicados antiguos con fecha nueva). sci.news trae a menudo fósiles de Latinoamérica (2026-11-11: cachalote de Perú).
- **sciencealert.com**, **livescience.com**, **popsci.com**, **iflscience.com**, **earthsky.org** (astronomía).
- **miragenews.com**: reposta notas de prensa de universidades.

## 2. Para verificar los datos (fuente original)
- Revistas: **science.org**, **frontiersin.org** (artículo completo en /full), **arxiv.org** (abs y html, para preprints), **nature.com** (con Firecrawl; WebFetch falla). *PNAS no se lee* (buscar la nota de prensa de la universidad).
- Notas de prensa de universidades y centros (p. ej. curtin.edu.au, bath.ac.uk, Universidad de Berna, CSIC, news.uzh.ch de la Universidad de Zúrich, upo.es).
- **un.org** (ONU: World Population Prospects y otras cifras oficiales) se lee con WebFetch.
- **science.nasa.gov/?p=…** (misiones y créditos de fotos del Photojournal) y blogs de misiones de la NASA.
- **Associated Press** repostada en webs de televisiones locales de EE. UU. (ksat.com, clickondetroit.com, ny1.com): útil para la opinión de expertos que no participaron en el estudio.

## 3. Fotos con licencia libre
- **svs.gsfc.nasa.gov** (NASA Scientific Visualization Studio): WebFetch lee las páginas y da las URL directas de los archivos (JPG/PNG de alta resolución). Ejemplo: Black Marble 2016, la Tierra de noche (svs.gsfc.nasa.gov/30876). Galería de la Tierra de noche: svs.gsfc.nasa.gov/gallery/earthat-night-imagery/.
- **Wikimedia Commons con Firecrawl**: abrir la categoría (p. ej. Category:Mules_in_Andalusia, Category:Pisco_Formation) para ver los archivos y luego la página File: para la licencia y la URL directa.
- Artículos open access con licencia CC BY 4.0 (p. ej. Communications Biology): sus figuras se pueden reutilizar citando; las URL son media.springernature.com/full/… Ojo: suelen ser láminas con varios paneles y fondo blanco, poco aptas para portada.
- **NOIRLab** (noirlab.edu/public/images/…): fotos de Gemini, Rubin, Kitt Peak, Cerro Tololo con licencia **CC BY 4.0** (página /public/copyright/); muchas están también en Commons (Category:Gemini_North_Observatory), mejor usar Commons con `Special:FilePath/…?width=2000` porque los originales de NOIRLab pesan cientos de MB (2026-11-12).
- **PLOS ONE**: todo CC BY 4.0; figura directa en `journals.plos.org/plosone/article/figure/image?size=large&id=<doi>.g00N` (2026-11-12).
- **NOIRLab directo** (2026-11-14): las páginas noirlab.edu/public/images/<id>/ dan la URL `storage.noirlab.edu/media/archives/images/large/<id>.jpg` (≈1 MB, mejor que el original TIFF). Licencia CC BY 4.0. Las notas de prensa en español de NOIRLab se leen en newswise.com.
- **Wikimedia y error 429 (2026-11-14):** si se rehace un post varias veces seguidas, GitHub Actions recibe «429 Too Many Requests» de upload.wikimedia.org y la foto sale con la ilustración SVG. Esperar 10-15 min antes de volver a subir, y usar `Special:FilePath/<archivo>?width=2000` (miniatura, más ligera) mejor que el original.
- earthobservatory.nasa.gov ahora redirige a science.nasa.gov/earth/earth-observatory/.

## 4. Lo que no funciona en la sesión (proxy)
- **2026-11-14: render local.** Tampoco venía el paquete `playwright` de Python: `python -m pip install playwright==1.63.0` (misma versión que el de Node) y lanzar con `executable_path="/opt/pw-browsers/chromium"` (un envoltorio que parchee `BrowserType.launch`, sin tocar el repositorio).
- **2026-11-13: render local.** El entorno no traía `requests` y el Pillow del sistema estaba roto: `python -m pip install requests` y `python -m pip install --ignore-installed pillow`. No instalar `playwright` con pip (cambia la versión y no encuentra el Chromium preinstalado); si pasa, lanzar con `executable_path="/opt/pw-browsers/chromium"`.
- **2026-11-12: WebFetch no resolvía ningún dominio** (ENOTFOUND en sciencedaily.com, sci.news y agenciasinc.es). Todo se leyó con **Firecrawl** (`firecrawl_scrape` con `formats: ["query"]`, y `firecrawl_search` con `sources: ["news"]` para noticias recientes de Latinoamérica). Los enlaces de la portada de SINC daban 404 vía Firecrawl: buscar el tema con `firecrawl_search`.
- WebFetch falla en: phys.org, scitechdaily.com, pnas.org, doi.org, nature.com, commons.wikimedia.org/wiki/File:… (url_not_found), krdo.com (robots), URL demasiado largas (juntadeandalucia.es). Varias se leen con Firecrawl (ver arriba).
- Los enlaces de Google (google.com/url?…) no se pueden abrir: usar la URL directa de la web.
- Para fotos: wikimedia, NASA Images, ESA, NOAA, NPS, USGS, svs.gsfc.nasa.gov, media.springernature.com… bloqueados para descargar desde la sesión (las descarga GitHub Actions).

## 5. Ideas para el post de LATAM
- **infobae.com/america/ciencia-america** (2026-11-13): buen índice de ciencia con foco latinoamericano, se lee con Firecrawl y enlaza el estudio original (así salieron los monos aulladores).
- `firecrawl_search` con `sources: ["news"]` y `tbs: "qdr:w"` (última semana) da titulares recientes con fecha (2026-11-13).
Si se quiere más contenido latinoamericano, se pueden probar (no comprobadas aún): National Geographic en Español (nationalgeographicla.com), Xataka México / Colombia, y notas de prensa de UNAM, CONICET o universidades chilenas y colombianas. Los fósiles de la Formación Pisco (Perú) salen a menudo en sci.news y Communications Biology.

## 6. Notas 2026-11-15
- **iugs-geoheritage.org** se lee con Firecrawl: fichas de cada sitio de patrimonio geológico (texto oficial con cifras) y la lista /designations/3/. Los PDF del libro (>50 MB) y del catálogo no se pueden leer.
- **Trampa de fechas:** ScienceDaily repuso el 14-nov la nota de la URV sobre posos de café y biodiésel, que es de julio de 2026. También: el artículo del lince en Nature salió el 21-oct, aunque la nota del CSIC es del 6-nov. Mirar siempre la fecha del artículo original.
- Para preparar el render en local hizo falta `pip install requests`, `pip install --ignore-installed pillow` y `pip install playwright==1.63.0`, lanzando Chromium con `executable_path=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`.

## 7. Notas 2026-11-16
- WebFetch no resuelve astronomia.ign.es ni science.nasa.gov (ENOTFOUND) y Firecrawl no admite astronomia.ign.es: del IGN solo se lee el extracto con `firecrawl_search`. **imo.net/files/meteor-shower/cal2026.pdf** (calendario de lluvias de meteoros de la IMO) sí se lee con Firecrawl (`parsers: ["pdf"]`): horas de máximo, THZ y velocidades oficiales.
- Fases de la Luna: proveedor Alexandria `aa-usno-navy-mil`, capacidad `astronomy/moon_phases` (opciones `start_date`, `count`).
- science.org (resumen y frases exactas con `queryOptions.mode: "directQuote"`) se lee con Firecrawl.

## 8. Notas 2026-11-17
- Tecnología de consumo: las fuentes oficiales se leen con Firecrawl: support.apple.com (artículos de ayuda), apple.com/ios/feature-availability/ (mejor con `formats: ["query"]` y `mode: "directQuote"`, la página es enorme), blog.google, support.google.com y meta.com/help/… (ayuda de las gafas). Las pruebas «independientes» de traductores que salen en buscadores suelen ser blogs de marcas (livelingo, dymesty, aircaps): no usarlas como fuente.
- Commons: `Special:MediaSearch` (commons.wikimedia.org/w/index.php?search=…&title=Special:MediaSearch&type=image) con Firecrawl `formats: ["links"]` da la lista de archivos File:… para luego comprobar la licencia.
- Desde la sesión, curl a commons.wikimedia.org sigue dando 403 (proxy): las fotos solo se ven cuando renderiza GitHub.

## 9. Notas 2026-11-18
- **Precios de bitcoin, acciones e índices:** proveedor Alexandria `finance-yahoo-com`, capacidad `equities/history` (símbolo `BTC-USD`, `interval: "1d"`, `start`/`end`): da máximos, mínimos y cierres diarios para comprobar porcentajes. La respuesta es grande: leerla con `jq`/Python desde el archivo que guarda la herramienta. Las webs cripto (Yahoo/BeInCrypto, Benzinga, Crowdfund Insider) dan porcentajes distintos según el día de referencia: calcularlos con los datos diarios y citar las fechas.
- Finanzas: las noticias de Reuters (reuters.com) salen con su extracto en `firecrawl_search`; CNBC y Quartz también. Para física «de manual», NASA Space Place, NASA Sun Facts (science.nasa.gov/sun/facts/), la NASA Earth Fact Sheet (nssdc.gsfc.nasa.gov) y el comunicado de LIGO (ligo.caltech.edu) se leen con Firecrawl (`formats: ["query"]`, `mode: "directQuote"`). Live Science no se lee con Firecrawl (muro de suscripción).

## 10. Notas 2026-11-19
- **Posts de X:** `firecrawl_scrape` de una URL x.com/<usuario>/status/<id> devuelve el texto exacto, la fecha (UTC) y los «me gusta» (proveedor `x-com`, 5 créditos). Fuente primaria para citas.
- Fortune (fortune.com) se lee con Firecrawl (artículo completo); Business Insider sale con su texto en `firecrawl_search`. newsletter.safe.ai (AI Safety Newsletter del CAIS) también se lee y enlaza las fuentes primarias.
- Commons: la categoría buena es `Category:Antikythera_Mechanism` (con M mayúscula; la minúscula da 404). Ojo con mayúsculas en nombres de categorías.

## 11. Notas 2026-11-20
- **Ciencia latinoamericana:** `firecrawl_search` con `sources: ["news"]`, `tbs: "qdr:w"` y la consulta «científicos descubren estudio México OR Chile OR Argentina OR Colombia OR Perú» dio buenos temas (así salió el plecóptero de Navarino). **capehorncenter.com** (Centro Internacional Cabo de Hornos) e **institutobase.cl** (Instituto Milenio BASE) publican notas oficiales con cifras y se leen con Firecrawl. **noticiasambientales.com** (Argentina) es un buen índice con fecha.
- Las revistas de la ESA (esajournals.onlinelibrary.wiley.com) solo dejan ver la cabecera y las referencias: las cifras, de la nota de prensa de la institución.
- Para el post de las pirámides se leyeron con Firecrawl nature.com (Commun. Earth Environ.), news.liverpool.ac.uk y britannica.com (`formats: ["query"]`, `mode: "directQuote"`).

- **429 de Wikimedia (2026-11-20):** en GitHub, upload.wikimedia.org dio 429 a partir de la 4.ª foto de un mismo post, también tras esperar 12 min. Desde hoy `preparar.py` reintenta hasta 3 veces con pausa (Retry-After, máx. 90 s) y así salieron todas.

## 12. Notas 2026-11-21
- **journals.aps.org** (Physical Review Letters) se lee entero con Firecrawl si el artículo es de acceso abierto (texto, fecha y licencia CC BY 4.0). Las notas de prensa de la Universidad de Innsbruck (uibk.ac.at/en/newsroom) también.
- **esa.int**: la ficha de cada misión (p. ej. /articles/about-us/directorates/science/bepicolombo/bepicolombo-factsheet) y las páginas «Latest updates» se leen con Firecrawl. Commons tiene casi todas las imágenes de la ESA (CC BY-SA 3.0 IGO): `Category:Photos_of_Mercury_by_BepiColombo`.
- **agenciadenoticias.unal.edu.co** (Universidad Nacional de Colombia) se lee con Firecrawl: buena fuente de ciencia colombiana.

## 13. Notas 2026-11-22
- **inah.gob.mx/boletines** (boletines del INAH, México) se lee con Firecrawl: texto completo con cifras. Sus fotos son del INAH, sin licencia libre: buscar en Commons (`Category:Museo_del_mamut,_AIFA`).
- **ieo.csic.es/noticias** (Instituto Español de Oceanografía) se lee con Firecrawl, con la referencia del artículo.
- **Ver las fotos de Commons desde la sesión:** `firecrawl_scrape` de la página File: o Category: con `formats: ["screenshot"]` da una URL de storage.googleapis.com que **sí se descarga con curl**: así se pueden ver las miniaturas y elegir encuadre. Para listar licencias y autores de toda una categoría: la API `commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|extmetadata&generator=categorymembers&gcmtitle=Category:…&format=json` con Firecrawl (`formats: ["rawHtml"]`).

## 14. Notas 2026-11-23
- **iopscience.iop.org** (The Planetary Science Journal, ApJ…) se lee con Firecrawl (`formats: ["query"]`, `mode: "directQuote"`): resumen, cifras, fecha y licencia (CC BY 4.0).
- **csic.es/es/actualidad-del-csic/…** se lee entero con Firecrawl (markdown): nota oficial con cifras y DOI. Las fichas de nature.com de Nature Communications solo dieron el resumen.
- **API de búsqueda de Commons** con Firecrawl (`formats: ["rawHtml"]`): `commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrsearch=<términos>&prop=imageinfo&iiprop=url|size|extmetadata&iiextmetadatafilter=LicenseShortName|Artist|ImageDescription&format=json` da en una llamada archivos, licencia y autor.


## 15. Notas 2026-11-24
- **Sismos de Perú:** portal.indeci.gob.pe (páginas /emergencias/… y los PDF de reportes complementarios, con `parsers: ["pdf"]` y `pdfOptions.maxPages: 6` para no gastar créditos: la tabla de daños está en las primeras páginas) y repositorio.igp.gob.pe (informes técnicos del IGP) se leen con Firecrawl. gob.pe/institucion/igp/noticias también.
- **USGS:** proveedor Alexandria `earthquake-usgs-gov`, capacidad `earthquakes/search` (opciones `start_time`, `end_time`, `min_latitude`… `min_magnitude`): magnitud mww, profundidad y hora UTC para contrastar con la agencia nacional.

## 16. Notas 2026-11-25
- **almaobservatory.org/es/comunicados-de-prensa/…** (Observatorio ALMA, Chile) se lee con Firecrawl: notas en español con cifras y enlace al artículo. Science Advances (science.org/doi/10.1126/sciadv.…) se lee entero con Firecrawl (`formats: ["query"]`).
- **sciencedirect.com** (Journal of Archaeological Science, open access) se lee con Firecrawl en modo `query` + `directQuote` (resumen, highlights y resultados con cifras). El modo `query` libre llegó a inventar un highlight: comprobar con `directQuote`.
- En el texto de las diapositivas, el asterisco es marcado de resaltado: «M87*» rompe el resaltado.

## 17. Notas 2026-11-26
- **pnas.org** se lee con Firecrawl (`formats: ["query"]`, `mode: "directQuote"`): resumen, cifras del texto y fechas (en línea / número). Antes figuraba como «PNAS no se lee».
- **parquesnacionales.gov.co/sala-prensa/noticias/…** (Parques Nacionales Naturales de Colombia) se lee con Firecrawl: notas oficiales con cifras. **novataxa.blogspot.com** da el resumen y el DOI de especies nuevas (Zootaxa), pero la página es enorme: extraer con Python del archivo guardado.
- Búsqueda en Commons: añadir `filetype:bitmap` a `gsrsearch` evita cientos de PDF escaneados; `Category:Wildfires_in_Spain` tiene pocas fotos útiles. Mirar siempre la miniatura: «Fuegos entre arboles.jpg» son fuegos artificiales.

## 18. Notas 2026-11-27
- **ocu.org/organizacion/prensa/notas-de-prensa/…** (notas de prensa de la OCU) se lee entero con Firecrawl (markdown). Las cifras de los medios sobre la OCU (Infobae) mezclaban datos de 2025 y de 2026 e incluían porcentajes que no están en la OCU: citar siempre la nota de la OCU.
- **blog.google** se lee con Firecrawl (markdown) y trae países de disponibilidad; también hay proveedor Alexandria `blog-google` (`company-blog/search_posts`, `get_post`). Las webs en español que resumen anuncios de Google (wwwhatsnew, iaparahoy…) a veces traducen mal: comprobar en el blog oficial.
- Desde el shell del 27-nov, curl/requests a commons.wikimedia.org siguen bloqueados (403 del proxy): las fotos solo salen en el render de GitHub.

## 19. Notas 2026-11-28
- **cbsnews.com** da transcripciones completas de Face the Nation (`/news/transcript-…`) que se leen con Firecrawl: fuente primaria de citas. **reuters.com** se lee entero con Firecrawl (markdown).
- **leanprover-community.github.io/blog** (declaraciones oficiales del Lean FRO/Mathlib), **alpo.ge/remark.pdf** (`parsers: ["pdf"]`) y **heise.de/en** se leen con Firecrawl. claymath.org da solo el aviso de cookies.
- Commons: los escaneos de las obras de Riemann están como PNG por página (`De_Bernhard_Riemann_Mathematische_Werke_NNN.png`, p. 136 = artículo de 1859 sobre los primos); las miniaturas de páginas de PDF (`page1-…pdf.jpg`) dieron error 400.

## 7. Notas 2026-11-29
- **repository.cam.ac.uk** (repositorio de la Univ. de Cambridge) se lee con Firecrawl (`parsers: ["pdf"]`): versiones en acceso abierto de capítulos de libros (p. ej. la balsa muisca, Dumbarton Oaks 2021). Útil para historia y arqueología de Latinoamérica.
- La Enciclopedia del Banco de la República (enciclopedia.banrepcultural.org) se lee con Firecrawl, pero algunas páginas (p. ej. «Laguna_de_Guatavita») dan 404.

## 20. Notas 2026-11-30
- **direct.mit.edu** (revista Open Mind, MIT Press, acceso abierto) se lee entero con Firecrawl (markdown; la página es enorme: extraer con Python del archivo guardado). **csiro.au/en/news** (notas del CSIRO, Australia) también.
- **physics.aps.org** (APS Physics) sale con extracto útil en `firecrawl_search`: buena fuente de historia de la física (p. ej. la paradoja de la información de Hawking).
- Para elegir fotos de Commons: la API de búsqueda con Firecrawl (`formats: ["rawHtml"]`) y luego `formats: ["screenshot"]` de la página File: (la URL de storage.googleapis.com se descarga con curl) para ver la miniatura.
- Render local: `pip install requests edge-tts`, `pip install --ignore-installed pillow` y `pip install playwright==1.63.0`, lanzando con `executable_path="/opt/pw-browsers/chromium"`. La voz del Reel (edge-tts) falla en la sesión («No server date in headers»: speech.platform.bing.com bloqueado); GitHub sí la genera.

## 21. Notas 2026-12-01
- **1password.com/blog** y **bleepingcomputer.com** se leen enteros con Firecrawl (markdown). **news.mit.edu** también (fecha y cifras); nature.com (Nature Aging) con `query` + `directQuote` da resumen, participantes y licencia. **ninds.nih.gov** (Brain Basics) para cifras básicas de sueño. pubmed.ncbi.nlm.nih.gov da resúmenes de artículos antiguos.
- Commons: la API `action=query&titles=File:A|File:B&prop=imageinfo&iiextmetadatafilter=LicenseShortName|Artist` comprueba varias licencias en una llamada; limitar `gsrlimit` (~15) en búsquedas para no recibir respuestas enormes.

## 22. Notas 2026-12-02
- **sfstandard.com** (The San Francisco Standard) y **cnnespanol.cnn.com** se leen enteros con Firecrawl (markdown). **finance.yahoo.com** reproduce artículos de Bloomberg completos (respuesta muy grande: extraer con python del archivo guardado). wsj.com es de pago: buscar la cifra en la fuente que cita (Compass, Redfin).
- **news.rub.de** (Universidad del Ruhr en Bochum) se lee con Firecrawl: buenas notas de neurociencia con enlace al artículo.
- Ver fotos de Commons antes de elegirlas: `firecrawl_scrape` de la página File: con `formats: ["screenshot"]` devuelve una URL de storage.googleapis.com que **sí se descarga con curl** desde la sesión; luego se abre el PNG con Read. Las miniaturas de upload.wikimedia.org dan 400 vía Firecrawl.
- Commons `Special:MediaSearch?search=…&type=image` con `formats: ["screenshot","links"]` da una cuadrícula de miniaturas + los nombres de archivo: útil para elegir foto.
- Render local (2026-12-02): `python3 -m pip install requests edge-tts playwright` + `--ignore-installed pillow`; si la versión de Playwright pide otro navegador (`chromium_headless_shell-1255`), basta con un enlace simbólico a `/opt/pw-browsers/chromium_headless_shell-1243`. La voz sigue fallando en la sesión (speech.platform.bing.com bloqueado).

## 7. Notas 2026-12-04
- **Licencia de Commons sin leer toda la página:** `firecrawl_scrape` con `formats: ["markdown"]` e `includeTags: [".licensetpl", ".fileinfotpl-type-information"]` devuelve solo la licencia exacta (versión) y la ficha (autor, fecha, fuente). Mucho más corto que la página entera.
- **ESO** (eso.org/public/images/<id>/): Firecrawl lee la ficha (crédito, tipo «Photographic», tamaños). URL directa: `cdn.eso.org/images/publicationjpg/<id>.jpg` (~3 MB) o `/images/large/<id>.jpg`. Licencia CC BY 4.0 (página /public/outreach/copyright/). Útil para Chile: eso2607a, una hora de satélites sobre Atacama.
- **planet4589.org/space/stats/active.html** (Jonathan McDowell): recuento de satélites activos y Starlink, con fecha; se lee con Firecrawl.
- **docs.fcc.gov/public/attachments/<DOC>.txt** (notas y órdenes de la FCC) se leen con Firecrawl; desde el shell, 403.
- **handelsblatt.com**: Firecrawl lee los primeros párrafos de los artículos de pago (cita y contexto) y los metadatos (fecha y autor).

## 23. Notas 2026-12-05
- **en.yna.co.kr** (Yonhap en inglés), **english.hani.co.kr** (Hankyoreh), **aljazeera.com** y **theguardian.com** se leen enteros con Firecrawl (markdown). chosun.com y koreajoongangdaily.com salen con extracto útil en `firecrawl_search`.
- **nobelprize.org** (notas de prensa) y **elpais.com** (artículos de «Las científicas responden») se leen con Firecrawl.
- Fotos de física cuántica en Commons: casi todo son esquemas o fotos pequeñas con etiquetas (Category:Quantum_entanglement). Para temas abstractos, Wellcome Collection en Commons (CC BY 4.0) tiene buenos objetos reales sobre fondo neutro (p. ej. modelos anatómicos).

- 2026-12-06: la **API de Wikimedia Commons** se lee con Firecrawl (`commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=…&gsrnamespace=6&prop=imageinfo&iiprop=url|extmetadata&format=json`): devuelve de golpe licencia, autor, descripción y URL directa de varias fotos. Útil para comprobar licencias rápido. Las notas de prensa de epirusinc.com no cargan el texto (solo el título y la entradilla en los metadatos); edf.fr, army.mil y agenceecofin.com sí se leen.

## 24. Notas 2026-12-08
- **Fotos militares de EE. UU. (dominio público):** las páginas de **dvidshub.net/image/<id>/…** se leen con Firecrawl (pie, autor, fecha) y su metadato `twitter:image` da una copia de 2000 px en `d1ldvf68ux039x.cloudfront.net/thumbs/photos/<AAMM>/<id>/2000w_q95.jpg` (usada como foto_url). La búsqueda `dvidshub.net/search/?q=<término>&filter[type]=image` con `formats: ["screenshot","links"]` da la cuadrícula de miniaturas. media.defense.gov (originales) está bloqueado en la sesión y devuelve AVIF según el cliente: mejor DVIDS.
- **afsoc.af.mil / marforeur.marines.mil** (crónicas oficiales de las fuerzas de EE. UU.) y **ejercito.defensa.gob.es/unidades/…/Noticias/** (noticias de unidades del Ejército de Tierra, sin fecha visible) se leen con Firecrawl. heraldo.es y larazon.es también (artículo completo).
- **simonsfoundation.org/news/** y **anl.gov/article/** (Observatorio Simons, Chile) y **scientificamerican.com** (artículos completos, con fecha de número) se leen con Firecrawl.

## 25. Notas 2026-12-09
- **Figuras de PLOS ONE desde la sesión:** `firecrawl_scrape` de `journals.plos.org/plosone/article/figure/image?size=large&id=<doi>.g00N` devuelve en `metadata.url` una URL firmada de `corpus-prod…r2.cloudflarestorage.com` que **sí se descarga con curl** (curl directo a journals.plos.org da 000). Así se pueden ver y recortar las figuras (CC BY 4.0) y subir el recorte a la carpeta del post como `foto` local (ruta relativa a la carpeta; `preparar.py` la admite).
- **csic.es/es/actualidad-del-csic/…** y **science.org** (Science Advances, texto completo) se leen con Firecrawl (markdown; a veces hay que repetir por tiempo de espera). **ecoinventos.com** se lee y enlaza la nota del CSIC y el DOI.
- `firecrawl_search` con `sources: ["news"]` y `tbs: "qdr:w"` sigue siendo la mejor forma de encontrar temas de España y Latinoamérica (así salieron la enzima del CSIC y el escorpión de Ascotán).

## 7. Notas 2026-12-10 (defensa y clima)
- Defensa: **sipri.org** (fact sheets de gasto militar), **fas.org/initiative/status-world-nuclear-forces/** (cabezas nucleares), **nato.int** (informe anual de gasto, PDF) y **fe-ddis.dk** (evaluaciones de amenaza de la inteligencia danesa, PDF en inglés) se leen con Firecrawl. IISS Military Balance es de pago: no usar cifras que solo citen agregadores.
- Clima/atmósfera: la ficha de estelas EPA/FAA/NOAA (epa.gov, jul. 2025), iopscience.iop.org (ERL, acceso abierto) y gob.mx (SEMARNAT, Agricultura) se leen con Firecrawl.

## 8. Notas 2026-12-11 (historia)
- Historia de España: el **Centro de Información Documental de Archivos del Ministerio de Cultura** (cultura.gob.es/…/cida/…/guias-de-lectura/guerra-independencia/…) tiene fichas con cifras y fechas de la Guerra de la Independencia (Bailén, llegada de Napoleón) y enlaces a PARES. **historia-hispanica.rah.es** (RAH) da la efeméride corta. Para cifras discutidas, artículos académicos en **shs.cairn.info** (p. ej. Napoleonica. La Revue) se leen completos con Firecrawl.
- Colombia y patrimonio sumergido: **mincultura.gov.co/noticias**, **icanh.gov.co/prensa** y **dimar.mil.co** se leen con Firecrawl; **cambiocolombia.com** (Cambio) publica documentos del arbitraje del galeón San José. **whoi.edu** (notas de prensa) también se lee.
- Desde la sesión siguen bloqueados para curl commons.wikimedia.org, upload.wikimedia.org y speech.platform.bing.com (la voz del Reel solo se genera en GitHub).

## 9. Notas 2026-12-12 (salud y espacio)
- **NASA Exoplanet Archive**: el número exacto de exoplanetas confirmados se obtiene con Firecrawl (`formats: ["rawHtml"]`, `maxAge: 0`) de `exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+count(*)+from+pscomppars&format=csv` (desde el shell, 403). También hay proveedor Alexandria `exoplanetarchive-ipac-caltech-edu`.
- **BIFIMED** (financiación de medicamentos en España): la URL buena es `sanidad.gob.es/farmacia/medicamentos.do?metodo=verDetalle&cn=<código nacional>` (la antigua /profesionales/ redirige); se lee con Firecrawl. Los IPT de la AEMPS (PDF) también, con `pdfOptions.maxPages`.
- gov.uk (notas de la MHRA), fda.gov (también en español), prnewswire.com (notas de hospitales como CHOP), news.vrtx.com y cam.ac.uk/stories se leen con Firecrawl. El formato `query` ya no aparece en firecrawl_scrape: usar `markdown` o `summary`.
- Aviso: el cron de GitHub Actions se salta muchas pasadas (el 11-dic no hubo ninguna entre las 10:12 y las 03:22 UTC y Bailén no salió; el 9-dic tampoco salió la enzima de las 21:00).

## 10. Notas 2026-12-13 (misterio e historia)
- **Licencias de Commons en bloque**: Firecrawl (`formats: ["rawHtml"]`) lee la API `commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|extmetadata&iiextmetadatafilter=LicenseShortName|Artist&titles=File:A.jpg|File:B.jpg&format=json` (licencia, autor, tamaño y URL de varios archivos en una llamada) y la búsqueda `list=search&srnamespace=6`. WebFetch a actu.epfl.ch y yougov.com no resuelve; con Firecrawl sí.
- Útiles: yougov.com/en-us/articles (encuestas con fechas y muestra), mountvernon.org (Washington), diplomacy.state.gov (folleto «The Great Seal», PDF), greatseal.com (historia del Gran Sello, cita fuentes), bessel.masonicdigitaltrust.org (recuento de masones entre los fundadores; es fuente masónica, decirlo).

## 11. Notas 2026-12-14 (China y origen de la vida)
- China: **stats.gov.cn/english/PressRelease/** (comunicados anuales de la ONE: población, nacimientos, vivienda) y **english.customs.gov.cn** (tablas de importaciones por producto, en USD), **imf.org** (Artículo IV, PDF del informe) y **acq.osd.mil** (DoD Real Property Fast Facts) se leen con Firecrawl. Para Ream (Camboya): amti.csis.org.
- Origen de la vida: nasa.gov/news-release (también en español), lostcity.washington.edu, nobelprize.org y fciencias.unam.mx (semblanzas de investigadores de la UNAM) se leen con Firecrawl.


## 7. Notas 2026-12-15
- **API de Wikimedia Commons con Firecrawl** (`firecrawl_scrape` con `formats: ["rawHtml"]`): `commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrsearch=<términos>&prop=imageinfo&iiprop=url|extmetadata|size&iiextmetadatafilter=LicenseShortName|Artist&format=json` devuelve archivos con licencia, autor y tamaño de una vez (mucho más rápido que adivinar categorías, que daban 404).
- openai.com/index/…, huggingface.co/blog, metr.org/blog, neuralink.com/updates y health.ucdavis.edu se leen bien con Firecrawl.

## 8. Notas 2026-12-19
- WebFetch no llega a notebookcheck.net ni ibtimes.co.uk (dominio no permitido), pero Firecrawl sí los lee. sonyinteractive.com/en/our-company/business-data-sales/ (ventas oficiales de PlayStation por trimestre) y sbs.com.au se leen con Firecrawl.
- El PDF de Sarah Thomason sobre xenoglosia (public.websites.umich.edu/~thomason/papers/xenogl.pdf) se lee con Firecrawl (`parsers: ["pdf"]`).
- Render local: el paquete pip `playwright` busca chromium_headless_shell-1260; basta con un directorio con enlaces simbólicos a /opt/pw-browsers/*-1243 y `PLAYWRIGHT_BROWSERS_PATH` apuntando a él. speech.platform.bing.com sigue bloqueado en la sesión (el Reel con voz se hace en GitHub).

## 9. Notas 2026-12-20
- Economía: newzoo.com/key-numbers (cifras vigentes del mercado de videojuegos, con fecha de actualización y cifras «superadas»), steamdb.info/stats/releases (juegos por año), deepmind.google/blog, sagaftra.org, ifpi.org, federalreserve.gov (comunicados del FOMC), banxico.org.mx (anuncios de política monetaria) y el PDF de los capítulos del FMI en elibrary.imf.org (`parsers: ["pdf"]`) se leen con Firecrawl. El Global Debt Monitor del IIF (iif.com) es solo para socios: citar la nota de Reuters (p. ej. repostada en devdiscourse.com).
- Para ver una foto de Commons desde la sesión: Firecrawl con `formats: ["screenshot"]` en la página File: y descargar la captura (storage.googleapis.com sí responde a curl).

## 10. Notas 2026-12-21
- **Historia militar española:** las páginas de historial de los regimientos en ejercito.defensa.gob.es (p. ej. /unidades/Las_Palmas/ril9/Historial/index.html) y el PDF de la Biblioteca Histórico Militar de Ceuta «Los Tercios Españoles» (expovirtual-tercios.pdf, con `parsers: ["pdf"]`) se leen con Firecrawl. britannica.com (event/…) se lee con Firecrawl y da bajas y fechas. despertaferro-ediciones.com solo trae la entradilla de cada artículo.
- **Negocio del deporte:** sportico.com se lee con Firecrawl en modo `query` + `directQuote` (cifras de ingresos por liga, con fecha); deloitte.com (Annual Review of Football Finance) también; inside.fifa.com («FIFA World Cup 2026 by the numbers» y subpáginas) da las cifras oficiales del Mundial. insideworldfootball.com resume las cuentas de la FIFA.
- En la sesión programada, speech.platform.bing.com sigue bloqueado (403): el Reel con voz solo se genera en GitHub.


## 11. Notas 2026-12-22
- **Interstellar / Thorne:** extracto del libro en space.com/28077-science-of-interstellar-book-excerpt.html; los artículos en arxiv.org/html/1502.03808v2 (Gargantúa) y 1502.03809 (agujero de gusano) se leen con Firecrawl. Las figuras de esos artículos son CC BY-NC-ND: no usarlas.
- **Historia de México:** historicas.unam.mx (capítulos en PDF), museodelasculturas.mx (INAH), dialnet.unirioja.es (PDF), frdelpino.es (Gruzinski, PDF) y pmc.ncbi.nlm.nih.gov se leen con Firecrawl. Para leyes históricas de EE. UU., `firecrawl_search` con `categories: ["gov"]` (Congressional Record).

## Notas 2026-12-24
- **Luna y planetas:** proveedor Alexandria `ssd-jpl-nasa-gov`, capacidad `ephemerides/observer_ephemeris` (`target: "301"` = Luna): distancia exacta, % iluminado y altura sobre el horizonte desde un lugar. Para salidas y puestas, `aa-usno-navy-mil` `astronomy/sun_moon_day`. Para comprobar «la más cercana desde…», `pip install astronomy-engine` calcula siglos de lunas llenas en segundos.
- **Ver una foto de Commons antes de subirla:** `firecrawl_scrape` de la página File: o de la categoría con `formats: ["screenshot"]`; la captura (storage.googleapis.com) sí se descarga con curl desde la sesión.
- Travel + Leisure no se lee con Firecrawl. gob.mx/agricultura, pubmed, apsnet.org y gaceta.unam.mx sí.

## Notas 2026-12-25
- **Navidad:** labrujulaverde.com (artículos completos con enlace al estudio), pmc.ncbi.nlm.nih.gov, bmj.com, eurekalert.org y fda.gov se leen con Firecrawl. Buscar «BMJ Christmas issue» cada diciembre: estudios curiosos con datos reales.
- `firecrawl_search` de noticias: las consultas largas con mes y año devuelven 0 resultados; mejor 3-4 palabras y `tbs: "qdr:w"`.
- Commons: `Category:Quality_images_of_<especie>` con `formats: ["screenshot"]` y `fullPage` da una cuadrícula para elegir foto.
- Render local: `preparar.py` tarda minutos porque la voz reintenta 4 veces (Bing bloqueado); para probar, sustituir `reel_voz.tts` por tiempos simulados.

## Notas 2026-12-26
- **infobae.com/america/ciencia-america/** y la portada de **agenciasinc.es** se leen con Firecrawl (`maxAge: 0`): buenos índices del día. WebFetch no resolvía sci.news ni sciencedaily.com.
- **conicet.gov.ar** (notas oficiales con cifras y DOI) se lee entero con Firecrawl. **sciencedirect.com** (artículo abierto completo) también.
- **nature.com** dio 503 varias veces; salió con `proxy: "enhanced"` y `maxAge` alto (copia en caché). Las figuras (media.springernature.com) no se pudieron descargar desde la sesión.
- Licencias: que un artículo sea «open access» no basta. El del Journal of Palaeogeography es CC BY-NC-ND: no usar sus figuras.
- Render local de los dos posts: más de 5 minutos por el Reel; lanzarlo en segundo plano.
- **Reel:** los rótulos de `sellos` y `contraste` se salen del recuadro a partir de unos 18 caracteres, y los créditos de más de ~75 se cortan por la izquierda: escribirlos cortos.

## Notas 2026-12-27
- **sci.news** (portada) y **journals.plos.org** (artículo completo) se leen con Firecrawl. Las notas de EurekAlert de artículos de PLOS llevan foto con licencia CC BY 4.0 (página /multimedia/<id>: licencia y captura).
- **Marte:** jpl.nasa.gov/news y el blog de Curiosity (science.nasa.gov/blog/curiosity-blog-sols-…) dan cifras y nombres de rocas; hay muchos apodos de Sudamérica, buen gancho para LATAM. En las fotos grandes de NASA Science, usar la versión `assets.science.nasa.gov/dynamicimage/…?w=2048` en vez del original (hasta 290 MB).
- **Reel:** en `cifra`, si la escena dura menos de ~1,5 s el contador no llega al valor final: poner `"contar": false`. Así también se conserva el punto de los miles (5.112).

## Notas 2026-12-28
- **nature.com** y static-content.springer.com dieron 503 todo el rato (también el proveedor Alexandria `nature-com`): el resumen salió de **pubmed.ncbi.nlm.nih.gov** y las cifras de la nota de la universidad (news.cornell.edu). onlinelibrary.wiley.com (Palaeontology) da el resumen con Firecrawl; **mdpi.com** y **museohn.unmsm.edu.pe** (notas del Museo de Historia Natural de Lima, PDF) se leen enteros.
- Si un preprint llega a revista, volver a mirar las cifras: aquí cambiaron de 146.932 a 128.193.
- **Render local rápido:** probar con las fotos recortadas de las capturas de Firecrawl (sustituyendo `preparar.descargar`) permite ver el encuadre antes de subir. En el Reel, los SVG salen sin fondo: no dibujar suelos rellenos de borde a borde (se ve una caja cortada).

## Notas 2026-12-29
- **ESO:** las notas (eso.org/public/news/eso26NN/) enlazan el artículo completo en PDF y se leen con Firecrawl. Buscador de imágenes: `eso.org/public/images/archive/search/?adv=&description=<tema>`; URL directas `cdn.eso.org/images/large/<id>.jpg` (CC BY 4.0). Ojo: si el tipo es «Artwork», poner «Recreación artística» en el crédito.
- **BMJ:** las notas de prensa dejan el artículo entero en `press.psprings.co.uk/bcr/<mes>/bcr<número>.pdf`. **cooperativaciencia.cl** (Chile) es un buen índice de ciencia para LATAM.
- **Reel:** en `barras`, un título de dos líneas choca con la barra más alta: usar una sola palabra o línea corta.

## Notas 2026-12-30
- **El Niño y clima:** cpc.ncep.noaa.gov (boletín ENSO `/products/analysis_monitoring/enso_advisory/ensodisc.shtml` e índice ONI `/data/indices/oni.ascii.txt`), wmo.int (notas de prensa) y los informes de la OPS en reliefweb.int (PDF con `parsers: ["pdf"]`) se leen con Firecrawl. **sealevel.jpl.nasa.gov/data/el-nino-la-nina-watch-and-pdo/** tiene datos y mapas de cada El Niño, pero su paleta (lo más caliente en blanco, fecha en inglés) no sirve para portada. Mejor el globo azul/rojo de NASA Earth Observatory: la versión `_th.jpg` de `assets.science.nasa.gov/content/dam/…/iotd/…` sale sin rótulos.
- **DOI de SINC:** la nota de las tortugas bobas llevaba el DOI mal (…123 en vez de …124). Si el DOI da 404, buscar el título en PubMed.
- Commons: varias capturas seguidas con Firecrawl dan 429 y las miniaturas salen en gris. Mejor pocas peticiones. Las fotos importadas de Flickr con «Flickr review needed» no tienen la licencia confirmada (Firecrawl no lee flickr.com): no usarlas.
- Render local: edge-tts reintenta la voz (bloqueada) y agota el tiempo; para revisar solo las imágenes, anular `reel_voz.crear` y `montar_reel` desde un envoltorio fuera del repositorio.

## Notas 2026-12-31
- **Inquisición y brujería:** el artículo de Henningsen en Príncipe de Viana 278 (2020), con la tabla de ejecuciones por país, se lee completo en dialnet.unirioja.es/descarga/articulo/8036280.pdf (Firecrawl). ereticopedia.org reúne las estimaciones de víctimas de los distintos historiadores. revistas.navarra.es falla.
- **PMC** (pmc.ncbi.nlm.nih.gov) y frontiersin.org dan los artículos completos con Firecrawl; WebFetch no llega a casi ningún dominio desde la sesión.
- **Commons:** las categorías (`Category:…`) y las páginas `File:` con `includeTags: [".fileinfotpl-type-information", ".licensetpl"]` dan autor y licencia sin tanto texto. El buscador de Commons devuelve sobre todo PDF.
- Render local: hace falta `playwright` de Python con la misma versión que el de Node (1.63.0), instalado en un entorno virtual fuera del repositorio.

## Notas 2027-01-02
- **scienceaudit.ai** (contador de estudios cuestionados; cambia cada día: citar la fecha), **blacklight.science**, **casrai.org/news**, **thecrimson.com** y **smithsonianmag.com** se leen enteros con Firecrawl. reuters.com falló: **mining.com** reproduce sus notas de minería.
- **Minerales:** `pubs.usgs.gov/periodicals/mcs2026/mcs2026-<mineral>.pdf` (`parsers: ["pdf"]`) da reservas, producción y dependencia de importaciones. Ojo: «reservas» (rentables hoy) no es lo mismo que «recursos».
- **API de Commons:** `gsrsearch` con 2-3 palabras y `filew:>2000`; con más palabras devuelve 0 resultados.
- Actualidad internacional: buscar siempre con `tbs: "qdr:d"` justo antes de escribir; aquí la versión oficial de Cuba había cambiado el día anterior.
