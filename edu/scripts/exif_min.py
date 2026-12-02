"""Lector EXIF mínimo (solo lectura): Make, Model, fechas, software y GPS."""
import struct, sys, os, hashlib

TAGS = {0x010F: 'Make', 0x0110: 'Model', 0x0131: 'Software', 0x0132: 'DateTime',
        0x9003: 'DateTimeOriginal', 0x9004: 'DateTimeDigitized', 0x8769: 'ExifIFD',
        0x8825: 'GPSIFD', 0xA002: 'Width', 0xA003: 'Height'}
GPS = {1: 'LatRef', 2: 'Lat', 3: 'LonRef', 4: 'Lon', 6: 'Alt', 29: 'GPSDate', 7: 'GPSTime'}
SZ = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 7: 1, 9: 4, 10: 8}


def ifd(t, off, e, names, out):
    n = struct.unpack(e + 'H', t[off:off + 2])[0]
    for i in range(n):
        tag, typ, cnt, val = struct.unpack(e + 'HHI4s', t[off + 2 + i * 12: off + 14 + i * 12])
        size = SZ.get(typ, 1) * cnt
        data = val if size <= 4 else t[struct.unpack(e + 'I', val)[0]:][:size]
        if typ == 2:
            v = data[:cnt].rstrip(b'\0').decode('latin-1')
        elif typ == 3:
            v = struct.unpack(e + 'H' * cnt, data[:2 * cnt]) if cnt <= 2 else cnt
        elif typ == 4:
            v = struct.unpack(e + 'I' * cnt, data[:4 * cnt])[0] if cnt == 1 else cnt
        elif typ == 5:
            v = [struct.unpack(e + 'II', data[j * 8:j * 8 + 8]) for j in range(cnt)]
            v = [a / b if b else 0 for a, b in v]
        else:
            v = data[:cnt]
        if tag in names:
            out[names[tag]] = v


def exif(path):
    b = open(path, 'rb').read()
    i = b.find(b'Exif\0\0')
    if i < 0:
        return None
    t = b[i + 6:]
    e = '<' if t[:2] == b'II' else '>'
    out = {}
    ifd(t, struct.unpack(e + 'I', t[4:8])[0], e, TAGS, out)
    if 'ExifIFD' in out:
        ifd(t, out.pop('ExifIFD'), e, TAGS, out)
    if 'GPSIFD' in out:
        g = {}
        ifd(t, out.pop('GPSIFD'), e, GPS, g)
        if 'Lat' in g and 'Lon' in g:
            lat = sum(x / 60 ** k for k, x in enumerate(g['Lat'])) * (-1 if g.get('LatRef') == 'S' else 1)
            lon = sum(x / 60 ** k for k, x in enumerate(g['Lon'])) * (-1 if g.get('LonRef') == 'W' else 1)
            out['GPS'] = f'{lat:.6f}, {lon:.6f}'
    return out


for root in sys.argv[1:]:
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if f.lower().endswith(('.jpg', '.jpeg')):
                p = os.path.join(dp, f)
                print(p.replace(root, ''), '|', exif(p) or 'SIN EXIF')
