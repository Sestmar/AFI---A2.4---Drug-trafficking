"""Lee la $MFT de la imagen RAW (solo lectura) y saca, para las rutas pedidas,
las 4 marcas de $STANDARD_INFORMATION (M, A, C, E) y las 4 de $FILE_NAME, en UTC,
el número de entrada MFT, el tamaño lógico y si la entrada está en uso o borrada.
Uso: python mft_times.py imagen.raw salida.json"""
import struct, sys, json, datetime as dt

IMG, OUT = sys.argv[1], sys.argv[2]
f = open(IMG, 'rb')
bs = f.read(512)
bps, = struct.unpack('<H', bs[11:13]); spc = bs[13]; clus = bps * spc
mft_lcn, = struct.unpack('<Q', bs[0x30:0x38])
cpr = struct.unpack('<b', bs[0x40:0x41])[0]
rec_size = 2 ** (-cpr) if cpr < 0 else cpr * clus


def ft(v):
    if not v:
        return None
    return (dt.datetime(1601, 1, 1) + dt.timedelta(microseconds=v // 10)).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]


def fixup(r):
    uo, uc = struct.unpack('<HH', r[4:8]); r = bytearray(r)
    usa = r[uo:uo + 2 * uc]
    for i in range(1, uc):
        r[i * bps - 2:i * bps] = usa[2 * i:2 * i + 2]
    return bytes(r)


def runs(data):
    out, o, lcn = [], 0, 0
    while data[o]:
        h = data[o]; ls, os_ = h & 0xF, h >> 4; o += 1
        ln = int.from_bytes(data[o:o + ls], 'little'); o += ls
        off = int.from_bytes(data[o:o + os_], 'little', signed=True); o += os_
        lcn += off; out.append((lcn, ln))
    return out


def attrs(r):
    o, = struct.unpack('<H', r[20:22])
    while o + 8 < len(r):
        t, ln = struct.unpack('<II', r[o:o + 8])
        if t == 0xFFFFFFFF or ln == 0:
            break
        yield t, r[o:o + ln]
        o += ln


# Runs de la propia $MFT (registro 0)
f.seek(mft_lcn * clus); r0 = fixup(f.read(rec_size))
mft_runs = None
for t, a in attrs(r0):
    if t == 0x80 and a[8]:
        mft_runs = runs(a[struct.unpack('<H', a[32:34])[0]:]); mft_size, = struct.unpack('<Q', a[48:56])

recs = {}
idx = 0
for lcn, ln in mft_runs:
    f.seek(lcn * clus); blob = f.read(ln * clus)
    for o in range(0, len(blob), rec_size):
        r = blob[o:o + rec_size]
        if r[:4] == b'FILE':
            try:
                r = fixup(r)
            except Exception:
                idx += 1; continue
            flags, = struct.unpack('<H', r[22:24])
            base, = struct.unpack('<Q', r[32:40])
            info = {'inuse': bool(flags & 1), 'dir': bool(flags & 2), 'si': None, 'fn': None, 'parent': None, 'name': None, 'size': None}
            if base & 0xFFFFFFFFFFFF == 0:
                for t, a in attrs(r):
                    if t == 0x10:
                        c = a[struct.unpack('<H', a[20:22])[0]:]
                        C, M, E, A = struct.unpack('<QQQQ', c[:32])
                        info['si'] = {'M': ft(M), 'A': ft(A), 'C': ft(C), 'E': ft(E)}
                    elif t == 0x30:
                        c = a[struct.unpack('<H', a[20:22])[0]:]
                        par, = struct.unpack('<Q', c[:8])
                        C, M, E, A = struct.unpack('<QQQQ', c[8:40])
                        nl = c[64]; ns = c[65]
                        nm = c[66:66 + 2 * nl].decode('utf-16le', 'replace')
                        if info['name'] is None or ns != 2:  # preferir nombre largo (no DOS)
                            info['name'] = nm; info['parent'] = par & 0xFFFFFFFFFFFF
                            info['fn'] = {'M': ft(M), 'A': ft(A), 'C': ft(C), 'E': ft(E)}
                    elif t == 0x80 and a[9] == 0:  # $DATA sin nombre
                        info['size'] = struct.unpack('<I', a[16:20])[0] if a[8] == 0 else struct.unpack('<Q', a[48:56])[0]
                recs[idx] = info
        idx += 1


def path(i, depth=0):
    r = recs.get(i)
    if not r or r['name'] is None or depth > 40:
        return '?'
    if i == 5:
        return 'C:'
    return path(r['parent'], depth + 1) + '\\' + r['name']


res = []
for i, r in recs.items():
    if r['name'] and not r['dir']:
        res.append({'mft': i, 'path': path(i), **r})
json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(res), 'ficheros;', sum(not x['inuse'] for x in res), 'entradas borradas')
