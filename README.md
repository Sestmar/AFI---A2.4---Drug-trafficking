# A2.4 · Drug trafficking

Análisis forense de la imagen de un ordenador decomisado en una investigación por un presunto delito de tráfico de sustancias estupefacientes.

- **Módulo**: Análisis Forense Informático · UD2 Windows Forensics
- **Centro**: IES Rafael Alberti (Cádiz)
- **Fecha**: 02/12/2026 (cierre a las 12:30)

## Grupo

| Integrante | Carpeta | Parte asignada |
|------------|---------|----------------|
| Sergio Estudillo | [sergio/](sergio/) | P1 (entorno) · P4.5 (comprimidos) · P4.6 (ficheros con contraseña) · P5 (otra conducta delictiva) |
| Eduardo Moreno Rodríguez | [edu/](edu/) | P1 (entorno) · P4.3 (metadatos de las fotografías) · P4.4 (hojas de cálculo) · anexo de hallazgos |
| Jesús Pedreño | [jesus/](jesus/) | P1 (entorno) · P2 (sistema) · P3 (usuarios) · 3.3 (contradicción de fechas) · P4.7 (navegación) |
| Mohammed Ghayat Zayoun | [moha/](moha/) | P1 (entorno) · P4.1 (ficheros eliminados) · P4.2 (documentos y fotografías) |

Cada integrante sube sus capturas y notas de trabajo a su carpeta. Lo definitivo se pasa después a los entregables comunes.

## Entregables

| Fichero | Contenido |
|---------|-----------|
| [cadena-custodia.md](cadena-custodia.md) | Identificación de la evidencia, verificación de los hashes y registro de acciones |
| [respuestas.md](respuestas.md) | Parte 1: respuestas a las preguntas, con herramientas y capturas |
| [informe-pericial.md](informe-pericial.md) · [PDF](informe-pericial.pdf) | Parte 2: informe pericial (cuerpo de 5 páginas como máximo, con los anexos 1 a 3) |
| [anexo-hallazgos.md](anexo-hallazgos.md) | Índice y fichas de los hallazgos (anexo del informe) |
| [capturas/](capturas/) | Capturas organizadas por pregunta |

## Convenciones

- Todas las horas se expresan en **UTC**, salvo que se indique otra zona. En cada dato hay que indicar la zona. El equipo analizado estaba configurado en Pacific Standard Time (UTC-8; UTC-7 en verano).
- Las capturas se nombran así: `pX-Y-descripcion.png` (por ejemplo, `p2-1-tamano-particion.png`).
- Las evidencias (E01, zip, exportaciones y el caso de Autopsy) **no se suben** al repositorio (ver `.gitignore`).
- Los commits siguen el formato de *conventional commits* (`docs: ...`, `feat: ...`).
