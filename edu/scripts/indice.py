"""Índice de hallazgos: ruta original, tamaño lógico, marcas NTFS (listado 7-Zip) y hashes."""
import csv, hashlib, os, datetime


def utc(v):
    # 7-Zip muestra hora local del host (UTC+1 en diciembre); se resta 1 h para UTC
    if not v:
        return v
    t = datetime.datetime.strptime(v[:19], '%Y-%m-%d %H:%M:%S') - datetime.timedelta(hours=1)
    return t.strftime('%Y-%m-%d %H:%M:%S') + ' UTC'

FS = r'E:\casos\drug\export\fs'
txt = open(r'E:\casos\drug\rr\ntfs_listing.txt', encoding='utf-8', errors='replace').read()
recs = {}
for blk in txt.split('\n\n'):
    d = dict(l.split(' = ', 1) for l in blk.splitlines() if ' = ' in l)
    if 'Path' in d:
        recs[d['Path'].lower()] = d

J = 'Documents and Settings\\John\\'
R = 'RECYCLER\\S-1-5-21-1343024091-152049171-725345543-'
want = [J + 'Desktop\\coca.pdf', J + 'Desktop\\Contactes.xls', J + 'Desktop\\manufacturing amfetas.link',
        J + 'Desktop\\manufacturing.link', J + 'Desktop\\providers.ico', J + 'My Documents\\contrasenyas.xls']
for d in [J + 'My Documents\\My Pictures', J + 'My Documents\\mataro store', R + '1003\\Dc2']:
    want += [os.path.join(d, f) for f in sorted(os.listdir(os.path.join(FS, d)))]
want += [R + '1003\\Dc1.link', R + '1004\\Dc1.xls', R + '1005\\Dc1.lnk',
         'Documents and Settings\\Ian\\My Documents\\My Pictures\\pedofilia.zip']

with open(r'E:\casos\drug\indice_hallazgos.csv', 'w', newline='', encoding='utf-8-sig') as fo:
    w = csv.writer(fo, delimiter=';')
    w.writerow(['Ruta', 'Tamaño lógico (B)', 'Modificado (M)', 'Accedido (A)', 'Creado (B)', 'MD5', 'SHA-256'])
    for p in want:
        r = recs.get(p.lower(), {})
        b = open(os.path.join(FS, p), 'rb').read()
        row = ['C:\\' + p, len(b), utc(r.get('Modified')), utc(r.get('Accessed')), utc(r.get('Created')),
               hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()]
        w.writerow(row)
        print(p.split('\\')[-1][:34].ljust(34), len(b), r.get('Modified'), r.get('Accessed'), r.get('Created'), row[5][:10])
