# Cadena de custodia y preservación

## 1. Evidencia recibida

| Campo | Valor |
|-------|-------|
| Descripción | Imagen forense del disco duro de un ordenador decomisado en una entrada y registro |
| Formato | EnCase (E01), dividida en 4 segmentos |
| Ficheros | `AFI_W.E01`, `AFI_W.E02`, `AFI_W.E03`, `AFI_W.E04` |
| Contenedor | `Evidencias_Drug_Trafficking.zip` (el documento de hashes lo llama `Evidencias-Proyecto_2.zip`) |
| Fuente | Descarga desde Moodle (A2.4) |
| Fecha de recepción | 02/12/2026 |

## 2. Verificación de la integridad

Algoritmo: **MD5** (el mismo que el de los valores de adquisición facilitados). Herramienta: `md5sum` (Git Bash). Fecha: 02/12/2026.

| Fichero | MD5 de adquisición | MD5 calculado | Resultado |
|---------|--------------------|---------------|-----------|
| AFI_W.E01 | 28fe02881e6afe82b2ce74249ca0cf33 | 28fe02881e6afe82b2ce74249ca0cf33 | ✅ Coincide |
| AFI_W.E02 | 07a4e96473dd0163f68c87ce9c9c1f22 | 07a4e96473dd0163f68c87ce9c9c1f22 | ✅ Coincide |
| AFI_W.E03 | fe1578a3d67f1c55ada968e86b995590 | fe1578a3d67f1c55ada968e86b995590 | ✅ Coincide |
| AFI_W.E04 | c4c8afb97e19edbd0ca47b3dac33e94e | c4c8afb97e19edbd0ca47b3dac33e94e | ✅ Coincide |
| Zip | 8c74e07d868acf37b53fb75cefaf20e5 | 8c74e07d868acf37b53fb75cefaf20e5 | ✅ Coincide |

SHA1 calculados como referencia adicional:

| Fichero | SHA1 |
|---------|------|
| AFI_W.E01 | 216c8dd5821d48155cda1b0126e47c3a68c12e37 |
| AFI_W.E02 | bbfd4cbd4caa631c427953210d1b7453ed08b456 |
| AFI_W.E03 | aed66fae390072fb75d633cc4d423a8ba27e3498 |
| AFI_W.E04 | 836e43bf894a5af7c7c2b10e41050e947addb738 |

> Captura de la verificación: [`p1-7-md5-evidencia-jesus.png`](capturas/p1-entorno/p1-7-md5-evidencia-jesus.png) (MD5 del contenedor y de los cuatro segmentos con `Get-FileHash`; coinciden con los valores de adquisición).

## 3. Trabajo sobre una copia

- El zip original se conserva sin modificar.
- Se trabaja sobre los segmentos extraídos en una carpeta de trabajo aparte.
- Las herramientas abren la imagen en **solo lectura** (FTK Imager y Autopsy no escriben en el E01).

## 4. Registro de acciones

| Fecha y hora | Responsable | Acción | Herramienta |
|--------------|-------------|--------|-------------|
| 02/12/2026 08:2X | Sergio Estudillo | Descarga y verificación MD5 de la evidencia | md5sum |
| 02/12/2026 08:4X | Sergio Estudillo | Creación del caso `A2.4-Drug-Trafficking` y carga de `AFI_W.E01` | Autopsy 4.23.1 |
| | | | |
