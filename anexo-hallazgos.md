# Anexo · Índice y fichas de los hallazgos

**Zona horaria de todas las marcas de tiempo: UTC.** NTFS guarda las marcas en UTC; se muestran tal cual, sin convertir. El equipo estaba configurado en *Pacific Standard Time* (UTC-8; UTC-7 en verano).

**Algoritmos de hash**: MD5 (el mismo que el de la adquisición) y SHA-256, calculados sobre el contenido lógico de cada fichero.

**Origen de las marcas**: lectura directa de la `$MFT` de la imagen (script `edu/scripts/mft_times.py`), contrastada con Autopsy 4.23.1 y 7-Zip 26.05.

**Significado de las marcas MAC** (atributo `$STANDARD_INFORMATION`, $SI):
- **M (Modified)**: última modificación del contenido. Al copiar un fichero, Windows **conserva** la M del original.
- **A (Accessed)**: último acceso. Poco fiable, porque se actualiza con retraso y al copiar.
- **C (Created)**: creación del fichero **en este volumen**. Al copiarlo, toma la fecha de la copia; por eso es habitual ver C posterior a M.
- **E (Entry modified)**: último cambio de la entrada de la MFT (renombrar, mover, cambiar atributos o borrar).
- **Creado ($FILE_NAME)**: segunda marca de creación, que solo modifica el propio sistema. Si no coincide con la de $SI, puede indicar una manipulación de fechas (*timestomping*).

**Aviso sobre el reloj**: el reloj del sistema se atrasó 28 días el 2013-04-25 02:08 UTC (ver respuesta 3.3). Las marcas que generó el propio equipo entre 2013-03-28 02:08 y ~05:00 UTC corresponden en realidad al 2013-04-25. No las M heredadas del soporte de origen que caen en esa franja (por ejemplo, las de `Contactes.xls` y `manufacturing amfetas.link`): su marca E sigue en la copia del 23/04 y tienen segundos pares y milésimas a cero, típicos de FAT.

## Índice

| ID | Fichero | Categoría | Cuenta | Estado | Pregunta |
|----|---------|-----------|--------|--------|----------|
| [H01](#h01) | `coca.pdf` | Documento PDF | John | Activo | 4.2 |
| [H02](#h02) | `manufacturing amfetas.link` | Documento PDF con extensión falsa | John | Activo | 4.2 |
| [H03](#h03) | `manufacturing.link` | Documento PDF con extensión falsa | John | Activo | 4.2 |
| [H04](#h04) | `providers.ico` | Documento Word con extensión falsa | John | Activo | 4.2 |
| [H05](#h05) | `Contactes.xls` | Hoja de cálculo cifrada | John | Activo | 4.4 · 4.6 |
| [H06](#h06) | `contrasenyas.xls` | Hoja de cálculo | John | Activo | 4.4 |
| [H07](#h07) | `coca.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H08](#h08) | `fabricando coca.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H09](#h09) | `fabricando coca 2.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H10](#h10) | `fabricando coca 3.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H11](#h11) | `fabricando coca 4.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H12](#h12) | `kasius.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H13](#h13) | `kasius 2.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H14](#h14) | `mercancia.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H15](#h15) | `mercancia 2.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H16](#h16) | `pastillas.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H17](#h17) | `proceso final.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H18](#h18) | `Maria en negocio Jorge.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H19](#h19) | `20130404_102700.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H20](#h20) | `20130404_102702.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H21](#h21) | `20130404_102715.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H22](#h22) | `store plane.jpg` | Fotografía | John | Activo | 4.2 · 4.3 |
| [H23](#h23) | `Dc1.link` | Fichero eliminado (papelera) · PDF | John | Eliminado | 4.1 |
| [H24](#h24) | `20130329_140030.jpg` | Fichero eliminado (papelera) · Fotografía | John | Eliminado | 4.1 · 4.3 |
| [H25](#h25) | `20130329_140033.jpg` | Fichero eliminado (papelera) · Fotografía | John | Eliminado | 4.1 · 4.3 |
| [H26](#h26) | `20130329_140035.jpg` | Fichero eliminado (papelera) · Fotografía | John | Eliminado | 4.1 · 4.3 |
| [H27](#h27) | `store plane.gif` | Fichero eliminado (papelera) · Fotografía | John | Eliminado | 4.1 · 4.3 |
| [H28](#h28) | `Almacen mataro.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H29](#h29) | `Almacen mataro 2.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H30](#h30) | `Almacen mataro 3.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H31](#h31) | `Almacen terrassa.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H32](#h32) | `Almacen terrassa 3.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H33](#h33) | `Almacen terrassa 4.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H34](#h34) | `Mercancia terrassa.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H35](#h35) | `fiesta Jorge.jpg` | Fichero eliminado definitivamente · Fotografía recuperada | No determinable (sesión activa: John) | Eliminado definitivamente | 4.1 · 4.2 |
| [H36](#h36) | `Dc1.xls` | Fichero eliminado (papelera) · Hoja de cálculo | Ian | Eliminado | 4.1 · 4.4 · 5 |
| [H37](#h37) | `pedofilia.zip` | Fichero comprimido cifrado | Ian | Activo | 4.5 · 4.6 · 5 |
| [H38](#h38) | `Dc1.lnk` | Fichero eliminado (papelera) · Acceso directo | Jessy | Eliminado | 4.1 · 5 |

## Figuras

Las capturas del contenido de cada hallazgo se agrupan en seis figuras. Cada imagen lleva una letra; la ficha indica su figura y su letra, y enlaza también la captura original.

### Figura A1. Documentos de la cuenta John (H01, H02, H03 y H23)

![Figura A1](capturas/laminas/A1.png)

### Figura A2. providers.ico y hojas de cálculo (H04 a H06)

![Figura A2](capturas/laminas/A2.png)

### Figura A3. Fotografías de «Mis imágenes» de la cuenta John (H07 a H18)

![Figura A3](capturas/laminas/A3.png)

### Figura A4. Carpeta «mataro store» (H19 a H22)

![Figura A4](capturas/laminas/A4.png)

### Figura A5. Carpeta «terrassa store», enviada a la papelera (H24 a H27)

![Figura A5](capturas/laminas/A5.png)

### Figura A6. Fotografías borradas definitivamente y recuperadas (H28 a H35)

![Figura A6](capturas/laminas/A6.png)

---

## H01

| Campo | Valor |
|-------|-------|
| Nombre | `coca.pdf` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\Desktop\coca.pdf` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11076 |
| Tamaño lógico | 5.826.655 bytes |
| MD5 | `e69f1a346f981d322f4ab8105cc3d337` |
| SHA-256 | `eb312cb66aa5ba35ebd59d8a99b2d46abc54408abddc396d1b593aa91f1dffb6` |
| M · Modificado (UTC) | 2013-03-27 05:46:30.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:42.500 |
| C · Creado (UTC) | 2013-04-23 00:58:42.171 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:42.500 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:42.171 |

**Contenido**

Figura A1, imagen (a): [ver figura](capturas/laminas/A1.png) · [captura original](capturas/anexo/H01.png)

_Texto extraído por Autopsy: artículo científico "Plantas de coca en Colombia. Discusión crítica sobre la taxonomía de las especies cultivadas del género Erythroxylum P. Browne" (Galindo Bonilla y Fernández-Alonso, Rev. Acad. Colomb. Cienc. 34(133): 455-465, 2010), de 10 páginas, con micrografías de cristales incrustadas. Es un documento público y académico, no ilícito en sí mismo; su relevancia está en el contexto (escritorio de John, junto al resto de hallazgos)._

**Relevancia**: Artículo científico sobre la planta de coca, guardado en el escritorio de la cuenta John.

---

## H02

| Campo | Valor |
|-------|-------|
| Nombre | `manufacturing amfetas.link` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\Desktop\manufacturing amfetas.link` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11080 |
| Tamaño lógico | 133.681 bytes |
| MD5 | `9c555bd582caa34a371fad2487273833` |
| SHA-256 | `1816a7f1bf4100f02a62e87739769654261034df42206ca639db9102439c52e0` |
| M · Modificado (UTC) | 2013-03-28 04:54:58.000 |
| A · Accedido (UTC) | 2013-05-01 20:05:26.828 |
| C · Creado (UTC) | 2013-04-23 00:58:52.109 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:52.109 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:52.109 |

**Contenido**

Figura A1, imagen (b): [ver figura](capturas/laminas/A1.png) · [captura original](capturas/anexo/H02.png)

_Texto extraído por Autopsy (el fichero se abre como PDF, 3 páginas): impresión del hilo de foro "FABRICACION DE METANFETAMINA EN CASA" de `tor4.foroactivo.com`, con fecha de impresión 27/03/13 en la cabecera. Describe los efectos de la metanfetamina e incluye una lista de precursores químicos y material de laboratorio para fabricarla (no se reproduce)._

**Relevancia**: Su extensión es .link, pero la firma interna (`%PDF-1.4`) es de PDF. Su contenido trata de la fabricación casera de **metanfetamina**. Cambiar la extensión dificulta encontrarlo y abrirlo.

---

## H03

| Campo | Valor |
|-------|-------|
| Nombre | `manufacturing.link` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\Desktop\manufacturing.link` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11081 |
| Tamaño lógico | 669.101 bytes |
| MD5 | `290dfaa70bbb28f0e7a0b4b36b23bd34` |
| SHA-256 | `0200a4b3c5d903519a95731e4c0d12046f6fb21695c232ef7fa0fd148bb63393` |
| M · Modificado (UTC) | 2013-04-17 17:22:42.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:52.156 |
| C · Creado (UTC) | 2013-04-23 00:58:52.109 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:52.156 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:52.109 |

**Contenido**

Figura A1, imagen (c): [ver figura](capturas/laminas/A1.png) · [captura original](capturas/anexo/H03.png)

_Texto extraído por Autopsy (pestaña Text → Extracted Text; el fichero se abre como PDF, 22 páginas): impresión de la página web "La química de los enteógenos indólicos" (`rauldelpino.tripod.com/quimicaindol.htm`), con fecha de impresión 27/03/13 en la cabecera. Índice: aminas fisiológicamente activas, química de los enteógenos indólicos, alcaloides, otros conceptos bioquímicos y algunas fórmulas. El primer apartado describe la anfetamina, la MDA y la MDMA (éxtasis), su estructura química común y sus efectos._

**Relevancia**: Extensión .link, pero es un PDF (`%PDF-1.4`). El nombre ("manufacturing") sugiere un proceso de fabricación; el contenido es un texto de química sobre anfetaminas, MDMA y otras sustancias psicoactivas, con fórmulas. Se imprimió el 27/03/13, el mismo día que `manufacturing amfetas.link` (H02) y `Dc1.link` (H23). Cambiar la extensión dificulta encontrarlo y abrirlo.

---

## H04

| Campo | Valor |
|-------|-------|
| Nombre | `providers.ico` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\Desktop\providers.ico` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11072 |
| Tamaño lógico | 38.400 bytes |
| MD5 | `4a7c3029c15e632ce560f6cb8654e0a2` |
| SHA-256 | `39062606aa7a137116e57956bd03baa1c5ee7e4dacfdc9671658870147a21af0` |
| M · Modificado (UTC) | 2013-04-17 17:24:42.000 |
| A · Accedido (UTC) | 2013-05-01 20:03:00.875 |
| C · Creado (UTC) | 2013-04-23 00:58:35.468 |
| E · Cambio en la MFT (UTC) | 2013-03-28 03:10:50.453 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:35.468 |

**Contenido**

Figura A2, imagen (a): [ver figura](capturas/laminas/A2.png) · [captura original](capturas/anexo/H04.png)

_Autopsy, Extension Mismatch Detected > Text > Extracted Text: documento "Proveedores productos" con el MIME real `application/msword`._

Texto extraído. El documento principal no tiene texto propio: la lista está en el documento Word que lleva incrustado (`ObjectPool/_1427699432`), comprobado leyendo sus flujos OLE con `olefile` (Python) sobre la copia exportada:

| Producto | Contacto | Punto de encuentro |
|---|---|---|
| Hoja de coca | Mikel Ezberria, 666556655 ("llamar solo los lunes tarde") | Zaragoza, gasolinera "La Pausa", A2 km 40 |
| Pasta base | Luisma (Badia), 666112211 | Badia, c/ Oporto, bar "Pep" |
| MDA | foro motor.net, contacto "Ian34" | — |
| Metilanfetamina | eBay, contacto "roxy2332" | — |
| Dietilamina | foro motor.net, contacto "Merkel69" | — |

Metadatos de Office que muestra Autopsy: autor y último autor `cfouz`, creado y modificado el 2013-04-17 08:24:00 UTC, revisión 1, 1 página.

**Relevancia**: Extensión .ico (icono), pero es un documento Word 97-2003 (firma OLE `D0CF11E0`, flujo `WordDocument`) que lleva otro documento Word incrustado. Es un **listado de proveedores de drogas y precursores**, con nombres, teléfonos y lugares de entrega. El autor de Office `cfouz` es el mismo que el de `contrasenyas.xls` y `Emule Known.met.xls`: los tres documentos se crearon fuera del equipo con la misma cuenta de Office. Los contactos "foro motor.net" coinciden con las credenciales de `contrasenyas.xls` y con las búsquedas de John en `foromotor.foroactivo.com` (4.7). El alias "Ian34" no basta para relacionarlo con la cuenta Ian del equipo.

---

## H05

| Campo | Valor |
|-------|-------|
| Nombre | `Contactes.xls` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\Desktop\Contactes.xls` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11068 |
| Tamaño lógico | 14.848 bytes |
| MD5 | `84f9be74d345e59725a8c793e7370d8f` |
| SHA-256 | `3bcb717c2dce638850e397de296fa6d37cb59e35312bcc93d7b43c37454fb2af` |
| M · Modificado (UTC) | 2013-03-28 04:07:40.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:27.343 |
| C · Creado (UTC) | 2013-04-23 00:58:27.343 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:27.343 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:27.343 |

**Contenido**

No se puede mostrar: está cifrado. Al abrirlo, Excel pide la contraseña.

Figura A2, imagen (b): [ver figura](capturas/laminas/A2.png) · [captura original](capturas/anexo/H05.png)

_Autopsy, Analysis Results: `Contactes.xls` como Encryption Detected, "Password protection detected"._

**Relevancia**: Excel protegido con contraseña de apertura (registro `FILEPASS`): su contenido está cifrado. El nombre ("contactos") sugiere una agenda. Su fecha de modificación cae en la ventana con el reloj atrasado.

---

## H06

| Campo | Valor |
|-------|-------|
| Nombre | `contrasenyas.xls` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\contrasenyas.xls` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 10993 |
| Tamaño lógico | 24.064 bytes |
| MD5 | `0a76cd274e4f4750b69cc57a4aa9a5b0` |
| SHA-256 | `6b3141cdc7414abefb54958a111d357ef4e4fac4a67dc739eda45e9c40e7a7ac` |
| M · Modificado (UTC) | 2013-04-22 23:34:22.000 |
| A · Accedido (UTC) | 2013-04-23 00:57:53.390 |
| C · Creado (UTC) | 2013-04-23 00:57:53.390 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:57:53.390 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:57:53.390 |

**Contenido**

Hoja "contrasenyas" (contraseñas parcialmente ocultadas en este anexo):

| Celda | Contenido |
|---|---|
| A1 | email |
| A3 | Jhon69@hotmail.com \ jhon_p\*\*\*\* |
| A4 | mercanciajp@hotmail.com \ john_p\*\*\*\* |
| A6 | ebay |
| A8 | jpsp \ negoci_p\*\*\*\* |
| A11 | foro motor.net |
| A13 | jpsp \ negoci_p\*\*\*\* |

Figura A2, imagen (c): [ver figura](capturas/laminas/A2.png) · [captura original](capturas/anexo/H06.png)

_Autopsy, pestaña Text: contenido de `contrasenyas.xls` con las credenciales de la cuenta John._

**Relevancia**: Listado de cuentas de correo, eBay y un foro de motor con sus contraseñas. Una de las cuentas es "mercanciajp@hotmail.com".

---

## H07

| Campo | Valor |
|-------|-------|
| Nombre | `coca.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\coca.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11121 |
| Tamaño lógico | 5.777 bytes |
| MD5 | `1ffb5afbe2990760fd1b504386593f95` |
| SHA-256 | `061c9e9cef4e2f62ddf8ab1e25e7f665037890119f958d385868d752832148c0` |
| M · Modificado (UTC) | 2013-03-27 05:19:58.000 |
| A · Accedido (UTC) | 2013-05-01 20:04:18.843 |
| C · Creado (UTC) | 2013-04-23 00:59:26.109 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.109 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.109 |

**Contenido**

Figura A3, imagen (a): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H07.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H08

| Campo | Valor |
|-------|-------|
| Nombre | `fabricando coca.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\fabricando coca.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11105 |
| Tamaño lógico | 6.413 bytes |
| MD5 | `66a8a952396995a7800ac63e8e2234bd` |
| SHA-256 | `7352059b3e7a29143d0c38dcb8610cbc79251049d41cc8a58662a8101dd2cdf3` |
| M · Modificado (UTC) | 2013-03-27 05:42:28.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (b): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H08.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H09

| Campo | Valor |
|-------|-------|
| Nombre | `fabricando coca 2.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\fabricando coca 2.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11093 |
| Tamaño lógico | 14.373 bytes |
| MD5 | `5131b40b7b745677b6a6b06e3580508c` |
| SHA-256 | `12ac6ae66c460ba004e1389991f429495246d743080c2c00c05c326b4da8368c` |
| M · Modificado (UTC) | 2013-03-27 05:42:34.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (c): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H09.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H10

| Campo | Valor |
|-------|-------|
| Nombre | `fabricando coca 3.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\fabricando coca 3.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11097 |
| Tamaño lógico | 9.994 bytes |
| MD5 | `99631163aabedd753f9a5d00b6fe74ac` |
| SHA-256 | `800242322a228a4db8567b0de03f33f259ebd46e6601b51a2b8e4907f7c87853` |
| M · Modificado (UTC) | 2013-03-27 05:43:20.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (d): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H10.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H11

| Campo | Valor |
|-------|-------|
| Nombre | `fabricando coca 4.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\fabricando coca 4.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11101 |
| Tamaño lógico | 12.608 bytes |
| MD5 | `ffbedbaa75fff0a2f405489082667c65` |
| SHA-256 | `7c6dffced23041315aa7fb9e3ac90e2f3934e1430d819eebb135ee9d634c3b63` |
| M · Modificado (UTC) | 2013-03-27 05:43:30.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (e): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H11.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H12

| Campo | Valor |
|-------|-------|
| Nombre | `kasius.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\kasius.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11108 |
| Tamaño lógico | 9.175 bytes |
| MD5 | `d56befec0c93acbad7fe9d48f5415a2b` |
| SHA-256 | `28bb98cf7e09a6d96f8bcb4ee5d683740a4a334790f946354df061f175ba20c0` |
| M · Modificado (UTC) | 2013-03-27 05:41:58.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (f): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H12.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H13

| Campo | Valor |
|-------|-------|
| Nombre | `kasius 2.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\kasius 2.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11107 |
| Tamaño lógico | 5.716 bytes |
| MD5 | `28f5966b1a4a72cb3b434f688bf8dd0b` |
| SHA-256 | `1ed78fad0270ba13b15f1222d973cab3f2de072f5d72902af7bc48bd1ac35db1` |
| M · Modificado (UTC) | 2013-03-27 05:42:04.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (g): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H13.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H14

| Campo | Valor |
|-------|-------|
| Nombre | `mercancia.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\mercancia.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11112 |
| Tamaño lógico | 6.917 bytes |
| MD5 | `c1481b245fe4f3b5362cd5e19ffaffba` |
| SHA-256 | `32700fcb07ed7a1c760911c5aa43a24a06afbb42c119fa54197330dc57978546` |
| M · Modificado (UTC) | 2013-03-27 05:20:08.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (h): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H14.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H15

| Campo | Valor |
|-------|-------|
| Nombre | `mercancia 2.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\mercancia 2.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11110 |
| Tamaño lógico | 8.620 bytes |
| MD5 | `5b5a015f4041bbed1bca11fc7be74fcc` |
| SHA-256 | `25543a3af9f7a0e72fed485116c24a4a45f9705aba49470b1cd891bf8ec8ea0e` |
| M · Modificado (UTC) | 2013-03-27 05:21:06.000 |
| A · Accedido (UTC) | 2013-05-01 20:04:44.968 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (i): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H15.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H16

| Campo | Valor |
|-------|-------|
| Nombre | `pastillas.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\pastillas.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11113 |
| Tamaño lógico | 12.942 bytes |
| MD5 | `6fe69a3ad25893e824b7c40e252f96a8` |
| SHA-256 | `9d51fd7fabfa93a72fcc7b947cc88d12536834756597b7dcf8b155eaf6f5d7c0` |
| M · Modificado (UTC) | 2013-03-27 05:19:22.000 |
| A · Accedido (UTC) | 2013-04-23 00:59:26.093 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (j): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H16.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H17

| Campo | Valor |
|-------|-------|
| Nombre | `proceso final.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\proceso final.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11114 |
| Tamaño lógico | 9.571 bytes |
| MD5 | `92111747b573b4672293735519a5497f` |
| SHA-256 | `5b58659dfb74cc396a5f62b290a16c5c939e4d4c18bf9e047e051e5bd9596ef9` |
| M · Modificado (UTC) | 2013-03-27 05:43:40.000 |
| A · Accedido (UTC) | 2013-05-01 20:04:35.140 |
| C · Creado (UTC) | 2013-04-23 00:59:26.109 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.109 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.109 |

**Contenido**

Figura A3, imagen (k): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H17.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H18

| Campo | Valor |
|-------|-------|
| Nombre | `Maria en negocio Jorge.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\My Pictures\Maria en negocio Jorge.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11109 |
| Tamaño lógico | 5.083 bytes |
| MD5 | `18f5a99105c58f8a71a3405562d2eafa` |
| SHA-256 | `b2412594f86335be25a83db0ee9ecaf576f9182a322fe69581ece2ccd4d6911f` |
| M · Modificado (UTC) | 2013-03-27 05:38:30.000 |
| A · Accedido (UTC) | 2013-05-01 20:05:07.468 |
| C · Creado (UTC) | 2013-04-23 00:59:26.093 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:59:26.093 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:59:26.093 |

**Contenido**

Figura A3, imagen (l): [ver figura](capturas/laminas/A3.png) · [captura original](capturas/anexo/H18.jpg)

**Relevancia**: Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.

---

## H19

| Campo | Valor |
|-------|-------|
| Nombre | `20130404_102700.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\mataro store\20130404_102700.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11043 |
| Tamaño lógico | 3.540.243 bytes |
| MD5 | `76fe581ab1493da21b8acc5968efc66e` |
| SHA-256 | `d51d12bee65829201935386c30e730f2d5a7d23ab3e4291ed30092444139c3a4` |
| M · Modificado (UTC) | 2013-04-04 17:27:00.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:06.500 |
| C · Creado (UTC) | 2013-04-23 00:58:06.296 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:06.500 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.296 |

**Contenido**

Figura A4, imagen (a): [ver figura](capturas/laminas/A4.png) · [captura original](capturas/anexo/H19.jpg)

**Relevancia**: EXIF: Samsung GT-I8190, 2013-04-04 10:26:59 (hora de la cámara). Sin GPS.

---

## H20

| Campo | Valor |
|-------|-------|
| Nombre | `20130404_102702.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\mataro store\20130404_102702.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11047 |
| Tamaño lógico | 3.529.432 bytes |
| MD5 | `a2fc7b3b4276bcebddc25b1bdfa534c8` |
| SHA-256 | `6468370cd5cc1f2011e70de813154b6dec2b1b94b7145997ec0f26ad9ca97a1e` |
| M · Modificado (UTC) | 2013-04-04 17:27:02.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:06.703 |
| C · Creado (UTC) | 2013-04-23 00:58:06.500 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:06.703 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.500 |

**Contenido**

Figura A4, imagen (b): [ver figura](capturas/laminas/A4.png) · [captura original](capturas/anexo/H20.jpg)

**Relevancia**: EXIF: Samsung GT-I8190, 2013-04-04 10:27:02 (hora de la cámara). Sin GPS.

---

## H21

| Campo | Valor |
|-------|-------|
| Nombre | `20130404_102715.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\mataro store\20130404_102715.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11048 |
| Tamaño lógico | 3.476.592 bytes |
| MD5 | `b63352ab8362d8c51cde10d3112a836f` |
| SHA-256 | `5268c5fbec4327de490e9abc4474c4763f316d4cb5a04d49995357bf7b7bc81c` |
| M · Modificado (UTC) | 2013-04-04 17:27:14.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:06.953 |
| C · Creado (UTC) | 2013-04-23 00:58:06.703 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:06.953 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.703 |

**Contenido**

Figura A4, imagen (c): [ver figura](capturas/laminas/A4.png) · [captura original](capturas/anexo/H21.jpg)

**Relevancia**: EXIF: Samsung GT-I8190, 2013-04-04 10:27:14 (hora de la cámara). **GPS 41.532609, 2.437281: Mataró (Barcelona)**, coherente con el nombre de la carpeta.

---

## H22

| Campo | Valor |
|-------|-------|
| Nombre | `store plane.jpg` |
| Ruta completa en el soporte original | `C:\Documents and Settings\John\My Documents\mataro store\store plane.jpg` |
| Estado | Activo |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11054 |
| Tamaño lógico | 16.203 bytes |
| MD5 | `7300f60364f28bc5ea67e96b1e1fed24` |
| SHA-256 | `af1127b988f92ec20d9763d814bf646c13a989306ad28828db0610fbe9c1c921` |
| M · Modificado (UTC) | 2013-03-27 05:47:56.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:06.953 |
| C · Creado (UTC) | 2013-04-23 00:58:06.953 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:06.953 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.953 |

**Contenido**

Figura A4, imagen (d): [ver figura](capturas/laminas/A4.png) · [captura original](capturas/anexo/H22.jpg)

**Relevancia**: Plano de un local ("store plane"). Sin EXIF.

---

## H23

| Campo | Valor |
|-------|-------|
| Nombre | `Dc1.link` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003\Dc1.link` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11085 |
| Tamaño lógico | 336.765 bytes |
| MD5 | `e34511d12ca29c5e3b0a71222acd8639` |
| SHA-256 | `57294ab0bf91993a1d42cd1c0606cbc00d3fbe8654028ed69ffaea8534a842f1` |
| M · Modificado (UTC) | 2013-03-28 04:56:26.000 |
| A · Accedido (UTC) | 2013-05-01 20:05:30.921 |
| C · Creado (UTC) | 2013-04-23 00:58:58.984 |
| E · Cambio en la MFT (UTC) | 2013-05-01 20:05:34.750 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:58.984 |

**Contenido**

Figura A1, imagen (d): [ver figura](capturas/laminas/A1.png) · [captura original](capturas/anexo/H23.png)

_Autopsy, papelera de la cuenta John (`RECYCLER\...-1003`) > Text > Extracted Text: PDF impreso "Las anfetaminas - Monografias.com"._

**Relevancia**: Papelera de John. Ruta original `C:\Documents and Settings\John\Desktop\manufacturing amfetas at home.link`, borrado el 2013-05-01 20:05:34 UTC (INFO2). Es un PDF.

---

## H24

| Campo | Valor |
|-------|-------|
| Nombre | `20130329_140030.jpg` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003\Dc2\20130329_140030.jpg` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11026 |
| Tamaño lógico | 2.828.407 bytes |
| MD5 | `2901dd8e2ce041334f2db3f12de93e50` |
| SHA-256 | `bfc4ce600129bcfd009470471dabb9b43261f957d636f755d30bea657fe7a72c` |
| M · Modificado (UTC) | 2013-03-29 21:00:30.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:05.968 |
| C · Creado (UTC) | 2013-04-23 00:58:05.812 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:05.968 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:05.812 |

**Contenido**

Figura A5, imagen (a): [ver figura](capturas/laminas/A5.png) · [captura original](capturas/anexo/H24.jpg)

**Relevancia**: Papelera de John: carpeta original `C:\Documents and Settings\John\My Documents\terrassa store`, borrada el 2013-05-01 20:05:44 UTC (INFO2). EXIF: Samsung GT-I8190, 2013-03-29 14:00:29.

---

## H25

| Campo | Valor |
|-------|-------|
| Nombre | `20130329_140033.jpg` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003\Dc2\20130329_140033.jpg` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11032 |
| Tamaño lógico | 2.771.280 bytes |
| MD5 | `2d5dc2235a854c295150624d2c719ca7` |
| SHA-256 | `816491232c9233c662952db5159ebd99e9dad749f909b12a085f322bcb51c9c3` |
| M · Modificado (UTC) | 2013-03-29 21:00:32.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:06.125 |
| C · Creado (UTC) | 2013-04-23 00:58:05.968 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:06.125 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:05.968 |

**Contenido**

Figura A5, imagen (b): [ver figura](capturas/laminas/A5.png) · [captura original](capturas/anexo/H25.jpg)

**Relevancia**: Papelera de John: carpeta original `C:\Documents and Settings\John\My Documents\terrassa store`, borrada el 2013-05-01 20:05:44 UTC (INFO2). EXIF: Samsung GT-I8190, 2013-03-29 14:00:32.

---

## H26

| Campo | Valor |
|-------|-------|
| Nombre | `20130329_140035.jpg` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003\Dc2\20130329_140035.jpg` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11033 |
| Tamaño lógico | 2.845.749 bytes |
| MD5 | `c189d1c1e3bf0bc600c39d136b197a68` |
| SHA-256 | `39f9d5dec15c93bf21bb80a7e97c825186f19f61e8dce2b2f42dcfd30f385d9f` |
| M · Modificado (UTC) | 2013-03-29 21:00:34.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:10.890 |
| C · Creado (UTC) | 2013-04-23 00:58:06.125 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:10.968 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.125 |

**Contenido**

Figura A5, imagen (c): [ver figura](capturas/laminas/A5.png) · [captura original](capturas/anexo/H26.jpg)

**Relevancia**: Papelera de John: carpeta original `C:\Documents and Settings\John\My Documents\terrassa store`, borrada el 2013-05-01 20:05:44 UTC (INFO2). EXIF: Samsung GT-I8190, 2013-03-29 14:00:34. Aparece en los documentos recientes de John.

---

## H27

| Campo | Valor |
|-------|-------|
| Nombre | `store plane.gif` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1003\Dc2\store plane.gif` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | John |
| Entrada MFT | 11034 |
| Tamaño lógico | 81.571 bytes |
| MD5 | `d08e19d022c44e0c346d1b070759eb0f` |
| SHA-256 | `18df1a0977c644e6cbfae09d5ae3a232cdde8c064d89dd0c1441454833aa41c1` |
| M · Modificado (UTC) | 2013-03-27 05:47:24.000 |
| A · Accedido (UTC) | 2013-04-23 00:58:13.140 |
| C · Creado (UTC) | 2013-04-23 00:58:06.281 |
| E · Cambio en la MFT (UTC) | 2013-04-23 00:58:13.203 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 00:58:06.281 |

**Contenido**

Figura A5, imagen (d): [ver figura](capturas/laminas/A5.png) · [captura original](capturas/anexo/H27.gif)

**Relevancia**: Papelera de John: carpeta original `C:\Documents and Settings\John\My Documents\terrassa store`, borrada el 2013-05-01 20:05:44 UTC (INFO2). Plano de un local. Aparece en los documentos recientes de John.

---

## H28

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen mataro.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15708, carpeta padre reutilizada). Nombre: `Almacen mataro.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15708 |
| Tamaño lógico | 6.998 bytes |
| MD5 | `c7c5a5521ed005ddad94cb9a9b254d6b` |
| SHA-256 | `5cec8378687c3255665e4123cb30b6e05b2117a8ee9e65fe9a4b986e0cc0fe84` |
| M · Modificado (UTC) | 2013-03-27 05:39:04.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.000 |
| C · Creado (UTC) | 2013-06-19 02:11:24.000 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.000 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.000 |

**Contenido**

Figura A6, imagen (a): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H28.jpg)

**Relevancia**: "Almacen mataro.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H29

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen mataro 2.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15706, carpeta padre reutilizada). Nombre: `Almacen mataro 2.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15706 |
| Tamaño lógico | 9.935 bytes |
| MD5 | `ba0268ffe1d3a340a595cfd9a8cd6b87` |
| SHA-256 | `9dd2e70416e70e5099303f04e5d48ad72d27155cf3e8dd5bc50dcfb93ebc056d` |
| M · Modificado (UTC) | 2013-03-27 05:39:14.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.000 |
| C · Creado (UTC) | 2013-06-19 02:11:24.000 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.000 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.000 |

**Contenido**

Figura A6, imagen (b): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H29.jpg)

**Relevancia**: "Almacen mataro 2.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H30

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen mataro 3.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15707, carpeta padre reutilizada). Nombre: `Almacen mataro 3.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15707 |
| Tamaño lógico | 14.399 bytes |
| MD5 | `07e03d5971f5b5a6433a13565cac407d` |
| SHA-256 | `9e75a74404967693442b99278fcce969ddc4f7046903e3fc449b537960e93394` |
| M · Modificado (UTC) | 2013-03-27 05:39:26.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.000 |
| C · Creado (UTC) | 2013-06-19 02:11:24.000 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.000 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.000 |

**Contenido**

Figura A6, imagen (c): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H30.jpg)

**Relevancia**: "Almacen mataro 3.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H31

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen terrassa.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15711, carpeta padre reutilizada). Nombre: `Almacen terrassa.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15711 |
| Tamaño lógico | 9.637 bytes |
| MD5 | `e9bc32019fe6c4bffb1ec9bef18b85aa` |
| SHA-256 | `bd9a18a33b5cec923b6a19d7ddcfb27c580377211761eb602c209d5fb8dfa9bd` |
| M · Modificado (UTC) | 2013-03-27 05:20:50.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.015 |
| C · Creado (UTC) | 2013-06-19 02:11:24.015 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.015 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.015 |

**Contenido**

Figura A6, imagen (d): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H31.jpg)

**Relevancia**: "Almacen terrassa.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H32

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen terrassa 3.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15709, carpeta padre reutilizada). Nombre: `Almacen terrassa 3.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15709 |
| Tamaño lógico | 6.943 bytes |
| MD5 | `1e6f15394d075ba43308da22ba92059c` |
| SHA-256 | `805967a139624368bb0c0dd494a0b4c751a649e022b7a32f957d6f592784a29a` |
| M · Modificado (UTC) | 2013-03-27 05:39:42.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.000 |
| C · Creado (UTC) | 2013-06-19 02:11:24.000 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.000 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.000 |

**Contenido**

Figura A6, imagen (e): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H32.jpg)

**Relevancia**: "Almacen terrassa 3.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H33

| Campo | Valor |
|-------|-------|
| Nombre | `Almacen terrassa 4.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15710, carpeta padre reutilizada). Nombre: `Almacen terrassa 4.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15710 |
| Tamaño lógico | 7.349 bytes |
| MD5 | `c641391cfe11009563aaf6d5ff7caf1b` |
| SHA-256 | `c8ab21e06cdcf9524c68f6ab6e2df645a19ebe86fc253a85c052c0d5696910cb` |
| M · Modificado (UTC) | 2013-03-27 05:40:28.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.000 |
| C · Creado (UTC) | 2013-06-19 02:11:24.000 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.000 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.000 |

**Contenido**

Figura A6, imagen (f): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H33.jpg)

**Relevancia**: "Almacen terrassa 4.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H34

| Campo | Valor |
|-------|-------|
| Nombre | `Mercancia terrassa.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15722, carpeta padre reutilizada). Nombre: `Mercancia terrassa.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15722 |
| Tamaño lógico | 8.968 bytes |
| MD5 | `957894f16f61655cec7110625c7e344b` |
| SHA-256 | `bbc8f083cb8bd891463aa62d477620fe884f653e6725ad833f13b312b9f43490` |
| M · Modificado (UTC) | 2013-03-27 05:38:52.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.046 |
| C · Creado (UTC) | 2013-06-19 02:11:24.046 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.046 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.046 |

**Contenido**

Figura A6, imagen (g): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H34.jpg)

**Relevancia**: "Mercancia terrassa.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H35

| Campo | Valor |
|-------|-------|
| Nombre | `fiesta Jorge.jpg` |
| Ruta completa en el soporte original | Desconocida (entrada MFT 15717, carpeta padre reutilizada). Nombre: `fiesta Jorge.jpg` |
| Estado | Eliminado definitivamente (recuperado de los clusters) |
| Cuenta de usuario asociada | No determinable (sesión activa: John) |
| Entrada MFT | 15717 |
| Tamaño lógico | 8.905 bytes |
| MD5 | `c6661d1558b767f31c1f65242af95118` |
| SHA-256 | `bd87c563633f99998dc3956239afcf2b3ea8d19dd8f65e6f483c1bc8ca27166e` |
| M · Modificado (UTC) | 2013-03-27 05:20:20.000 |
| A · Accedido (UTC) | 2013-06-19 02:11:24.031 |
| C · Creado (UTC) | 2013-06-19 02:11:24.031 |
| E · Cambio en la MFT (UTC) | 2013-06-19 02:11:24.031 |
| Creado en $FILE_NAME (UTC) | 2013-06-19 02:11:24.031 |

**Contenido**

Figura A6, imagen (h): [ver figura](capturas/laminas/A6.png) · [captura original](capturas/anexo/H35.jpg)

**Relevancia**: "fiesta Jorge.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.

---

## H36

| Campo | Valor |
|-------|-------|
| Nombre | `Dc1.xls` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1004\Dc1.xls` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | Ian |
| Entrada MFT | 12817 |
| Tamaño lógico | 323.584 bytes |
| MD5 | `8bf95bc38e190d29924815187bf67f88` |
| SHA-256 | `48beaa0f327b48198204b938001a8c4f3c5dd952f3a9b170bb064e2bc41ff6ed` |
| M · Modificado (UTC) | 2013-03-01 01:48:58.000 |
| A · Accedido (UTC) | 2013-03-28 03:09:51.500 |
| C · Creado (UTC) | 2013-04-23 02:12:47.046 |
| E · Cambio en la MFT (UTC) | 2013-03-28 03:09:54.718 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 02:12:47.046 |

**Contenido**

Hoja "Emule Known.met". Columnas: nombre del fichero, hash ed2k, tamaño, fecha de última escritura, fecha de última petición, fecha de último aceptado, bytes subidos. 1.058 filas. Por su naturaleza, el contenido no se reproduce en este anexo.

**Relevancia**: Papelera de Ian. Ruta original `C:\Program Files\eMule\config\Emule Known.met.xls`, borrado el 2013-03-28 03:09:54 UTC con el reloj atrasado (real: 2013-04-25). Exportación del `known.met` de eMule: 1.058 filas; al menos 39 nombres con términos asociados a material de abuso sexual infantil. **No se reproducen los nombres.**

---

## H37

| Campo | Valor |
|-------|-------|
| Nombre | `pedofilia.zip` |
| Ruta completa en el soporte original | `C:\Documents and Settings\Ian\My Documents\My Pictures\pedofilia.zip` |
| Estado | Activo |
| Cuenta de usuario asociada | Ian |
| Entrada MFT | 12506 |
| Tamaño lógico | 8.899.826 bytes |
| MD5 | `a54529c01bf3a24963ded1fa74579de5` |
| SHA-256 | `34ce197333d7bd4b5b971039c16adfe36f252880e0c4124bcad4b2f8e119149d` |
| M · Modificado (UTC) | 2013-03-28 04:33:36.000 |
| A · Accedido (UTC) | 2013-04-23 02:08:37.453 |
| C · Creado (UTC) | 2013-04-23 02:08:36.953 |
| E · Cambio en la MFT (UTC) | 2013-04-23 02:08:37.453 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 02:08:36.953 |

**Contenido**

No se muestra: solo se ha listado la estructura del zip (186 entradas cifradas en `ilegal content\`), sin extraer nada.

**Segunda instancia (mismo fichero, hash idéntico)**: existe una copia byte a byte en `C:\Program Files\eMule\Incoming\pedofilia.zip` (MFT y marcas propias; C = 2013-04-23 02:08:54 UTC). Es la carpeta de descargas de **eMule** (red P2P eDonkey), lo que indica que el fichero se obtuvo por descarga P2P.

**Relevancia**: 186 entradas cifradas con ZipCrypto en la carpeta `ilegal content\`. **No se ha descomprimido, visualizado ni intentado descifrar**: posible delito distinto del investigado (hallazgo casual); se propone comunicarlo al juzgado.

---

## H38

| Campo | Valor |
|-------|-------|
| Nombre | `Dc1.lnk` |
| Ruta completa en el soporte original | `C:\RECYCLER\S-1-5-21-1343024091-152049171-725345543-1005\Dc1.lnk` |
| Estado | Eliminado (en papelera, recuperable) |
| Cuenta de usuario asociada | Jessy |
| Entrada MFT | 12798 |
| Tamaño lógico | 652 bytes |
| MD5 | `7d4a9edf87e4da0fe6cddff3a1cfc904` |
| SHA-256 | `c6ed8bbe046dfc54609248db08de18f8bab6f8d29b01f899840c40c858e20896` |
| M · Modificado (UTC) | 2013-04-23 02:08:03.859 |
| A · Accedido (UTC) | 2013-04-23 02:18:31.828 |
| C · Creado (UTC) | 2013-04-23 02:08:03.859 |
| E · Cambio en la MFT (UTC) | 2013-04-23 02:18:33.015 |
| Creado en $FILE_NAME (UTC) | 2013-04-23 02:08:03.859 |

**Contenido**

Acceso directo de Windows (.lnk) al programa eMule.

**Relevancia**: Papelera de Jessy. Ruta original `C:\Documents and Settings\All Users\Desktop\eMule.lnk` (acceso directo de eMule en el escritorio común), borrado el 2013-04-23 02:18:33 UTC, 4 minutos después de que la cuenta Ian ejecutara eMule.

---
