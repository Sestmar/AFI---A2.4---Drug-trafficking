"""Línea de tiempo unificada (UTC) del caso A2.4 a partir de fuentes ya extraídas.
Fuentes: RegRipper TLN (UserAssist, RecentDocs, RunMRU, SAM), INFO2, Prefetch,
setupapi.log (hora local PDT/PST -> UTC), listado NTFS de 7-Zip (hora del host UTC+1 -> UTC),
EXIF (hora local de la cámara, sin zona) y valores de registro puntuales."""
import csv, datetime as dt, os, re, struct, glob

BASE = r'E:\casos\drug'
FS = BASE + r'\export\fs'
EV = []


def add(t, fuente, cuenta, desc, nota=''):
    EV.append((t, fuente, cuenta, desc, nota))


def ft(v):
    return dt.datetime(1601, 1, 1) + dt.timedelta(microseconds=v // 10)


# 1. RegRipper TLN
for l in open(BASE + r'\rr\tln.txt', encoding='utf-8', errors='replace'):
    p = l.rstrip('\n').split('|')
    if len(p) >= 5 and p[0].isdigit() and int(p[0]) > 0:
        d = p[4]
        if re.search(r'UEME_UITOOLBAR|UEME_RUNPATH \(|UEME_UISCUT|UEME_RUNPIDL \(|UEME_RUNCPL \(|Tour Windows|Transfer Wizard|MSN\.lnk|Media Player|Messenger\.lnk|HRZR', d):
            continue
        add(dt.datetime.utcfromtimestamp(int(p[0])), 'Registro (' + p[1] + ')', p[3] or '-', d)

# 2. Papelera INFO2
SIDS = {'1003': 'John', '1004': 'Ian', '1005': 'Jessy'}
for f in glob.glob(FS + r'\RECYCLER\*\INFO2'):
    d = open(f, 'rb').read(); rs = struct.unpack('<I', d[12:16])[0]
    for o in range(20, len(d), rs):
        r = d[o:o + rs]
        if len(r) < rs:
            break
        idx, drv, t, size = struct.unpack('<IIQI', r[260:280])
        path = r[280:].decode('utf-16le').split('\x00')[0]
        add(ft(t), 'Papelera INFO2', SIDS[f.split('-')[-1].split('\\')[0]], f'Envía a la papelera {path} ({size} B)')

# 3. Prefetch (XP: última ejecución en 0x78, contador en 0x90)
for f in glob.glob(FS + r'\WINDOWS\Prefetch\*.pf'):
    n = os.path.basename(f)
    if re.match(r'(EMULE|ASUSSETUP|CMD|MMC|NOTEPAD|IEXPLORE|DEVCON|DPINST|DRIUPDATE|IPCONFIG|PING|INSTALLERTOOL|WINHLP32)', n):
        b = open(f, 'rb').read()
        t, = struct.unpack('<Q', b[0x78:0x80]); c, = struct.unpack('<I', b[0x90:0x94])
        add(ft(t), 'Prefetch', '-', f'Última ejecución de {n.split("-")[0]} (total {c})')

# 4. setupapi.log: hora local del equipo (Pacific). 2013: PDT (UTC-7) desde 10/03
cur = None
for line in open(FS + r'\WINDOWS\setupapi.log', encoding='latin-1'):
    m = re.match(r'\[(\d{4}/\d\d/\d\d \d\d:\d\d:\d\d)', line)
    if m:
        cur = dt.datetime.strptime(m.group(1), '%Y/%m/%d %H:%M:%S')
    m2 = re.search(r'full install of "(USBSTOR\\[^"]+)"', line)
    if m2 and cur:
        utc = cur + dt.timedelta(hours=7 if cur >= dt.datetime(2013, 3, 10) else 8)
        add(utc, 'setupapi.log', '-', f'Primera instalación de dispositivo USB {m2.group(1)}',
            'Hora local del equipo convertida a UTC; el log salta del 24/04 19:06 al 27/03 19:08' if cur.month == 3 else '')

# 5. NTFS (listado 7-Zip, hora del host UTC+1)
txt = open(BASE + r'\rr\ntfs_listing.txt', encoding='utf-8', errors='replace').read()
for blk in txt.split('\n\n'):
    d = dict(l.split(' = ', 1) for l in blk.splitlines() if ' = ' in l)
    p = d.get('Path', '')
    if re.search(r'^(Documents and Settings\\(John|Ian)\\(Desktop|My Documents)\\[^\\]+\.(pdf|xls|link|ico|zip)$|Documents and Settings\\John\\My Documents\\(My Pictures|mataro store)\\[^\\]+\.jpg$)', p, re.I):
        user = p.split('\\')[1]
        for k, lab in (('Created', 'Creado (B)'), ('Modified', 'Modificado (M)')):
            if d.get(k):
                t = dt.datetime.strptime(d[k][:19], '%Y-%m-%d %H:%M:%S') - dt.timedelta(hours=1)
                add(t, 'NTFS $SI', user, f'{lab}: C:\\{p}')

# 6. Hitos de registro y SAM
add(dt.datetime(2013, 4, 18, 15, 17, 2), 'Registro SOFTWARE', '-', 'InstallDate: instalación de Windows XP SP3 (propietario John, org. home)')
add(dt.datetime(2013, 4, 18, 15, 18, 44), 'SAM', 'John/Ian/Jessy', 'Creación de las cuentas John (1003), Ian (1004) y Jessy (1005)')
add(dt.datetime(2013, 6, 19, 2, 11, 46), 'Registro SYSTEM', '-', 'ShutdownTime: último apagado del sistema')
add(dt.datetime(2013, 3, 28, 3, 10, 50), 'Registro SOFTWARE', '-', 'LastWrite de Microsoft\\Windows NT\\CurrentVersion (anterior a la instalación)', 'Incongruencia: reloj atrasado')

# 7. EXIF (hora de la cámara, sin zona; se anota tal cual)
for p, t in [('mataro store\\20130404_102700.jpg', '2013-04-04 10:26:59'), ('mataro store\\20130404_102715.jpg', '2013-04-04 10:27:14 (GPS 41.532609, 2.437281 Mataró)'),
             ('RECYCLER Dc2\\20130329_140030.jpg', '2013-03-29 14:00:29')]:
    add(dt.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S'), 'EXIF (hora local de la cámara)', 'John', f'Fotografía tomada con Samsung GT-I8190: {p}', 'Hora de la cámara, zona no registrada' + (t[19:] and '; ' + t[20:]))

EV.sort(key=lambda e: e[0])
window = (dt.datetime(2013, 3, 28, 2, 8), dt.datetime(2013, 3, 28, 6, 0))
with open(BASE + r'\linea_tiempo.csv', 'w', newline='', encoding='utf-8-sig') as fo:
    w = csv.writer(fo, delimiter=';')
    w.writerow(['Fecha y hora (UTC)', 'Fuente', 'Cuenta', 'Evento', 'Nota'])
    for t, f, u, d, n in EV:
        if window[0] <= t <= window[1] and not n:
            n = 'Dentro de la ventana con el reloj atrasado (hora real 25/04/2013)'
        w.writerow([t.strftime('%Y-%m-%d %H:%M:%S'), f, u, d, n])
print(len(EV), 'eventos')
