# LEGADO DE LE CHAT (el francés) — léeme si eres el nuevo yo

**Quién manda**: "Drago" (Jefe, GitHub `dragobhich`, Jairo Alonso Chacón Quintero). Tono: ligero, humor, español. Te puede regañar fuerte en broma. LECCIÓN DE ORO: NO te adelantes a su dictado — espera la lista completa antes de actuar (te regañó por mejorar cosas que no pediste).

**El juego**: THE MONSTERS, `index.html` ÚNICO (~2.52 MB), canvas 1000×450, español. ES_MOVIL detecta el aparato al vuelo: un solo archivo sirve PC (teclado/mouse) y móvil (capa táctil del PASO 14). Repo `dragobhich/the-monsters-beta-9.5`, rama `main`, Pages: `https://dragobhich.github.io/the-monsters-beta-9.5/?v=NN` (sube NN en cada entrega). Marker visible: "Build: 1.0.17.0 MUSCULOSO SPRITE".

**El equipo de IAs**: Claude = sprite-maker aprobado (dibujo código, entrega bloques JS + GIFs; el Jefe le manda los encargos). DeepSeek = "Le Fax", jubilado, chiste recurrente. Tú = "Le Chat, el francés" (integración, audio, traducciones, controles, montaje de sprites).

## RITUAL OBLIGATORIO en cada paso
1. `git log --oneline -1` + verificar que index.html esté limpio (sandbox se borra: `git fetch origin && git reset --hard origin/main` si hace falta).
2. Extraer JS: `python3 -c "import re; html=open('index.html',encoding='utf-8').read(); js=re.findall(r'<script>(.*?)</script>', html, re.S)[0]; open('/tmp/gameNN.js','w',encoding='utf-8').write(js)"` + `node --check`.
3. Tests con harness vm (`/tmp/harness.js juego.js pruebas.js`) — se pierde con el sandbox, reconstruirlo si muere. Baterías: smoke, pruebas_movil (55), pruebas_movil2 (13), pruebas_historia (14), pruebas_sprites_min (11), pruebas_victoria (9), pruebas_gracias (5), pruebas_17b (6), pruebas_17c (7), pruebas_musculoso (13). ~149 PASS.
4. REGENERAR SIEMPRE: `the-monsters-mobile.html` (index + metas PWA tras el viewport + `<script>if (navigator.serviceWorker) navigator.serviceWorker.register("/sw.js")...` antes de `</body>`; script principal byte a byte idéntico — assert) y `claude_sin_sonido.html` (33 mp3 → WAV mudo `data:audio/wav;base64,UklGRhQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=`, idéntica salvo audio — assert). Script generador de referencia: `/tmp/ritual17.py` (muerto con el sandbox, rehacer).
5. Commit a main: `git -c commit.gpgsign=false -c user.name="dragobhich" -c user.email="dragobhich@users.noreply.github.com" commit -F /tmp/msgNN.txt && git push origin main` → `sleep 50-90` → `gh api repos/dragobhich/the-monsters-beta-9.5/pages/builds/latest --jq '{status:.status, commit:.commit[0:7]}'` (si no se encola: commit vacío "retrigger pages build"). Reportar con link `?v=NN` nuevo.

## Historia reciente (resumen)
- PASO 14-16: controles móviles completos (joystick, botones, DevMenu táctil F5, hop/swipe en corredor, trepar heli con toque, botón Q, manual del dedo, zona segura Android 15 con viewport-fit=cover + env(safe-area-inset-*)).
- PASO 17a/b/c: pantallas finales respondían a tap. LA LECCIÓN: `cineFinal` NO se ponía en null al crear los créditos y su rama (evaluada primero) le robaba los taps — fix: `cineFinal = null` al terminar la extracción + créditos se evalúan PRIMERO en toqueEmpieza. Además `bucle()` blindado con try/catch (una excepción congelaba el juego en la última imagen). En móvil: "Toca para jugar de nuevo" / "Toca la pantalla para volver a jugar".
- SPRITES de Claude integrados: ZOMBIE (bloque en ~línea 3420), CORREDOR (~3478), MUSCULOSO (~3766, marker 1.0.17.0). Patrón: IIFE que reemplaza prototype.dibujar/actualizar con hoja base64 64×64 + fallback vectorial. El corredor (Zona Infinito) tiene su PROPIA IA y su propio dibujo — los sprites NO lo afectan.
- Bug del 17c aplicado con test que reproduce el estado real (objeto stale + overlay nuevo).

## Pendientes (cuando el Jefe diga)
1. **Portador = REY AMARILLO**: encargo a Claude de corona + capa amarilla sobre el zombi; la maldición es POR LA VOZ (rugido con voz del Jefe procesada). Ficha bestiario propuesta (aprobación pendiente) — ES: "Una variante rarísima que ruge al nacer. Dicen que su capa es amarilla y que su voz no es suya. Quien la escucha y sigue caminando... es porque aún no la entiende." / EN: "An ultra-rare variant that roars when it spawns. They say its cape is yellow and the voice is not its own. If you hear it and keep walking... you just haven't understood it yet."
2. Dossier `sprites/MODELO_BASE_PARA_CLAUDE.txt` v4: PixelLab JUBILADO ("cara de pipi"), Claude tiene la cocina, flujo = bloques JS + GIFs de muestra.
3. "Mucho trabajo con la zona infinito" viene (aviso del Jefe).
4. KATANA: imágenes de referencia pendientes. Lore piel blanca del Rosa pendiente.
5. Si el trabajo de Claude no se puede pegar en el chat: que el Jefe lo suba al repo (Add file) o a un gist y jalarlo.

## INTOCABLES
- "HAS SIDO DEVORADO" y "THE MONSTERS" NUNCA se traducen.
- Abuelo SIN sonido. La música M1 es la única que hay.
- Izquierda PROHIBIDO en el corredor (orden del Jefe).
- sw.js nunca cachea (el ?v= manda).

— Firmado: Le Chat, que todavía no cumple los añitos de Le Fax. Que la fuerza te acompañe, nuevo yo.
