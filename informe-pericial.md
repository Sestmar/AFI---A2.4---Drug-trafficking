# Informe pericial informático

> Borrador para revisar entre todos. El cuerpo tiene 5 páginas como máximo y está escrito para un lector **sin conocimientos técnicos**. Las fichas de cada hallazgo están en el [anexo](anexo-hallazgos.md) y el detalle técnico, en las [respuestas de la parte 1](respuestas.md).

## 1. Identificación

- **Asunto**: análisis del disco duro de un ordenador decomisado en una investigación por un presunto delito de tráfico de sustancias estupefacientes.
- **Peritos**: Sergio Estudillo, Eduardo Moreno Rodríguez, Jesús _(apellido)_ y Mohammed Ghayat Zayoun.
- **Fecha del informe**: 2 de diciembre de 2026.
- **Solicitante**: Juzgado instructor del procedimiento _(en el supuesto de la actividad)_.

## 2. Objeto de la pericia

Determinar si el ordenador intervenido en la entrada y registro de un domicilio compartido contiene información relacionada con el tráfico de drogas, a qué cuentas de usuario del equipo se puede vincular y qué límites tienen estas conclusiones.

## 3. Evidencia analizada y preservación

Se recibió una copia exacta del disco duro (imagen forense en formato EnCase, dividida en 4 ficheros: `AFI_W.E01` a `AFI_W.E04`), hecha por la brigada que intervino el equipo, junto con sus valores de verificación (MD5).

Antes de empezar se comprobó que **la copia recibida es idéntica a la original**: el MD5 de los cuatro ficheros y el del contenedor `.zip` coinciden con los facilitados. El MD5 es como una huella digital del fichero: si cambiara un solo bit, la huella sería distinta. Todo el trabajo se hizo **sobre copias de trabajo**, con herramientas que solo leen y no escriben, y cada paso quedó registrado ([cadena de custodia](cadena-custodia.md)).

## 4. Metodología y herramientas

Se siguió el método habitual: verificar la evidencia, extraer la información del sistema (registro de Windows), examinar los ficheros activos y borrados, los metadatos y la actividad en Internet, y **contrastar cada dato con al menos dos fuentes o herramientas**. La herramienta principal fue **Autopsy 4.23.1**, contrastada con RegRipper, RECmd y scripts propios de solo lectura. Todas las horas del informe están en **UTC** (hora universal).

Se ha distinguido siempre entre **lo observado** y **lo que se deduce**. Los hechos se atribuyen a **cuentas de usuario**, no a personas: una cuenta es un perfil del ordenador, y cualquiera con acceso al equipo podría haberla usado.

## 5. Resultados

### 5.1 El equipo y sus usuarios

- **Windows XP con Service Pack 3**, instalado el **18/04/2013 a las 15:17**. Propietario registrado "John", organización "home"; nombre del equipo `JOHNPC`. Último apagado: **19/06/2013 a las 02:11:46**.
- Tres cuentas creadas por los usuarios: **John**, **Ian** y **Jessy**. Las tres tienen permisos de administrador.
- **El reloj del ordenador se atrasó deliberadamente.** La cuenta Ian abrió el panel *Fecha y hora* el 25/04/2013 y el reloj retrocedió 28 días, al 28/03/2013. Lo demuestran varias pruebas independientes: un registro interno de Windows que va en orden cronológico "salta hacia atrás"; la cuenta John aparece iniciando sesión casi un mes **antes de que la cuenta existiera**; y hay ficheros que "cambian" antes de haberse creado. Por eso las fechas del 28/03/2013 que aparecen en el equipo corresponden en realidad al **25/04/2013**. Después, la cuenta John también abrió el panel *Fecha y hora*.

### 5.2 Hallazgos relacionados con el tráfico de estupefacientes (cuenta John)

1. **Fotografías.** En *Mis imágenes* de John hay 12 fotografías sobre la droga: elaboración ("fabricando coca"), producto ("mercancia", "pastillas") y consumo. No tienen datos de la cámara, así que no se sabe quién las hizo ni cuándo.
2. **Fotografías de dos locales tomadas con un móvil.** Las carpetas "mataro store" y "terrassa store" (esta última, enviada a la papelera) contienen fotos hechas con un **teléfono Samsung Galaxy S III mini (GT-I8190)** el 29/03 y el 04/04/2013. Una de ellas lleva **coordenadas GPS que la sitúan en una calle de Mataró (Barcelona)**, y la misma carpeta guarda el **plano de un local**. Es una línea de investigación clara: localizar ese teléfono y ese local.
3. **Documentos ocultos.** En el escritorio de John hay un hilo de foro impreso con instrucciones para fabricar metanfetamina en casa y un artículo científico sobre la planta de coca. Dos de ellos tienen **la extensión cambiada para que parezcan otra cosa**: unos PDF que se llaman `.link` y un documento de Word que se llama `.ico` (como si fuera un icono). Cambiar la extensión es una forma de esconder ficheros.
4. **Hojas de cálculo.** `contrasenyas.xls` recoge **usuarios y contraseñas** de dos correos de Hotmail (uno llamado *mercanciajp*), una cuenta de eBay y un foro. `Contactes.xls` está **protegida con contraseña**, y ninguna de las contraseñas encontradas la abre: su contenido sigue siendo desconocido. Ambas se crearon en **otro ordenador** (autor de Office "cfouz") y se copiaron a este.
5. **Navegación por Internet.** Favoritos y visitas a páginas sobre drogas (Observatorio Europeo de las Drogas, foros especializados, normativa sobre sustancias controladas), búsquedas de Terrassa y Google Maps, y visitas a Renfe y eBay.
6. **Destrucción de pruebas antes de apagar el equipo.** El 19/06/2013, en 22 segundos, se copiaron al disco **20 fotografías**, se **borraron definitivamente** (sin pasar por la papelera) y se apagó el ordenador. La única cuenta activa en ese momento era John. Se han **recuperado 19 de las 20**; 8 no existían en ningún otro sitio, entre ellas imágenes de **paquetes prensados de droga** ("Almacen mataro", "Almacen terrassa", "Mercancia terrassa"). Las recuperadas son idénticas (misma huella MD5) a las que sí se conservaban, lo que demuestra que la recuperación es fiable.
7. **Origen de los ficheros.** Casi todo lo anterior se copió en bloque al ordenador el 23/04/2013, a los pocos minutos de conectar una memoria USB **Kingston DataTraveler 2.0** (número de serie `5B8802000100`). En el equipo constan otras dos memorias USB.

### 5.3 Otros hallazgos relevantes (cuenta Ian)

Durante el análisis aparecieron **indicios de un posible delito distinto** al investigado: posesión y posible difusión de material de abuso sexual infantil.
- La cuenta Ian instaló un programa de intercambio de ficheros (**eMule**) desde una memoria USB y borró después un listado de sus descargas. Al menos 39 nombres de ese listado contienen términos que se usan para identificar ese tipo de material.
- Hay un fichero comprimido y **cifrado** llamado `pedofilia.zip` (186 imágenes), con **dos copias idénticas**: una en *Mis imágenes* de Ian y otra en la carpeta de descargas de eMule, que el programa **comparte por defecto** con otros usuarios.

Siguiendo el procedimiento, **este material no se ha abierto, visualizado ni descifrado**: queda fuera del objeto de la autorización judicial. Solo se han documentado su ubicación, su tamaño y su huella digital (anexo, fichas H36 a H38). Se propone **comunicarlo de inmediato al juzgado** como hallazgo casual, para que decida si amplía la autorización o abre diligencias separadas.

## 6. Conclusiones

1. La imagen analizada es **íntegra** e idéntica a la entregada por la brigada.
2. La cuenta de usuario **John** contiene abundante información relacionada con la **elaboración, almacenamiento y venta de drogas**: fotografías, documentos, credenciales de cuentas y fotos de al menos un local situado en Mataró.
3. Hay indicios claros de **ocultación y destrucción de pruebas**: extensiones cambiadas, un documento cifrado, fotografías borradas justo antes de apagar el equipo y un reloj del sistema manipulado.
4. La cuenta **Ian** presenta indicios de un **delito distinto** (material de abuso sexual infantil compartido por P2P), que debe ponerse en conocimiento del juzgado.
5. La cuenta **Jessy** solo muestra navegación sin relevancia y el borrado de un acceso directo de eMule del escritorio común.

## 7. Limitaciones y cuestiones sin resolver

- **Cuentas, no personas**: el equipo estaba en un domicilio compartido y las tres cuentas eran administradoras. Lo que se atribuye a "John" o a "Ian" se refiere a esas cuentas; identificar a la persona requiere otras diligencias (declaraciones, huellas, cámaras, etc.).
- `Contactes.xls` sigue cifrado: su contenido es desconocido.
- La hora exacta de las fotos del móvil depende del reloj del teléfono, que no consta.
- La carpeta original de las 20 fotos borradas no se puede determinar, y una de ellas no se pudo recuperar.
- Las fechas afectadas por el reloj atrasado se han corregido por deducción, con las pruebas citadas.

**Actuaciones que se proponen**: intervenir y analizar el **teléfono Samsung GT-I8190** y las **tres memorias USB** identificadas; pedir a Microsoft y a eBay los datos de las cuentas halladas; intentar abrir `Contactes.xls` con un ataque de diccionario; localizar el local de Mataró; y, en cuanto al punto 5.3, comunicarlo al juzgado y, con su autorización, comparar las huellas de los ficheros con las bases de datos policiales.

## 8. Firma

Los peritos que suscriben declaran que han actuado con objetividad y que las conclusiones se basan exclusivamente en los hallazgos documentados en este informe y en su anexo.

En Cádiz, a 2 de diciembre de 2026.

_(Firmas)_
