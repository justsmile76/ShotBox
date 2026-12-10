import os
import tempfile

from PIL import Image

import ayarlar
from kaydet import kaydet, temiz_ad


def _ayar(d, bicim="png"):
    a = dict(ayarlar.VARSAYILAN)
    a.update(klasor=os.path.join(d, "alt"), bicim=bicim)
    return a


def test_varsayilan_numara():
    with tempfile.TemporaryDirectory() as d:
        r = Image.new("RGB", (10, 10), "red")
        adlar = [os.path.basename(kaydet(r, _ayar(d))) for _ in range(3)]
        assert adlar == ["Ekran-Alıntısı-1.png", "Ekran-Alıntısı-2.png", "Ekran-Alıntısı-3.png"]


def test_ozel_ad_ve_cakisma():
    with tempfile.TemporaryDirectory() as d:
        r = Image.new("RGB", (10, 10))
        a = os.path.basename(kaydet(r, _ayar(d), 'Fa:tu/ra?'))
        b = os.path.basename(kaydet(r, _ayar(d), "Fatura"))
        assert (a, b) == ("Fatura.png", "Fatura-2.png")


def test_bicimler():
    with tempfile.TemporaryDirectory() as d:
        r = Image.new("RGBA", (10, 10), (1, 2, 3, 255))
        for b in ayarlar.BICIMLER:
            yol = kaydet(r, _ayar(d, b))
            assert yol.endswith("." + b) and os.path.getsize(yol) > 0


def test_ayar_yukle_kaydet():
    with tempfile.TemporaryDirectory() as d:
        y = os.path.join(d, "a.json")
        a = ayarlar.yukle(y)
        a["bicim"] = "jpg"
        ayarlar.kaydet(a, y)
        assert ayarlar.yukle(y)["bicim"] == "jpg"


def test_temiz_ad():
    assert temiz_ad(' a<b>.. ') == "ab"


def test_dogrula():
    a = dict(ayarlar.VARSAYILAN)
    assert ayarlar.dogrula(a) is None
    assert ayarlar.dogrula({**a, "tus_ad": "enter"})  # tekrar eden tuş
    assert ayarlar.dogrula({**a, "klasor": " "})
    assert ayarlar.dogrula({**a, "tus_ad": "esc"})
