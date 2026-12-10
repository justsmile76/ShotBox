"""Tam ekran seçim katmanı: mouse ile alan seç, Enter kaydet, S ad ver, N yeniden, Esc çık."""
import tkinter as tk

from PIL import Image, ImageEnhance, ImageGrab, ImageTk

from kaydet import kaydet


_ESDEGER = {"return": "enter", "kp_enter": "enter"}


def tus_adi(keysym):
    """Tk keysym -> ayarlarda saklanan ad (Return -> enter)."""
    k = keysym.lower()
    return _ESDEGER.get(k, k)


class Katman:
    def __init__(self, ayar):
        self.ayar = ayar
        self.kok = tk.Tk()
        self.kok.withdraw()
        self.kok.overrideredirect(True)
        self.kok.attributes("-topmost", True)
        self.tuval = tk.Canvas(self.kok, highlightthickness=0, cursor="crosshair")
        self.tuval.pack(fill="both", expand=True)
        self.ad_kutusu = None
        self.sonuc = None
        self.ekran = self.koyu = None
        self.baslangic = self.secim = None
        self.fare = None  # artı çizgileri için son mouse konumu

        self.tuval.bind("<Motion>", self.hareket)
        self.tuval.bind("<ButtonPress-1>", self.bas)
        self.tuval.bind("<B1-Motion>", self.surukle)
        self.tuval.bind("<ButtonRelease-1>", self.birak)
        self.kok.bind("<Key>", self.tus)
        self.yeniden_al()

    # --- ekran ---
    def yeniden_al(self):
        self.kok.withdraw()
        self.kok.update()
        self.ekran = ImageGrab.grab()
        self.koyu = ImageEnhance.Brightness(self.ekran).enhance(0.5)
        g, y = self.ekran.size
        self.kok.geometry(f"{g}x{y}+0+0")
        self.koyu_tk = ImageTk.PhotoImage(self.koyu)
        self.secim = self.baslangic = None
        self.ad_kapat()
        self.ciz()
        self.kok.deiconify()
        self.kok.focus_force()
        self.tuval.focus_set()

    def ciz(self):
        self.tuval.delete("all")
        self.tuval.create_image(0, 0, anchor="nw", image=self.koyu_tk)
        if self.secim:
            x1, y1, x2, y2 = self.secim
            self.parlak_tk = ImageTk.PhotoImage(self.ekran.crop(self.secim))
            self.tuval.create_image(x1, y1, anchor="nw", image=self.parlak_tk)
            self.tuval.create_rectangle(x1, y1, x2, y2, outline="#00aaff", width=2)
        self.arti_ciz()

    def arti_ciz(self):
        """Windows'un ters renkli imleci bazı zeminlerde kaybolur; her zeminde görünen
        siyah + beyaz kesikli artı çizgileri mouse'u izler."""
        self.tuval.delete("arti")
        if not self.fare:
            return
        x, y = self.fare
        g, yuk = self.ekran.size
        for renk, kesik in (("black", ()), ("white", (4, 4))):
            self.tuval.create_line(0, y, g, y, fill=renk, dash=kesik, tags="arti")
            self.tuval.create_line(x, 0, x, yuk, fill=renk, dash=kesik, tags="arti")

    # --- mouse ---
    def hareket(self, e):
        self.fare = (e.x, e.y)
        self.arti_ciz()

    def bas(self, e):
        self.ad_kapat()
        self.baslangic = (e.x, e.y)
        self.secim = None
        self.ciz()

    def surukle(self, e):
        self.fare = (e.x, e.y)
        if self.baslangic:
            x0, y0 = self.baslangic
            self.secim = (min(x0, e.x), min(y0, e.y), max(x0, e.x), max(y0, e.y))
            self.ciz()

    def birak(self, e):
        if self.secim and (self.secim[2] - self.secim[0] < 3 or self.secim[3] - self.secim[1] < 3):
            self.secim = None
            self.ciz()

    # --- klavye ---
    def tus(self, e):
        if e.keysym == "Escape":
            self.kapat()
        elif self.ad_kutusu is not None:
            return  # ad yazılırken diğer kısayollar çalışmaz (Enter kutuda işlenir)
        elif tus_adi(e.keysym) == self.ayar["tus_yeniden"].lower():
            self.yeniden_al()
        elif tus_adi(e.keysym) == self.ayar["tus_ad"].lower() and self.secim:
            self.ad_ac()
        elif tus_adi(e.keysym) == self.ayar["tus_onay"].lower() and self.secim:
            self.onayla(None)

    def ad_ac(self):
        x1, y1, x2, y2 = self.secim
        self.ad_degeri = tk.StringVar()
        self.ad_kutusu = tk.Entry(self.tuval, textvariable=self.ad_degeri, width=30, font=("Segoe UI", 11))
        self.ad_kutusu.place(x=x1, y=min(y2 + 8, self.ekran.size[1] - 34))
        self.ad_kutusu.bind("<Return>", lambda _e: self.onayla(self.ad_degeri.get()))
        self.ad_kutusu.bind("<KP_Enter>", lambda _e: self.onayla(self.ad_degeri.get()))
        self.ad_kutusu.bind("<Escape>", lambda _e: self.kapat())
        self.ad_kutusu.focus_set()

    def ad_kapat(self):
        if self.ad_kutusu is not None:
            self.ad_kutusu.destroy()
            self.ad_kutusu = None

    def onayla(self, ad):
        self.sonuc = kaydet(self.ekran.crop(self.secim), self.ayar, ad)
        self.kapat()

    def kapat(self):
        self.kok.destroy()


def yakala(ayar):
    """Katmanı açar; kaydedilen dosya yolunu (iptalde None) döndürür."""
    k = Katman(ayar)
    k.kok.mainloop()
    return k.sonuc
