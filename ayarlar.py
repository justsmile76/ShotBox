"""Kalıcı ayarlar (ayarlar.json)."""
import json
import os
import sys

BICIMLER = ("png", "jpg", "bmp", "webp", "gif")

VARSAYILAN = {
    "klasor": os.path.join(os.path.expanduser("~"), "Pictures", "Ekran-Alintilari"),
    "bicim": "png",
    "jpg_kalite": 90,
    "tus_yakala": "print screen",
    "tus_onay": "enter",
    "tus_ad": "s",
    "tus_yeniden": "n",
    "baslangic": False,
}


def _dosya():
    kok = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
    return os.path.join(kok, "ayarlar.json")


def yukle(yol=None):
    yol = yol or _dosya()
    ayar = dict(VARSAYILAN)
    try:
        with open(yol, encoding="utf-8") as f:
            ayar.update(json.load(f))
    except (OSError, ValueError):
        pass
    if ayar["bicim"] not in BICIMLER:
        ayar["bicim"] = "png"
    return ayar


def kaydet(ayar, yol=None):
    with open(yol or _dosya(), "w", encoding="utf-8") as f:
        json.dump(ayar, f, ensure_ascii=False, indent=2)


def dogrula(ayar):
    """Hata metni döndürür, sorun yoksa None."""
    if not str(ayar.get("klasor", "")).strip():
        return "Kayıt klasörü boş olamaz."
    if ayar.get("bicim") not in BICIMLER:
        return "Geçersiz resim biçimi."
    if not str(ayar.get("tus_yakala", "")).strip():
        return "Yakalama tuşu boş olamaz."
    tuslar = [ayar.get(k, "").strip().lower() for k in ("tus_onay", "tus_ad", "tus_yeniden")]
    if not all(tuslar):
        return "Onay, ad ve yeniden seç tuşları boş olamaz."
    if len(set(tuslar)) != 3:
        return "Onay, ad ve yeniden seç tuşları farklı olmalı."
    if "esc" in tuslar or "escape" in tuslar:
        return "Esc tuşu çıkış için ayrılmıştır."
    return None
