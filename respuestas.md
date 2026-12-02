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

**Equipo anfitrión (estación de análisis)**: Windows 11 Home, versión 10.0.26300; CPU _(pendiente: ver `Configuración → Sistema → Información`)_; _(RAM)_ GB. El análisis se realiza directamente sobre el equipo anfitrión, sin máquina virtual.

**Ubicación de la evidencia y del caso**: para no comprometer el disco del sistema (`C:`, con poco espacio libre) ni la integridad de las evidencias, tanto la imagen como el caso de Autopsy se ubican en el disco `D:` (NTFS, con espacio suficiente):
- Contenedor original sin modificar: `D:\imagen-k\Evidencias_Drug_Trafficking.zip`.
- Copia de trabajo (segmentos extraídos): `D:\imagen-k\evidencia\AFI_W.E01` … `AFI_W.E04`.
- Caso de Autopsy: `D:\imagen-k\caso\`.
- Ficheros exportados para su análisis: `D:\imagen-k\export\`.

**Copia y verificación de la evidencia**: se calculó el MD5 de los cuatro segmentos con `md5sum` (GNU coreutils, en Git Bash) y coinciden con los MD5 de adquisición facilitados; también coincide el MD5 del `.zip` contenedor. Como comprobación adicional se calculó el SHA-1 de cada segmento. Todo el análisis se hace sobre la copia, y tanto FTK Imager como Autopsy abren la imagen en **solo lectura** (ver [cadena-custodia.md](cadena-custodia.md)).

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Autopsy | 4.23.1 | Herramienta principal de análisis: sistema de ficheros, borrados, EXIF, extensiones falsas, cifrado, comprimidos y actividad web |
| AccessData FTK Imager | 8.3.0.27 | Visualización del árbol de particiones y exportación de ficheros concretos |
| GNU `md5sum` / `sha1sum` (coreutils) | 8.32 | Verificación de la integridad de los segmentos (MD5 y SHA-1) |
| Git para Windows (Git Bash) | 2.47.1 | Entorno de línea de comandos y control de versiones del repositorio del grupo |
| Python | 3.13.5 | Scripts auxiliares de apoyo |

**Configuración de Autopsy**:
- Zona horaria de la fuente de datos: **Europe/Madrid**. Las marcas de tiempo de NTFS se almacenan en UTC; en el trabajo del grupo se expresan en **UTC**.
- Módulos de ingesta ejecutados: Recent Activity, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Picture Analyzer, Encryption Detection, Interesting Files Identifier, Keyword Search, Hash Lookup y Data Source Integrity.

**Capturas**:
- [`p1-1-anfitrion-sergio.png`](capturas/p1-entorno/p1-1-anfitrion-sergio.png): características del equipo anfitrión (`winver` + Información del sistema) _(pendiente)_.
- [`p1-2-ftk-version-sergio.png`](capturas/p1-entorno/p1-2-ftk-version-sergio.png): versión de FTK Imager (`Help → About`) _(pendiente)_.
- [`p1-3-autopsy-version-sergio.png`](capturas/p1-entorno/p1-3-autopsy-version-sergio.png): versión de Autopsy (`Help → About`) _(pendiente)_.
- [`p1-4-md5-sergio.png`](capturas/p1-entorno/p1-4-md5-sergio.png): verificación MD5 de los segmentos con `md5sum` _(pendiente)_.
- [`p1-5-autopsy-modulos-sergio.png`](capturas/p1-entorno/p1-5-autopsy-modulos-sergio.png): módulos de ingesta seleccionados _(pendiente)_.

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

### 4.2 Documentos y fotografías relacionados con las conductas delictivas

### 4.3 Metadatos de las fotografías

### 4.4 Hojas de cálculo

### 4.5 Ficheros comprimidos

### 4.6 Ficheros protegidos con contraseña

### 4.7 Actividad de navegación por Internet

- Historial:
- Favoritos:
- Búsquedas:
- Otros rastros (cookies, descargas, caché):

## 5. Hallazgos de otra posible conducta delictiva

- **Descripción**:
- **Localización**:
- **Actuaciones propuestas**:
