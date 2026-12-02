"""Genera el anexo de hallazgos (índice + fichas) en Markdown a partir de la MFT leída de la imagen.
Marcas en UTC. Copia las fotografías al repositorio para mostrar su contenido.
Uso: python anexo.py <repo>"""
import json, hashlib, os, shutil, sys

REPO = sys.argv[1]
BASE = r'E:\casos\drug'
FS = BASE + r'\export\fs'
REC = BASE + r'\export\recuperados'
IMGDIR = os.path.join(REPO, 'capturas', 'anexo')
os.makedirs(IMGDIR, exist_ok=True)
mft = {x['mft']: x for x in json.load(open(BASE + r'\rr\mft.json', encoding='utf-8'))}
bypath = {x['path'].lower(): x for x in mft.values() if x['inuse']}

J = 'C:\\Documents and Settings\\John\\'
R = 'C:\\RECYCLER\\S-1-5-21-1343024091-152049171-725345543-'
# (ruta en la imagen | nº MFT si borrado, categoría, cuenta, pregunta, contenido, relevancia)
H = []


def add(ref, cat, cuenta, preg, contenido, relev, estado='Activo'):
    H.append(dict(ref=ref, cat=cat, cuenta=cuenta, preg=preg, contenido=contenido, relev=relev, estado=estado))


CAPT = 'captura'  # el contenido se muestra con una captura de Autopsy (pendiente de hacer)
add(J + 'Desktop\\coca.pdf', 'Documento PDF', 'John', '4.2', CAPT, 'Documento sobre la cocaína guardado en el escritorio de la cuenta John.')
add(J + 'Desktop\\manufacturing amfetas.link', 'Documento PDF con extensión falsa', 'John', '4.2', CAPT,
    'Su extensión es .link, pero la firma interna (`%PDF-1.4`) es de PDF. Por el nombre, trata de la fabricación de anfetaminas. Cambiar la extensión dificulta encontrarlo y abrirlo.')
add(J + 'Desktop\\manufacturing.link', 'Documento PDF con extensión falsa', 'John', '4.2', CAPT,
    'Extensión .link, pero es un PDF (`%PDF-1.4`). Por el nombre, trata de un proceso de fabricación.')
add(J + 'Desktop\\providers.ico', 'Documento Word con extensión falsa', 'John', '4.2', CAPT,
    'Extensión .ico (icono), pero es un documento Word 97-2003 (firma OLE `D0CF11E0`, flujo `WordDocument`) que lleva otro documento Word incrustado. El nombre ("proveedores") sugiere un listado de proveedores.')
add(J + 'Desktop\\Contactes.xls', 'Hoja de cálculo cifrada', 'John', '4.4 · 4.6', 'cifrado',
    'Excel protegido con contraseña de apertura (registro `FILEPASS`): su contenido está cifrado. El nombre ("contactos") sugiere una agenda. Su fecha de modificación cae en la ventana con el reloj atrasado.')
add(J + 'My Documents\\contrasenyas.xls', 'Hoja de cálculo', 'John', '4.4', 'contrasenyas',
    'Listado de cuentas de correo, eBay y un foro de motor con sus contraseñas. Una de las cuentas es "mercanciajp@hotmail.com".')
for f in ['coca.jpg', 'fabricando coca.jpg', 'fabricando coca 2.jpg', 'fabricando coca 3.jpg', 'fabricando coca 4.jpg', 'kasius.jpg', 'kasius 2.jpg',
          'mercancia.jpg', 'mercancia 2.jpg', 'pastillas.jpg', 'proceso final.jpg', 'Maria en negocio Jorge.jpg']:
    add(J + 'My Documents\\My Pictures\\' + f, 'Fotografía', 'John', '4.2 · 4.3', 'img', 'Fotografía relacionada con la fabricación o la venta de droga. Sin metadatos EXIF.')
for f, rel in [('20130404_102700.jpg', 'EXIF: Samsung GT-I8190, 2013-04-04 10:26:59 (hora de la cámara). Sin GPS.'),
               ('20130404_102702.jpg', 'EXIF: Samsung GT-I8190, 2013-04-04 10:27:02 (hora de la cámara). Sin GPS.'),
               ('20130404_102715.jpg', 'EXIF: Samsung GT-I8190, 2013-04-04 10:27:14 (hora de la cámara). **GPS 41.532609, 2.437281: Mataró (Barcelona)**, coherente con el nombre de la carpeta.'),
               ('store plane.jpg', 'Plano de un local ("store plane"). Sin EXIF.')]:
    add(J + 'My Documents\\mataro store\\' + f, 'Fotografía', 'John', '4.2 · 4.3', 'img', rel)
add(R + '1003\\Dc1.link', 'Fichero eliminado (papelera) · PDF', 'John', '4.1', CAPT,
    'Papelera de John. Ruta original `C:\\Documents and Settings\\John\\Desktop\\manufacturing amfetas at home.link`, borrado el 2013-05-01 20:05:34 UTC (INFO2). Es un PDF.', 'Eliminado (en papelera, recuperable)')
for f, rel in [('20130329_140030.jpg', 'EXIF: Samsung GT-I8190, 2013-03-29 14:00:29.'), ('20130329_140033.jpg', 'EXIF: Samsung GT-I8190, 2013-03-29 14:00:32.'),
               ('20130329_140035.jpg', 'EXIF: Samsung GT-I8190, 2013-03-29 14:00:34. Aparece en los documentos recientes de John.'),
               ('store plane.gif', 'Plano de un local. Aparece en los documentos recientes de John.')]:
    add(R + '1003\\Dc2\\' + f, 'Fichero eliminado (papelera) · Fotografía', 'John', '4.1 · 4.3', 'img',
        'Papelera de John: carpeta original `C:\\Documents and Settings\\John\\My Documents\\terrassa store`, borrada el 2013-05-01 20:05:44 UTC (INFO2). ' + rel, 'Eliminado (en papelera, recuperable)')
for n, rel in [(15708, 'Almacen mataro'), (15706, 'Almacen mataro 2'), (15707, 'Almacen mataro 3'), (15711, 'Almacen terrassa'), (15709, 'Almacen terrassa 3'),
               (15710, 'Almacen terrassa 4'), (15722, 'Mercancia terrassa'), (15717, 'fiesta Jorge')]:
    add(n, 'Fichero eliminado definitivamente · Fotografía recuperada', 'No determinable (sesión activa: John)', '4.1 · 4.2', 'img',
        f'"{rel}.jpg". Copiada al disco el 2013-06-19 02:11:24 UTC y borrada fuera de la papelera antes de las 02:11:42; el equipo se apagó a las 02:11:46. '
        'Recuperada siguiendo sus *data runs* en la MFT. No existe ninguna otra copia en el disco. La carpeta original no se puede determinar porque su entrada MFT (15704) se reutilizó.',
        'Eliminado definitivamente (recuperado de los clusters)')
add(R + '1004\\Dc1.xls', 'Fichero eliminado (papelera) · Hoja de cálculo', 'Ian', '4.1 · 4.4 · 5', 'knownmet',
    'Papelera de Ian. Ruta original `C:\\Program Files\\eMule\\config\\Emule Known.met.xls`, borrado el 2013-03-28 03:09:54 UTC con el reloj atrasado (real: 2013-04-25). Exportación del `known.met` de eMule: 1.058 filas; al menos 39 nombres con términos asociados a material de abuso sexual infantil. **No se reproducen los nombres.**', 'Eliminado (en papelera, recuperable)')
add('C:\\Documents and Settings\\Ian\\My Documents\\My Pictures\\pedofilia.zip', 'Fichero comprimido cifrado', 'Ian', '4.5 · 4.6 · 5', 'zip',
    '186 entradas cifradas con ZipCrypto en la carpeta `ilegal content\\`. **No se ha descomprimido, visualizado ni intentado descifrar**: posible delito distinto del investigado (hallazgo casual); se propone comunicarlo al juzgado.')
add(R + '1005\\Dc1.lnk', 'Fichero eliminado (papelera) · Acceso directo', 'Jessy', '4.1 · 5', 'lnk',
    'Papelera de Jessy. Ruta original `C:\\Documents and Settings\\All Users\\Desktop\\eMule.lnk` (acceso directo de eMule en el escritorio común), borrado el 2013-04-23 02:18:33 UTC, 4 minutos después de que la cuenta Ian ejecutara eMule.', 'Eliminado (en papelera, recuperable)')


def ts(d, k):
    return (d or {}).get(k) or '—'


rows, fichas = [], []
for i, h in enumerate(H, 1):
    hid = f'H{i:02d}'
    if isinstance(h['ref'], int):
        m = mft[h['ref']]
        name = [x for x in os.listdir(REC) if x.startswith(f'MFT{h["ref"]}_')][0]
        local = os.path.join(REC, name)
        ruta = f'Desconocida (entrada MFT {h["ref"]}, carpeta padre reutilizada). Nombre: `{m["name"]}`'
        fname = m['name']
    else:
        m = bypath[h['ref'].lower()]
        local = os.path.join(FS, h['ref'][3:])
        ruta = f'`{h["ref"]}`'
        fname = os.path.basename(h['ref'])
    b = open(local, 'rb').read()
    md5, sha = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
    if h['contenido'] == 'img':
        ext = os.path.splitext(fname)[1].lower()
        shutil.copyfile(local, os.path.join(IMGDIR, hid + ext))
        cont = f'![{hid} · {fname}](capturas/anexo/{hid}{ext})'
    elif h['contenido'] == CAPT:
        cont = f'![{hid} · {fname}](capturas/anexo/{hid}.png)\n\n_Captura del contenido en Autopsy (pendiente: `capturas/anexo/{hid}.png`)._'
    elif h['contenido'] == 'contrasenyas':
        cont = ('Hoja "contrasenyas" (contraseñas parcialmente ocultadas en este anexo):\n\n| Celda | Contenido |\n|---|---|\n'
                '| A1 | email |\n| A3 | Jhon69@hotmail.com \\ jhon_p\\*\\*\\*\\* |\n| A4 | mercanciajp@hotmail.com \\ john_p\\*\\*\\*\\* |\n'
                '| A6 | ebay |\n| A8 | jpsp \\ negoci_p\\*\\*\\*\\* |\n| A11 | foro motor.net |\n| A13 | jpsp \\ negoci_p\\*\\*\\*\\* |\n\n'
                f'![{hid}](capturas/anexo/{hid}.png)\n\n_Captura en Autopsy (pendiente)._')
    elif h['contenido'] == 'cifrado':
        cont = f'No se puede mostrar: está cifrado. Al abrirlo, Excel pide la contraseña.\n\n![{hid}](capturas/anexo/{hid}.png)\n\n_Captura de Autopsy "Encryption Detected" (pendiente)._'
    elif h['contenido'] == 'knownmet':
        cont = ('Hoja "Emule Known.met". Columnas: nombre del fichero, hash ed2k, tamaño, fecha de última escritura, fecha de última petición, fecha de último aceptado, bytes subidos. '
                '1.058 filas. Por su naturaleza, el contenido no se reproduce en este anexo.')
    elif h['contenido'] == 'zip':
        cont = 'No se muestra: solo se ha listado la estructura del zip (186 entradas cifradas en `ilegal content\\`), sin extraer nada.'
    else:
        cont = 'Acceso directo de Windows (.lnk) al programa eMule.'
    si, fn = m['si'], m['fn']
    rows.append(f'| [{hid}](#{hid.lower()}) | `{fname}` | {h["cat"]} | {h["cuenta"]} | {h["estado"].split(" (")[0]} | {h["preg"]} |')
    fichas.append(f'''## {hid}

| Campo | Valor |
|-------|-------|
| Nombre | `{fname}` |
| Ruta completa en el soporte original | {ruta} |
| Estado | {h["estado"]} |
| Cuenta de usuario asociada | {h["cuenta"]} |
| Entrada MFT | {m["mft"]} |
| Tamaño lógico | {len(b):,} bytes |
| MD5 | `{md5}` |
| SHA-256 | `{sha}` |
| M · Modificado (, UTC) | {ts(si, "M")} |
| A · Accedido (, UTC) | {ts(si, "A")} |
| C · Creado (, UTC) | {ts(si, "C")} |
| E · Cambio en la MFT (, UTC) | {ts(si, "E")} |
| Creado (, UTC) | {ts(fn, "C")} |

**Contenido**

{cont}

**Relevancia**: {h["relev"]}

---
'''.replace(',', '.') if False else f'''## {hid}

| Campo | Valor |
|-------|-------|
| Nombre | `{fname}` |
| Ruta completa en el soporte original | {ruta} |
| Estado | {h["estado"]} |
| Cuenta de usuario asociada | {h["cuenta"]} |
| Entrada MFT | {m["mft"]} |
| Tamaño lógico | {len(b):,} bytes |
| MD5 | `{md5}` |
| SHA-256 | `{sha}` |
| M · Modificado (, UTC) | {ts(si, "M")} |
| A · Accedido (, UTC) | {ts(si, "A")} |
| C · Creado (, UTC) | {ts(si, "C")} |
| E · Cambio en la MFT (, UTC) | {ts(si, "E")} |
| Creado (, UTC) | {ts(fn, "C")} |

**Contenido**

{cont}

**Relevancia**: {h["relev"]}

---
'''.replace(f'{len(b):,} bytes', f'{len(b):,} bytes'.replace(',', '.')))

head = '''# Anexo · Índice y fichas de los hallazgos

**Zona horaria de todas las marcas de tiempo: UTC.** NTFS guarda las marcas en UTC; se muestran tal cual, sin convertir. El equipo estaba configurado en *Pacific Standard Time* (UTC-8; UTC-7 en verano).

**Algoritmos de hash**: MD5 (el mismo que el de la adquisición) y SHA-256, calculados sobre el contenido lógico de cada fichero.

**Origen de las marcas**: lectura directa de la `$MFT` de la imagen (script `edu/scripts/mft_times.py`), contrastada con Autopsy 4.23.1 y 7-Zip 26.05.

**Significado de las marcas MAC** (atributo `$STANDARD_INFORMATION`, $SI):
- **M (Modified)**: última modificación del contenido. Al copiar un fichero, Windows **conserva** la M del original.
- **A (Accessed)**: último acceso. Poco fiable, porque se actualiza con retraso y al copiar.
- **C (Created)**: creación del fichero **en este volumen**. Al copiarlo, toma la fecha de la copia; por eso es habitual ver C posterior a M.
- **E (Entry modified)**: último cambio de la entrada de la MFT (renombrar, mover, cambiar atributos o borrar).
- **Creado ($FILE_NAME)**: segunda marca de creación, que solo modifica el propio sistema. Si no coincide con la de $SI, puede indicar una manipulación de fechas (*timestomping*).

**Aviso sobre el reloj**: el reloj del sistema se atrasó 28 días el 2013-04-25 02:08 UTC (ver respuesta 3.3). Las marcas entre 2013-03-28 02:08 y ~05:00 UTC corresponden en realidad al 2013-04-25.

## Índice

| ID | Fichero | Categoría | Cuenta | Estado | Pregunta |
|----|---------|-----------|--------|--------|----------|
'''
open(os.path.join(REPO, 'anexo-hallazgos.md'), 'w', encoding='utf-8').write(head + '\n'.join(rows) + '\n\n---\n\n' + '\n'.join(fichas))
print(len(H), 'hallazgos')
