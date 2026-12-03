# VAG Heritage Pro
Portal editorial independiente en español. 167 familias de vehículos, 10 marcas, comparador, historia, 36 preguntas y recomendador. Sin frameworks, claves, registro ni base de datos. El portal funciona con HTML/CSS/JS estáticos; no necesita PHP, aunque puede servirse con PHP, Apache, Nginx o Live Server.

## Abrir en Windows (VS Code)
1. Extrae toda la carpeta ZIP y ábrela en Visual Studio Code.
2. Abre `index.html` con Live Server (o con el navegador). Alternativamente, desde la terminal: `php -S localhost:8000` y visita http://localhost:8000.
3. Para preparar las fotos locales antes de publicar, desde la terminal ejecuta `py tools/descargar_fotos.py` (o `python tools/descargar_fotos.py` en otros sistemas). Requiere Python 3.10+ y acceso a Internet. Puedes empezar por `py tools/descargar_fotos.py --brand SEAT` y repetir para el catálogo completo. Guarda progresivamente lo conseguido y puede reanudarse.
4. Revisa las fotos y `data/photo-review.json` (archivos sin imagen verificada) antes de publicar. Las búsquedas por modelo no garantizan la generación o carrocería exacta; comprueba el archivo original. La web no inventa una foto cuando no encuentra un archivo con licencia y autor reconocidos.
5. Publica el contenido completo del directorio en el alojamiento, preservando las rutas. No publiques el directorio `tools/` si no lo necesitas en producción.

## Fotografías
El catálogo contiene referencias individuales de búsqueda para los 167 modelos y más de cien nombres de archivos candidatos obtenidos de los artículos correspondientes. No se incluyen binarios fotográficos en esta entrega porque la red del entorno de creación no permitió descargarlos ni comprobar sus licencias individuales. El navegador consulta Wikimedia mediante CORS cuando las imágenes entran en pantalla, solicita los metadatos de licencia y autor, y muestra los créditos enlazados. La herramienta opcional descarga las fotografías elegibles y genera `data/photos.json` y `data/photos.js`, que tienen prioridad sobre la API remota. No es necesario instalar bibliotecas Python. No publiques fotografías sin comprobar que corresponden al modelo y respetan las condiciones de la licencia. Las fotos son representativas de generaciones; no garantizan un acabado exacto. No son fotografías propias ni oficiales. No se simula afiliación con los fabricantes.

## Arquitectura
- `index.html`: estructura semántica y secciones.
- `assets/css/main.css`: diseño, responsive, componentes.
- `assets/css/photos.css`: fichas, fotos, créditos y mejoras del recomendador.
- `assets/js/core.js`: utilidades, marcas, historia, fuentes.
- `assets/js/catalog.js`: filtros, fichas, comparador.
- `assets/js/photos.js`: carga perezosa, licencias y créditos.
- `assets/js/recommender.js`: scoring y controlador del formulario.
- `assets/js/quiz.js`: cuestionario y puntuación.
- `assets/js/navigation.js`: navegación.
- `data/catalog.json`: catálogo editable (orden estable: los IDs fotográficos se corresponden con la posición de cada modelo).
- `data/catalog.js`: copia generada para abrir también desde file://. Después de editar el JSON, ejecuta `py tools/sincronizar_catalogo.py`.
- `data/photos.json`, `data/photos.js`: registro de imágenes locales y créditos.
- `assets/images/vehicles/`: caché local de fotografías obtenidas por el descargador.
- `archive/`: página original SEAT preservada.

## Recomendador
Presupuesto relativo y plazas mínimas son restricciones; carrocería y energía pueden ser preferencias u obligaciones. Si no hay coincidencias estrictas se muestra una explicación y, cuando existen, alternativas que mantienen los requisitos básicos. La recomendación se calcula en el navegador, sin enviar los datos del formulario a ningún servidor. No es cotización ni garantía de disponibilidad; comprobar los datos del fabricante. No se presentan precios exactos, potencia o consumo sin una ficha técnica específica.
