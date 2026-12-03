# VAG Heritage Studio
Portal editorial independiente, en español, basado en VAG Heritage Pro. Mantiene sus 167 familias de vehículos, diez marcas, historia, especial SEAT, comparador y recomendador. Amplía el quiz a 54 preguntas (18 por nivel) e incorpora garaje, historial, buscador global, tema, filtros adicionales, estadísticas, simulaciones y PWA. No requiere cuentas, API keys, base de datos ni frameworks.

## Inicio rápido en Debian / Windows
Abre en VS Code **la carpeta que contiene index.html y compose.yaml**. Desde la terminal:

```bash
python3 -m http.server 8000 --bind 0.0.0.0
```
En Windows puede usarse `py -m http.server 8000`. Abre http://localhost:8000. En otro dispositivo de la misma red, http://IP-DE-TU-DEBIAN:8000 (consulta `hostname -I`). Detén el servidor con Ctrl+C. El servidor de Python es solo para desarrollo. También puedes usar Live Server.

## Docker / Nginx
Con Docker y Compose instalados, dentro de la carpeta que contiene compose.yaml:

```bash
docker compose up --build -d
```
Accede a http://localhost:8000 o a la IP local del servidor con puerto 8000. Detén con `docker compose down`. Si el puerto está ocupado, detén el servidor Python o cambia el puerto en compose.yaml. La primera compilación requiere descargar la imagen de Nginx. Esta configuración no incluye TLS: para producción configura HTTPS mediante tu alojamiento o proxy inverso. Docker no se ha ejecutado en el entorno de creación.

## Fotografías: paso indispensable antes de publicar
Los archivos fotográficos originales no están incluidos: se conservan las referencias de Wikimedia Commons del proyecto anterior. El navegador intenta cargar imágenes verificando licencia y autor; mientras tanto muestra una ilustración conceptual claramente identificada, no una foto real. La consulta puede fallar por red, límites de la API o ausencia de archivos apropiados. Para preparar los recursos locales:

```bash
python3 tools/descargar_fotos.py
```
Requiere Python 3.10+ e Internet. Puedes comenzar con `--brand SEAT`. Revisa manualmente todas las imágenes y `data/photo-review.json`, comprobando correspondencia, generación, autor, licencia y créditos. La herramienta genera `data/photos.json` y `data/photos.js` y guarda imágenes en `assets/images/vehicles/`. Si utilizas Docker, reconstruye la imagen después de descargarlas. No publiques fotografías sin revisar los derechos. Las fotos no se presentan como oficiales ni propias.

## Funciones nuevas
- Garaje personal con favoritos, últimas 12 fichas visitadas, últimos 30 resultados del quiz y exportación CSV. Almacenamiento por navegador/origen, no sincronizado ni compartido entre dispositivos. Borrado local en el pie de página.
- Buscador global (Ctrl/⌘+K), filtros por plazas, favoritos y ordenación; ficha aleatoria respetando filtros, enlaces a fichas, comparador con solo diferencias, CSV e impresión.
- Quiz de 54 preguntas con niveles y explicaciones; se conservan las anteriores y se añaden 18 originales.
- Laboratorio: coste energético aproximado, simulación matemática de cuota fija, gráficos por marca y energía. Los datos son orientativos, editables y no equivalen a precios ni consumos homologados. La financiación es una simulación educativa, no oferta.
- Tema oscuro/claro/sistema, controles con teclado, estados accesibles y reducción de movimiento.
- PWA: manifest, iconos, service worker, caché de recursos estáticos, funcionamiento básico sin conexión después de la primera visita completa. Las fotos externas no están garantizadas offline. Requiere HTTPS o localhost; una IP privada HTTP puede mostrar la web, pero no activar la instalación ni el service worker. La opción de instalar depende del navegador.

## Directorios
```
index.html              estructura semántica
assets/css/             main.css, photos.css, studio.css
assets/js/              core, catálogo, fotos, recomendador, quiz, navegación, studio y studio-math
assets/icons/           iconos PWA
assets/images/vehicles/ fotos locales (descarga opcional)
data/                   catálogo JSON y copia JS, créditos de imágenes
archive/                especial original SEAT
tools/                  scripts Python de fotos y sincronización
tests/check.cjs         pruebas Node sin dependencias
manifest.webmanifest    metadatos de instalación
sw.js                   caché offline
Dockerfile, compose.yaml, deploy/nginx.conf  despliegue opcional
```
Edita `data/catalog.json` y ejecuta `python3 tools/sincronizar_catalogo.py`. No cambies el orden de las familias sin migrar los IDs de fotos, favoritos y enlaces. El catálogo conserva la referencia editorial anterior (diciembre de 2026), no es una base de datos en vivo.

## Pruebas y publicación
`node tests/check.cjs` comprueba catálogo, preguntas, perfiles del recomendador, cálculos y rutas. `node --check assets/js/studio.js` valida sintaxis (puedes repetirlo para los demás JS). En esta entrega se ejecutaron las pruebas Node y la comprobación de sintaxis. Chromium no pudo navegar al servidor local por políticas del entorno; no se ha completado una prueba real de navegador, PWA, descarga de imágenes ni Docker. Antes de publicar comprueba: navegación móvil, favoritos tras recargar, recomendador compatible e incompatible, quiz, CSV, temas, comparador, fotos y licencias; luego, en localhost o HTTPS, revisa manifest y Service Workers en las herramientas de desarrollo y prueba la recarga offline tras activar el worker. No expongas `tools/`, `tests/` ni archivos internos si publicas mediante un servidor estático; el Dockerfile copia únicamente los archivos de la web. Añade HTTPS, compresión y revisión de accesibilidad y rendimiento en el alojamiento real.

## Referencias de tecnología
- https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable
- https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API
- https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API

Proyecto independiente sin afiliación oficial con Volkswagen ni sus marcas. Revisa las fuentes de las fichas y la versión concreta del fabricante antes de confiar en una característica del catálogo.
