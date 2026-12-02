# Notas de trabajo · jesus

Partes asignadas: 2, 3 y 4.7 (redactadas en [respuestas.md](../respuestas.md)). Todas las horas en UTC.

Capturas en `capturas/` del repositorio, con el nombre `pX-Y-descripcion-jesus.png`.

| Pregunta | Hallazgo | Herramienta | Captura |
|----------|----------|-------------|---------|
| 2 | Windows XP SP3 x86 5.1.2600, John / home, Product ID 76487-341-1072684-22504, instalación 18/04/2013 15:17:02, apagado 19/06/2013 02:11:46 | Autopsy, WRR | p2-3, p2-4, p2-5 |
| 2.1 | Partición `/dev/sda1` de 2.623.832.064 bytes, sin tabla de particiones | Autopsy (Container) | p2-1, p2-2 |
| 2 | Zona horaria Pacific Standard Time (predeterminada de XP) | WRR (Raw Data) | p2-6 |
| 3 | John 1003, Ian 1004, Jessy 1005; contraseñas puestas a la vez al instalar | WRR (SAM), Autopsy | p3-1 a p3-5 |
| 3.3 | Fechas imposibles: logon de John antes de la instalación, borrado de Ian antes de la creación, apagado posterior a la adquisición del E01 | WRR, Autopsy | p3-6, p2-2, p2-5 |
| 4.7 | Historial por cuenta con ajuste de +2 h; búsquedas de John sobre fabricación y precio de la cocaína, penas y lugares de Terrassa y Mataró | Autopsy (Recent Activity, CSV) | p4-7-* |

## Aportaciones para otras partes (para Edu)

- La memoria Kingston DataTraveler 2.0 (serie 5B8802000100) consta en Autopsy con fecha 23/04/2013 02:07:08; las aperturas de `F:\UOC\agaur\` por la cuenta Ian son de 02:09-02:14. Refuerza que F: sea esa memoria.
- Desfase de las fotos copiadas del móvil: `20130404_102715.jpg` tiene M = 17:27:14 UTC y EXIF 10:27:14 (hora española, UTC+2), 9 horas. Las del 29/03 tienen M = 21:00:30 UTC y nombre 14:00:30 (UTC+1), 7 horas. Ambas cuadran con que Windows interpretó la hora local de la tarjeta (FAT) como hora del Pacífico (UTC-7 en esas fechas). Confirma la zona del equipo y que el móvil estaba en hora española.
- Coincidencia "foro motor": contacto de MDA en `providers.ico`, credenciales en `contrasenyas.xls` y búsquedas de John en `foromotor.foroactivo.com` ("drugs", "john pastis").
- Fecha de adquisición del E01 (25/04/2013 03:13:51, examinador cfouz): toda fecha posterior en la imagen (25/04 noche, 30/04, 01/05, 19/06) es de reloj adelantado.
- Búsqueda de la contraseña de Contactes.xls (Keyword Search, Substring Match: pastis, contactes, Ezberria, Luisma): no aparece fuera de contrasenyas.xls (jhon_pastis, john_pastis, negoci_pastis). El slack de Contactes.xls no contiene texto en claro.
- Existió `contactes.txt` (8.3: CONTAC~1.TXT) en la misma carpeta que coca.pdf (Escritorio de John): aparece en $MFT, $LogFile, NTUSER.DAT de John y de Ian, espacio sin asignar y ficheros tallados (.edb). Solo se recupera el nombre, no el contenido.
- `providers.ico` contiene una imagen incrustada (`Desktop/providers.ico/image_0.emf`, 9.092 bytes, extraída por Embedded File Extractor) con una línea adicional: "Dietilamina - foro motor.net, contacto Merkel69". Dos contactos en foro motor.net (Ian34 y Merkel69).
- Para el 4.1: añadir una frase que agrupe los borrados como posibles acciones de ocultación (papelera en las tres cuentas, borrado de 20 fotos antes del apagado), como dato observado y con la intención como hipótesis. La 3.3 ya lo menciona y remite a los datos.
- README: la convención de horas dice UTC+1 (Europe/Madrid), pero el grupo trabaja en UTC y en abril Madrid era UTC+2. Conviene cambiarla a UTC.
