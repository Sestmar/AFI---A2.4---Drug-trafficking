# Parte 1 · Análisis forense del sistema

> En cada respuesta hay que indicar: **herramienta empleada**, **captura** (en `capturas/`) y **una explicación de lo que demuestra**.
> Hay que distinguir siempre el **dato observado** de la **hipótesis**, y atribuir los hechos a **cuentas de usuario**, no a personas.

## 1. Entorno de trabajo

- Equipo anfitrión: _(SO, CPU, RAM, disco donde se trabaja)_
- Herramientas y versiones: Autopsy 4.23.1, FTK Imager _(versión)_, md5sum (Git Bash), _(otras)_
- Ubicación de la evidencia y del caso: _(disco y carpeta de trabajo)_
- Zona horaria configurada en las herramientas: Europe/Madrid (UTC+1)

**Captura**:

### Entorno de Moha

**Equipo anfitrión**: Windows 11 Pro 10.0.26200, AMD Ryzen 7 PRO 5850U, 16 GB de RAM.

**Máquina forense**: máquina virtual dedicada en Oracle VirtualBox 7.2.20 con Windows 11 Enterprise Evaluation (compilación 26100), 4 GB de RAM y 2 CPU. Las evidencias se guardan en un disco virtual aparte (`E:`, 100 GB, NTFS), separado del disco del sistema. Carpeta del caso: `E:\caso\drug\`.

**Copia y verificación de la evidencia**: los segmentos `AFI_W.E01` a `AFI_W.E04` se copiaron a `E:\caso\drug\` desde una carpeta compartida de VirtualBox. Se calculó el MD5 de los cuatro segmentos en origen y en la copia con `Get-FileHash` (PowerShell 5.1): los cuatro coinciden con los MD5 de adquisición (ver [cadena-custodia.md](cadena-custodia.md)). Todo el análisis se hace sobre esa copia y las herramientas abren la imagen en solo lectura.

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Oracle VirtualBox | 7.2.20 | Máquina virtual forense |
| Autopsy | 4.23.1 | Caso `A2.4-drug-trafficking`: integridad de la imagen, sistema de ficheros, borrados, carving, EXIF, extensiones falsas, cifrado y actividad web |
| MiTeC Windows Registry Recovery x64 (`WRR64.exe`) | 3.1.3.0 | Lectura de las colmenas `SOFTWARE`, `SYSTEM` y `SAM` exportadas con Autopsy |
| PowerShell (`Get-FileHash`) | 5.1 | MD5 de los segmentos de la copia |

**Configuración de Autopsy**:
- Zona horaria de visualización: **UTC** (*Tools → Options → View → Etc/GMT*). Todas las horas de mis respuestas están en UTC.
- Zona horaria de la fuente de datos: Europe/Paris (UTC+1, la misma que Madrid). No afecta a NTFS, que guarda las marcas en UTC.
- Módulos de ingesta: Data Source Integrity, Recent Activity, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Encryption Detection, Picture Analyzer y PhotoRec Carver.

**Capturas**:
- [`p1-1-anfitrion-moha.png`](capturas/p1-entorno/p1-1-anfitrion-moha.png): características del equipo anfitrión.
- [`p1-2-md5-copia-moha.png`](capturas/p1-entorno/p1-2-md5-copia-moha.png): MD5 de los cuatro segmentos de la copia en `E:\caso\drug\`; coinciden con los de adquisición.
- [`p1-3-autopsy-utc-moha.png`](capturas/p1-entorno/p1-3-autopsy-utc-moha.png): Autopsy configurado para mostrar las horas en UTC.
- [`p1-4-autopsy-modulos-moha.png`](capturas/p1-entorno/p1-4-autopsy-modulos-moha.png): módulos de ingesta seleccionados.
- [`p1-5-wrr64-moha.png`](capturas/p1-entorno/p1-5-wrr64-moha.png): WRR64 con la colmena `SOFTWARE` de la imagen cargada; [`p1-6-wrr64-version-moha.png`](capturas/p1-entorno/p1-6-wrr64-version-moha.png): versión 3.1.3.0.

### Entorno de Sergio

El análisis se ha realizado íntegramente con **Autopsy 4.23.1**, trabajando sobre una copia de los segmentos de la imagen (`AFI_W.E01`–`E04`) que Autopsy abre en **solo lectura**; el contenedor original se conserva sin modificar. La integridad se verificó previamente comparando los MD5 con los valores de adquisición (ver [cadena-custodia.md](cadena-custodia.md)).

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Autopsy | 4.23.1 | Herramienta de análisis: sistema de ficheros, borrados, EXIF, extensiones falsas, cifrado, comprimidos y actividad web |

**Configuración de Autopsy**:
- Zona horaria de la fuente de datos: **Europe/Madrid**. Las marcas de tiempo de NTFS se almacenan en UTC; en el trabajo del grupo se expresan en **UTC**.
- Módulos de ingesta ejecutados: Recent Activity, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Picture Analyzer, Encryption Detection, Interesting Files Identifier, Keyword Search, Hash Lookup y Data Source Integrity.

## 2. Sistema operativo

| Dato | Valor | Fuente (artefacto o clave de registro) | Herramienta |
|------|-------|-----------------------------------------|-------------|
| 2.1 Tamaño de la partición | | | |
| 2.2 Sistema operativo y versión | | `SOFTWARE\Microsoft\Windows NT\CurrentVersion` | |
| 2.3 Usuario y organización registrados | | `...\CurrentVersion` → `RegisteredOwner` / `RegisteredOrganization` | |
| 2.4 Product ID | | `...\CurrentVersion` → `ProductId` | |
| 2.5 Service Pack | | `...\CurrentVersion` → `CSDVersion` | |
| 2.6 Fecha y hora de instalación | | `...\CurrentVersion` → `InstallDate` | |
| 2.7 Último apagado | | `SYSTEM\ControlSet00X\Control\Windows` → `ShutdownTime` | |

**Capturas y explicación**:

## 3. Usuarios del sistema

Cuentas que no son predeterminadas (fuente: `SAM\Domains\Account\Users`):

| Usuario | RID | Último inicio de sesión | Último cambio de contraseña | Nº de inicios de sesión |
|---------|-----|-------------------------|-----------------------------|-------------------------|
| | | | | |

### 3.3 Contradicciones con las fechas del apartado 2

- **Dato observado**:
- **Posible explicación (hipótesis)**:
- **Datos en los que se apoya**:

**Capturas y explicación**:

## 4. Hallazgos

### 4.1 Archivos eliminados y recuperación

**Herramientas**: Autopsy 4.23.1 (árbol *Data Sources*, pestañas *Hex*, *Text → Strings*, *File Metadata*, *Application* y *Thumbnail*) y el navegador de la máquina forense para ver el PDF exportado. **Horas en UTC.**

Windows XP no deja los borrados en una papelera "moderna": guarda lo que se envía a la papelera en `C:\RECYCLER\<SID>\`, renombrado como `Dc1`, `Dc2`…, y anota la ruta original en el fichero índice `INFO2`. Autopsy no lo convierte en artefacto, así que se revisó carpeta a carpeta.

#### a) Papelera de la cuenta John (`RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003`)

**Dato observado.** `INFO2` (pestaña *Strings*) da las rutas originales de los dos elementos:

| Elemento | Ruta original (según `INFO2`) | Enviado a la papelera (Change Time, UTC) | Contenido recuperado |
|----------|-------------------------------|-------------------------------------------|----------------------|
| `Dc1.link` | `C:\Documents and Settings\John\Desktop\manufacturing amfetas at home.link` | 2013-05-01 20:05:34 | **Íntegro.** 336.765 bytes. Aunque la extensión es `.link`, es un **PDF**: cabecera `%PDF-1.4` (*Hex*) y MIME `application/pdf` (*File Metadata*). Es el artículo «Las anfetaminas» de Monografías.com (5 páginas, impreso el 27/03/13): clasificación, forma de obtención, consumo y efectos |
| `Dc2` (carpeta) | `C:\Documents and Settings\John\My Documents\terrassa store` | 2013-05-01 20:05:44 | **Íntegro.** 3 fotos de la fachada de un edificio tomadas con segundos de diferencia (`20130329_140030/033/035.jpg`), el plano de un local (`store plane.gif`) y `Thumbs.db` |

Todos los ficheros de `Dc2` tienen *Change Time* 2013-04-23 00:58, cuando se copiaron al equipo, y *Modified Time* anterior (27-29/03/2013), que es la fecha original conservada al copiar.

**Interpretación (hipótesis).** Desde la cuenta John se envió a la papelera, con 10 segundos de diferencia, un documento sobre anfetaminas con un nombre que alude a fabricarlas en casa y una carpeta con fotos y el plano de un local de Terrassa. El nombre (`manufacturing amfetas at home`) promete más que el contenido: el PDF es un artículo divulgativo, no un manual de fabricación. Que se borrara no prueba por sí solo intención de ocultarlo.

#### b) Ficheros borrados definitivamente (`$OrphanFiles`)

**Dato observado.** Autopsy agrupa en `$OrphanFiles` 20 imágenes JPEG borradas cuya carpeta ya no existe (*Flags*: `Unallocated`). Todas tienen la misma marca:

- **Created, Accessed y Changed: 2013-06-19 02:11:24 UTC**. Se copiaron al disco en ese segundo.
- **Modified: 2013-03-27 05:19-05:43 UTC**. Es la fecha original, que Windows conserva al copiar.

Autopsy muestra el contenido de **19 de las 20** (*Thumbnail*):

| Grupo | Ficheros | Qué muestran |
|-------|----------|--------------|
| Almacenes | `Almacen mataro` (1, 2, 3), `Almacen terrassa` (1, 3, 4) | Fardos y paquetes apilados y envueltos |
| Fabricación | `fabricando coca` (1, 2, 3, 4) | Hojas de coca secándose, esquemas del proceso y un recipiente con líquido |
| Producto y consumo | `coca`, `mercancia` (1, 2), `Mercancia terrassa`, `pastillas`, `kasius` (1, 2), `Maria en negocio Jorge`, `fiesta Jorge` | Polvo blanco, rayas, pastillas y personas consumiendo |
| No recuperable | `proceso final.jpg` | Sale en blanco: sus datos se sobrescribieron |

**Interpretación (hipótesis).** Las 20 imágenes se copiaron y se borraron en los segundos previos al último apagado del equipo (`ShutdownTime` 2013-06-19 02:11:46 UTC, apartado 2.7). Es compatible con un intento de eliminar pruebas antes de apagar. Con estos datos no se puede saber desde qué carpeta ni qué cuenta las borró; según el análisis de UserAssist del grupo, la cuenta activa en ese momento era John. La mayoría coinciden por nombre con las fotos que siguen en `John\My Documents\My Pictures` (apartado 4.2); las de los almacenes, `Mercancia terrassa` y `fiesta Jorge` **solo existen gracias a la recuperación**.

**Capturas** (`capturas/p4-hallazgos/`):
- [`p4-1-recycler-john-moha.png`](capturas/p4-hallazgos/p4-1-recycler-john-moha.png): contenido de la papelera de John.
- [`p4-1-info2-rutas-moha.png`](capturas/p4-hallazgos/p4-1-info2-rutas-moha.png): rutas originales en `INFO2`.
- [`p4-1-dc1-hex-pdf-moha.png`](capturas/p4-hallazgos/p4-1-dc1-hex-pdf-moha.png) y [`p4-1-dc1-mime-pdf-moha.png`](capturas/p4-hallazgos/p4-1-dc1-mime-pdf-moha.png): `Dc1.link` es un PDF (cabecera y MIME).
- [`p4-1-dc1-contenido-moha.png`](capturas/p4-hallazgos/p4-1-dc1-contenido-moha.png), [`-p2`](capturas/p4-hallazgos/p4-1-dc1-contenido-p2-moha.png) y [`-p3`](capturas/p4-hallazgos/p4-1-dc1-contenido-p3-moha.png): contenido del PDF.
- [`p4-1-dc2-terrassa-store-moha.png`](capturas/p4-hallazgos/p4-1-dc2-terrassa-store-moha.png) y [`p4-1-dc2-miniaturas-moha.png`](capturas/p4-hallazgos/p4-1-dc2-miniaturas-moha.png): carpeta `terrassa store` recuperada.
- [`p4-1-orphan-1-moha.png`](capturas/p4-hallazgos/p4-1-orphan-1-moha.png), [`-2`](capturas/p4-hallazgos/p4-1-orphan-2-moha.png) y [`-3`](capturas/p4-hallazgos/p4-1-orphan-3-moha.png): miniaturas de las 20 imágenes de `$OrphanFiles`.
- [`p4-1-orphan-tabla-mac-moha.png`](capturas/p4-hallazgos/p4-1-orphan-tabla-mac-moha.png): marcas MAC, tamaño y estado `Unallocated`.

Las papeleras de Ian y Jessy, la ruta exacta de recuperación y los hashes de cada fichero están en el [anexo](anexo-hallazgos.md) (H23-H38).

### 4.2 Documentos y fotografías relacionados con las conductas delictivas

### 4.3 Metadatos de las fotografías

_Responsable: Edu. Horas en UTC salvo que se indique otra cosa._

**Herramientas**: Autopsy 4.23.1 (módulo *Picture Analyzer*, vistas *EXIF Metadata* y *Geolocation*, visor *Hex*) y, como contraste independiente, un lector EXIF propio en Python 3.14.3 ([`edu/scripts/exif_min.py`](edu/scripts/exif_min.py)), que lee los bytes del fichero sin interpretarlos con otra herramienta.

**¿Existen?** Sí, pero solo en una parte de las fotografías. Autopsy detecta **8 fotografías con metadatos EXIF** en todo el disco:

| Fichero | Ubicación (cuenta) | Cámara (Make / Model) | Fecha EXIF (hora del dispositivo) | GPS |
|---------|--------------------|-----------------------|-----------------------------------|-----|
| `20130404_102700.jpg` | `John\My Documents\mataro store\` (John) | SAMSUNG GT-I8190 | 2013-04-04 10:26:59 | No |
| `20130404_102702.jpg` | `John\My Documents\mataro store\` (John) | SAMSUNG GT-I8190 | 2013-04-04 10:27:02 | No |
| `20130404_102715.jpg` | `John\My Documents\mataro store\` (John) | SAMSUNG GT-I8190 | 2013-04-04 10:27:14 | **41.532609 N, 2.437281 E, altitud 75 m** |
| `20130329_140030.jpg` | Papelera de John (`RECYCLER\…-1003\Dc2\`, carpeta original `terrassa store`) | SAMSUNG GT-I8190 | 2013-03-29 14:00:29 | No |
| `20130329_140033.jpg` | Ídem | SAMSUNG GT-I8190 | 2013-03-29 14:00:32 | No |
| `20130329_140035.jpg` | Ídem | SAMSUNG GT-I8190 | 2013-03-29 14:00:34 | No |
| `emcdda_building[1].jpg` | Caché de Internet Explorer de John | NIKON D300 | 2010-11-10 | No |
| `Scan_Pic0005[1].jpg` | Caché de Internet Explorer de Jessy | HP oj_g510g-m (escáner) | 2012-05-01 | No |

**No tienen EXIF**: las 12 fotografías de `John\My Documents\My Pictures\` (`coca.jpg`, `fabricando coca*.jpg`, `mercancia*.jpg`, `pastillas.jpg`, `kasius*.jpg`, `proceso final.jpg`, `Maria en negocio Jorge.jpg`), `store plane.jpg` (plano de un local) y las 19 fotografías recuperadas tras su borrado definitivo (ver 4.1 y anexo H28-H35). Que no tengan EXIF es coherente con imágenes **descargadas de Internet o editadas**, que suelen perder los metadatos de la cámara. No se puede saber quién las tomó ni cuándo.

La diferencia se comprueba a nivel de byte, sin depender de la interpretación de ninguna herramienta: una foto con EXIF empieza por `FF D8 FF E1` seguido del texto `Exif` (segmento APP1, que contiene los metadatos), mientras que una sin EXIF empieza por `FF D8 FF E0` seguido de `JFIF` (cabecera básica de JPEG, sin metadatos de cámara).

**¿Qué información permiten obtener?**
1. **El dispositivo**: las 6 fotos de la cuenta John relacionadas con los locales ("mataro store" y "terrassa store") se tomaron con un mismo **teléfono Samsung GT-I8190 (Galaxy S III mini)**, con firmware `I8190XXAMB2`. Es un dispositivo que conviene localizar e intervenir, porque puede contener más fotos, mensajes y ubicaciones.
2. **Cuándo**: las fotos de "terrassa store" se tomaron el 29/03/2013 hacia las 14:00, y las de "mataro store" el 04/04/2013 hacia las 10:27. Es la hora del reloj del móvil; el EXIF no guarda la zona horaria. Autopsy la interpreta como hora de Madrid (CEST, UTC+2) y la muestra como 08:27 UTC; esa conversión es una **suposición**, porque no consta cómo estaba configurado el móvil.
3. **Dónde**: `20130404_102715.jpg` tiene coordenadas GPS que sitúan la toma en **Mataró (Barcelona), en la calle del General Llauder**, junto a Camí Ral y la Avinguda del Maresme. Es coherente con el nombre de la carpeta ("mataro store"), con la fachada con persianas que muestra la foto y con el plano de un local (`store plane.jpg`) guardado en la misma carpeta.
4. **Cuidado con la caché de Internet**: el EXIF de `emcdda_building[1].jpg` (descargada de `www.emcdda.europa.eu`, el Observatorio Europeo de las Drogas) y de `Scan_Pic0005[1].jpg` (foto de un edificio descargada de un blog de `blogspot.com`) describe la cámara de **quien publicó la imagen**, no un dispositivo de los usuarios del equipo. Solo prueba que esas cuentas visitaron esas páginas.

**Conclusión**: los metadatos vinculan la cuenta **John** con un teléfono Samsung GT-I8190 que tomó fotos de dos locales, al menos uno en Mataró, el 29/03 y el 04/04/2013. Que esa cuenta las guardara no prueba quién hizo las fotos: para eso habría que intervenir el teléfono.

**Capturas**:
- [`p4-3-1-exif-metadata.png`](capturas/p4-hallazgos/p4-3-1-exif-metadata.png): vista *EXIF Metadata* de Autopsy con las 8 fotos, su fecha, modelo y fabricante.
- [`p4-3-2-contenido-foto-mataro.png`](capturas/p4-hallazgos/p4-3-2-contenido-foto-mataro.png): contenido de una foto de `mataro store` (fachada y persianas de un local).
- [`p4-3-3-exif-gps-mataro.png`](capturas/p4-hallazgos/p4-3-3-exif-gps-mataro.png): metadatos completos de `20130404_102715.jpg`: fecha, Samsung GT-I8190, latitud, longitud y altitud.
- [`p4-3-4-geolocalizacion-general.png`](capturas/p4-hallazgos/p4-3-4-geolocalizacion-general.png): módulo *Geolocation*: una única foto con coordenadas, situada en el noreste de España.
- [`p4-3-5-geolocalizacion-mataro-calle.png`](capturas/p4-hallazgos/p4-3-5-geolocalizacion-mataro-calle.png): el mismo punto a nivel de calle (c. del General Llauder, Mataró), con los datos EXIF.
- [`p4-3-6-foto-sin-exif.png`](capturas/p4-hallazgos/p4-3-6-foto-sin-exif.png): `Maria en negocio Jorge.jpg`: la pestaña *Analysis Results* aparece desactivada porque no hay metadatos.
- [`p4-3-7-hex-sin-exif-jfif.png`](capturas/p4-hallazgos/p4-3-7-hex-sin-exif-jfif.png): vista *Hex* de esa misma foto: cabecera `FF D8 FF E0` + `JFIF`, sin EXIF.
- [`p4-3-8-hex-con-exif.png`](capturas/p4-hallazgos/p4-3-8-hex-con-exif.png): vista *Hex* de `20130404_102715.jpg`: cabecera `FF D8 FF E1` + `Exif`; en los bytes en bruto se lee la fecha, `SAMSUNG`, `GT-I8190` y el firmware.
- [`p4-1-borradas-antes-del-apagado.png`](capturas/p4-hallazgos/p4-1-borradas-antes-del-apagado.png): las 20 fotos borradas definitivamente (`$OrphanFiles`, estado *Unallocated*), creadas y borradas el 2013-06-19 a las 02:11:24 UTC. Ninguna de ellas tiene EXIF (comprobado con `exif_min.py` sobre las 19 recuperadas). Es la misma captura que sirve para el 4.1.
- [`p4-1-foto-recuperada-almacen-mataro.png`](capturas/p4-hallazgos/p4-1-foto-recuperada-almacen-mataro.png): contenido de `Almacen mataro.jpg`, una de las fotos borradas y recuperadas (paquetes prensados marcados con letras). La pestaña *Analysis Results* está desactivada: no tiene EXIF.

### 4.4 Hojas de cálculo

### 4.5 Ficheros comprimidos

**Herramienta**: Autopsy 4.23.1 → `File Views → File Types → By Extension → Archives` (contrastado con `By MIME Type`).

Autopsy clasifica **18 ficheros** como comprimidos. Se distinguen dos grupos:

1. **Ficheros del sistema y de instaladores** (`.cab`): `sp3.cab`, `hscmui.cab`, `hscsp_w3.cab`, `pchdt_w3.cab`, `instance_Professional_32_1033.cab`, `package_1.cab` … `package_6.cab`. Las fechas de 2008-04-14 corresponden al Service Pack 3 de Windows XP y los demás a paquetes de instalación de Office. **Sin relevancia para el caso.**
2. **`pedofilia.zip`**: Autopsy detecta **dos instancias idénticas** (mismo MD5 y SHA-256, 8 899 826 bytes), marcadas como *Notable* con cifrado de contenido (*Content-only Encryption*):
   - `C:\Documents and Settings\Ian\My Documents\My Pictures\pedofilia.zip` (cuenta **Ian**).
   - `C:\Program Files\eMule\Incoming\pedofilia.zip`, la **carpeta de descargas de eMule** (red P2P eDonkey). Esto indica que el fichero se obtuvo por descarga P2P.

   Ambas están en la ficha [H37](anexo-hallazgos.md#h37). Su contenido no se analiza por tratarse de un posible hallazgo casual ajeno al objeto de la pericia (ver la P5).

**Conclusión**: de los 18 comprimidos, 16 son ficheros propios de Windows XP, de su ayuda, de instaladores o de la caché del navegador, sin relevancia. El único relevante es `pedofilia.zip` (dos copias del mismo fichero cifrado, una de ellas en la carpeta de descargas de eMule). No se localizaron comprimidos con la extensión alterada: la comprobación por tipo MIME coincide con la clasificación por extensión. Lista completa en [sergio/archives.csv](sergio/archives.csv).

> Capturas: ver [sergio/notas.md](sergio/notas.md) (`p4-5-1-archives-autopsy.png`).

### 4.6 Ficheros protegidos con contraseña

**Herramienta**: Autopsy 4.23.1, módulo *Encryption Detection* → `Analysis Results → Encryption Detected` (3) y `Encryption Suspected` (2).

**Ficheros realmente cifrados** (*Encryption Detected*):

| Fichero | Cuenta | Protección | Acceso al contenido |
|---------|--------|------------|---------------------|
| `Contactes.xls` | John | Contraseña **de apertura** de Excel (registro `FILEPASS`) | **No conseguido** (ver abajo) |
| `pedofilia.zip` (2 instancias) | Ian | Contenido cifrado (ZipCrypto) | No se intenta: posible delito ajeno (P5) |

**Sospechas descartadas** (*Encryption Suspected*): `oembios.bin` (2 instancias), marcado por su alta entropía (7,999988). Es un fichero de licencia OEM de Windows XP, cifrado por diseño: **falso positivo, sin relevancia**.

**Intento de acceso a `Contactes.xls`** (ficha [H05](anexo-hallazgos.md#h05)):
- Se exportó una copia y se abrió con Excel: pide contraseña de apertura, por lo que **no se ve ningún dato sin ella**.
- Se localizó en la imagen el fichero `contrasenyas.xls` (perfil de John, ficha [H06](anexo-hallazgos.md#h06)) con credenciales de la cuenta. Se probaron las tres (`negoci_pastis`, `john_pastis`, `jhon_pastis`) y **ninguna abre el fichero**.
- Se buscó la contraseña en el resto de la imagen con *Keyword Search* _(resultado pendiente del reindexado)_.

**Resultado**: `Contactes.xls` queda **localizado y documentado, pero no se ha podido acceder a su contenido** con las credenciales disponibles en la imagen. El nombre («contactos») y su ubicación en el escritorio de John sugieren una agenda del negocio, pero su contenido no puede afirmarse sin abrirlo.

> Capturas: ver [sergio/notas.md](sergio/notas.md) (`p4-6-*`).

### 4.7 Actividad de navegación por Internet

- Historial:
- Favoritos:
- Búsquedas:
- Otros rastros (cookies, descargas, caché):

## 5. Hallazgos de otra posible conducta delictiva

- **Descripción**:
- **Localización**:
- **Actuaciones propuestas**:
