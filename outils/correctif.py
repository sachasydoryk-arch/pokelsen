#!/usr/bin/env python3
"""Correctif BPS. correctif.py creer origine.gbc nouvelle.gbc sortie.bps | appliquer origine.gbc correctif.bps sortie.gbc"""
import sys, zlib
K = 12


def nombre(n):
    o = bytearray()
    while True:
        x = n & 127; n >>= 7
        if not n: o.append(x | 128); return bytes(o)
        o.append(x); n -= 1


def signe(n): return nombre(abs(n) << 1 | (n < 0))


def creer(a, b):
    o = bytearray(b'BPS1' + nombre(len(a)) + nombre(len(b)) + nombre(0)); ou = {}
    for i in range(len(a) - K, -1, -1): ou[a[i:i + K]] = i
    vu = {}; i = lit = 0; rs = rt = 0; n = len(b)
    def commun(x, p, y):
        k = 0
        while y + k < n and p + k < len(x) and x[p + k] == b[y + k]: k += 1
        return k
    def vide():
        nonlocal lit
        if i > lit: o.extend(nombre((i - lit - 1) << 2 | 1)); o.extend(b[lit:i])
    while i < n:
        c = [(commun(a, i, i), 0, i)]; h = b[i:i + K]
        if h in ou: c.append((commun(a, ou[h], i), 2, ou[h]))
        if h in vu: c.append((commun(b, vu[h], i), 3, vu[h]))
        if i and b[i - 1:i] == b[i:i + 1]: c.append((commun(b, i - 1, i), 3, i - 1))
        l, t, p = max(c, key=lambda q: q[0] - (q[1] > 0) * 3)
        if l < (4 if t == 0 else 8):
            vu[h] = i; i += 1; continue
        vide(); o.extend(nombre((l - 1) << 2 | t))
        if t == 2: o.extend(signe(p - rs)); rs = p + l
        if t == 3: o.extend(signe(p - rt)); rt = p + l
        for k in range(i, i + l, 1 if l < 64 else 16): vu[b[k:k + K]] = k
        i += l; lit = i
    vide()
    for x in (a, b): o += zlib.crc32(x).to_bytes(4, 'little')
    return bytes(o + zlib.crc32(o).to_bytes(4, 'little'))


def appliquer(a, p):
    assert p[:4] == b'BPS1' and zlib.crc32(p[:-4]) == int.from_bytes(p[-4:], 'little'), 'correctif abîmé'
    assert zlib.crc32(a) == int.from_bytes(p[-12:-8], 'little'), "ce n'est pas la bonne ROM d'origine (Crystal US 1.0)"
    i = 4
    def nb():
        nonlocal i
        n = 0; s = 1
        while True:
            x = p[i]; i += 1; n += (x & 127) * s
            if x & 128: return n
            s <<= 7; n += s
    nb(); nb(); m = nb(); i += m; o = bytearray(); rs = rt = 0
    while i < len(p) - 12:
        x = nb(); l = (x >> 2) + 1; t = x & 3
        if t == 0: o += a[len(o):len(o) + l]
        elif t == 1: o += p[i:i + l]; i += l
        else:
            d = nb(); d = -(d >> 1) if d & 1 else d >> 1
            if t == 2: rs += d; o += a[rs:rs + l]; rs += l
            else:
                rt += d
                for _ in range(l): o.append(o[rt]); rt += 1
    assert zlib.crc32(o) == int.from_bytes(p[-8:-4], 'little'), 'résultat incorrect'
    return bytes(o)


if __name__ == '__main__':
    q, a, b, s = sys.argv[1:]; a, b = open(a, 'rb').read(), open(b, 'rb').read()
    r = creer(a, b) if q == 'creer' else appliquer(a, b)
    if q == 'creer': assert appliquer(a, r) == b
    open(s, 'wb').write(r); print(s, len(r), 'octets')
