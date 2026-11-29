"""Reel con voz en off («formato explicativo», pedido por Miquel el 29-nov-2026).

Voz gratuita de Microsoft (edge-tts) con tiempos por palabra, subtítulos palabra a palabra arriba
y escenas animadas (fotos con zoom, ilustraciones, cifras que cuentan, barras, listas, sellos)
sincronizadas con lo que se dice. Termina con la llamada: pregunta como comentario + «Seguir».

Campo opcional "reel_voz" en post.json (si falta, se narra el texto de las diapositivas):
{
 "voz": "en-US-BrianMultilingualNeural", "velocidad": "+8%",
 "pregunta": "¿Triunfo humano o de la máquina?",
 "bloques": [
   {"texto": "Este problema lleva *167* años sin resolverse…",       # lo que se dice; *x* = palabra en recuadro
    "visual": {"tipo": "cifra", "valor": "167", "texto": "años sin resolver"}},
   {"texto": "…", "visuales": [                                       # varias escenas en un bloque:
       {"tipo": "imagen", "diapositiva": 2},                          #   empiezan en su palabra "al"
       {"tipo": "barras", "al": "versión", "items": [{"etiqueta": "17 millones", "valor": 17000000},
                                                      {"etiqueta": "113.000", "valor": 113000, "al": "corta"}]}]}
 ]
}
Tipos de visual: imagen (diapositiva N o foto local), svg (dibujo propio 1080x900), cifra, barras, lista,
sellos (estilo "ok"/"no"), contraste (2 items), llamada (se añade sola al final).
Comunes: titulo, fuente, al (palabra donde empieza), zoom (0.08 por defecto). Los items pueden llevar "al".
"""
import asyncio, base64, difflib, json, mimetypes, os, pathlib, re, subprocess, unicodedata

AQUI = pathlib.Path(__file__).resolve().parent
VOZ = "en-US-BrianMultilingualNeural"   # elegida por Miquel el 29-nov-2026
VELOCIDAD = "+8%"
FPS = 25
HANDLE = "@elcafedeschrodinger"

def norm(s):
    return re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))

def limpiar(t):
    return t.replace(" ", " ").replace("*", "").replace("_", " ")

def pregunta_del_pie(pie):
    for par in reversed([p.strip() for p in (pie or "").split("\n") if p.strip()]):
        if par.endswith("?") and len(par) < 140:
            return par
    return "¿Qué opinas?"

def bloques_de(post):
    rv = post.get("reel_voz") or {}
    if rv.get("bloques"):
        bl = [dict(b) for b in rv["bloques"]]
    else:  # sin guion propio: se narran las diapositivas sobre su foto o su dibujo
        bl = [{"texto": d["texto"], "visual": {"tipo": "imagen", "diapositiva": i, "fuente": d.get("fuente")}}
              for i, d in enumerate(post["diapositivas"], 1)]
    preg = rv.get("pregunta") or pregunta_del_pie(post.get("pie", ""))
    ult = bl[-1].get("visuales") or [bl[-1].get("visual", {})]
    if not any(v.get("tipo") == "llamada" for v in ult):
        bl.append({"texto": f"{preg} Te leo en los comentarios.", "visual": {"tipo": "llamada"}})
    return bl, preg

async def tts(texto, voz, velocidad, destino):
    import edge_tts
    ultimo = None
    for intento in range(4):
        try:
            c = edge_tts.Communicate(texto, voz, rate=velocidad, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
            audio, bounds = bytearray(), []
            async for ch in c.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    bounds.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
            if audio and bounds:
                destino.write_bytes(audio)
                return bounds
        except Exception as e:  # el servicio a veces corta la conexión (1006): reintentar
            ultimo = e
        await asyncio.sleep(15 * (intento + 1))
    raise RuntimeError(f"la voz no se pudo generar: {ultimo}")

def alinear(palabras, bounds):
    """Tiempo de cada palabra del guion a partir de los WordBoundary (que a veces agrupan «17 millones»)."""
    sub = []
    for o, d, tx in bounds:
        parts = tx.split(); L = sum(len(x) for x in parts) or 1; acc = o
        for x in parts:
            dd = d * len(x) / L; sub.append((acc, dd, x)); acc += dd
    A = [norm(w) for w in palabras]; B = [norm(x) for _, _, x in sub]
    tm = [None] * len(A)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            tm[blk.a + k] = sub[blk.b + k][:2]
    for i in range(len(A)):
        if tm[i] is None:
            prev = next((tm[k] for k in range(i - 1, -1, -1) if tm[k]), (0, 0))
            nxt = next((tm[k] for k in range(i + 1, len(A)) if tm[k]), None)
            t0 = prev[0] + prev[1]; t1 = nxt[0] if nxt else t0 + .3
            tm[i] = (t0, max(t1 - t0, .12))
    return tm, sub[-1][0] + sub[-1][1]

def uri(p):
    p = pathlib.Path(p)
    return f"data:{mimetypes.guess_type(str(p))[0] or 'image/jpeg'};base64," + base64.b64encode(p.read_bytes()).decode()

def preparar_datos(post, carpeta, tmp):
    rv = post.get("reel_voz") or {}
    bloques, preg = bloques_de(post)
    # palabras (con marca de clave) y texto locutado
    palabras, de_bloque = [], []
    for b, bl in enumerate(bloques):
        texto = bl["texto"].replace(" ", " ")
        for m in re.finditer(r"\*([^*]+)\*|(\S+)", texto):
            if m.group(1):
                for w in m.group(1).split():
                    palabras.append({"w": w, "k": True}); de_bloque.append(b)
            else:
                palabras.append({"w": m.group(2).replace("*", ""), "k": False}); de_bloque.append(b)
    # pegar puntuación suelta («clave*.» → la palabra anterior)
    limpio = []
    for p, b in zip(palabras, de_bloque):
        if limpio and not norm(p["w"]) and p["w"] in ".,:;?!…":
            limpio[-1][0]["w"] += p["w"]; continue
        limpio.append((p, b))
    palabras = [p for p, _ in limpio]; de_bloque = [b for _, b in limpio]
    locucion = " ".join(limpiar(bl["texto"]) for bl in bloques)
    mp3 = tmp / "voz.mp3"
    bounds = asyncio.run(tts(locucion, rv.get("voz", VOZ), rv.get("velocidad", VELOCIDAD), mp3))
    tm, fin_audio = alinear([p["w"] for p in palabras], bounds)
    for p, (t, d), b in zip(palabras, tm, de_bloque):
        p["t"], p["d"], p["b"] = round(t, 3), round(d, 3), b
    # visuales con su instante de inicio
    def instante(palabra, b, desde):
        objetivo = norm(palabra)
        for p in palabras:
            if p["b"] == b and p["t"] >= desde - 1e-6 and norm(p["w"]).startswith(objetivo):
                return p["t"]
        return None
    visuales = []
    for b, bl in enumerate(bloques):
        ps = [p for p in palabras if p["b"] == b]
        b0, b1 = max(ps[0]["t"] - .15, 0), ps[-1]["t"] + ps[-1]["d"]
        lista = bl.get("visuales") or [bl.get("visual") or {"tipo": "imagen", "diapositiva": min(b + 1, len(post["diapositivas"]))}]
        n = len(lista); desde = b0
        for i, v in enumerate(lista):
            v = dict(v)
            t0 = instante(v["al"], b, desde) if v.get("al") else None
            v["t0"] = round(t0 - .1 if t0 is not None else b0 + (b1 - b0) * i / n, 3); desde = v["t0"]
            for it in v.get("items", []) or []:
                if isinstance(it, dict) and it.get("al"):
                    it["t"] = instante(it["al"], b, v["t0"])
            if v.get("tipo") == "llamada":
                ts = instante("comentarios", b, v["t0"])
                v["t_seguir"] = (ts + .8) if ts else v["t0"] + 3.5
            # imágenes: diapositiva N (su foto descargada o, si no, su dibujo) o foto local
            if v.get("tipo") == "imagen":
                d = post["diapositivas"][int(v.get("diapositiva", 1)) - 1] if v.get("diapositiva") else v
                foto = d.get("foto")
                if foto and pathlib.Path(foto if pathlib.Path(foto).is_absolute() else carpeta / foto).exists():
                    ruta = pathlib.Path(foto if pathlib.Path(foto).is_absolute() else carpeta / foto)
                    v["src"] = uri(ruta); v.setdefault("foto_pos", d.get("foto_pos", "center"))
                    if d.get("credito"): v.setdefault("credito", d["credito"])
                elif d.get("svg"):
                    v["tipo"] = "svg"; v["svg"] = d["svg"]
            visuales.append(v)
    for k, v in enumerate(visuales):
        v["t1"] = visuales[k + 1]["t0"] if k + 1 < len(visuales) else fin_audio + 2
    return {"palabras": palabras, "visuales": visuales, "dur": round(fin_audio + 2.2, 2), "pregunta": preg, "handle": HANDLE}, mp3

async def capturar(datos, carpeta_frames, anton):
    from playwright.async_api import async_playwright
    html = (AQUI / "reel_voz.html").read_text(encoding="utf-8").replace(
        "__ANTON__", "data:font/woff2;base64," + base64.b64encode(anton).decode())
    pagina = carpeta_frames.parent / "reel_voz.html"; pagina.write_text(html, encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto(pagina.as_uri())
        await pg.evaluate("d => init(d)", datos)
        await pg.wait_for_timeout(500)
        n = int(datos["dur"] * FPS)
        for i in range(n):
            await pg.evaluate(f"render({i / FPS})")
            await pg.screenshot(path=str(carpeta_frames / f"{i:05d}.jpg"), type="jpeg", quality=88)
        await b.close()
    return n

def crear(post, carpeta, tmp, destino, anton):
    """Genera destino (mp4 1080x1920 con voz). Lanza excepción si algo falla (preparar.py usa entonces el Reel sin voz)."""
    tmp = pathlib.Path(tmp); frames = tmp / "frames_voz"; frames.mkdir(parents=True, exist_ok=True)
    datos, mp3 = preparar_datos(post, carpeta, tmp)
    asyncio.run(capturar(datos, frames, anton))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(frames / "%05d.jpg"),
                    "-i", str(mp3), "-af", "apad", "-shortest", "-c:v", "libx264", "-profile:v", "high",
                    "-pix_fmt", "yuv420p", "-crf", "21", "-preset", "medium", "-r", "30",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", str(destino)], check=True)
    return datos["dur"]
