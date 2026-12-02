# Parte 1 · Análisis forense del sistema

> En cada respuesta hay que indicar: **herramienta empleada**, **captura** (en `capturas/`) y **una explicación de lo que demuestra**.
> Hay que distinguir siempre el **dato observado** de la **hipótesis**, y atribuir los hechos a **cuentas de usuario**, no a personas.

## 1. Entorno de trabajo

- Equipo anfitrión: _(SO, CPU, RAM, disco donde se trabaja)_
- Herramientas y versiones: Autopsy 4.23.1, FTK Imager _(versión)_, md5sum (Git Bash), _(otras)_
- Ubicación de la evidencia y del caso: _(disco y carpeta de trabajo)_
- Zona horaria configurada en las herramientas: Europe/Madrid (UTC+1)

**Captura**:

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
