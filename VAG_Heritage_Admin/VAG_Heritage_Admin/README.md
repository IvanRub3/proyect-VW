# VAG Heritage — Control Center

Portal independiente de automoción. Edición Ultimate + administración real en PHP. Conserva el catálogo original de 167 familias, 18 versiones técnicas, 54 preguntas iniciales, historia, comparadores, recomendador, garaje, PWA, calculadoras y arcade.

## Inicio en Debian con Docker (recomendado)

1. Detén la edición anterior en su directorio (`docker compose down`) para liberar el puerto 8000.
2. Descomprime este ZIP, abre la carpeta `VAG_Heritage_Admin` y comprueba que contiene `compose.yaml`.
3. Ejecuta `docker compose up --build -d`.
4. Portal: http://localhost:8000/ — Panel: http://localhost:8000/admin/
5. Usuario inicial: `admin`. Contraseña inicial: la indicada por el propietario del proyecto (`Usuario14`). Cámbiala inmediatamente en Seguridad antes de exponer el servicio.

`docker compose down` detiene el servicio sin eliminar los datos. **No uses `docker compose down -v` salvo que quieras eliminar deliberadamente el volumen y todo su contenido**. Los cambios se mantienen en el volumen `vag_data`. Los cambios de código o fotografías físicas requieren reconstruir el contenedor. Los cambios desde administración no requieren reconstrucción.

## Desarrollo sin Docker

Necesitas PHP 8.2 o superior con las extensiones estándar (sesión y JSON). Desde la raíz:

```sh
php -S 127.0.0.1:8000 -t public router.php
```

Para una prueba de confianza en la misma red puedes enlazar a `0.0.0.0:8000`, pero no publiques el servidor integrado de PHP en Internet. Usa un servidor con HTTPS. No uses `python3 -m http.server` ni Live Server para esta edición: no ejecutan PHP. Nunca sirvas la raíz del proyecto; únicamente `public/`.

## Áreas de administración

- Resumen con datos reales de la colección, cobertura editorial, actividad y estado del portal.
- Vehículos: crear familias, editar carrocería, motores, plazas, descripción, nivel de precio, clasificación histórica y referencias de fotos.
- Fichas técnicas: crear, editar y eliminar versiones; potencia, velocidad máxima, aceleración, consumo, autonomía, precio con fecha y fuente HTTPS. Los campos desconocidos pueden quedar vacíos.
- Marcas: edición de historia, sede, enlaces y color. Identificadores fijos para conservar asociaciones.
- Historia, tecnología, TRATON y Motor Quiz: alta, edición, eliminación; el quiz conserva al menos una pregunta por nivel.
- Ajustes: título HTML, anuncio público y mantenimiento (503 en la portada). El panel sigue accesible. Los recursos públicos siguen disponibles; la PWA puede mostrar datos anteriores sin conexión.
- Estadísticas: cargas de página y eventos agregados de fichas, recomendador, quiz y arcade. Retención de hasta 90 días con actividad; visualización 7/30 días. No equivalen a visitantes únicos ni filtran robots. No almacenan respuestas de usuarios ni perfiles. Son métricas aproximadas, manipulables por clientes públicos.
- Copias: crear, descargar JSON, restaurar; copia automática previa a cada restauración. Incluyen contenido editorial y ajustes, no contraseña, métricas, fotografías binarias ni código fuente.
- Registro de las últimas 300 operaciones administrativas. No es un registro de auditoría inmutable.
- Seguridad: cambio de contraseña, invalidación de sesiones, protección CSRF, hash de contraseña, cookies HttpOnly/SameSite, caducidad por inactividad (30 min) y absoluta (12 h), 5 intentos fallidos por IP y ventana de 15 min. El límite es básico y no sustituye protección perimetral.

Los vehículos conservan su índice para que las colecciones locales, comparativas y referencias fotográficas sigan funcionando; no se eliminan ni renombran desde el panel, pero pueden marcarse como históricos. Una restauración anterior a la creación de modelos nuevos puede dejar referencias locales a esos modelos obsoletas; el usuario puede borrar sus datos locales. Los cambios en referencias de fotografías no sustituyen por sí solos imágenes previamente descargadas: hay que actualizar el archivo físico/registro fotográfico y revisar la licencia.

## Arquitectura

```
public/                  Única raíz pública (Apache / PHP)
  index.php              Portal público y mantenimiento
  admin/                 Login, API JSON autenticada y frontend del panel
  data/                  Endpoints de catálogo y fichas; fotos estáticas
  assets/                CSS, JS, iconos y fotografías
  event.php              Contadores agregados
  sw.js                  PWA: no intercepta administración
private/                 Fuera de la raíz pública
  bootstrap.php          Persistencia, sesiones y utilidades
  validation.php         Validación de datos de administración
  site.html              Plantilla original Ultimate
  seed/                  Datos iniciales y hash de contraseña inicial
  storage/               Datos locales (ignorado por Git; volumen en Docker)
deploy/apache.conf        Configuración Apache
router.php                Enrutador de desarrollo PHP
compose.yaml / Dockerfile Despliegue
```

Se usa un almacén JSON privado con bloqueo y sustitución atómica, adecuado para un proyecto pequeño con un administrador. No necesita MySQL ni dependencias JavaScript. No edites directamente `state.json` mientras se ejecuta la web. El archivo inicial se crea una sola vez; una nueva imagen Docker no sobrescribe el volumen. Para un sitio de alto tráfico, conviene migrar la persistencia a una base de datos, usar métricas robustas, separar servicios y añadir monitoreo.

## Fotografías

El proyecto conserva los nombres de archivos, referencias y lógica de Wikimedia Commons. Las fotografías reales no están incluidas si no se descargaron anteriormente. Verifica modelo, generación, autor y licencia antes de publicar. Puedes descargar fotos de la colección inicial con `python3 tools/descargar_fotos.py --brand SEAT`; para un catálogo modificado, crea y descarga una copia desde el panel y usa `python3 tools/descargar_fotos.py --catalog ruta/al/backup.json --refresh`. Se guardan en `public/assets/images/vehicles/` y los créditos en `public/data/photos.*`. Revisa `public/data/photo-review.json` y reconstruye el contenedor. La herramienta necesita conexión a Internet. Las herramientas de sincronización de semillas se conservan para edición offline, no alteran automáticamente un almacén ya inicializado.

## Publicación y seguridad

- Utiliza HTTPS mediante proxy inverso de confianza o configuración TLS de Apache; configura `VAG_HTTPS=1` solo cuando el acceso ya esté servido por HTTPS (activa la cookie Secure). No confíes en cabeceras de proxy no verificadas.
- Cambia la contraseña inicial y no reutilices una contraseña personal. No compartas el volumen ni sus copias sin autorización. Mantén PHP y el sistema actualizados.
- Protege `/admin/` adicionalmente con VPN o restricciones de red si es posible. El panel tiene una sola cuenta administrativa; no existe registro público ni gestión multiusuario. No se incluyen correo, recuperación de cuenta, 2FA ni WAF.
- Los logs del servidor Apache pueden incluir direcciones IP; configura su retención y la información de privacidad del sitio. El panel no guarda identificadores personales de visitantes en las métricas. Los intentos de login usan un hash de la dirección IP del cliente para la limitación.
- El archivo privado incluye un hash inicial reproducible desde las credenciales conocidas; tras cambiar la contraseña, la persistencia utiliza el nuevo hash. El hash inicial solo vuelve a aplicarse si inicializas un almacén vacío.
- Las copias del panel no sustituyen copias completas de infraestructura. Exporta copias fuera del servidor y guarda el volumen privado con permisos restrictivos.
- PWA requiere HTTPS salvo localhost; datos administrativos no se almacenan en la caché PWA. Tras migrar desde Ultimate, recarga la web y, si observas datos antiguos, actualiza o elimina el service worker anterior.

## Pruebas

```sh
node tests/check.cjs
node tests/ultimate.cjs
python3 tests/admin.py
```

Las pruebas comprueban los datos iniciales, el recomendador, las calculadoras, acceso HTTP privado, login, CSRF, edición y publicación del catálogo, conflicto de revisión, mantenimiento, métricas, copias, restauración y cambio de contraseña con invalidación. Se ejecutan con un almacén temporal y no modifican tus datos reales. Docker y el despliegue TLS deben comprobarse en el equipo de destino.

Portal editorial independiente, no afiliado oficialmente al Grupo Volkswagen. Datos técnicos y licencias sujetos a revisión.
