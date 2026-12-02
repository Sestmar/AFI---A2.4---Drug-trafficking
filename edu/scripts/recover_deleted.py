"""Recupera (solo lectura sobre la imagen) el contenido de entradas MFT borradas siguiendo
sus data runs, y comprueba si la carpeta padre fue reutilizada (número de secuencia).
Uso: python recover_deleted.py imagen.raw carpeta_salida n_mft [n_mft ...]"""
import struct, sys, os, hashlib

IMG, OUTD, ids = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]]
os.makedirs(OUTD, exist_ok=True)
f = open(IMG, 'rb'); bs = f.read(512)
bps, = struct.unpack('<H', bs[11:13]); clus = bps * bs[13]
mft_lcn, = struct.unpack('<Q', bs[0x30:0x38]); rs = 1024


def fixup(r):
    uo, uc = struct.unpack('<HH', r[4:8]); r = bytearray(r); usa = r[uo:uo + 2 * uc]
    for i in range(1, uc):
        r[i * bps - 2:i * bps] = usa[2 * i:2 * i + 2]
    return bytes(r)


def runs(d):
    out, o, lcn = [], 0, 0
    while d[o]:
        h = d[o]; ls, os_ = h & 0xF, h >> 4; o += 1
        ln = int.from_bytes(d[o:o + ls], 'little'); o += ls
        off = int.from_bytes(d[o:o + os_], 'little', signed=True); o += os_
        lcn += off; out.append((lcn, ln))
    return out


def attrs(r):
    o, = struct.unpack('<H', r[20:22])
    while o + 8 < len(r):
        t, ln = struct.unpack('<II', r[o:o + 8])
        if t == 0xFFFFFFFF or ln == 0:
            break
        yield t, r[o:o + ln]; o += ln


f.seek(mft_lcn * clus); r0 = fixup(f.read(rs))
mruns = [runs(a[struct.unpack('<H', a[32:34])[0]:]) for t, a in attrs(r0) if t == 0x80][0]


def rec(n):
    off = n * rs
    for lcn, ln in mruns:
        if off < ln * clus:
            f.seek(lcn * clus + off); return fixup(f.read(rs))
        off -= ln * clus


def fname(r):
    for t, a in attrs(r):
        if t == 0x30:
            c = a[struct.unpack('<H', a[20:22])[0]:]
            return c[66:66 + 2 * c[64]].decode('utf-16le'), struct.unpack('<Q', c[:8])[0]
    return None, None


for n in ids:
    r = rec(n); name, par = fname(r)
    pn, pseq = par & 0xFFFFFFFFFFFF, par >> 48
    pr = rec(pn); pcur, = struct.unpack('<H', pr[16:18]); pname, _ = fname(pr)
    data = None
    for t, a in attrs(r):
        if t == 0x80 and a[9] == 0:
            if a[8] == 0:
                vo, vl = struct.unpack('<HI', a[20:22] + a[16:20])[0], struct.unpack('<I', a[16:20])[0]
                data = a[struct.unpack('<H', a[20:22])[0]:][:vl]
            else:
                size, = struct.unpack('<Q', a[48:56]); buf = b''
                for lcn, ln in runs(a[struct.unpack('<H', a[32:34])[0]:]):
                    f.seek(lcn * clus); buf += f.read(ln * clus)
                data = buf[:size]
    out = os.path.join(OUTD, f'MFT{n}_{name}')
    open(out, 'wb').write(data)
    print(f'{n};{name};{len(data)};padre MFT {pn} seq ref {pseq} / actual {pcur} ({"REUTILIZADA, ahora " + str(pname) if pseq != pcur else pname});'
          f'cabecera {data[:3].hex()};md5 {hashlib.md5(data).hexdigest()};sha256 {hashlib.sha256(data).hexdigest()}')
