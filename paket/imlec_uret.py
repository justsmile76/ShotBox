"""imlec.cur üretir: ince siyah artı + beyaz kenar (her zeminde görünür), 32x32, sıcak nokta ortada."""
import os
import struct

N, M = 32, 15  # boyut, merkez (sıcak nokta)


def piksel(x, y):
    """(B, G, R, A)"""
    if 1 <= x <= 29 and 1 <= y <= 29:
        if x == M or y == M:
            return (0, 0, 0, 255)
        if (abs(x - M) == 1 and 0 < y < 30) or (abs(y - M) == 1 and 0 < x < 30):
            return (255, 255, 255, 255)
    if (x == M and y in (0, 30)) or (y == M and x in (0, 30)):
        return (255, 255, 255, 255)  # uç kenarları
    return (0, 0, 0, 0)


def uret(yol):
    renk = b"".join(bytes(piksel(x, y)) for y in reversed(range(N)) for x in range(N))
    maske = b""
    for y in reversed(range(N)):
        bitler = 0
        for x in range(N):
            if piksel(x, y)[3] == 0:
                bitler |= 1 << (N - 1 - x)
        maske += struct.pack(">I", bitler)
    bih = struct.pack("<IiiHHIIiiII", 40, N, N * 2, 1, 32, 0, len(renk) + len(maske), 0, 0, 0, 0)
    veri = bih + renk + maske
    baslik = struct.pack("<HHH", 0, 2, 1) + struct.pack("<BBBBHHII", N, N, 0, 0, M, M, len(veri), 22)
    with open(yol, "wb") as f:
        f.write(baslik + veri)


if __name__ == "__main__":
    uret(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "imlec.cur"))
