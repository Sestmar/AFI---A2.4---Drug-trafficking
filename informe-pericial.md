# Informe pericial informático

**Asunto**: análisis del disco duro de un ordenador decomisado en una investigación por un presunto delito de tráfico de sustancias estupefacientes.
**Peritos**: Sergio Estudillo, Eduardo Moreno Rodríguez, Jesús Pedreño y Mohammed Ghayat Zayoun.
**Solicitante**: Juzgado instructor del procedimiento _(en el supuesto de la actividad)_.
**Fecha**: 2 de diciembre de 2026.

> **Estructura.** Parte de la vista en clase (UD2, «Contenido de un informe») y se adapta al caso:
> - **5.2 Destinatario (añadido)**: el informe va a un juzgado, un lector sin conocimientos técnicos; decirlo de entrada justifica el lenguaje del resto.
> - **Índice de figuras (reducido a una remisión)**: el cuerpo no lleva figuras; las capturas que prueban cada hallazgo están en el anexo de hallazgos.
> - **7.2.3 Línea temporal (añadida)**: el caso depende del orden de los hechos y de un reloj manipulado, así que se resume aquí con la fuente de cada dato.
> - **7.2.4 Otros hallazgos (añadido)**: apareció un posible delito distinto que el juzgado debe conocer.
> - **Anexo 3 con glosario**: para los términos técnicos que no se pueden evitar.
>
> El cuerpo (apartados 1 a 9) tiene 5 páginas como máximo. El detalle técnico está en las [respuestas de la parte 1](respuestas.md) y las fichas de cada hallazgo, en el [anexo de hallazgos](anexo-hallazgos.md).

## 1. Juramento. Declaración de abstención y tacha

Los peritos declaran, bajo juramento, que han actuado y actuarán con la mayor objetividad posible, tomando en consideración tanto lo que pueda favorecer como lo que sea susceptible de causar perjuicio a cualquiera de las partes, y que conocen las sanciones penales en las que podrían incurrir si incumplieran su deber como peritos. Declaran también que no concurre en ellos ninguna causa de abstención ni de tacha respecto de las partes ni del objeto de la pericia.

## 2. Palabras clave

Informática forense · Windows XP · Autopsy · imagen forense · tráfico de estupefacientes · ocultación de ficheros · borrado de pruebas · manipulación del reloj · línea temporal.

## 3. Índice de figuras

Las figuras (capturas de pantalla) que prueban cada hallazgo están en el [anexo de hallazgos](anexo-hallazgos.md), una o varias por ficha (H01 a H38), y en las [respuestas de la parte 1](respuestas.md), organizadas por pregunta en la carpeta `capturas/`.

## 4. Resumen ejecutivo

**Qué se ha encontrado.** El ordenador contiene abundante información relacionada con el **tráfico de drogas** en la cuenta de usuario **John**: una **lista de proveedores** de drogas y precursores con teléfonos y puntos de entrega, fotografías de la droga y de **locales en Mataró y Terrassa** (una con coordenadas GPS de una calle de Mataró), documentos sobre fabricación de metanfetamina, y credenciales de correo, eBay y un foro. Varios ficheros estaban **disfrazados** (extensión cambiada) y uno está **cifrado**. Justo antes del último apagado se **borraron 20 fotografías**, de las que se han recuperado 19. Además, el **reloj del ordenador se atrasó** a propósito desde la cuenta **Ian**.

**La historia, en cinco líneas.** El material se preparó fuera del equipo en marzo y abril de 2013 y llegó en bloque la noche del 22 al 23 de abril, en la sesión de John, tras conectar una memoria USB. Esa misma noche John buscó en Internet lugares de Terrassa y Mataró y cómo fabricar cocaína, y al día siguiente su precio. El 25 de abril, poco antes de la copia judicial del disco, el reloj se atrasó 28 días desde la cuenta Ian. En la última sesión, con la cuenta John activa, se copiaron y se borraron 20 fotografías y se apagó el equipo.

**Hallazgo casual.** En la cuenta **Ian** hay indicios de un **delito distinto** (material de abuso sexual infantil compartido por eMule). No se ha abierto ni visualizado y se propone comunicarlo de inmediato al juzgado.

**Qué se recomienda.** Intervenir el teléfono Samsung y las memorias USB identificados; pedir a Microsoft y a eBay los datos de las cuentas halladas; identificar a los contactos de la lista de proveedores; intentar abrir el fichero cifrado; y localizar los locales de Mataró y Terrassa.

## 5. Introducción

### 5.1 Antecedentes

En la entrada y registro de un domicilio compartido por varias personas se decomisó un ordenador que podría estar relacionado con un presunto delito de tráfico de sustancias estupefacientes. Una brigada especializada clonó el disco y envió la imagen forense al laboratorio. Hay autorización judicial para analizar cualquier contenido local del disco.

### 5.2 Destinatario

El informe va dirigido al **juzgado instructor**: un lector con formación jurídica pero **sin conocimientos técnicos**. Por eso el cuerpo usa un lenguaje claro y explica cada término técnico la primera vez que aparece (y en el glosario del anexo 3). El detalle técnico, para quien quiera reproducir el análisis o para un perito de la otra parte, está en las respuestas de la parte 1 y en el anexo de hallazgos.

### 5.3 Objetivos

Determinar si el ordenador contiene información relacionada con el tráfico de drogas, a qué cuentas de usuario del equipo se puede vincular y qué límites tienen estas conclusiones. Por indicación del procedimiento, si aparece otro posible delito se documenta sin profundizar y se comunica al juzgado.

## 6. Fuentes de información

### 6.1 Adquisición de evidencias

Se recibió una copia exacta del disco duro (imagen forense en formato EnCase, dividida en 4 ficheros: `AFI_W.E01` a `AFI_W.E04`), hecha por la brigada el 25/04/2013 desde un equipo Linux, junto con sus valores de verificación (MD5).

Antes de empezar se comprobó que **la copia recibida es idéntica a la original**: el MD5 de los cuatro ficheros coincide con el facilitado (anexo 2). El MD5 funciona como una huella digital: si cambiara un solo bit, la huella sería distinta. Todo el trabajo se hizo **sobre copias de trabajo**, con herramientas que solo leen, y cada paso quedó registrado en la [cadena de custodia](cadena-custodia.md).

## 7. Análisis

### 7.1 Herramientas utilizadas

**Autopsy 4.23.1** (herramienta principal), contrastada con **MiTeC Windows Registry Recovery**, **RegRipper**, **RECmd**, `md5sum`/`sha256sum` y scripts propios en Python de solo lectura (EXIF, MFT, propiedades de Office). Las versiones exactas de cada integrante están en el punto 1 de las respuestas.

### 7.2 Procesos

Se siguió el método habitual: verificar la evidencia, extraer la información del sistema (registro de Windows), examinar los ficheros activos y borrados, los metadatos y la actividad en Internet, y **contrastar cada dato con al menos dos fuentes o herramientas**. Todas las horas están en **UTC** (hora universal). Se distingue siempre **lo observado** de **lo que se deduce**, y los hechos se atribuyen a **cuentas de usuario**, no a personas.

#### 7.2.1 Análisis del sistema y de los usuarios

- **Windows XP con Service Pack 3**, instalado el **18/04/2013 a las 15:17**. Propietario "John", organización "home"; equipo `JOHNPC`. Último apagado: **19/06/2013 a las 02:11:46**.
- Tres cuentas: **John**, **Ian** y **Jessy**, creadas en el mismo segundo y las tres con permisos de administrador.
- **El reloj del ordenador se atrasó deliberadamente.** La cuenta Ian abrió el panel *Fecha y hora* el 25/04/2013 y el reloj retrocedió 28 días, al 28/03/2013. Lo demuestran pruebas independientes: un registro de Windows que va en orden cronológico "salta hacia atrás"; la cuenta John aparece iniciando sesión antes de que la cuenta existiera; y hay ficheros que "cambian" antes de haberse creado. Las marcas que el propio equipo generó con fecha 28/03/2013 corresponden en realidad al 25/04/2013. No ocurre lo mismo con las fechas que los ficheros traían de fuera, que se conservan del soporte de origen.

#### 7.2.2 Análisis de los ficheros relacionados con el tráfico de estupefacientes (cuenta John)

1. **Lista de proveedores.** Un documento de Word disfrazado de icono (`providers.ico`) contiene una lista titulada «Proveedores productos»: hoja de coca, pasta base, MDA, metilanfetamina y dietilamina, con nombres o alias de contacto, teléfonos y **puntos de encuentro** (una gasolinera de la A-2 en Zaragoza y un bar de Badia). Dos contactos son usuarios de un foro, «motor.net», del que hay credenciales guardadas (ficha H04).
2. **Fotografías.** En *Mis imágenes* hay 12 fotografías de elaboración ("fabricando coca"), producto ("mercancia", "pastillas") y consumo. No tienen datos de la cámara (fichas H07 a H18).
3. **Fotografías de dos locales tomadas con un móvil.** Las carpetas "mataro store" y "terrassa store" (esta última, enviada a la papelera) contienen fotos hechas con un **Samsung Galaxy S III mini (GT-I8190)** el 29/03 y el 04/04/2013. Una lleva **coordenadas GPS de una calle de Mataró (Barcelona)** y la carpeta guarda el **plano de un local** (fichas H19 a H22 y H24 a H27).
4. **Documentos disfrazados.** En el escritorio hay un hilo de foro impreso sobre **fabricación de metanfetamina en casa**, una página web sobre la química de las anfetaminas y el éxtasis, y un artículo sobre la planta de coca. Los dos primeros son PDF renombrados como `.link`. Cambiar la extensión es una forma de esconder ficheros (fichas H01 a H03, y H23 para la copia de la papelera).
5. **Hojas de cálculo.** `contrasenyas.xls` recoge **usuarios y contraseñas** de dos correos de Hotmail (uno llamado *mercanciajp*), una cuenta de eBay y el foro. Se creó en **otro ordenador** (autor de Office "cfouz"), como el documento de proveedores. `Contactes.xls` está **protegida con contraseña** y ninguna de las encontradas la abre; solo se puede leer que su única hoja se llama "negoci" (fichas H05 y H06).
6. **Navegación por Internet.** Búsquedas como "building drugs at home", cómo fabricar cocaína y su precio en Cataluña; favoritos de organismos sobre drogas; mapas de Terrassa y Mataró; y búsquedas sobre la pena por tráfico de drogas (4.7).
7. **Destrucción de pruebas antes de apagar el equipo.** El 19/06/2013, en 22 segundos, se copiaron al disco **20 fotografías**, se **borraron definitivamente** y se apagó el ordenador. La única cuenta activa era John. Se han **recuperado 19**; varias no existían en ningún otro sitio, entre ellas imágenes de **paquetes prensados de droga** ("Almacen mataro", "Almacen terrassa"). Las que sí se conservaban en otro lugar son idénticas a las recuperadas (misma huella MD5), lo que demuestra que la recuperación es fiable (fichas H28 a H35).
8. **Origen de los ficheros.** Casi todo se copió en bloque el 23/04/2013, a los pocos minutos de conectar una memoria USB **Kingston DataTraveler 2.0** (número de serie `5B8802000100`). En el equipo constan otras dos memorias USB.

#### 7.2.3 Línea temporal resumida (UTC)

| Fecha y hora (UTC) | Cuenta | Hecho | Fuente |
|---|---|---|---|
| 27/03 a 22/04/2013 | (fuera del equipo) | Se elaboran las fotos, los documentos y las hojas de cálculo | Fechas de los ficheros y metadatos de Office |
| 18/04/2013 15:17 | — | Instalación de Windows; las tres cuentas, a las 15:18 | Registro, SAM |
| 23/04/2013 00:49 | — | Se conecta la memoria Kingston DataTraveler 2.0 | setupapi.log |
| 23/04/2013 00:57-00:59 | John | Copia en bloque del material al disco | NTFS (fecha de creación) |
| 23/04/2013 01:58-02:07 | John | Mapas de Terrassa y Mataró; búsquedas sobre fabricar drogas | Historial de Internet Explorer |
| 23/04/2013 02:07-02:16 | Ian | Instala eMule desde un USB; búsquedas del punto 7.2.4 | UserAssist, Prefetch, historial |
| 24/04/2013 01:59 | John | Busca el precio de la cocaína en España | Historial |
| 25/04/2013 02:08 | Ian | Abre *Fecha y hora*: el reloj se atrasa 28 días | UserAssist, setupapi.log |
| 25/04/2013 03:13 | — | Copia judicial del disco | Metadatos del E01 |
| 19/06/2013 02:11:24-02:11:46 | John | Copia y borrado de 20 fotos; apagado | MFT, registro |

La línea temporal completa, con todas las fuentes, está en [`jesus/linea-tiempo.md`](jesus/linea-tiempo.md). Las fechas posteriores a la copia judicial solo sirven para ordenar los hechos: el reloj estaba adelantado.

#### 7.2.4 Otros hallazgos relevantes (cuenta Ian)

Durante el análisis aparecieron **indicios de un posible delito distinto**: posesión y posible difusión de material de abuso sexual infantil. La cuenta Ian instaló **eMule** (intercambio de ficheros) desde una memoria USB y borró después un listado de sus descargas, en el que al menos 39 nombres contienen términos asociados a ese material. Hay un fichero comprimido y **cifrado**, `pedofilia.zip`, con **dos copias idénticas**: una en *Mis imágenes* de Ian y otra en la carpeta de descargas de eMule, que el programa **comparte por defecto**.

Siguiendo el procedimiento, **este material no se ha abierto, visualizado ni descifrado**: solo se han documentado su ubicación, tamaño y huella digital (fichas H36 y H37).

## 8. Limitaciones

- **Cuentas, no personas**: el equipo estaba en un domicilio compartido y las tres cuentas eran administradoras. Lo atribuido a "John" o a "Ian" se refiere a esas cuentas; identificar a la persona requiere otras diligencias.
- `Contactes.xls` sigue cifrado: su contenido es desconocido.
- La hora de las fotos del móvil depende del reloj del teléfono, que no consta.
- La carpeta original de las 20 fotos borradas no se puede determinar y una no se pudo recuperar.
- Las fechas afectadas por el reloj atrasado se han corregido por deducción, con las pruebas citadas.
- El alias «Ian34» de la lista de proveedores no permite relacionarlo con la cuenta Ian.

## 9. Conclusiones

1. La imagen analizada es **íntegra** e idéntica a la entregada por la brigada.
2. La cuenta **John** contiene abundante información relacionada con el **suministro, la elaboración y la venta de drogas**: una lista de proveedores con puntos de entrega, fotografías del producto y de locales en Mataró y Terrassa, documentos sobre fabricación y credenciales de cuentas.
3. Hay indicios claros de **ocultación y destrucción de pruebas**: extensiones cambiadas, un documento cifrado, fotografías borradas justo antes de apagar el equipo y un reloj del sistema manipulado.
4. La cuenta **Ian** presenta indicios de un **delito distinto**, que debe comunicarse al juzgado.
5. La cuenta **Jessy** solo muestra navegación sin relevancia y el borrado de un acceso directo de eMule del escritorio común.

**Actuaciones que se proponen**: intervenir y analizar el teléfono Samsung GT-I8190 y las tres memorias USB identificadas; pedir a Microsoft y a eBay los datos de las cuentas halladas; identificar a los contactos de la lista de proveedores; intentar abrir `Contactes.xls` con un ataque de diccionario; localizar los locales de Mataró y Terrassa; y comunicar el punto 7.2.4 al juzgado para que decida si amplía la autorización o abre diligencias separadas.

En Cádiz, a 2 de diciembre de 2026.

_(Firmas de los peritos)_

---

## 10. Anexo 1. Sobre los peritos

Sergio Estudillo, Eduardo Moreno Rodríguez, Jesús Pedreño y Mohammed Ghayat Zayoun, alumnos del módulo de Análisis Forense Informático del IES Rafael Alberti (Cádiz). El reparto del trabajo está en el [README](README.md).

## 11. Anexo 2. Sumas de verificación

| Fichero | MD5 de adquisición | MD5 comprobado |
|---|---|---|
| `AFI_W.E01` | `28fe02881e6afe82b2ce74249ca0cf33` | Coincide |
| `AFI_W.E02` | `07a4e96473dd0163f68c87ce9c9c1f22` | Coincide |
| `AFI_W.E03` | `fe1578a3d67f1c55ada968e86b995590` | Coincide |
| `AFI_W.E04` | `c4c8afb97e19edbd0ca47b3dac33e94e` | Coincide |

Los hashes de cada fichero relevante (MD5 y SHA-256) están en su ficha del [anexo de hallazgos](anexo-hallazgos.md). El registro completo está en la [cadena de custodia](cadena-custodia.md).

## 12. Anexo 3. Otras necesidades

- **Anexo de hallazgos**: [anexo-hallazgos.md](anexo-hallazgos.md), una ficha por hallazgo con ruta, contenido, marcas de tiempo con zona, tamaño, hash y captura.
- **Glosario**:
  - **Imagen forense**: copia exacta, bit a bit, de un disco.
  - **Hash (MD5, SHA-256)**: huella digital de un fichero; cualquier cambio la altera.
  - **Extensión**: final del nombre de un fichero (`.pdf`, `.xls`) que indica a Windows con qué programa abrirlo.
  - **Metadatos / EXIF**: datos guardados dentro de un fichero (autor, fecha, cámara, GPS).
  - **MFT**: índice de ficheros del disco en Windows; conserva rastros de ficheros borrados.
  - **P2P (eMule)**: programas para intercambiar ficheros directamente entre usuarios.
  - **UTC**: hora universal; en España es UTC+1 en invierno y UTC+2 en verano.
