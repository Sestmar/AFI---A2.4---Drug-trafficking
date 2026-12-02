# Notas de trabajo · Sergio

Parte asignada: **P1** (entorno, individual), **P4.5** (ficheros comprimidos) y **P4.6** (ficheros protegidos con contraseña).

Herramienta principal: Autopsy 4.23.1. **Todas las horas están en UTC**, según el criterio del anexo del grupo. Hay que tener en cuenta el aviso del anexo: el reloj del sistema se atrasó 28 días el 2013-04-25, así que las marcas entre el 2013-03-28 02:08 y las ~05:00 UTC corresponden en realidad al 2013-04-25.

---

## P4.5 · Ficheros comprimidos

**Herramienta**: Autopsy 4.23.1 → `File Views → File Types → By Extension → Archives`.

![Archives en Autopsy](capturas/p4-5-1-archives-autopsy.png)

**Qué demuestra**: Autopsy clasifica **18 ficheros** como comprimidos por su extensión. Se dividen en dos grupos:

1. **Ficheros `.cab` del sistema y de instaladores** (`sp3.cab`, `hscmui.cab`, `hscsp_w3.cab`, `pchdt_w3.cab`, `instance_Professional_32_1033.cab`, `package_1.cab` … `package_6.cab`). Las fechas de modificación de 2008-04-14 coinciden con la publicación del Service Pack 3 de Windows XP, y los demás son paquetes de instalación de Office. **No tienen relevancia para el caso.**
Lista completa exportada con `Save Table as CSV`: [archives.csv](archives.csv). Resumen:

| Grupo | Ficheros | Valoración |
|-------|----------|------------|
| Cabinets del sistema (`.cab`) | `data1.cab`, `driver.cab`, `sp3.cab`, `hscmui.cab`, `hscsp_w3.cab`, `pchdt_w3.cab`, `instance_Professional_32_1033.cab`, `package_1.cab`–`package_6.cab` (13) | Propios de Windows XP SP3, de la ayuda (pchealth) e instaladores. Sin relevancia. |
| Caché de Internet y DRM | `swflash[1].cab` (Temporary Internet Files de Jessy), `npdrmv2.zip`, `npds.zip` (Windows Media Player) (3) | Temporales del sistema y del navegador. Sin relevancia. |
| **Contenido del caso** | `pedofilia.zip` ×2 | **Cifrados, Notable.** Ver abajo. |

2. **`pedofilia.zip` (dos instancias idénticas)**: mismo tamaño (8 899 826 B) e **idéntico hash** (misma MD5 y SHA-256), es decir, el mismo fichero en dos rutas. Autopsy las marca como *Notable* con **Content-only Encryption**: el contenido del zip está cifrado.

| Instancia | Ruta | Cuenta | M (UTC) | C (UTC) | MD5 |
|-----------|------|--------|---------|---------|-----|
| (1) | `C:\Documents and Settings\Ian\My Documents\My Pictures\pedofilia.zip` | Ian | 2013-03-28 04:33:36 | 2013-04-23 02:08:36 | `a54529c01bf3a24963ded1fa74579de5` |
| (2) | `C:\Program Files\eMule\Incoming\pedofilia.zip` | — (carpeta de descargas de eMule, programa P2P) | 2013-03-28 04:33:36 | 2013-04-23 02:08:54 | `a54529c01bf3a24963ded1fa74579de5` |

SHA-256 (ambas): `34ce197333d7bd4b5b971039c16adfe36f252880e0c4124bcad4b2f8e119149d`. Ficha del anexo: [H37](../anexo-hallazgos.md#h37).

**Interpretación**:
- **Dato observado**: la copia (2) está en `Program Files\eMule\Incoming`, la carpeta donde **eMule** (red P2P eDonkey) deposita las descargas completadas.
- **Dato observado**: las dos instancias son el mismo fichero (hash idéntico) y se crearon con 18 segundos de diferencia el 23/04/2013.
- **Hipótesis**: el fichero se obtuvo por descarga P2P con eMule y hay una segunda copia en la carpeta de imágenes de la cuenta Ian. No se puede afirmar la dirección exacta de la copia solo con estas marcas.
- **Dato observado**: la M (28/03) es una **fecha heredada del soporte de origen**, no una edición en este equipo. Las dos copias se crearon el 23/04, antes de que el reloj se atrasara (25/04, ver 3.3), así que su M no pertenece a esa franja.

**Comprobación de extensiones falsas**: la clasificación por tipo MIME coincide con la de por extensión; no se detectan comprimidos disfrazados con otra extensión dentro de este grupo.

---

## P4.6 · Ficheros protegidos con contraseña

**Herramienta**: Autopsy 4.23.1, módulo *Encryption Detection* → `Analysis Results → Encryption Detected` y `Encryption Suspected`.

![Encryption Detected](capturas/p4-6-1-encryption-detected.png)

![Encryption Suspected](capturas/p4-6-2-encryption-suspected.png)

**Qué demuestran**:

*Encryption Detected* (3 resultados, puntuación *Notable*):

| Fichero | Tipo de protección | Ruta | Cuenta | Acceso al contenido |
|---------|--------------------|------|--------|---------------------|
| `Contactes.xls` | Excel con contraseña de apertura (*Password protection detected*) | `C:\Documents and Settings\John\Desktop\Contactes.xls` | John | _En curso_ |
| `pedofilia.zip` (2 copias) | Zip con el contenido cifrado (*Content-only Encryption*) | Ver la P4.5 | Ian (copia 1) | **No se intenta** (ver la nota) |

*Encryption Suspected* (2 resultados, *Likely Notable*):

| Fichero | Motivo | Valoración |
|---------|--------|------------|
| `oembios.bin` (2) | Entropía alta (7,999988) | **Falso positivo.** Es un fichero de Windows XP que almacena los datos de licencia OEM y está cifrado por diseño. No tiene relevancia para el caso. |

### Ficha de `Contactes.xls`

**Herramienta**: Autopsy 4.23.1 → pestaña *File Metadata* (incluye la salida de `istat` de The Sleuth Kit).

![Metadatos de Contactes.xls](capturas/p4-6-3-contactes-metadata.png)

![istat de Contactes.xls (1)](capturas/p4-6-4-contactes-istat-1.png)

![istat de Contactes.xls (2)](capturas/p4-6-5-contactes-istat-2.png)

| Campo | Valor |
|-------|-------|
| Ruta completa | `C:\Documents and Settings\John\Desktop\Contactes.xls` (nombre corto 8.3: `CONTAC~1.XLS`) |
| Tipo MIME | `application/vnd.ms-excel` (Excel 97-2003) |
| Tamaño lógico | 14 848 bytes |
| Estado | Activo (*Allocated*), entrada de la MFT 11068 |
| Propietario (SID) | `S-1-5-21-1343024091-152049171-725345543-1003` → RID **1003**, el de la cuenta **John**, que coincide con la ruta del perfil |
| MD5 | `84f9be74d345e59725a8c793e7370d8f` (ficha [H05](../anexo-hallazgos.md#h05)) |
| M (UTC) | 2013-03-28 04:07:40 |
| A (UTC) | 2013-04-23 00:58:27 |
| C (UTC) | 2013-04-23 00:58:27 |
| E (UTC) | 2013-04-23 00:58:27 |

> `istat` muestra las mismas marcas en la zona horaria del equipo del analista (CES). En este trabajo se usa **UTC**.

**Interpretación**:
- **Dato observado**: el fichero llegó al Escritorio de John el 2013-04-23 a las 00:58:27 UTC (C, E y `$FILE_NAME`), en la copia en bloque desde el USB.
- **Dato observado**: la M (2013-03-28 04:07 UTC) es una **fecha heredada del soporte de origen**, NO una edición en este equipo (corrección de Edu, commit `f84bde1`). Si se hubiera modificado aquí, NTFS habría actualizado también la marca de cambio en la MFT, que sigue en la copia del 23/04; además los segundos pares y las milésimas a cero son típicos de FAT (resolución de 2 s). Aunque el valor caiga en la franja del reloj atrasado, no pertenece a ella: el fichero se creó el 23/04, antes del cambio de reloj del 25/04.
- **Metadatos OLE** (legibles aunque el contenido esté cifrado): la única hoja se llama `negoci` (como la cuenta `negoci_…` de `contrasenyas.xls`) y el autor/empresa es `UC`. Son indicios de que es una agenda del negocio, pero su contenido no se puede afirmar sin abrirlo.

**Búsqueda de la contraseña dentro de la imagen** (Keyword Search, *Substring Match*):
- El índice de Keyword Search no existía en el primer ingest. Se volvió a lanzar el módulo (junto con Hash Lookup y Data Source Integrity) desde `Run Ingest Modules`.
- Credenciales de `contrasenyas.xls` (John, ficha [H06](../anexo-hallazgos.md#h06)) probadas sobre la copia exportada: `negoci_p****`, `john_p****`, `jhon_p****`, y variantes (`negocio_p****`, `pastis`, `jpastis`, `jpsp`, `Jhon69`, `mercancia`, `negoci`, y las mismas con mayúscula inicial) → **ninguna abre** el fichero.
- Búsquedas de texto en toda la imagen:
  - `pastis` (58 resultados): todos ruido. Es el **apellido/alias de la cuenta John** («John Pastis», perfil de Facebook en caché) y publicidad del licor Pastis (Pernod Ricard). No hay contraseña nueva.
  - `contactes`: **sin resultados**.
  - `password` (1023): todos de ficheros del sistema (`*.dll`, ayudas `*.chm`, `oobe\setup`). Ninguna nota de usuario.
  - `clave` (27): cadenas de DLL en español y el metadato «Palabras clave» de `coca.pdf`. Ninguna contraseña.
- Capturas: `p4-6-8-keyword-pastis.png`, `p4-6-9-keyword-password.png`, `p4-6-10-keyword-clave.png`.

**Conclusión P4.6**: `Contactes.xls` queda **localizado y documentado, pero NO accesible**. Su contraseña de apertura no coincide con ninguna credencial de la cuenta y **no aparece en claro en ninguna parte de la imagen**.

**Nota sobre `pedofilia.zip`**: el nombre sugiere un posible delito distinto del que se investiga, y su análisis queda fuera del objeto de la pericia. No se intenta acceder al contenido. Se documenta su existencia, ubicación, tamaño, hash y marcas de tiempo, y se propone comunicarlo a la autoridad judicial como **hallazgo casual** (ver la P5).
