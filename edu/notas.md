# Notas de trabajo · edu

Capturas en `capturas/`, con el nombre `pX-Y-descripcion.png`.

> **Zona horaria**: todas las horas de estas notas están en **UTC**. El equipo analizado estaba configurado en *Pacific Standard Time* (Bias 480 min, UTC-8; en verano UTC-7). Ojo: en abril-junio de 2013 Europe/Madrid era UTC+2 (horario de verano), no UTC+1.
>
> Ficheros de apoyo en esta carpeta:
> - [`linea-tiempo.csv`](linea-tiempo.csv): 126 eventos en UTC (registro, SAM, papelera, prefetch, setupapi.log, NTFS y EXIF).
> - [`indice-hallazgos.csv`](indice-hallazgos.csv): ruta, tamaño lógico, marcas MAC en UTC, MD5 y SHA-256 de cada hallazgo.
> - [`scripts/`](scripts/): scripts de solo lectura con los que se generaron (Python 3, sin dependencias).

## Entorno y herramientas (con versión)

- **Equipo anfitrión**: Windows 11 Home 10.0.26200, AMD Ryzen 7 7435HS. Evidencia y casos en un disco externo (`E:\casos\drug\`), separado del sistema.
- **Copia de trabajo**: E01 extraídos del zip y marcados como solo lectura; exportación a RAW con ewfexport para el análisis lógico (MD5 de los datos 700fb0d4368319f2d08f08620240a704).

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Autopsy | 4.23.1 | Caso, análisis del sistema de ficheros, borrados, EXIF, extensiones falsas, cifrado, actividad web, capturas. Zona horaria de la fuente: Europe/Madrid (no afecta a NTFS, que guarda UTC); visualización en GMT |
| md5sum (GNU coreutils, Git Bash) | 8.32 | Verificación de los hashes de la evidencia |
| 7-Zip | 26.05 (x64) | Extracción del zip, listado de marcas NTFS de la imagen y listado (sin extraer) de `pedofilia.zip` |
| ewfexport (libewf, incluido en Autopsy) | 20130416 | Conversión E01 → RAW de trabajo |
| RegRipper (`rip.exe`, rr-full incluido en Autopsy) | Rip v.4.0 | Hives SOFTWARE, SYSTEM, SAM y NTUSER.DAT (plugins winver, compname, timezone, shutdown, samparse, usbstor, mountdev, userassist, recentdocs, typedurls, runmru y sus versiones `_tln`) |
| RECmd (Eric Zimmerman, en KAPE) | 2.0.0.0 | Valores de `CurrentVersion` (ProductId, InstallDate…) |
| Python | 3.14.3 | Scripts propios de solo lectura en [`scripts/`](scripts/): INFO2, EXIF, BIFF (xls), índice y línea del tiempo |
| Git | 2.53.0 | Control de versiones del trabajo |

## Resumen de hallazgos

| Pregunta | Hallazgo | Herramienta | Captura |
|----------|----------|-------------|---------|
| 3.3 | El reloj del sistema se atrasó 28 días el 25/04/2013 (ver sección "Manipulación del reloj") | RegRipper (samparse, userassist), setupapi.log | p3-3-* |
| 4.1 | 4 elementos en la papelera (RECYCLER) de las tres cuentas | INFO2 (script), Autopsy | p4-1-* |
| 4.2 | Documentos y fotos de fabricación y venta de cocaína y anfetaminas en la cuenta John | Autopsy, 7-Zip | p4-2-* |
| 4.3 | EXIF: Samsung GT-I8190, una foto con GPS en Mataró | Autopsy (EXIF), exif_min.py | p4-3-* |
| 4.4 | Contactes.xls (cifrado), contrasenyas.xls (credenciales), Emule Known.met.xls (borrado) | Autopsy, biff_min.py | p4-4-* |
| 4.5 | pedofilia.zip (186 ficheros) | 7-Zip (solo listado) | p4-5-* |
| 4.6 | Contactes.xls (contraseña de apertura) y pedofilia.zip (ZipCrypto) | Autopsy (Encryption Detection), biff_min.py | p4-6-* |
| 4.7 | Historial, TypedURLs, favoritos y cookies sobre drogas, Terrassa, Mataró, Renfe y eBay | RegRipper (typedurls), Autopsy (Recent Activity) | p4-7-* |
| 4.x | Ficheros con extensión falsa (.link = PDF, .ico = Word) | Autopsy (Extension Mismatch) | p4-2-* |
| 4.x | 3 memorias USB conectadas | RegRipper (usbstor, mountdev), setupapi.log | p4-8-* |
| 5 | Cuenta Ian: eMule y listado de descargas con indicios de material de abuso sexual infantil | RegRipper, INFO2, Autopsy | p5-* |

---

## Manipulación del reloj (para el 3.3 de Jesús)

**Dato observado**
- SAM: la cuenta John tiene *último inicio de sesión* el **2013-03-28 03:10:49 UTC**, pero la cuenta se creó el **2013-04-18 15:18:44 UTC** y Windows se instaló el **2013-04-18 15:17:02 UTC** (`InstallDate`). Inicia sesión casi un mes antes de existir.
- La clave `SOFTWARE\Microsoft\Windows NT\CurrentVersion` tiene LastWrite **2013-03-28 03:10:50 UTC**, también anterior a la instalación.

**Explicación (hipótesis respaldada por datos)**: se atrasó el reloj del sistema.
1. UserAssist de **Ian**: `UEME_RUNCPL:timedate.cpl` (panel *Fecha y hora*) el **2013-04-25 02:08:01 UTC**.
2. `C:\WINDOWS\setupapi.log` es un registro secuencial y salta hacia atrás: tras la entrada `[2013/04/24 19:06:53]` (hora local del Pacífico) la siguiente es `[2013/03/27 19:08:22]`. Es la misma hora del día, 28 días antes: 2013-04-25 02:08 UTC pasa a ser 2013-03-28 02:08 UTC.
3. Dentro de esa ventana falsa (2013-03-28 02:08 → ~05:00 UTC):
   - 02:08:28: primera conexión del USB Kingston DT 100 G2 (setupapi.log).
   - 03:09:54: Ian envía a la papelera `Emule Known.met.xls`.
   - 03:10:49: John inicia sesión (SAM).
   - 03:10:52: UserAssist de **John**: `timedate.cpl` (5 ejecuciones en total). Probablemente restaura la hora.
   - 04:07:40: se modifica `Contactes.xls`; 04:54:58: se modifica `manufacturing amfetas.link`; 04:33:36: se modifica `pedofilia.zip` (su fecha de modificación es anterior a la de creación, 2013-04-23).
4. Las fechas "28/03/2013" de esos artefactos corresponden en realidad al 25/04/2013. **No se puede afirmar qué persona** cambió la hora, solo desde qué cuentas se abrió el panel.

---

## 4.1 Archivos eliminados y recuperación

Papelera de Windows XP (`C:\RECYCLER\<SID>\INFO2`). Contenido recuperable íntegro porque los ficheros siguen en la carpeta `RECYCLER`:

| Cuenta (SID) | Fichero en papelera | Ruta original | Borrado (UTC) | Tamaño |
|--------------|--------------------|---------------|---------------|--------|
| John (…-1003) | `Dc1.link` | `C:\Documents and Settings\John\Desktop\manufacturing amfetas at home.link` | 2013-05-01 20:05:34 | 339.968 B (es un **PDF**) |
| John (…-1003) | `Dc2\` (carpeta) | `C:\Documents and Settings\John\My Documents\terrassa store` | 2013-05-01 20:05:44 | 8.544.256 B: 3 fotos `20130329_1400xx.jpg`, `store plane.gif`, `Thumbs.db` |
| Ian (…-1004) | `Dc1.xls` | `C:\Program Files\eMule\config\Emule Known.met.xls` | 2013-03-28 03:09:54 (*reloj atrasado*, real 25/04) | 323.584 B |
| Jessy (…-1005) | `Dc1.lnk` | `C:\Documents and Settings\All Users\Desktop\eMule.lnk` | 2013-04-23 02:18:33 | 4.096 B |

Pendiente en Autopsy: ficheros borrados fuera de la papelera (vista *Deleted Files*) y `Thumbs.db` (miniaturas de imágenes que ya no existen).

### 4.1 bis · Borrado definitivo justo antes del apagado (MFT)

Leyendo la `$MFT` directamente (`scripts/mft_times.py`) aparecen **20 entradas borradas fuera de la papelera** (MFT 15706-15725), todas JPEG:
- Marcas $SI: **C = A = E = 2013-06-19 02:11:24 UTC** y M de 2013-03-27. Se **copiaron** al disco en ese segundo, dentro de una carpeta (entrada MFT 15704, secuencia 3).
- La entrada 15704 se **reutilizó** (secuencia 4) para un fichero de Restaurar sistema (`RP3\A0000295.ini`), creado según $FILE_NAME a las **02:11:42.687**. Por tanto, la carpeta y las fotos se borraron **entre 02:11:24 y 02:11:42**. El equipo se apagó a las **02:11:46** (`ShutdownTime`).
- La única cuenta con actividad en ese momento es **John** (UserAssist, 02:11:06-02:11:22).
- **Recuperadas 19 de 20** siguiendo sus *data runs* (`scripts/recover_deleted.py`). `proceso final.jpg` tiene los clusters sobrescritos. Las que también existen en `My Pictures` dan **el mismo MD5**, lo que demuestra que la recuperación es íntegra.
- **8 fotografías solo existen gracias a la recuperación**: `Almacen mataro` (1, 2, 3), `Almacen terrassa` (1, 3, 4), `Mercancia terrassa` (bolsa con polvo blanco y billetes de euro) y `fiesta Jorge`.
- Interpretación (hipótesis): copiar, borrar y apagar en 22 segundos es compatible con un intento de **eliminar pruebas**. La carpeta original no se puede determinar.

Fichas completas en el anexo común: [`../anexo-hallazgos.md`](../anexo-hallazgos.md) (H28-H35).

## 4.2 Documentos y fotografías (cuenta John)

**Escritorio** (`C:\Documents and Settings\John\Desktop\`):
- `coca.pdf`: 5.826.655 B, PDF 1.3.
- `manufacturing amfetas.link`: 133.681 B. **Es un PDF** (cabecera `%PDF-1.4`) con extensión cambiada.
- `manufacturing.link`: 669.101 B. **Es un PDF** (`%PDF-1.4`).
- `providers.ico`: 38.400 B. **Es un documento de Word 97-2003** (cabecera OLE `D0CF11E0`, stream `WordDocument`) con otro documento Word incrustado (`EMBED Word.Document.8`).
- `Contactes.xls`: 14.848 B, cifrado (ver 4.6).

Cambiar la extensión es una técnica de **ocultación**: Windows no abre el fichero con el programa correcto y no aparece al buscar por tipo.

**Mis imágenes** (`...\John\My Documents\My Pictures\`): `coca.jpg`, `fabricando coca.jpg` (y 2, 3, 4), `kasius.jpg` (y 2), `mercancia.jpg` (y 2), `pastillas.jpg`, `proceso final.jpg`, `Maria en negocio Jorge.jpg`. Ninguna tiene EXIF.

**Carpeta** `...\John\My Documents\mataro store\`: `20130404_102700.jpg`, `20130404_102702.jpg`, `20130404_102715.jpg` y `store plane.jpg` (plano de un local).

**Copia en bloque**: todos estos ficheros tienen fecha de **creación** entre 2013-04-23 00:57 y 00:59 UTC y fechas de **modificación** anteriores (marzo-abril). Se copiaron desde otro soporte, justo después de conectar el USB **Kingston DataTraveler 2.0** (setupapi.log: 2013-04-23 00:49:40 UTC). Desde ese mismo soporte se ejecutó `drv PC\...\AsusSetup.exe` (drivers de red, 00:50:42).

## 4.3 Metadatos de las fotografías

| Fichero | Cámara | Fecha EXIF (hora de la cámara) | GPS |
|---------|--------|--------------------------------|-----|
| mataro store\20130404_102700.jpg | SAMSUNG GT-I8190 (Galaxy S III mini), firmware I8190XXAMB2 | 2013-04-04 10:26:59 | No |
| mataro store\20130404_102702.jpg | SAMSUNG GT-I8190 | 2013-04-04 10:27:02 | No |
| mataro store\20130404_102715.jpg | SAMSUNG GT-I8190 | 2013-04-04 10:27:14 | **41.532609, 2.437281 (Mataró, Barcelona)** |
| RECYCLER Dc2\20130329_140030/033/035.jpg | SAMSUNG GT-I8190 | 2013-03-29 14:00:29-34 | No |
| Resto de fotos de My Pictures y store plane.jpg | Sin EXIF | — | — |

Permiten: identificar el **modelo de móvil** con el que se tomaron (dispositivo a buscar e intervenir), la **fecha** de la toma y, en una, el **lugar** (Mataró, coherente con el nombre "mataro store" y la cookie `mataro-parc`). La fecha EXIF es la hora del reloj del móvil, sin zona horaria.

## 4.4 Hojas de cálculo

- `...\John\My Documents\contrasenyas.xls` (24.064 B, hoja "contrasenyas"): listado de **cuentas y contraseñas**: dos correos de Hotmail (`Jhon69@hotmail.com`, `mercanciajp@hotmail.com`), una cuenta de eBay y una de un foro de motor, con contraseñas del tipo `*_pastis` / `negoci_pastis`. El nombre "mercancia" del correo coincide con el de las fotos.
- `...\John\Desktop\Contactes.xls` (14.848 B): **cifrada** (ver 4.6). Por el nombre, posible agenda de contactos (clientes o proveedores). Sergio probó las tres contraseñas de `contrasenyas.xls` y **ninguna la abre** (ver 4.6).
- `RECYCLER\…-1004\Dc1.xls` = `Emule Known.met.xls` (Ian, borrada): exportación del fichero `known.met` de eMule, con 1.058 filas (nombre, hash ed2k, tamaño y fechas de los ficheros descargados o compartidos). Ver punto 5.

## 4.5 Ficheros comprimidos

- `...\Ian\My Documents\My Pictures\pedofilia.zip`: 8.899.826 B, 186 entradas en la carpeta `ilegal content\`. Creado 2013-04-23 02:08:36 UTC (sesión de Ian). **No se ha descomprimido** (ver punto 5).
- No hay más comprimidos en las carpetas de usuario. En las listas de eMule figuran `.zip` y `.rar` descargados.

## 4.6 Ficheros protegidos con contraseña

| Fichero | Protección | ¿Acceso? |
|---------|-----------|----------|
| `John\Desktop\Contactes.xls` | Contraseña de apertura de Excel (registro `FILEPASS`, contenido cifrado) | No por ahora. Vía: probar las contraseñas halladas en `contrasenyas.xls` o un ataque de diccionario, porque está amparado por la autorización |
| `Ian\...\pedofilia.zip` | ZipCrypto en sus 186 entradas | **No se intenta**: por el nombre y el contexto, posible delito distinto. Se comunica al juzgado (punto 5) |

## 4.7 Navegación por Internet (Internet Explorer 6)

- **TypedURLs (John)**: `foromotor.es`, `hotmail.com`, `renfe.es`, búsqueda MSN "terrassa vallparadis", `ebay.es`, `google.es`, búsqueda "google maps". Último cambio 2013-05-01 20:05:25 UTC.
- **Favoritos (John)**: *CADCA · Building drug-free communities*, *Controlled drugs licences, fees and returns (GOV.UK)*, *EMCDDA · Building a national drugs observatory*.
- **Cookies (John)**: `narcoticnews`, `www.emcdda.europa`, `cadca`, `bluelight` (foro de drogas), `mataro-parc`, `terrassa`, `renfe`, `ebay`, `facebook`, `noticias.juridicas`...
- **Ian**: `google.es`, `hotmail.com`. **Jessy**: `yahoo.es`. Cookies de publicidad y portales.
- Pendiente en Autopsy: historial completo (`index.dat`) en *Web History*.

## 4.8 Dispositivos USB conectados

| Dispositivo | N.º de serie | Primera conexión (setupapi.log → UTC) |
|-------------|--------------|----------------------------------------|
| Generic Storage Device | 00000000000006 | 2013-04-18 15:07:03 |
| Kingston DataTraveler 2.0 | 5B8802000100 | 2013-04-23 00:49:40 (justo antes de la copia en bloque de John) |
| Kingston DT 100 G2 | 001CC0C5FC16BC31E31F0025 | 2013-03-28 02:08:28 *reloj atrasado* (real 2013-04-25 02:08) |

Letras asignadas a extraíbles: E: y F:. eMule se instaló desde `F:\UOC\agaur\eMule0.50a-Installer.exe`.

---

## 5. Otra posible conducta delictiva (cuenta Ian)

**Descripción (datos observados)**
- La cuenta Ian instaló eMule (P2P) desde un USB (`F:\UOC\agaur\`) el 2013-04-23 02:07:44 UTC y lo ejecutó por última vez el 2013-04-25 02:07:26 UTC.
- Envió a la papelera `Emule Known.met.xls`: un listado de 1.058 ficheros de eMule. Al menos **39 nombres** contienen términos que se usan para identificar **material de abuso sexual infantil** (MASI). En el informe no se reproducen los nombres.
- En `My Pictures` tiene `pedofilia.zip`, cifrado y con 186 imágenes.
- La cuenta Jessy borró el acceso directo de eMule del escritorio común (2013-04-23 02:18:33 UTC), 4 minutos después de que Ian lo usara.

- **Segunda copia de `pedofilia.zip`** en `C:\Program Files\eMule\Incoming\` (MFT 12521), con el mismo MD5 `a54529c01bf3a24963ded1fa74579de5`, creada el 2013-04-23 02:08:54 UTC, 18 s después de la de `My Pictures`. `Incoming` es la carpeta de descargas de eMule (`preferences.ini`: `IncomingDir=C:\Program Files\eMule\Incoming`), que eMule comparte por defecto en la red P2P: es un **indicio de posible distribución**, no una prueba.

**Actuaciones propuestas**
1. **Detener el análisis de ese material**: no descomprimir, no visualizar y no intentar descifrar `pedofilia.zip`. La autorización judicial es para el delito de tráfico de drogas; esto es un **hallazgo casual** de un delito distinto (art. 189 CP).
2. **Comunicarlo de inmediato** al juzgado instructor para que amplíe la autorización o abra diligencias separadas.
3. Preservar y documentar ubicación, tamaño y hash (MD5/SHA-256 en el índice) de `pedofilia.zip` y `Dc1.xls`.
4. Con autorización: cotejar los hashes ed2k/MD5 con las bases de datos policiales de MASI, analizar la configuración de eMule (`known.met`, `preferences.ini`, carpetas compartidas) para saber si **compartía** (distribución) o solo descargaba, y localizar el USB de `F:\UOC\agaur`.
5. Atribución: los hechos se vinculan a la **cuenta Ian**, no a una persona concreta. En un domicilio compartido y con las tres cuentas como administradoras, cualquiera con acceso al equipo podría haber usado otra cuenta.
