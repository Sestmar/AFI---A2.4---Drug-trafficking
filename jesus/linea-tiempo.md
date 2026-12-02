# Línea de tiempo del caso

Todas las horas en UTC. Fuentes: análisis de Jesús (Autopsy y WRR) y línea de tiempo de Edu ([edu/linea-tiempo.csv](../edu/linea-tiempo.csv): registro, SAM, INFO2, Prefetch, setupapi.log y NTFS). Las horas del historial de Internet Explorer ya llevan el ajuste de +2 horas explicado en la 4.7.

Hay tres tipos de fecha y conviene no mezclarlos:

- **Real**: tomada con el reloj del equipo en hora (hasta el 25/04/2013 02:08).
- **Atrasada**: el reloj marcaba 28 días menos. Las marcas del "28/03/2013" entre las 02:08 y las 05:00 son en realidad del 25/04/2013.
- **Adelantada**: fechas posteriores a la adquisición de la imagen (25/04/2013 03:13:51). Solo sirven para ordenar los hechos.

Las fechas "Modificado" de los ficheros copiados se conservan del soporte de origen: dicen cuándo se editó el fichero fuera del equipo, no cuándo llegó.

## 1. Antes de que existiera este Windows (fechas heredadas de los ficheros)

| Fecha (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 27/03/2013 05:19-05:43 | (origen externo) | Se modifican las fotos `pastillas`, `coca`, `mercancia`, `kasius`, `fabricando coca` (1-4), `proceso final` y `Maria en negocio Jorge` | NTFS, fecha M conservada |
| 27/03/2013 05:46 | (origen externo) | Se modifica `coca.pdf` | NTFS M |
| 27/03/2013 05:47 | (origen externo) | Se modifica el plano del local (`store plane`) | NTFS M |
| 27/03/2013 (tarde, hora del Pacífico) | (origen externo) | Se imprimen desde el navegador a PDF las páginas de fabricación de metanfetamina, química de los enteógenos y anfetaminas (cabecera de impresión 27/03/13) | Texto de los PDF |
| 28/03/2013 04:07:40 | (origen externo) | Se modifica `Contactes.xls`. Es una fecha heredada: su marca de cambio en la MFT sigue en la copia del 23/04 y los segundos pares con .000 son típicos de FAT, así que no es una acción en la franja del reloj atrasado | NTFS M y E |
| 28/03/2013 04:54:58 | (origen externo) | Se modifica `manufacturing amfetas.link` (fecha heredada, por el mismo motivo) | NTFS M y E |
| 28/03/2013 04:07 | (origen externo) | Se modifica `Contactes.xls` (fecha heredada; ver nota de la fase 5) | NTFS M |
| 28/03/2013 04:54 | (origen externo) | Se modifica `manufacturing amfetas.link` (fecha heredada) | NTFS M |
| 29/03/2013 13:00 | (móvil) | Fotos `20130329_1400xx.jpg` con un Samsung GT-I8190 (hora española, UTC+1) | EXIF |
| 04/04/2013 08:27 | (móvil) | Fotos `20130404_1027xx.jpg` con el mismo Samsung; una con GPS en Mataró (41.532609, 2.437281) | EXIF |
| 17/04/2013 17:22-17:24 | (origen externo) | Se modifican `manufacturing.link` y `providers.ico` (lista de proveedores) | NTFS M |

## 2. Instalación del equipo (reloj real)

| Fecha (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 18/04/2013 15:07 | - | Primera conexión de un USB genérico (lector de tarjetas) | setupapi.log |
| 18/04/2013 15:17:02 | - | Instalación de Windows XP SP3, propietario "John", organización "home". Zona horaria: Pacific Standard Time, la predeterminada | Registro SOFTWARE y SYSTEM |
| 18/04/2013 15:18:44 | John, Ian, Jessy | Creación de las tres cuentas en el mismo segundo, las tres administradoras | SAM |
| 18/04/2013 15:19-15:23 | John, Ian, Jessy | Primer uso de cada cuenta (configuración de pantalla) | UserAssist |

## 3. Noche del 22 al 23 de abril: llega el material (reloj real)

| Fecha (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 22/04/2013 23:34 | (origen externo) | Se modifica `contrasenyas.xls` (correos, eBay y foro motor.net con contraseñas) | NTFS M |
| 23/04/2013 00:49:40 | - | Se conecta por primera vez la memoria Kingston DataTraveler 2.0, serie 5B8802000100 | setupapi.log |
| 23/04/2013 00:50 | John | Abre `drv PC\URL download.txt` y ejecuta instaladores de controladores de red desde `drv PC` | UserAssist, Prefetch, LNK |
| 23/04/2013 00:52-00:55 | John | Abre la consola de administración, el símbolo del sistema y hace `ping` | UserAssist, Prefetch |
| 23/04/2013 00:57-00:59 | John | Copia en bloque al disco: `contrasenyas.xls`, carpeta `mataro store` (fotos y plano), carpeta `terrassa store`, y en el Escritorio `Contactes.xls` (cifrado), `providers.ico`, `coca.pdf`, `manufacturing amfetas.link`, `manufacturing.link`; y las fotos de `My Pictures` | NTFS, fecha de creación |
| 23/04/2013 00:58 | John | Abre `terrassa store`, una de sus fotos y `store plane.gif` | LNK, RecentDocs |
| 23/04/2013 01:57-01:58 | John | Símbolo del sistema e `ipconfig` | Prefetch |
| 23/04/2013 01:58-02:00 | John | Google Maps: Terrassa (Rambla, Parc Vallparadís), una dirección de Barcelona (Gran de Sant Andreu, 505) y Mataró Parc | Historial IE |
| 23/04/2013 02:01 | John | Visita y guarda en favoritos GOV.UK (licencias de drogas controladas), CADCA y EMCDDA | Historial, favoritos |
| 23/04/2013 02:02-02:04 | John | Busca "building drugs at home" y en YouTube cómo fabricar cocaína; ve un vídeo | Historial, búsquedas |
| 23/04/2013 02:04-02:07 | John | Busca "john pastis" en Google, Facebook, eBay y en el foro foromotor, donde también busca "drugs" | Historial |
| 23/04/2013 02:07:44 | Ian | Instala eMule desde `F:\UOC\agaur\` (la memoria USB) | UserAssist, Prefetch |
| 23/04/2013 02:08 | Ian | Se crean las dos copias de `pedofilia.zip` (perfil de Ian y `eMule\Incoming`) | NTFS (fichas de Edu y Sergio) |
| 23/04/2013 02:10-02:14 | Ian | Abre `preferences.ini` y `Emule Known.met.xls` en `C:\Program Files\eMule\config\` y en `F:\UOC\agaur\` | RecentDocs, historial IE, LNK |
| 23/04/2013 02:14:42 | Ian | Ejecuta eMule | UserAssist, Prefetch |
| 23/04/2013 02:15-02:16 | Ian | Búsquedas en Google con términos explícitos de material de abuso sexual infantil | Historial, búsquedas |
| 23/04/2013 02:18:33 | Jessy | Envía a la papelera el acceso directo de eMule del escritorio común | INFO2 |
| 23/04/2013 02:18:56 | Jessy | Último inicio de sesión de Jessy | SAM |
| 23/04/2013 02:19-02:24 | Jessy | Navega: perros y protectoras de Terrassa, programas de televisión | Historial, búsquedas |

## 4. 24 y 25 de abril (reloj real)

| Fecha (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 24/04/2013 01:58 | Ian | Busca foros sobre material de abuso sexual infantil y visita un hilo | UserAssist (IE), historial |
| 24/04/2013 01:59 | John | Busca "cocaine price" y "price cocaine spain catalonia"; visita narcoticnews.com y un hilo de bluelight.ru sobre cocaína en España | Historial, búsquedas |
| 25/04/2013 02:06:52 | Ian | Último inicio de sesión de Ian | SAM |
| 25/04/2013 02:06-02:07 | - | Arranque: se enumeran ratón, lector de tarjetas, llave HASP y hubs USB | USB Device Attached |
| 25/04/2013 02:07:26 | Ian | Última ejecución de eMule | UserAssist |
| 25/04/2013 02:08:01 | Ian | Abre el panel Fecha y hora: el reloj se atrasa 28 días | UserAssist, setupapi.log |

## 5. Reloj atrasado (marcas del "28/03/2013" = 25/04/2013 real)

| Fecha marcada (UTC) | Fecha real aproximada | Cuenta | Hecho | Fuente |
|---|---|---|---|---|
| 28/03/2013 02:08:28 | 25/04 02:08 | - | Primera conexión de la memoria Kingston DT 100 G2 8 GB, serie 001CC0C5FC16BC31E31F0025 | setupapi.log |
| 28/03/2013 03:09:54 | 25/04 03:09 | Ian | Envía a la papelera `Emule Known.met.xls` (listado de 1.058 descargas de eMule) | INFO2 |
| 28/03/2013 03:10:49 | 25/04 03:10 | John | Último inicio de sesión de John | SAM |
| 28/03/2013 03:10:50 | 25/04 03:10 | - | Último arranque registrado | Registro SYSTEM |
| 28/03/2013 03:10:52 | 25/04 03:10 | John | Abre el panel Fecha y hora (5 veces en total desde esta cuenta) | UserAssist |

## 6. Adquisición de la imagen

| Fecha | Hecho | Fuente |
|---|---|---|
| 25/04/2013 03:13:51 | Clonación de la partición `/dev/sda1` desde un equipo Linux (examinador cfouz, caso uoc). Zona horaria no registrada | Metadatos del E01 |

## 7. Reloj adelantado (fechas posteriores a la adquisición)

Estas fechas son imposibles en tiempo real. Lo más probable es que correspondan a la última sesión de John, con el reloj adelantado (John abrió el panel Fecha y hora 5 veces). Solo indican el orden.

| Fecha marcada (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 25/04/2013 23:00 | John | Busca horarios de Mataró Parc, Parc Vallparadís de Terrassa, "pena delito trafico de droga" y el Código Penal | Historial, búsquedas |
| 30/04/2013 23:01-23:02 | John | Google Maps: Mataró Parc, Passeig del Vint-i-Dos de Juliol 555 de Terrassa, estaciones de Renfe de Terrassa y Mataró | Historial, búsquedas |
| 01/05/2013 20:03 | John | Abre Internet Explorer: fotomotor.es y minimotos en eBay | UserAssist, historial |
| 01/05/2013 20:05:34 | John | Envía a la papelera `manufacturing amfetas at home.link` | INFO2 |
| 01/05/2013 20:05:44 | John | Envía a la papelera la carpeta `terrassa store` (3 fotos, plano y Thumbs.db) | INFO2 |
| 19/06/2013 02:11:06 | John | Última actividad de John en el explorador | UserAssist |
| 19/06/2013 02:11:24-02:11:42 | (John, única sesión activa) | Se copian y se borran definitivamente 20 fotos (almacenes de Mataró y Terrassa, mercancía, fiesta); 19 recuperadas por Edu | MFT |
| 19/06/2013 02:11:46 | - | Último apagado | Registro SYSTEM |

## Lectura de conjunto

- El material relacionado con las drogas se crea fuera del equipo (marzo y abril) y llega en bloque la noche del 22 al 23 de abril, en la sesión de John, tras conectar una memoria USB.
- Esa misma noche, la cuenta John busca lugares de Terrassa y Mataró, cómo fabricar cocaína y su propia identidad en línea; un día después, el precio de la cocaína.
- En paralelo, la cuenta Ian instala eMule desde un USB y deja indicios de material de abuso sexual infantil (pregunta 5).
- El 25 de abril, poco antes de la clonación, el reloj se atrasa desde la cuenta Ian; en la sesión siguiente de John se borran ficheros y el reloj aparece adelantado hasta junio.
- Todo se atribuye a cuentas de usuario, no a personas.
