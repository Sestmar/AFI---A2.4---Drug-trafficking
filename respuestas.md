# Parte 1 · Análisis forense del sistema

> En cada respuesta hay que indicar: **herramienta empleada**, **captura** (en `capturas/`) y **una explicación de lo que demuestra**.
> Hay que distinguir siempre el **dato observado** de la **hipótesis**, y atribuir los hechos a **cuentas de usuario**, no a personas.

## 1. Entorno de trabajo

Cada integrante trabajó en su propio equipo, con la misma imagen verificada por hash. Abajo se detalla el entorno de cada uno (equipo, herramientas con su versión, ubicación de la evidencia y zona horaria). La herramienta común es **Autopsy 4.23.1** y todas las horas del trabajo se expresan en **UTC**.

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

**Figura P1a** (6 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P1a.png). Debajo, cada captura por separado.

- (a) [`p1-1-anfitrion-moha.png`](capturas/p1-entorno/p1-1-anfitrion-moha.png): características del equipo anfitrión.
- (b) [`p1-2-md5-copia-moha.png`](capturas/p1-entorno/p1-2-md5-copia-moha.png): MD5 de los cuatro segmentos de la copia en `E:\caso\drug\`; coinciden con los de adquisición.
- (c) [`p1-3-autopsy-utc-moha.png`](capturas/p1-entorno/p1-3-autopsy-utc-moha.png): Autopsy configurado para mostrar las horas en UTC.
- (d) [`p1-4-autopsy-modulos-moha.png`](capturas/p1-entorno/p1-4-autopsy-modulos-moha.png): módulos de ingesta seleccionados.
- (e) [`p1-5-wrr64-moha.png`](capturas/p1-entorno/p1-5-wrr64-moha.png): WRR64 con la colmena `SOFTWARE` de la imagen cargada; (f) [`p1-6-wrr64-version-moha.png`](capturas/p1-entorno/p1-6-wrr64-version-moha.png): versión 3.1.3.0.

### Entorno de Sergio

El análisis se ha realizado íntegramente con **Autopsy 4.23.1**, trabajando sobre una copia de los segmentos de la imagen (`AFI_W.E01`–`E04`) que Autopsy abre en **solo lectura**; el contenedor original se conserva sin modificar. La integridad se verificó previamente comparando los MD5 con los valores de adquisición (ver [cadena-custodia.md](cadena-custodia.md)).

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Autopsy | 4.23.1 | Herramienta de análisis: sistema de ficheros, borrados, EXIF, extensiones falsas, cifrado, comprimidos y actividad web |

**Configuración de Autopsy**:
- Zona horaria de la fuente de datos: **Europe/Madrid**. Las marcas de tiempo de NTFS se almacenan en UTC; en el trabajo del grupo se expresan en **UTC**.
- Módulos de ingesta ejecutados: Recent Activity, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Picture Analyzer, Encryption Detection, Interesting Files Identifier, Keyword Search, Hash Lookup y Data Source Integrity.

### Entorno de Jesús

**Equipo anfitrión**: Windows 11 Pro 10.0.26300 (64 bits), Intel Core i5-1235U (12.ª generación, 1,30 GHz), 16 GB de RAM.

**Máquina forense**: máquina virtual dedicada en VMware Workstation Pro 26H1 (versión 26.0.0.25388281) con Windows 11 Pro de 64 bits (compilación 26300.9457). El contenedor recibido se descomprimió en el anfitrión y los cuatro segmentos se copiaron a la carpeta de trabajo de la VM, `C:\Users\tago\Desktop\casos\evidencias\`. El caso de Autopsy y las colmenas extraídas están en carpetas separadas (`casos\A2.4-Drug-Trafficking\` y `casos\registro\`), de modo que la imagen no se mezcla con los resultados.

**Verificación de la evidencia**: antes de empezar se calculó el MD5 del contenedor y de los cuatro segmentos con `Get-FileHash -Algorithm MD5` (PowerShell). Los cinco valores coinciden con los de `Hashes-Adquisicion-Proyecto2.pdf`. El contenedor recibido se llama `Evidencias_Drug_Trafficking.zip` y en el documento de hashes figura como `Evidencias-Proyecto_2.zip`, pero su MD5 es idéntico (`8c74e07d868acf37b53fb75cefaf20e5`). Todo el análisis se hace sobre la copia; Autopsy abre la imagen en solo lectura y los ficheros que se han tenido que abrir con otro programa se exportaron antes a una carpeta aparte.

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| VMware Workstation Pro | 26H1 (26.0.0.25388281) | Máquina virtual forense |
| Autopsy | 4.23.1 | Caso `A2.4-Drug-Trafficking` (número `A2.4-DT-2026-001`): integridad, sistema de ficheros, papelera, EXIF, extensiones falsas, cifrado, actividad web, cuentas y USB. Extracción de las colmenas del registro |
| MiTeC Windows Registry Recovery x64 | 3.1.3.0 | Colmenas `SOFTWARE`, `SYSTEM` y `SAM`: datos del sistema, zona horaria y cuentas |
| PowerShell (`Get-FileHash`) | | MD5 del contenedor y de los segmentos |
| Microsoft Edge | | Lectura de copias exportadas de PDF y comprobación de coordenadas GPS en un mapa |

**Configuración de Autopsy**:
- Zona horaria de la fuente de datos: Europe/Madrid. Las horas se muestran y se anotan en UTC. NTFS y el registro guardan las marcas en UTC, así que no dependen de esta opción. La excepción es el historial de Internet Explorer, que Autopsy desplaza 2 horas (ver 4.7).
- Fuente de datos: Disk Image, `AFI_W.E01`, tamaño de sector detectado automáticamente.
- Módulos de ingesta activados: Recent Activity, Hash Lookup, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Picture Analyzer, Keyword Search, Email Parser, Encryption Detection, Interesting Files Identifier, PhotoRec Carver, Data Source Integrity y GPX Parser. Se desactivaron los que no aplican a un equipo con Windows XP: Central Repository, Virtual Machine Extractor, los analizadores de Android e iOS, DJI Drone Analyzer, YARA Analyzer, Plaso y Cyber Triage.
- Resultado del ingest: completado, 25.391 ficheros y 5.975 artefactos.

**Capturas**:

**Figura P1b** (5 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P1b.png). Debajo, cada captura por separado.

- (a) [`p1-7-md5-evidencia-jesus.png`](capturas/p1-entorno/p1-7-md5-evidencia-jesus.png): MD5 del contenedor y de los cuatro segmentos; coinciden con los de adquisición.
- (b) [`p1-8-autopsy-modulos-jesus.png`](capturas/p1-entorno/p1-8-autopsy-modulos-jesus.png) y (c) [`p1-9-autopsy-modulos-2-jesus.png`](capturas/p1-entorno/p1-9-autopsy-modulos-2-jesus.png): módulos de ingesta seleccionados.
- (d) [`p1-10-ingest-completado-jesus.png`](capturas/p1-entorno/p1-10-ingest-completado-jesus.png): resumen de la fuente de datos con el ingest completado.
- (e) [`p1-11-wrr-version-jesus.png`](capturas/p1-entorno/p1-11-wrr-version-jesus.png): versión de Windows Registry Recovery x64 (3.1.3.0).

### Entorno de Edu

**Equipo anfitrión**: Windows 11 Home 10.0.26200, AMD Ryzen 7 7435HS, 16 GB de RAM. El análisis se hace directamente sobre el anfitrión, sin máquina virtual, porque el disco del sistema (`C:`) tiene poco espacio.

**Ubicación de la evidencia y del caso**: todo en un disco externo (`E:`, NTFS, 931 GB), separado del disco del sistema, en `E:\casos\drug\`:
- `zip\`: contenedor original, sin modificar (MD5 verificado al recibirlo y otra vez tras copiarlo).
- `img\`: segmentos `AFI_W.E01` a `AFI_W.E04` extraídos con 7-Zip y marcados como **solo lectura**; MD5 verificados con `md5sum` (ver [cadena-custodia.md](cadena-custodia.md)).
- `work\AFI_W.raw`: copia de trabajo en RAW generada con `ewfexport` (MD5 de los datos `700fb0d4368319f2d08f08620240a704`), para las herramientas que no leen E01.
- `autopsy\`: caso de Autopsy.

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Autopsy | 4.23.1 | Análisis principal y capturas: EXIF, geolocalización, hojas de cálculo, cifrado, metadatos NTFS (`istat`) y vista hexadecimal |
| md5sum (GNU coreutils, Git Bash) | 8.32 | Verificación de los hashes de la evidencia |
| 7-Zip | 26.05 (x64) | Extracción del zip y listado de la estructura de `pedofilia.zip` sin extraer su contenido |
| ewfexport (libewf, incluido en Autopsy) | 20130416 | Conversión E01 → RAW de trabajo |
| RegRipper (`rip.exe`, incluido en Autopsy) | 4.0 | Colmenas SOFTWARE, SYSTEM, SAM y NTUSER.DAT, para contrastar |
| RECmd (Eric Zimmerman) | 2.0.0.0 | Valores de `CurrentVersion`, para contrastar |
| Python + Pillow | 3.14.3 / 13.0.0 | Scripts propios de solo lectura ([`edu/scripts/`](edu/scripts/)): lectura de la MFT, recuperación de borrados, EXIF, BIFF, índice, línea de tiempo y marcado de capturas |

**Configuración de Autopsy**:
- Zona horaria de visualización: **UTC** (*Tools → Options → View → Etc/GMT*). Zona de la fuente de datos: Europe/Madrid, que no afecta a NTFS porque guarda las marcas en UTC.
- Módulos de ingesta: todos salvo Keyword Search, Plaso, Virtual Machine Extractor, Cyber Triage y los analizadores de Android, iOS y drones, que no aplican a un Windows XP.

**Capturas**:
- [`p1-1-autopsy-procesando-edu.png`](capturas/p1-entorno/p1-1-autopsy-procesando-edu.png): caso `A2.4_Drug_trafficking` con la fuente `AFI_W.E01` procesándose.

## 2. Sistema operativo

Herramientas: Autopsy 4.23.1 (resumen de la fuente de datos y artefacto Operating System Information) y MiTeC Windows Registry Recovery x64 sobre las colmenas `SOFTWARE` y `SYSTEM` extraídas de `C:\WINDOWS\system32\config\` con Autopsy. Los datos del registro se han contrastado con las dos herramientas y coinciden. Horas en UTC.

| Dato | Valor | Fuente (artefacto o clave de registro) | Herramienta |
|------|-------|-----------------------------------------|-------------|
| 2.1 Tamaño de la partición | 2.623.832.064 bytes (2,62 GB), sector de 512 bytes; 1.967.673.297 bytes sin asignar | Metadatos del contenedor E01 | Autopsy (View Summary Information > Container) |
| 2.2 Sistema operativo y versión | Microsoft Windows XP, 32 bits (x86), versión 5.1.2600 (Multiprocessor Free), Build Lab 2600.xpsp.080413-2111 | `SOFTWARE\Microsoft\Windows NT\CurrentVersion` | Autopsy y WRR |
| 2.3 Usuario y organización registrados | Usuario: John. Organización: home | `...\CurrentVersion` → `RegisteredOwner` / `RegisteredOrganization` | Autopsy y WRR |
| 2.4 Product ID | 76487-341-1072684-22504 | `...\CurrentVersion` → `ProductId` | Autopsy y WRR |
| 2.5 Service Pack | Service Pack 3 | `...\CurrentVersion` → `CSDVersion` | Autopsy y WRR |
| 2.6 Fecha y hora de instalación | 18/04/2013 15:17:02 UTC | `...\CurrentVersion` → `InstallDate` | WRR |
| 2.7 Último apagado | 19/06/2013 02:11:46 UTC (fecha del reloj del equipo, ver 3.3) | `SYSTEM\ControlSet001\Control\Windows` → `ShutdownTime` | WRR |

Otros datos del sistema:

- Nombre del equipo: JOHNPC. Directorio del sistema: `C:\WINDOWS`.
- Zona horaria configurada: Pacific Standard Time (`SYSTEM\ControlSet001\Control\TimeZoneInformation`): `Bias` 480 minutos (UTC-8), `ActiveTimeBias` 420 minutos (UTC-7, horario de verano activo en el último apagado). Es la zona que Windows XP trae por defecto, así que no se cambió al instalar, aunque el resto de indicios sitúan el uso del equipo en España. Consecuencia: el registro y NTFS guardan las horas en UTC y se pueden usar tal cual, pero cualquier hora local que haya generado el propio equipo está en hora del Pacífico.
- La imagen corresponde a una sola partición: en los datos de adquisición figura `Device Label: /dev/sda1` y la imagen no tiene tabla de particiones. Disco de origen según la adquisición: `1 2624MB DISC ATA ST3250310AS`. Adquirida el 25/04/2013 03:13:51 desde un equipo Linux, examinador `cfouz`, caso `uoc`. La zona horaria de esa fecha no consta.
- El hash MD5 interno del contenido adquirido es `700fb0d4368319f2d08f08620240a704`.
- El "usuario registrado" es el nombre que se escribió al instalar Windows. Identifica la instalación, no a una persona.

**Capturas y explicación**:

**Figura P2** (7 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P2.png). Debajo, cada captura por separado.

- (a) [`p2-1-tamano-particion-jesus.png`](capturas/p2-sistema/p2-1-tamano-particion-jesus.png): pestaña Container de Autopsy con el tamaño exacto de la partición, el sector, el espacio sin asignar y el MD5 interno.
- (b) [`p2-2-datos-adquisicion-jesus.png`](capturas/p2-sistema/p2-2-datos-adquisicion-jesus.png): datos de adquisición guardados en el E01 (partición `/dev/sda1`, modelo de disco, examinador y fecha).
- (c) [`p2-3-autopsy-os-info-jesus.png`](capturas/p2-sistema/p2-3-autopsy-os-info-jesus.png): Operating System Information de Autopsy: Windows XP Service Pack 3, x86, JOHNPC, Product ID, propietario y organización.
- (d) [`p2-4-wrr-software-jesus.png`](capturas/p2-sistema/p2-4-wrr-software-jesus.png): WRR sobre `SOFTWARE`: confirma los datos anteriores y da la versión, el Build Lab y la fecha de instalación.
- (e) [`p2-5-wrr-system-jesus.png`](capturas/p2-sistema/p2-5-wrr-system-jesus.png): WRR sobre `SYSTEM`: último apagado, último arranque y nombre del equipo.
- (f) [`p2-6-zona-horaria-jesus.png`](capturas/p2-sistema/p2-6-zona-horaria-jesus.png): valores de `TimeZoneInformation` (Pacific Standard Time).
- (g) [`p2-7-colmenas-config-jesus.png`](capturas/p2-sistema/p2-7-colmenas-config-jesus.png): las colmenas de `config` tienen fecha de modificación 19/06/2013 02:11:46 UTC, la misma que `ShutdownTime`. Windows escribe el registro al apagarse, así que las dos fuentes coinciden.

## 3. Usuarios del sistema

Herramientas: WRR sobre la colmena `SAM` (vista SAM > Groups and Users) y Autopsy (OS Accounts) para el SID completo. Horas en UTC.

SID de la máquina: `S-1-5-21-1343024091-152049171-725345543`. Se descartan las cuentas predeterminadas de Windows XP: Administrator (RID 500), Guest (501), HelpAssistant y SUPPORT_388945a0. Las cuentas creadas por un usuario empiezan en el RID 1000.

| Usuario | RID | Último inicio de sesión | Último cambio de contraseña |
|---------|-----|-------------------------|-----------------------------|
| John | 1003 | 28/03/2013 03:10:49 | 18/04/2013 15:18:44 |
| Ian | 1004 | 25/04/2013 02:06:52 | 18/04/2013 15:18:44 |
| Jessy | 1005 | 23/04/2013 02:18:56 | 18/04/2013 15:18:44 |

- Las tres contraseñas se establecieron en el mismo segundo, 1 minuto y 42 segundos después de la instalación. Las tres cuentas se crearon durante la instalación de Windows XP.
- El campo "Account expiration" vale 30/12/1899 en las tres: es el valor vacío del campo, es decir, las cuentas no caducan.

### 3.3 Contradicciones con las fechas del apartado 2

- **Dato observado**:
  1. El último inicio de sesión de John (28/03/2013 03:10:49) es anterior a la instalación del sistema (18/04/2013 15:17:02) y al último cambio de su propia contraseña (18/04/2013 15:18:44). La cuenta inicia sesión casi un mes antes de existir.
  2. El último arranque registrado en `SYSTEM` es del 28/03/2013 03:10:50, un segundo después de ese inicio de sesión y también anterior a la instalación.
  3. El último apagado (19/06/2013) es casi dos meses posterior a la fecha de adquisición de la imagen (25/04/2013 03:13:51), que no la pone el equipo investigado sino el equipo que hizo la clonación. Un equipo no puede apagarse después de haber sido clonado y entregado al laboratorio.
  4. En la papelera de Ian, `Dc1.xls` (`Emule Known.met.xls`) aparece eliminado el 28/03/2013 03:09:54, pero se creó en el disco el 23/04/2013 02:12:47. Se borró antes de existir.
- **Posible explicación (hipótesis)**: el reloj del sistema se cambió varias veces. Se atrasó 28 días el 25/04/2013 hacia las 02:08 UTC, de modo que las marcas que el propio equipo generó con fecha "28/03/2013" desde las 02:08 corresponden en realidad al 25/04/2013; la última de esa franja es la de las 03:10:52, poco antes de la adquisición (03:13:51). Las marcas del 28/03 a las 04:07 y 04:54 (`Contactes.xls` y `manufacturing amfetas.link`) no entran en la franja: son fechas heredadas del soporte de origen (ver la línea temporal de Jesús). Después se adelantó al menos hasta el 19/06/2013, que es la fecha con la que se apagó. Toda la actividad con fecha posterior al 25/04/2013 (navegación del 25/04 por la noche y del 30/04, borrados del 01/05, apagado del 19/06) tuvo que ocurrir antes de la clonación, con el reloj adelantado.
- **Datos en los que se apoya**:
  - Fecha de adquisición del E01 (25/04/2013 03:13:51), ajena al equipo investigado.
  - UserAssist de la cuenta Ian: ejecución del panel Fecha y hora (`timedate.cpl`) el 25/04/2013 02:08:01; UserAssist de John: `timedate.cpl` a las 03:10:52 (hora ya atrasada), con 5 ejecuciones en total. Y `C:\WINDOWS\setupapi.log`, que es secuencial, salta de `[2013/04/24 19:06:53]` a `[2013/03/27 19:08:22]` (hora del Pacífico). Datos obtenidos por Edu con RegRipper, ver [edu/notas.md](edu/notas.md).
  - Último inicio de sesión real de Ian el 25/04/2013 02:06:52, justo antes del cambio de hora.
  - Fechas imposibles en NTFS: carpeta `RECYCLER\...-1003` y su `INFO2` modificados el 01/05/2013; colmenas del registro modificadas el 19/06/2013.
- **Límites**: el cambio de hora se puede vincular a las cuentas desde las que se abrió el panel, no a una persona. La zona horaria de la fecha de adquisición no consta: si fuera hora española (UTC+2), la adquisición sería a las 01:13:51 UTC, anterior al último inicio de sesión de Ian, lo que indicaría que tampoco esa fecha es del todo fiable. La conclusión de fondo no cambia: el reloj del equipo no es fiable a partir del 25/04/2013 y las fechas de ese periodo se interpretan como orden de los hechos, no como fecha real. La secuencia completa, separando fechas reales, atrasadas y adelantadas, está en [jesus/linea-tiempo.md](jesus/linea-tiempo.md).
- **Relación con otras acciones de ocultación**: el cambio de hora no es la única acción que dificulta el análisis. En el equipo también se observan ficheros con la extensión cambiada (dos PDF como `.link` y un documento de Word como `.ico`, cuenta John), borrados a la papelera en las tres cuentas, el borrado de 20 fotografías segundos antes del último apagado (cuenta John, la única activa en ese momento) y ficheros protegidos con contraseña o cifrados (`Contactes.xls` en John y `pedofilia.zip` en Ian). Son datos observados. Que su finalidad fuera ocultar pruebas es una hipótesis coherente con ellos, pero no se puede demostrar la intención ni atribuir las acciones a una persona concreta. En cualquier caso, ninguna impidió el análisis: la papelera conserva los ficheros y sus rutas originales, la MFT permitió recuperar las fotografías, y los accesos directos y el historial guardan rastro de la actividad.

**Capturas y explicación**:

**Figura P3** (6 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P3.png). Debajo, cada captura por separado.

- (a) [`p3-1-sam-sid-maquina-jesus.png`](capturas/p3-usuarios/p3-1-sam-sid-maquina-jesus.png): SID de la máquina en la colmena SAM.
- (b) [`p3-2-sam-john-jesus.png`](capturas/p3-usuarios/p3-2-sam-john-jesus.png), (c) [`p3-3-sam-ian-jesus.png`](capturas/p3-usuarios/p3-3-sam-ian-jesus.png) y (d) [`p3-4-sam-jessy-jesus.png`](capturas/p3-usuarios/p3-4-sam-jessy-jesus.png): lista de cuentas y, para cada una, último inicio de sesión y último cambio de contraseña.
- (e) [`p3-5-autopsy-os-accounts-jesus.png`](capturas/p3-usuarios/p3-5-autopsy-os-accounts-jesus.png): SID completo de cada cuenta (RID 1003 john, 1004 ian, 1005 jessy).
- (f) [`p3-6-papelera-ian-fechas-jesus.png`](capturas/p3-usuarios/p3-6-papelera-ian-fechas-jesus.png): `Dc1.xls` en la papelera de Ian, con fecha de creación (23/04/2013) posterior a la de eliminación (28/03/2013).
- [`p2-5-wrr-system-jesus.png`](capturas/p2-sistema/p2-5-wrr-system-jesus.png) y [`p2-2-datos-adquisicion-jesus.png`](capturas/p2-sistema/p2-2-datos-adquisicion-jesus.png): último arranque y apagado frente a la fecha de adquisición.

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

#### a.2) Papeleras de las cuentas Ian y Jessy

| Cuenta (SID) | Elemento | Ruta original (según `INFO2`) | Enviado a la papelera (Changed, UTC) | Tamaño y tipo |
|--------------|----------|-------------------------------|---------------------------------------|---------------|
| Ian (`…-1004`) | `Dc1.xls` | `C:\Program Files\eMule\config\Emule Known.met.xls` | 2013-03-28 03:09:54 (*reloj atrasado*; según el apartado 3.3 corresponde al 2013-04-25) | 323.584 B, `application/vnd.ms-excel`. Creado en el volumen el 2013-04-23 02:12:47 |
| Jessy (`…-1005`) | `Dc1.lnk` | `C:\Documents and Settings\All Users\Desktop\eMule.lnk` (escritorio común) | 2013-04-23 02:18:33 | 652 B. Acceso directo a `C:\Program Files\eMule\emule.exe` (carpeta de trabajo `…\eMule\config`), creado en el equipo `johnpc` |

**Dato observado.** Desde la cuenta Ian se envió a la papelera una hoja de cálculo exportada de la configuración de **eMule** (programa P2P), y desde la cuenta Jessy, el acceso directo a eMule del escritorio común, unos 10 minutos después de crearse ese acceso (Created 02:08:03 → Changed 02:18:33).

**Actuación.** El contenido de `Dc1.xls` **no se ha examinado**: por el análisis del grupo, contiene indicios de un delito distinto del investigado. Solo se documentan su ubicación, tamaño y fechas. Se trata en el punto 5.

**Figura P4-1a** (6 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-1a.png). Debajo, cada captura por separado.

**Capturas**: (a) [`p4-1-recycler-ian-moha.png`](capturas/p4-hallazgos/p4-1-recycler-ian-moha.png), (b) [`p4-1-info2-ian-moha.png`](capturas/p4-hallazgos/p4-1-info2-ian-moha.png), (c) [`p4-1-dc1xls-metadata-ian-moha.png`](capturas/p4-hallazgos/p4-1-dc1xls-metadata-ian-moha.png), (d) [`p4-1-info2-jessy-moha.png`](capturas/p4-hallazgos/p4-1-info2-jessy-moha.png), (e) [`p4-1-dc1lnk-metadata-jessy-moha.png`](capturas/p4-hallazgos/p4-1-dc1lnk-metadata-jessy-moha.png) y (f) [`p4-1-dc1lnk-strings-jessy-moha.png`](capturas/p4-hallazgos/p4-1-dc1lnk-strings-jessy-moha.png).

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

**Figura P4-1b** (9 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-1b.png). Debajo, cada captura por separado.

- (a) [`p4-1-recycler-john-moha.png`](capturas/p4-hallazgos/p4-1-recycler-john-moha.png): contenido de la papelera de John.
- (b) [`p4-1-info2-rutas-moha.png`](capturas/p4-hallazgos/p4-1-info2-rutas-moha.png): rutas originales en `INFO2`.
- (c) [`p4-1-dc1-hex-pdf-moha.png`](capturas/p4-hallazgos/p4-1-dc1-hex-pdf-moha.png) y (d) [`p4-1-dc1-mime-pdf-moha.png`](capturas/p4-hallazgos/p4-1-dc1-mime-pdf-moha.png): `Dc1.link` es un PDF (cabecera y MIME).
- (e) [`p4-1-dc1-contenido-moha.png`](capturas/p4-hallazgos/p4-1-dc1-contenido-moha.png), (f) [`-p2`](capturas/p4-hallazgos/p4-1-dc1-contenido-p2-moha.png) y (g) [`-p3`](capturas/p4-hallazgos/p4-1-dc1-contenido-p3-moha.png): contenido del PDF.
- (h) [`p4-1-dc2-terrassa-store-moha.png`](capturas/p4-hallazgos/p4-1-dc2-terrassa-store-moha.png) y (i) [`p4-1-dc2-miniaturas-moha.png`](capturas/p4-hallazgos/p4-1-dc2-miniaturas-moha.png): carpeta `terrassa store` recuperada.

**Figura P4-1c** (4 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-1c.png). Debajo, cada captura por separado.

- (a) [`p4-1-orphan-1-moha.png`](capturas/p4-hallazgos/p4-1-orphan-1-moha.png), (b) [`-2`](capturas/p4-hallazgos/p4-1-orphan-2-moha.png) y (c) [`-3`](capturas/p4-hallazgos/p4-1-orphan-3-moha.png): miniaturas de las 20 imágenes de `$OrphanFiles`.
- (d) [`p4-1-orphan-tabla-mac-moha.png`](capturas/p4-hallazgos/p4-1-orphan-tabla-mac-moha.png): marcas MAC, tamaño y estado `Unallocated`.

#### c) Resto de ficheros borrados en las carpetas de usuario (*Deleted Files → File System*)

**Dato observado.** Autopsy lista 506 entradas borradas en el sistema de ficheros. Ordenadas por ruta, las que están en `Documents and Settings\Ian`, `\Jessy` y `\John` son **cookies** (`ian@google[3].txt`, `jessy@telecinco[2].txt`, `john@ebay[2].txt`…), **caché de Internet Explorer** (`Temporary Internet Files\Content.IE5\…`: `.jpg`, `.js`, `.htm`, `.aspx`…) y **temporales** (`My Documents\TMP4352$.TMP`). Todas tienen **tamaño 0** y **marcas de tiempo vacías**: solo queda la entrada del nombre en el índice de la carpeta y su contenido no es recuperable. Las de `Default User` y `All Users` son ficheros temporales del sistema. Destaca una entrada: **`John\My Documents\My Pictures\fiesta Jorge.jpg`**, también vacía. Indica que esa foto estuvo en *Mis imágenes* de John; su contenido es el que se recupera en `$OrphanFiles` (b), y por eso no aparece entre las fotos que siguen activas en esa carpeta. En `Program Files` solo hay restos de instalaciones (eMule, Windows Media Player, Pinball) y en `System Volume Information`, ficheros de puntos de restauración.

**Interpretación.** Es el borrado normal que hace el navegador al renovar su caché y sus cookies. No aporta indicios adicionales del delito. Los borrados relevantes son los de la papelera (a) y los de `$OrphanFiles` (b).

**Figura P4-1d** (3 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-1d.png). Debajo, cada captura por separado.

**Capturas**: (a) [`p4-1-deleted-fs-ian-moha.png`](capturas/p4-hallazgos/p4-1-deleted-fs-ian-moha.png), (b) [`p4-1-deleted-fs-jessy-john-moha.png`](capturas/p4-hallazgos/p4-1-deleted-fs-jessy-john-moha.png) y (c) [`p4-1-deleted-fs-fiesta-jorge-moha.png`](capturas/p4-hallazgos/p4-1-deleted-fs-fiesta-jorge-moha.png).

La ruta exacta de recuperación y los hashes de cada fichero están en el [anexo](anexo-hallazgos.md) (H23-H38).

### 4.2 Documentos y fotografías relacionados con las conductas delictivas

**Herramientas**: Autopsy 4.23.1 (árbol *Data Sources*, *Extension Mismatch Detector*, *Encryption Detection*, *Embedded File Extractor*; pestañas *Text → Strings / Extracted Text*, *Thumbnail*). **Horas en UTC.** Todos los ficheros están en la cuenta **John** (`C:\Documents and Settings\John\`).

#### a) Escritorio de John (`John\Desktop`)

| Fichero | Aviso de Autopsy | Modified (UTC) | Qué es realmente |
|---------|------------------|----------------|------------------|
| `providers.ico` | Extensión falsa | 2013-04-17 17:24:42 | **Documento de Word** disfrazado de icono, con una imagen incrustada. Lista de **proveedores** (ver b) |
| `manufacturing amfetas.link` | Extensión falsa | 2013-03-28 04:54:58 | **PDF** con extensión cambiada: hilo de foro impreso «Fabricación de metanfetamina en casa» (ficha [H02](anexo-hallazgos.md#h02)) |
| `manufacturing.link` | Extensión falsa | 2013-04-17 17:22:42 | **PDF** con extensión cambiada: página web impresa «La química de los enteógenos indólicos» (anfetamina, MDA, MDMA, fórmulas; ficha [H03](anexo-hallazgos.md#h03)) |
| `coca.pdf` | — | 2013-03-27 05:46:30 | PDF con 5 imágenes incrustadas de microscopía de tejido vegetal (ver c) |
| `Contactes.xls` | Cifrado | 2013-03-28 04:07:40 | Hoja de cálculo protegida con contraseña (se trata en 4.4 y 4.6) |

Todos menos `providers.ico` tienen *Changed* 2013-04-23 00:58 UTC, momento de una copia en bloque al equipo. `providers.ico` se **creó** en esa copia (2013-04-23 00:58:35) pero su entrada de la MFT **cambió** el 2013-03-28 03:10:50: otra marca imposible que se explica por el reloj atrasado (ver 3.3). Cambiar la extensión es una forma de **ocultación**: Windows no los abre con el programa correcto y no aparecen al buscar por tipo de documento.

#### b) `providers.ico`: agenda de proveedores

**Dato observado.** El *Embedded File Extractor* saca de `providers.ico` la imagen incrustada `image_0.emf`, cuyo texto (*Extracted Text*) es una lista titulada **«Proveedores productos»**:

| Sustancia | Contacto | Datos asociados |
|-----------|----------|-----------------|
| Hoja de coca | Nombre y apellido + teléfono móvil | «Llamar solo los lunes tarde». Punto de encuentro: gasolinera en la A-2 (Zaragoza) |
| Pasta base | Alias + teléfono móvil | Punto de encuentro: un bar en Badia |
| MDA | Usuario «Ian34» en el foro *motor.net* | — |
| Metilanfetamina | Usuario «roxy2332» en eBay | — |
| Dietilamina | Usuario «Merkel69» en el foro *motor.net* | — |

Los nombres y teléfonos completos se recogen en el anexo, no en este documento. El documento principal no tiene texto propio: toda la lista está en el Word incrustado (`ObjectPool/_1427699432`), según la lectura de sus flujos OLE con `olefile` (ficha [H04](anexo-hallazgos.md#h04)).

**Interpretación (hipótesis).** Es una agenda de suministro de sustancias (precursores, base y drogas de síntesis) con canales de contacto y puntos de entrega. Dos proveedores se contactan por el mismo foro, *motor.net*, del que `contrasenyas.xls` guarda credenciales (4.4). «Ian34» es un alias de foro: **no permite relacionarlo con la cuenta Ian del equipo**.

#### c) Documentos PDF

- `Dc1.link` (papelera, antes `manufacturing amfetas at home.link`): artículo «Las anfetaminas» de Monografías.com. Ver 4.1.
- `manufacturing amfetas.link` → PDF de 3 páginas, impreso el 27/03/13 desde un foro (`tor4.foroactivo.com`): hilo **«Fabricación de metanfetamina en casa»**. Tras una parte divulgativa sobre efectos y riesgos, el autor del hilo incluye una **lista de precursores químicos y material de laboratorio para fabricar la droga en casa**. Por su naturaleza, ese contenido no se reproduce en esta respuesta; queda referenciado por su ubicación y hash.
- `manufacturing.link` → PDF de 22 páginas, impreso el 27/03/13 desde `rauldelpino.tripod.com`: **«La química de los enteógenos indólicos»**, con fórmulas y estructuras de anfetamina, MDA, MDMA (éxtasis), mescalina y otros compuestos, y comentarios orientados a quien quiere sintetizarlos.
- **Interpretación (hipótesis):** a diferencia de `Dc1.link` y `coca.pdf`, estos dos documentos sí tratan la **fabricación** de drogas de síntesis. Junto con la lista de proveedores, que incluye precursores (dietilamina) y drogas de síntesis (MDA, metilanfetamina), son compatibles con un interés por **producir** estas sustancias, no solo por consumirlas. Se guardaron con extensión falsa (`.link`), lo que dificulta encontrarlos por tipo.
- `coca.pdf` (10 páginas): artículo científico de botánica **«Plantas de coca en Colombia. Discusión crítica sobre la taxonomía de las especies cultivadas del género *Erythroxylum*»** (Galindo Bonilla y Fernández-Alonso, *Rev. Acad. Colomb. Cienc.* 34, 2010). Las 5 imágenes incrustadas son las figuras del artículo: flores, cristales y polen de la planta al microscopio.
  - **Interpretación (hipótesis):** es un documento público y académico, no un manual de producción. Indica **interés por la planta de coca y sus variedades**, coherente con el resto de hallazgos («hoja de coca» en la lista de proveedores y las fotos `fabricando coca`), pero por sí solo no prueba ninguna actividad delictiva.

#### d) Otros rastros

- **`contactes.txt` borrado del escritorio de John**: según el análisis del grupo, su nombre aparece en la MFT, el `$LogFile`, el `NTUSER.DAT` de John y de Ian y el espacio sin asignar, pero su contenido no se puede recuperar.
- **Fotografías en `John\My Documents\My Pictures`** (activas): `coca.jpg`, `fabricando coca` (1-4: hojas de coca secándose, esquema del proceso, tabla y recipiente con líquido), `mercancia` (1, 2: polvo blanco y pastillas), `pastillas.jpg`, `kasius` (1, 2), `Maria en negocio Jorge.jpg` (personas consumiendo) y un diagrama de proceso. *Modified* de marzo de 2013 y *Changed* 2013-04-23 00:59 UTC: se copiaron en bloque con los documentos del escritorio. `fiesta Jorge.jpg` aparece sin contenido: es la entrada borrada; su imagen se recupera en `$OrphanFiles` (4.1 b).
- **Carpeta `John\My Documents\mataro store`** (activa): 3 fotos de la fachada y la puerta de un local tomadas con segundos de diferencia (`20130404_102700/702/715.jpg`, *Modified* 2013-04-04 17:27 UTC) y el plano de un local (`store plane.jpg`). Copiadas el 2013-04-23 00:58 UTC. Es la misma estructura que `terrassa store` (4.1 a): fotos del exterior y plano de un local, una carpeta para Mataró y otra para Terrassa. Los metadatos EXIF (modelo de móvil y GPS) se tratan en 4.3.
- **Otras fotografías recuperadas**: almacenes de Mataró y Terrassa, `Mercancia terrassa` y `fiesta Jorge` (`$OrphanFiles`, 4.1 b) y las fotos y el plano de `terrassa store` (papelera de John, 4.1 a).
- **Interpretación (hipótesis):** las imágenes muestran producto (polvo blanco, pastillas), fases de elaboración de cocaína y lugares de almacenamiento. Sus nombres («mercancia», «Almacen», «negocio Jorge») sugieren un uso comercial. Por sí solas no permiten identificar a las personas que aparecen ni asegurar que las fotos las tomara el usuario de la cuenta: varias son imágenes genéricas descargadas.

- **Documentos recientes de John** (`John\Recent`): accesos directos creados el 2013-04-23 entre 00:50:34 y 00:58:13 UTC: `drv PC.lnk` y `URL download.lnk` (00:50:34), `20130329_140035.jpg.lnk` (00:58:10), `store plane.gif.lnk` y `terrassa store.lnk` (00:58:13). Prueban que desde la cuenta John **se abrieron** la carpeta `terrassa store`, su plano y una de sus fotos, minutos después de copiarlos al equipo.

#### e) Cuentas Ian y Jessy

Se revisaron el escritorio, *Mis documentos* y *Mis imágenes* de las otras dos cuentas:
- **Ian**: el escritorio solo tiene accesos directos de Windows (Internet Explorer, Pinball, Solitario); en *Mis documentos* hay un temporal borrado. En *Mis imágenes* solo está `pedofilia.zip` (cifrado, copiado el 2013-04-23 02:08:37 UTC), que no se abre y se trata en el punto 5.
- **Jessy**: el escritorio solo tiene accesos directos de Windows (Internet Explorer, Windows Messenger) y *Mis imágenes* solo el acceso a las imágenes de muestra.

**Resultado**: las cuentas Ian y Jessy **no contienen documentos ni fotografías relacionados con el tráfico de estupefacientes**. Todo lo hallado en este apartado está en la cuenta John.

**Capturas** (`capturas/p4-hallazgos/`):

**Figura P4-2a** (9 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-2a.png). Debajo, cada captura por separado.

- (a) [`p4-2-escritorio-john-moha.png`](capturas/p4-hallazgos/p4-2-escritorio-john-moha.png): escritorio de John con los avisos de extensión falsa y cifrado.
- (b) [`p4-2-providers-strings-moha.png`](capturas/p4-hallazgos/p4-2-providers-strings-moha.png): `providers.ico` es un Word (`EMBED Word.Document.8`).
- (c) [`p4-2-providers-emf-incrustado-moha.png`](capturas/p4-hallazgos/p4-2-providers-emf-incrustado-moha.png): lista de proveedores en la imagen incrustada.
- (d) [`p4-2-coca-pdf-imagenes-moha.png`](capturas/p4-hallazgos/p4-2-coca-pdf-imagenes-moha.png) y (e) [`p4-2-coca-pdf-image1-moha.png`](capturas/p4-hallazgos/p4-2-coca-pdf-image1-moha.png): imágenes incrustadas en `coca.pdf`.
- (f) [`p4-2-manufacturing-amfetas-p1-moha.png`](capturas/p4-hallazgos/p4-2-manufacturing-amfetas-p1-moha.png): primera página de `manufacturing amfetas.link` (exportado como PDF).
- (g) [`p4-2-manufacturing-p1-moha.png`](capturas/p4-hallazgos/p4-2-manufacturing-p1-moha.png) y (h) [`p4-2-manufacturing-imagenes-moha.png`](capturas/p4-hallazgos/p4-2-manufacturing-imagenes-moha.png): primera página de `manufacturing.link` y sus 24 imágenes incrustadas.

**Figura P4-2b** (6 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-2b.png). Debajo, cada captura por separado.

- (a) [`p4-2-my-documents-john-moha.png`](capturas/p4-hallazgos/p4-2-my-documents-john-moha.png), (b) [`p4-2-my-pictures-tabla-moha.png`](capturas/p4-hallazgos/p4-2-my-pictures-tabla-moha.png) y (c) [`p4-2-my-pictures-miniaturas-moha.png`](capturas/p4-hallazgos/p4-2-my-pictures-miniaturas-moha.png): `My Documents` y `My Pictures` de John.
- (d) [`p4-2-mataro-store-tabla-moha.png`](capturas/p4-hallazgos/p4-2-mataro-store-tabla-moha.png) y (e) [`p4-2-mataro-store-miniaturas-moha.png`](capturas/p4-hallazgos/p4-2-mataro-store-miniaturas-moha.png): carpeta `mataro store`.

**Figura P4-2c** (5 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-2c.png). Debajo, cada captura por separado.

- (a) [`p4-2-escritorio-ian-moha.png`](capturas/p4-hallazgos/p4-2-escritorio-ian-moha.png), (b) [`p4-2-my-documents-ian-moha.png`](capturas/p4-hallazgos/p4-2-my-documents-ian-moha.png), (c) [`p4-2-my-pictures-ian-moha.png`](capturas/p4-hallazgos/p4-2-my-pictures-ian-moha.png), (d) [`p4-2-escritorio-jessy-moha.png`](capturas/p4-hallazgos/p4-2-escritorio-jessy-moha.png) y (e) [`p4-2-my-pictures-jessy-moha.png`](capturas/p4-hallazgos/p4-2-my-pictures-jessy-moha.png): cuentas Ian y Jessy.
- (f) [`p4-2-recent-john-moha.png`](capturas/p4-hallazgos/p4-2-recent-john-moha.png): documentos recientes de John.
- (i) [`p4-2-coca-pdf-titulo-moha.png`](capturas/p4-hallazgos/p4-2-coca-pdf-titulo-moha.png): primera página de `coca.pdf` (exportado y abierto en el navegador).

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

**Figura P4-3a** (5 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-3a.png). Debajo, cada captura por separado.

- (a) [`p4-3-1-exif-metadata.png`](capturas/p4-hallazgos/p4-3-1-exif-metadata.png): vista *EXIF Metadata* de Autopsy con las 8 fotos, su fecha, modelo y fabricante.
- (b) [`p4-3-2-contenido-foto-mataro.png`](capturas/p4-hallazgos/p4-3-2-contenido-foto-mataro.png): contenido de una foto de `mataro store` (fachada y persianas de un local).
- (c) [`p4-3-3-exif-gps-mataro.png`](capturas/p4-hallazgos/p4-3-3-exif-gps-mataro.png): metadatos completos de `20130404_102715.jpg`: fecha, Samsung GT-I8190, latitud, longitud y altitud.
- (d) [`p4-3-4-geolocalizacion-general.png`](capturas/p4-hallazgos/p4-3-4-geolocalizacion-general.png): módulo *Geolocation*: una única foto con coordenadas, situada en el noreste de España.
- (e) [`p4-3-5-geolocalizacion-mataro-calle.png`](capturas/p4-hallazgos/p4-3-5-geolocalizacion-mataro-calle.png): el mismo punto a nivel de calle (c. del General Llauder, Mataró), con los datos EXIF.

**Figura P4-3b** (5 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-3b.png). Debajo, cada captura por separado.

- (a) [`p4-3-6-foto-sin-exif.png`](capturas/p4-hallazgos/p4-3-6-foto-sin-exif.png): `Maria en negocio Jorge.jpg`: la pestaña *Analysis Results* aparece desactivada porque no hay metadatos.
- (b) [`p4-3-7-hex-sin-exif-jfif.png`](capturas/p4-hallazgos/p4-3-7-hex-sin-exif-jfif.png): vista *Hex* de esa misma foto: cabecera `FF D8 FF E0` + `JFIF`, sin EXIF.
- (c) [`p4-3-8-hex-con-exif.png`](capturas/p4-hallazgos/p4-3-8-hex-con-exif.png): vista *Hex* de `20130404_102715.jpg`: cabecera `FF D8 FF E1` + `Exif`; en los bytes en bruto se lee la fecha, `SAMSUNG`, `GT-I8190` y el firmware.
- (d) [`p4-1-borradas-antes-del-apagado.png`](capturas/p4-hallazgos/p4-1-borradas-antes-del-apagado.png): las 20 fotos borradas definitivamente (`$OrphanFiles`, estado *Unallocated*), creadas y borradas el 2013-06-19 a las 02:11:24 UTC. Ninguna de ellas tiene EXIF (comprobado con `exif_min.py` sobre las 19 recuperadas). Es la misma captura que sirve para el 4.1.
- (e) [`p4-1-foto-recuperada-almacen-mataro.png`](capturas/p4-hallazgos/p4-1-foto-recuperada-almacen-mataro.png): contenido de `Almacen mataro.jpg`, una de las fotos borradas y recuperadas (paquetes prensados marcados con letras). La pestaña *Analysis Results* está desactivada: no tiene EXIF.

### 4.4 Hojas de cálculo

_Responsable: Edu. Horas en UTC salvo que se indique otra cosa._

**Herramientas**: Autopsy 4.23.1 (vistas *File Types → By Extension → Documents → Office* y *By MIME Type → application/vnd.ms-excel*, pestañas *Text* (Apache Tika), *File Metadata* (The Sleuth Kit `istat`) y *Analysis Results* del módulo *Encryption Detection*) y, como contraste, un lector BIFF propio en Python 3.14.3 ([`edu/scripts/biff_min.py`](edu/scripts/biff_min.py)).

**Localización**: se buscaron las hojas de cálculo **por extensión y por tipo real (MIME)**, porque en este disco hay ficheros con la extensión cambiada (ver 4.2). Las dos búsquedas devuelven las mismas hojas: **ninguna hoja de cálculo está oculta con otra extensión**. Lo confirma también una búsqueda de la firma OLE y el flujo `Workbook` en todos los ficheros del disco. Aparecen 3 hojas relevantes; el resto (`excel.xls`, 5.632 bytes, y `excel4.xls`, 1.518 bytes, con fecha de 2008 y repetidas en cada perfil) son **plantillas vacías de Office**, sin relevancia.

| Hoja | Ruta | Cuenta (propietario NTFS) | Estado | Contenido |
|------|------|---------------------------|--------|-----------|
| `contrasenyas.xls` | `C:\Documents and Settings\John\My Documents\` | John (SID …-1003) | Activa | Cuentas y contraseñas |
| `Contactes.xls` | `C:\Documents and Settings\John\Desktop\` | John | Activa, **cifrada** | No accesible |
| `Dc1.xls` (original `Emule Known.met.xls`) | `C:\RECYCLER\S-1-5-21-…-1004\` | Ian (SID …-1004) | **Eliminada** (papelera) | Listado de descargas de eMule |

**1. `contrasenyas.xls`** (ficha [H06](anexo-hallazgos.md#h06)). Una hoja llamada "contrasenyas" con **credenciales de cuatro servicios**: dos correos de Hotmail (`Jhon69@hotmail.com` y `mercanciajp@hotmail.com`), una cuenta de eBay y una de un foro de motor (`foro motor.net`), con sus contraseñas (se omiten en este documento). Todas las contraseñas siguen el patrón `*_pastis`, y uno de los correos se llama **"mercancia"**, la misma palabra que aparece en las fotografías (`mercancia.jpg`). Esas cuentas son líneas de investigación: con autorización judicial, se puede pedir a Microsoft y a eBay el contenido y los registros de acceso.
- **Metadatos internos del documento** (Apache Tika): autor y último autor **`cfouz`**, creado el **2013-04-16 12:30:34Z** y modificado el **2013-04-22 14:34:21Z**. `cfouz` no es ninguna cuenta de este equipo, y la creación es **anterior a la instalación de Windows** (2013-04-18): la hoja **se creó en otro ordenador** y se copió a este. La copia fue el 2013-04-23 00:57:53 (creación en NTFS), dentro de la copia en bloque de los ficheros de John justo después de conectar el USB Kingston DataTraveler 2.0 (ver la línea de tiempo).
- **Hipótesis sobre la hora de modificación**: NTFS da 2013-04-22 23:34:22 y el documento 14:34:21. Coinciden los segundos, así que es el mismo guardado; las 9 horas de diferencia apuntan a que el ordenador de origen tenía otra zona horaria. No se puede confirmar.

**2. `Contactes.xls`** (ficha [H05](anexo-hallazgos.md#h05)). Autopsy la marca como **Notable** con *Encryption Detected: Password protection detected*. Su contenido está **cifrado** (registro `FILEPASS` de Excel): Tika no puede extraer texto y en *Strings* solo aparecen cadenas aleatorias. Las tres contraseñas de `contrasenyas.xls` **no la abren** (ver 4.6). Lo que sí se puede leer son sus **propiedades OLE**, que Excel 97-2003 guarda sin cifrar (leídas con `olefile` de Python sobre la copia exportada; en *Strings* se ven al final): la única hoja del libro se llama **`negoci`**, como la cuenta `negoci_…` de `contrasenyas.xls`; el encabezado "Hojas de cálculo" indica un Excel en español; autor, último autor y empresa son **`UC`** (no `cfouz`, el autor de `contrasenyas.xls`); y las marcas de Office dan creación el 2013-03-27 18:07:31 y último guardado el 2013-03-27 19:07:38. Por su nombre ("contactos") y su ubicación en el escritorio de John podría ser una agenda, pero **su contenido no se puede afirmar**. Su fecha de modificación (2013-03-28 04:07:40) **no es una edición hecha en este equipo**, sino la que el fichero traía de su soporte de origen: si se hubiera modificado aquí, NTFS habría actualizado también la marca de cambio en la MFT, que sigue en la copia en bloque (2013-04-23 00:58:27); además tiene segundos pares y milésimas a cero, como todos los ficheros copiados esa noche, lo que es típico de una memoria FAT (resolución de 2 segundos). Aunque el valor cae en la franja del reloj atrasado (ver 3.3), no forma parte de ella.

**3. `Dc1.xls`, hoja eliminada de la cuenta Ian** (ficha [H36](anexo-hallazgos.md#h36)). Está en la papelera de Ian; su ruta original era `C:\Program Files\eMule\config\Emule Known.met.xls`. Es una exportación a Excel del fichero `known.met` de eMule: 1.058 filas con nombre, hash ed2k, tamaño y fechas de los ficheros que eMule descargó o compartió. Al menos 39 nombres contienen términos asociados a material de abuso sexual infantil, así que **su contenido no se ha visualizado en Autopsy ni se reproduce aquí** (ver punto 5).
- **Prueba de manipulación del reloj**: según `$STANDARD_INFORMATION`, el fichero se **creó** el 2013-04-23 02:12:47, pero su entrada de la MFT **cambió** el 2013-03-28 03:09:54 y se **accedió** el 2013-03-28 03:09:51. Un fichero no puede cambiar un mes antes de existir: confirma que el reloj del sistema se atrasó (ver 3.3).
- También fue creada por el usuario de Office **`cfouz`**, el mismo autor que `contrasenyas.xls`. Dos hojas de dos cuentas distintas comparten origen fuera de este equipo. `cfouz` es el nombre configurado en una instalación de Office y **no identifica a una persona**.

**Conclusión**: hay tres hojas de cálculo relevantes. Las dos de la cuenta John están relacionadas con la actividad investigada: credenciales de cuentas, una de ellas llamada "mercancia", y una posible agenda cifrada a la que no se ha podido acceder. La de la cuenta Ian, eliminada, pertenece a la otra posible conducta delictiva (punto 5). Las dos hojas legibles se crearon fuera del equipo por el mismo usuario de Office.

**Capturas**:

**Figura P4-4** (9 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-4.png). Debajo, cada captura por separado.

- (a) [`p4-4-1-hojas-calculo.png`](capturas/p4-hallazgos/p4-4-1-hojas-calculo.png): documentos de Office por extensión; las 3 hojas relevantes y las plantillas sin relevancia.
- (b) [`p4-4-2-hojas-calculo-por-mime.png`](capturas/p4-hallazgos/p4-4-2-hojas-calculo-por-mime.png): la misma búsqueda por tipo real (MIME): salen las mismas hojas.
- (c) [`p4-4-3-contrasenyas-contenido.png`](capturas/p4-hallazgos/p4-4-3-contrasenyas-contenido.png): contenido de `contrasenyas.xls` (contraseñas tapadas) y sus metadatos internos (autor `cfouz` y fechas).
- (d) [`p4-4-4-contrasenyas-metadatos.png`](capturas/p4-hallazgos/p4-4-4-contrasenyas-metadatos.png): ruta, marcas MAC, MD5 y SHA-256; coinciden con la ficha H06.
- (e) [`p4-4-5-contrasenyas-propietario-si-fn.png`](capturas/p4-hallazgos/p4-4-5-contrasenyas-propietario-si-fn.png): propietario NTFS = SID de John; `$FILE_NAME` coherente con `$STANDARD_INFORMATION`.
- (f) [`p4-4-6-contactes-cifrado-detectado.png`](capturas/p4-hallazgos/p4-4-6-contactes-cifrado-detectado.png): `Contactes.xls`: *Encryption Detected – Password protection detected*.
- (g) [`p4-4-7-contactes-sin-texto-legible.png`](capturas/p4-hallazgos/p4-4-7-contactes-sin-texto-legible.png): *Extracted Text* desactivado y en *Strings* solo cadenas aleatorias (contenido cifrado).
- (h) [`p4-4-8-dc1-metadatos.png`](capturas/p4-hallazgos/p4-4-8-dc1-metadatos.png): `Dc1.xls` en la papelera de Ian: ruta, fechas incoherentes, MD5 y SHA-256 (sin abrir su contenido).
- (i) [`p4-4-9-dc1-propietario-si.png`](capturas/p4-hallazgos/p4-4-9-dc1-propietario-si.png): propietario = SID de Ian; creado el 23/04 pero con la MFT modificada el 28/03.

### 4.5 Ficheros comprimidos

**Herramienta**: Autopsy 4.23.1 → `File Views → File Types → By Extension → Archives` (contrastado con `By MIME Type`).

Autopsy clasifica **18 ficheros** como comprimidos. Se distinguen dos grupos:

1. **Ficheros del sistema y de instaladores** (`.cab`): `sp3.cab`, `hscmui.cab`, `hscsp_w3.cab`, `pchdt_w3.cab`, `instance_Professional_32_1033.cab`, `package_1.cab` … `package_6.cab`. Los ficheros con fecha 2008-04-14 corresponden al Service Pack 3 de Windows XP y los demás, a paquetes de instalación de Office. **Sin relevancia para el caso.**
2. **`pedofilia.zip`**: Autopsy detecta **dos instancias idénticas** (mismo MD5 y SHA-256, 8.899.826 bytes), marcadas como *Notable* con cifrado de contenido (*Content-only Encryption*):
   - `C:\Documents and Settings\Ian\My Documents\My Pictures\pedofilia.zip` (cuenta **Ian**).
   - `C:\Program Files\eMule\Incoming\pedofilia.zip`, la **carpeta de descargas de eMule** (red P2P eDonkey). Esto indica que el fichero se obtuvo por descarga P2P.

   Ambas están en la ficha [H37](anexo-hallazgos.md#h37). Su contenido no se analiza por tratarse de un posible hallazgo casual ajeno al objeto de la pericia (ver el punto 5).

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
- Se localizó en la imagen el fichero `contrasenyas.xls` (perfil de John, ficha [H06](anexo-hallazgos.md#h06)) con credenciales de la cuenta. Se probaron las tres (`negoci_p****`, `john_p****`, `jhon_p****`) y sus variantes razonables (`negocio_p****`, `pastis`, `jpastis`, `jpsp`, `Jhon69`, `mercancia`, `negoci`, y con mayúscula inicial): **ninguna abre el fichero**.
- Se buscó la contraseña en toda la imagen con *Keyword Search* (`pastis`, `contactes`, `password`, `clave`): solo aparecen falsos positivos del sistema y el alias «John Pastis» en la actividad web; **no hay ninguna contraseña en claro**.
- **Verificación independiente**: un segundo analista del equipo repitió la búsqueda (`pastis`, `contactes`, `Ezberria`, `Luisma`) y revisó el *slack space* del fichero, con el mismo resultado negativo. Dos analistas confirman el hallazgo.

**Resultado**: `Contactes.xls` queda **localizado y documentado, pero no se ha obtenido su contraseña**: se probaron las credenciales halladas en `contrasenyas.xls` y sus variantes, y la contraseña no aparece en claro en ninguna parte de la imagen. Su contenido es, por tanto, **inaccesible** con los datos disponibles. Como actuación futura **amparada por la autorización judicial**, se propone un **ataque de diccionario / por fuerza bruta** sobre el fichero cifrado. El nombre («contactos») y su ubicación en el escritorio de John sugieren una agenda del negocio, pero su contenido no puede afirmarse sin abrirlo.

> Capturas: ver [sergio/notas.md](sergio/notas.md) (`p4-6-*`).

### 4.7 Actividad de navegación por Internet

Herramientas: Autopsy 4.23.1 (Recent Activity: Web History, Web Search, Web Bookmarks y Recent Documents), con las tablas exportadas a CSV y filtradas por cuenta mediante la columna Username del historial. El navegador es Internet Explorer 6 (ficheros `index.dat` de cada perfil). TypedURLs y cookies, de Edu con RegRipper ([edu/notas.md](edu/notas.md)).

**Ajuste de horas.** Para un mismo acceso, Autopsy muestra en el historial una hora 2 horas anterior a la del acceso directo LNK y a la de NTFS. Por ejemplo, la apertura de `URL download.txt` figura a las 22:50:34 del 22/04 en el historial y a las 00:50:34 del 23/04 en su LNK, y lo mismo ocurre con `terrassa store` (22:58:10 frente a 00:58:10) y con la configuración de eMule (00:10-00:14 frente a 02:09-02:14). Con la hora corregida, las búsquedas de Jessy empiezan a las 02:19, justo después de que la cuenta Jessy borrara el acceso directo de eMule (02:18:33 según INFO2), y la actividad de Ian con eMule cuadra con la conexión del USB. Hay además una tercera fuente independiente, el UserAssist del registro (que guarda en UTC la última ejecución de cada programa): la cuenta Ian abre Internet Explorer a las 01:58:16 del 24/04 y su primera búsqueda de esa sesión figura en el historial a las 23:58 del 23/04, exactamente 2 horas antes; la cuenta Jessy abre Internet Explorer por última vez a las 02:23:40 del 23/04, dentro de su navegación corregida (02:19-02:24). Por eso las horas de este apartado son las del historial más 2 horas, en UTC. La causa más probable es que Autopsy interpreta esas marcas con la zona de la fuente de datos (Europe/Madrid, UTC+2 en abril). Las fechas posteriores al 25/04/2013 dependen del reloj manipulado (ver 3.3) y solo indican el orden de los hechos.

**Historial**

Cuenta John:

| Hora (UTC) | Actividad |
|---|---|
| 23/04/2013 00:50-00:58 | Abre desde el disco `Desktop\drv PC\URL download.txt`, `My Documents\terrassa store\20130329_140035.jpg` y `store plane.gif`, recién copiados |
| 23/04/2013 01:58-02:00 | Google Maps: "Terrassa - Rambla", "Parc Vallparadís, Terrassa", "Carrer Gran de Sant Andreu, 505, 08030 Barcelona" y "MATARO PARC, Mataró" |
| 23/04/2013 02:01 | Visita y guarda en favoritos tres páginas sobre la regulación y el control de drogas (GOV.UK, CADCA y EMCDDA) |
| 23/04/2013 02:02-02:04 | Busca en Google "building drugs at home" y en YouTube "building drugs at home", "building coca", "building cocaine" y "how to building cocaine". Reproduce un vídeo (`youtube.com/watch?v=sHzdsFiBbFc`) |
| 23/04/2013 02:04-02:07 | Busca "john pastis" en Google, abre el perfil de Facebook `john.pastis.1` y busca "john pastis", "drugs" y "jpastis" en el foro `foromotor.foroactivo.com`. Busca "john pastis" y "j pastis" en eBay |
| 24/04/2013 01:59 | Busca "cocaine price" y "price cocaine spain catalonia". Visita `narcoticnews.com` (precios de la cocaína en EE. UU.) y un hilo de `bluelight.ru` titulado "cocaine in spain" |
| 25/04/2013 23:00 (reloj alterado) | Busca "mataro park horarios" y "terrassa vallparadis". Visita `noticias.juridicas.com` (derecho penal) y busca "pena delito trafico de droga" y "codigo penal español" |
| 30/04/2013 23:01 (reloj alterado) | Google Maps: "MATARO PARC", "Passeig del Vint-i-Dos de Juliol 555, Terrassa", "renfe, Terrassa" y "renfe, mataro". Visita `renfe.com` |
| 01/05/2013 20:03 (reloj alterado) | Visita `fotomotor.es` y la categoría Minimotos y Pocket Bikes de eBay |

Cuenta Ian:

| Hora (UTC) | Actividad |
|---|---|
| 23/04/2013 02:10-02:14 | Abre desde el explorador `preferences.ini` de eMule y `Emule Known.met.xls`, tanto en `C:\Program Files\eMule\config\` como en `F:\UOC\agaur\` (memoria USB) |
| 23/04/2013 02:15-02:16 | Búsquedas en Google con términos explícitos relacionados con material de abuso sexual infantil. No se reproducen (ver pregunta 5) |
| 24/04/2013 01:58 | Busca foros sobre el mismo tema y visita un hilo de un foro con un título relacionado (ver pregunta 5) |

Cuenta Jessy:

| Hora (UTC) | Actividad |
|---|---|
| 23/04/2013 02:19-02:24 | Busca en Bing "perritos", "perritos terrassa" y protectoras de animales en Terrassa y Montcada i Reixac. Visita `telecinco.es` (Sálvame) y una sección de prensa del corazón. Sin relación aparente con los hechos investigados |

**Favoritos**

Además de los enlaces que Windows crea por defecto (MSN, Hotmail, Windows Media, Radio Station Guide, Customize Links, Windows Marketplace), en la cuenta John hay tres favoritos añadidos el 23/04/2013 entre las 02:01:09 y las 02:01:50 UTC:

- *Controlled drugs licences, fees and returns - Detailed guidance - GOV.UK* (`https://www.gov.uk/controlled-drugs-licences-fees-and-returns`)
- *CADCA: Building drug-free communities* (`http://www.cadca.org/`)
- *EMCDDA: Building a national drugs observatory, a joint handbook* (`http://www.emcdda.europa.eu/publications/joint/ndo-handbook`)

Son páginas públicas e institucionales sobre el control de drogas. Por sí solas no indican una conducta ilícita, pero muestran interés por el tema en la misma sesión que las búsquedas sobre fabricar cocaína.

**Búsquedas**

Autopsy recupera 366 búsquedas, aunque la mayoría son las sugerencias de autocompletar que Google guarda mientras se teclea letra a letra ("t", "te", "ter"...). Las búsquedas completas relevantes son las que aparecen en las tablas del historial. Resumen por temas:

- Fabricación de drogas (John): "building drugs at home", "building coca", "building cocaine", "how to building cocaine".
- Precio de la cocaína (John): "cocaine price", "price cocaine spain catalonia".
- Consecuencias penales (John): "pena delito trafico de droga", "codigo penal español".
- Lugares (John): Terrassa (Rambla, Parc Vallparadís, Passeig del Vint-i-Dos de Juliol), Mataró (Mataró Parc y sus horarios), la estación de Renfe de cada ciudad y una dirección de Barcelona (Carrer Gran de Sant Andreu, 505).
- Identidad en línea (John): "john pastis", "jpastis" y "j pastis".
- Material de abuso sexual infantil (Ian): ver pregunta 5.
- Ocio (Jessy): animales y programas de televisión.

**Otros rastros (cookies, descargas, caché)**

- TypedURLs de John (direcciones tecleadas a mano): `foromotor.es`, `hotmail.com`, `renfe.es`, `ebay.es`, `google.es` y la búsqueda "terrassa vallparadis".
- Cookies de John: `narcoticnews`, `emcdda.europa`, `cadca`, `bluelight`, `mataro-parc`, `terrassa`, `renfe`, `ebay`, `facebook`, `noticias.juridicas`. Las de Ian y Jessy son de publicidad y portales.
- Caché de Internet Explorer: `emcdda_building[1].jpg` en el perfil de John (imagen descargada de la web del EMCDDA, cámara Nikon D300, 2010) y `Scan_Pic0005[1].jpg` en el de Jessy (escaneada con una HP en 2012). Son imágenes descargadas al navegar, no fotografías del usuario.
- Accesos directos recientes (LNK): confirman con hora NTFS las aperturas de `drv PC`, `URL download.txt`, `terrassa store`, sus fotos y `store plane.gif` (John), y de la configuración de eMule y `F:\UOC\agaur\Emule Known.met.xls` (Ian).

**Relación con otros hallazgos**

- Las búsquedas de lugares coinciden con los nombres de las carpetas `terrassa store` y `mataro store`, y con la foto con GPS tomada en Mataró (41.532609, 2.437281).
- John busca "drugs" en `foromotor.foroactivo.com`. El documento `providers.ico` cita como contacto para MDA a "foro motor.net, contacto Ian34", y `contrasenyas.xls` guarda credenciales de "foro motor.net". Es una coincidencia que conviene investigar. El alias "Ian34" no permite afirmar ninguna relación con la cuenta Ian.
- La búsqueda de penas y del Código Penal muestra interés por las consecuencias legales. No prueba por sí sola que el usuario supiera que cometía un delito.
- Toda la actividad se atribuye a cuentas de usuario, no a personas: el equipo estaba en un domicilio compartido y las tres cuentas eran de administrador.

**Capturas y explicación**:

**Figura P4-7** (5 capturas en una sola imagen, con su letra): [abrir figura](capturas/laminas/P4-7.png). Debajo, cada captura por separado.

- (a) [`p4-7-1-lnk-recientes-jesus.png`](capturas/p4-hallazgos/p4-7-1-lnk-recientes-jesus.png): Recent Documents de Autopsy (accesos directos LNK). Sirve de referencia horaria para el ajuste de 2 horas.
- (b) [`p4-7-2-mapa-gps-mataro-jesus.png`](capturas/p4-hallazgos/p4-7-2-mapa-gps-mataro-jesus.png): las coordenadas de la foto `20130404_102715.jpg` situadas en Mataró.
- (c) [`p4-7-3-historial-john-jesus.png`](capturas/p4-hallazgos/p4-7-3-historial-john-jesus.png): Web History ordenado por cuenta, con entradas de John (Google Maps, foromotor, EMCDDA, GOV.UK, bluelight, Código Penal). Horas tal como las muestra Autopsy, sin el ajuste de 2 horas.
- (d) [`p4-7-4-busquedas-drogas-john-jesus.png`](capturas/p4-hallazgos/p4-7-4-busquedas-drogas-john-jesus.png): Web Search ordenado por fecha, con las búsquedas "building drugs at home", "building coca", "building cocaine" y "how to building cocaine" y el autocompletar letra a letra.
- (e) [`p4-7-5-favoritos-john-jesus.png`](capturas/p4-hallazgos/p4-7-5-favoritos-john-jesus.png): Web Bookmarks, con los tres favoritos sobre drogas (EMCDDA, CADCA y GOV.UK) entre los predeterminados de Windows.

## 5. Hallazgos de otra posible conducta delictiva

**Herramienta**: Autopsy 4.23.1 (*Data Artifacts → Installed Programs, Run Programs, USB Device Attached, Web History, Web Search, Recent Documents*; papelera `RECYCLER`; *File Types → Archives*; *Encryption Detection*). **Horas en UTC.** Los hechos se atribuyen a **cuentas de usuario**, no a personas.

Durante el análisis del delito investigado (tráfico de drogas) aparecieron **indicios de un posible delito distinto**: tenencia y posible difusión de **material de abuso sexual infantil (MASI)**, vinculados a la cuenta **Ian**. Se trata de un **hallazgo casual**.

### 5.1 Descripción (datos observados)

- **eMule instalado desde un USB**: la cuenta Ian instaló el programa de intercambio P2P **eMule** el 2013-04-23 02:07:44 desde `F:\UOC\agaur\` (unidad extraíble) y lo ejecutó por última vez el 2013-04-25 02:07:26.
- **Listado de descargas borrado**: en la papelera de Ian está `Dc1.xls` (nombre original `Emule Known.met.xls`, ficha [H36](anexo-hallazgos.md#h36)), un listado de 1.058 ficheros de eMule. **Al menos 39 nombres** contienen términos usados para identificar MASI. *(Los nombres no se reproducen en el informe.)*
- **Fichero cifrado `pedofilia.zip`** (186 imágenes), con **dos copias idénticas** (mismo MD5 `a54529c01bf3a24963ded1fa74579de5`, ficha [H37](anexo-hallazgos.md#h37)):
  - `C:\Documents and Settings\Ian\My Documents\My Pictures\pedofilia.zip`.
  - `C:\Program Files\eMule\Incoming\pedofilia.zip`, creada 18 s después. `Incoming` es la carpeta que eMule (según `preferences.ini`) **comparte por defecto** en la red P2P: es un **indicio de posible distribución**, no una prueba.
- **Copia del listado en el USB**: entre las 02:10 y las 02:14 del 2013-04-23, la cuenta Ian abrió `Emule Known.met.xls` tanto en `C:\Program Files\eMule\config\` como en `F:\UOC\agaur\` (historial de Internet Explorer de Ian y accesos directos LNK). Existe, por tanto, otra copia del listado fuera del equipo. La memoria conectada en ese momento es una Kingston DataTraveler 2.0, número de serie `5B8802000100` (USB Device Attached, 2013-04-23 02:07:08).
- **Búsquedas en Internet**: el 2013-04-23 entre las 02:15 y las 02:16, la cuenta Ian hizo en Google varias búsquedas con términos explícitos de MASI, y el 2013-04-24 hacia las 01:58 buscó foros sobre el tema y visitó un hilo de un foro con un título relacionado (detalle y ajuste horario en la [4.7](#47-actividad-de-navegación-por-internet); los términos no se reproducen). Indican una búsqueda activa de ese contenido, no solo su tenencia.
- **La cuenta Jessy** borró el acceso directo de eMule del escritorio común (ficha [H38](anexo-hallazgos.md#h38)) el 2013-04-23 02:18:33, 4 minutos después de que la cuenta Ian lo usara.
- **Secuencia del 2013-04-25**: la última ejecución de eMule por la cuenta Ian (02:07:26) es 35 segundos anterior a la apertura del panel Fecha y hora desde esa misma cuenta (02:08:01), con el que se atrasó el reloj (ver 3.3). Se deja constancia del orden de los hechos, sin atribuirle una intención.

### 5.2 Localización

| Elemento | Ruta | Ficha |
|----------|------|-------|
| `pedofilia.zip` (copia 1) | `C:\Documents and Settings\Ian\My Documents\My Pictures\` | [H37](anexo-hallazgos.md#h37) |
| `pedofilia.zip` (copia 2) | `C:\Program Files\eMule\Incoming\` | [H37](anexo-hallazgos.md#h37) |
| `Dc1.xls` (listado `Emule Known.met.xls`) | Papelera de Ian (`RECYCLER\...-1004`) | [H36](anexo-hallazgos.md#h36) |
| Instalación de eMule | `C:\Program Files\eMule\` | — |
| Copia de `Emule Known.met.xls` fuera del equipo | `F:\UOC\agaur\` (memoria Kingston DataTraveler 2.0, serie `5B8802000100`) | — |
| Búsquedas web | `index.dat` del perfil de Ian (Internet Explorer) | — |

### 5.3 Actuaciones propuestas

1. **Detener el análisis de ese material**: no descomprimir, no visualizar y no intentar descifrar `pedofilia.zip`. La autorización judicial cubre el delito de tráfico de drogas; esto es un hallazgo casual de un posible delito distinto (art. 189 CP).
2. **Comunicarlo de inmediato al juzgado instructor** para que amplíe la autorización o abra diligencias separadas.
3. **Preservar y documentar** ubicación, tamaño y hash (MD5/SHA-256) de `pedofilia.zip` y del listado `Dc1.xls`, sin acceder a su contenido.
4. **Con la debida autorización**: cotejar los hashes ed2k/MD5 con las bases de datos policiales de MASI; analizar la configuración de eMule (`known.met`, `preferences.ini`, carpetas compartidas) para determinar si **compartía** (distribución) o solo descargaba; y localizar y analizar la memoria USB Kingston DataTraveler 2.0 con número de serie `5B8802000100`, que contenía `F:\UOC\agaur\` (instalador de eMule y una copia del listado).
5. **Atribución**: los hechos se vinculan a la **cuenta Ian**, no a una persona. En un domicilio compartido y con las tres cuentas como administradoras, cualquiera con acceso al equipo podría haber usado otra cuenta.
