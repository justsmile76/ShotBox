"""Görüntüyü ayarlardaki klasöre ve biçimde kaydeder."""
import os
import re

VARSAYILAN_AD = "Ekran-Alıntısı"
_YASAK = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def temiz_ad(ad):
    ad = _YASAK.sub("", ad or "").strip().strip(".")
    return ad


def _sonraki_sayi(klasor):
    kalip = re.compile(rf"^{re.escape(VARSAYILAN_AD)}-(\d+)\.\w+$")
    en_buyuk = 0
    for d in os.listdir(klasor):
        m = kalip.match(d)
        if m:
            en_buyuk = max(en_buyuk, int(m.group(1)))
    return en_buyuk + 1


def _benzersiz(klasor, ad, uzanti):
    yol = os.path.join(klasor, f"{ad}.{uzanti}")
    n = 2
    while os.path.exists(yol):
        yol = os.path.join(klasor, f"{ad}-{n}.{uzanti}")
        n += 1
    return yol


def kaydet(resim, ayar, ad=None):
    """Resmi kaydeder, yazılan dosya yolunu döndürür. ad boşsa Ekran-Alıntısı-N."""
    klasor = ayar["klasor"]
    os.makedirs(klasor, exist_ok=True)
    uzanti = ayar["bicim"]
    ad = temiz_ad(ad)
    if ad:
        yol = _benzersiz(klasor, ad, uzanti)
    else:
        yol = os.path.join(klasor, f"{VARSAYILAN_AD}-{_sonraki_sayi(klasor)}.{uzanti}")
    secenek = {}
    if uzanti == "jpg":
        resim = resim.convert("RGB")
        secenek = {"quality": int(ayar.get("jpg_kalite", 90))}
    elif uzanti == "bmp":
        resim = resim.convert("RGB")
    elif uzanti == "gif":
        resim = resim.convert("P", palette=1)
    resim.save(yol, **secenek)
    return yol
