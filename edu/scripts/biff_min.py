"""Lector BIFF8 mínimo (solo lectura): detecta FILEPASS y vuelca SST y celdas.
Lee el stream Workbook resolviendo la cadena de sectores del contenedor OLE."""
import struct, sys


def ole_stream(b, name='Workbook'):
    ss = 1 << struct.unpack('<H', b[30:32])[0]
    nfat = struct.unpack('<I', b[44:48])[0]
    dirstart = struct.unpack('<I', b[48:52])[0]
    difat = list(struct.unpack('<109I', b[76:76 + 436]))[:nfat]
    sec = lambda i: b[512 + i * ss: 512 + (i + 1) * ss]
    fat = []
    for s in difat:
        fat += struct.unpack('<%dI' % (ss // 4), sec(s))
    chain = lambda s: iter(lambda it=[s]: (it.__setitem__(0, fat[it[0]]) or None) if False else None, 1)

    def read(s):
        out = b''
        while s < 0xFFFFFFFA:
            out += sec(s)
            s = fat[s]
        return out
    d = read(dirstart)
    for i in range(0, len(d), 128):
        e = d[i:i + 128]
        nl = struct.unpack('<H', e[64:66])[0]
        n = e[:max(nl - 2, 0)].decode('utf-16le')
        if n in (name, 'Book'):
            start, size = struct.unpack('<II', e[116:124])
            if size < 4096:
                return None  # mini stream: no se da en estos ficheros
            return read(start)[:size]


def ustr(d, o):
    n, f = struct.unpack('<HB', d[o:o + 3]); o += 3
    rt = sz = 0
    if f & 8: rt = struct.unpack('<H', d[o:o + 2])[0]; o += 2
    if f & 4: sz = struct.unpack('<I', d[o:o + 4])[0]; o += 4
    if f & 1:
        s = d[o:o + 2 * n].decode('utf-16le', 'replace'); o += 2 * n
    else:
        s = d[o:o + n].decode('latin-1'); o += n
    return s, o + rt * 4 + sz


def main(path):
    b = open(path, 'rb').read()
    w = ole_stream(b)
    o, sst, cells, sheet = 0, [], [], 0
    while o + 4 <= len(w):
        rid, ln = struct.unpack('<HH', w[o:o + 4]); d = w[o + 4:o + 4 + ln]; o += 4 + ln
        if rid == 0x2F:
            print('FILEPASS presente: el libro está CIFRADO (protegido con contraseña de apertura)')
            return
        if rid == 0x85:
            print('Hoja:', d[8:].decode('latin-1', 'replace').strip('\x00\x01'))
        if rid == 0xFC:
            n = struct.unpack('<I', d[4:8])[0]; p = 8
            while o + 4 <= len(w) and struct.unpack('<H', w[o:o + 2])[0] == 0x3C:  # CONTINUE (simplificado)
                l2 = struct.unpack('<H', w[o + 2:o + 4])[0]; d += w[o + 5:o + 4 + l2]; o += 4 + l2
            for _ in range(n):
                try:
                    s, p = ustr(d, p); sst.append(s)
                except Exception:
                    break
        if rid == 0xFD:
            r, c, _, i = struct.unpack('<HHHI', d[:10]); cells.append((r, c, sst[i] if i < len(sst) else '?'))
        if rid == 0x203:
            r, c, _, v = struct.unpack('<HHHd', d[:14]); cells.append((r, c, v))
        if rid == 0x27E:
            r, c, _, rk = struct.unpack('<HHHI', d[:10])
            v = (rk >> 2) if rk & 2 else struct.unpack('<d', struct.pack('<Q', (rk & 0xFFFFFFFC) << 32))[0]
            cells.append((r, c, v / 100 if rk & 1 else v))
        if rid == 0x0A:
            sheet += 1
    for r, c, v in cells:
        print(f'R{r + 1}C{c + 1}: {v}')


main(sys.argv[1])
