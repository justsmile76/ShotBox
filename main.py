"""ShotBox: gizli simge (tray) + genel kısayol.
Kullanım: python main.py [--tray | --simdi]   (--simdi: bir kez hemen yakala)"""
import os
import queue
import sys

import ayarlar
from yakala import yakala

komutlar = queue.Queue()


def _dpi():
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass


def _simge():
    from PIL import Image, ImageDraw
    r = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(r)
    d.rounded_rectangle((4, 4, 60, 60), 8, fill=(0, 120, 215, 255))
    d.rectangle((18, 18, 46, 46), outline=(255, 255, 255, 255), width=4)
    return r


def _klasoru_ac(ayar):
    os.makedirs(ayar["klasor"], exist_ok=True)
    os.startfile(ayar["klasor"])


def _kisayol(ayar, onceki=None):
    import keyboard
    if onceki:
        try:
            keyboard.remove_hotkey(onceki)
        except (KeyError, ValueError):
            pass
    keyboard.add_hotkey(ayar["tus_yakala"], lambda: komutlar.put("yakala"))
    return ayar["tus_yakala"]


def main():
    _dpi()
    ayar = ayarlar.yukle()
    if "--simdi" in sys.argv:
        print(yakala(ayar) or "İptal edildi")
        return

    import pystray
    menu = pystray.Menu(
        pystray.MenuItem("Yakala", lambda: komutlar.put("yakala"), default=True),
        pystray.MenuItem("Ayarlar", lambda: komutlar.put("ayarlar")),
        pystray.MenuItem("Kayıt klasörünü aç", lambda: komutlar.put("klasor")),
        pystray.MenuItem("Çıkış", lambda: komutlar.put("cikis")),
    )
    simge = pystray.Icon("ShotBox", _simge(), "ShotBox", menu)
    simge.run_detached()
    kayitli = _kisayol(ayar)

    while True:  # tkinter pencereleri yalnızca bu (ana) iş parçacığında açılır
        komut = komutlar.get()
        if komut == "cikis":
            break
        if komut == "yakala":
            yakala(ayar)
        elif komut == "ayarlar":
            import ayarlar_pencere
            if ayarlar_pencere.ac(ayar):
                kayitli = _kisayol(ayar, kayitli)
        elif komut == "klasor":
            _klasoru_ac(ayar)
    simge.stop()


if __name__ == "__main__":
    try:
        main()
    except Exception:  # pythonw'de konsol yok: hatayı dosyaya yaz
        import traceback
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hata.log"), "a", encoding="utf-8") as f:
            traceback.print_exc(file=f)
        raise
