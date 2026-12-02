# Notas de trabajo · Sergio

Parte asignada: **P1** (entorno, individual), **P4.5** (ficheros comprimidos) y **P4.6** (ficheros protegidos con contraseña).

Herramienta principal: Autopsy 4.23.1. Las marcas de tiempo de las capturas se muestran en **UTC**, que es la zona que tiene configurada la vista de Autopsy.

---

## P4.5 · Ficheros comprimidos

**Herramienta**: Autopsy 4.23.1 → `File Views → File Types → By Extension → Archives`.

**Captura**: [p4-5-1-archives-autopsy.png](capturas/p4-5-1-archives-autopsy.png)

![Archives en Autopsy](capturas/p4-5-1-archives-autopsy.png)

**Qué demuestra**: Autopsy clasifica **18 ficheros** como comprimidos por su extensión. Se dividen en dos grupos:

1. **Ficheros `.cab` del sistema y de instaladores** (`sp3.cab`, `hscmui.cab`, `hscsp_w3.cab`, `pchdt_w3.cab`, `instance_Professional_32_1033.cab`, `package_1.cab` … `package_6.cab`). Las fechas de modificación de 2008-04-14 coinciden con la publicación del Service Pack 3 de Windows XP, y los demás son paquetes de instalación de Office. **No tienen relevancia para el caso.**
2. **`pedofilia.zip` (dos copias)**: el mismo tamaño, 8 899 826 bytes, y la misma fecha de modificación, 2013-03-28 04:33:36 UTC. Se crearon en el disco el 2013-04-23 a las 02:08:36 y a las 02:08:54 UTC. Autopsy les asigna la puntuación *Notable* y el resultado **Encryption Detected – Content-only Encryption (Archive File)**: el zip está cifrado con contraseña.

| Fichero | Ruta | Tamaño | Modificado (UTC) | Creado (UTC) | Estado | Cuenta |
|---------|------|--------|------------------|--------------|--------|--------|
| pedofilia.zip (1) | _pendiente_ | 8 899 826 B | 2013-03-28 04:33:36 | 2013-04-23 02:08:36 | Allocated | _pendiente_ |
| pedofilia.zip (2) | _pendiente_ | 8 899 826 B | 2013-03-28 04:33:36 | 2013-04-23 02:08:54 | Allocated | _pendiente_ |

**Observación**: la fecha de modificación (28/03) es **anterior** a la de creación (23/04). Es lo normal cuando se copia o se extrae un fichero: se conserva la fecha de modificación original y la de creación es la de la llegada al disco. **Hipótesis**: el zip se trajo de otro soporte o se descargó, y después se duplicó 18 segundos más tarde.

_Pendiente_: el resto de la lista (hay 18 resultados y la captura muestra 15), la ruta completa y el MD5 de cada zip, y comprobar con `By MIME Type` si hay comprimidos con la extensión cambiada.

---

## P4.6 · Ficheros protegidos con contraseña

**Herramienta**: Autopsy 4.23.1, módulo *Encryption Detection* → `Analysis Results → Encryption Detected` y `Encryption Suspected`.

**Capturas**:

![Encryption Detected](capturas/p4-6-1-encryption-detected.png)

![Encryption Suspected](capturas/p4-6-2-encryption-suspected.png)

**Qué demuestran**:

*Encryption Detected* (3 resultados, puntuación *Notable*):

| Fichero | Tipo de protección | Ruta | Acceso al contenido |
|---------|--------------------|------|---------------------|
| `Contactes.xls` | Hoja de Excel protegida con contraseña (*Password protection detected*) | `C:\Documents and Settings\John\Desktop\Contactes.xls` | _En curso_ |
| `pedofilia.zip` (2 copias) | Zip con el contenido cifrado (*Content-only Encryption*) | `/img_AFI_W.E01/Docu…` y `/img_AFI_W.E01/Prog…` _(completar)_ | **No se intenta** (ver la nota) |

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
| Modificado (M) | 2013-03-28 04:07:40 UTC (06:07:40 CEST) |
| Accedido (A) | 2013-04-23 00:58:27 UTC (02:58:27 CEST) |
| Creado (C) | 2013-04-23 00:58:27 UTC (02:58:27 CEST) |
| Cambio en la MFT (E) | 2013-04-23 00:58:27 UTC (02:58:27 CEST) |
| MD5 | _pendiente (Autopsy no lo calculó porque el módulo de hash no estaba activo)_ |

**Interpretación**:
- **Dato observado**: la fecha de modificación (28/03) es anterior a la de creación (23/04), y `$FILE_NAME` coincide con la creación. **Hipótesis**: el fichero se copió al Escritorio de John el 23/04/2013 desde otro origen y conservó la fecha de modificación original. Es el mismo patrón que el de `pedofilia.zip` (modificado el 28/03 y copiado el 23/04).
- `istat` muestra las horas en **CES**, que es la hora de verano de Europa central (UTC+2). Autopsy las muestra en UTC. En abril, la hora de Madrid es UTC+2, no UTC+1.

**Nota sobre `pedofilia.zip`**: el nombre sugiere un posible delito distinto del que se investiga, y su análisis queda fuera del objeto de la pericia. No se intenta acceder al contenido. Se documenta su existencia, ubicación, tamaño, hash y marcas de tiempo, y se propone comunicarlo a la autoridad judicial como **hallazgo casual** (ver la P5).
