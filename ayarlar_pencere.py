"""Ayarlar penceresi."""
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import ayarlar
import baslangic
from yakala import tus_adi

_TUSLAR = (
    ("tus_onay", "Onay tuşu (kaydet)"),
    ("tus_ad", "Ad verme tuşu"),
    ("tus_yeniden", "Yeniden seçme tuşu"),
)


def ac(ayar):
    """Pencereyi açar. Kaydedilirse ayar sözlüğünü günceller ve True döndürür."""
    kok = tk.Tk()
    kok.title("ShotBox - Ayarlar")
    kok.resizable(False, False)
    kok.attributes("-topmost", True)
    sonuc = {"kaydedildi": False}

    v = {k: tk.StringVar(value=str(ayar[k])) for k in
         ("klasor", "bicim", "jpg_kalite", "tus_yakala", "tus_onay", "tus_ad", "tus_yeniden")}
    bas = tk.BooleanVar(value=bool(ayar.get("baslangic")))
    bekleyen = {"anahtar": None}

    f = ttk.Frame(kok, padding=12)
    f.grid()

    ttk.Label(f, text="Kayıt klasörü").grid(row=0, column=0, sticky="w")
    ttk.Entry(f, textvariable=v["klasor"], width=38).grid(row=0, column=1, padx=4)

    def gozat():
        d = filedialog.askdirectory(parent=kok, initialdir=v["klasor"].get() or None)
        if d:
            v["klasor"].set(d)

    ttk.Button(f, text="Gözat", command=gozat).grid(row=0, column=2)

    ttk.Label(f, text="Resim biçimi").grid(row=1, column=0, sticky="w", pady=4)
    ttk.Combobox(f, textvariable=v["bicim"], values=ayarlar.BICIMLER,
                 state="readonly", width=8).grid(row=1, column=1, sticky="w", padx=4)

    ttk.Label(f, text="JPG kalitesi (1-100)").grid(row=2, column=0, sticky="w")
    ttk.Spinbox(f, from_=1, to=100, textvariable=v["jpg_kalite"], width=6).grid(
        row=2, column=1, sticky="w", padx=4)

    ttk.Label(f, text="Yakalama tuşu").grid(row=3, column=0, sticky="w", pady=4)
    ttk.Entry(f, textvariable=v["tus_yakala"], width=20, state="readonly").grid(
        row=3, column=1, sticky="w", padx=4)

    def yakala_tusu_oku():
        def oku():
            try:
                import keyboard
                tus = keyboard.read_hotkey(suppress=False)
                kok.after(0, lambda: (v["tus_yakala"].set(tus), btn_y.config(state="normal", text="Değiştir")))
            except Exception:
                kok.after(0, lambda: btn_y.config(state="normal", text="Değiştir"))
        btn_y.config(state="disabled", text="Tuşa bas…")
        threading.Thread(target=oku, daemon=True).start()

    btn_y = ttk.Button(f, text="Değiştir", command=yakala_tusu_oku)
    btn_y.grid(row=3, column=2)

    def tus_bekle(anahtar, dugme):
        bekleyen["anahtar"], bekleyen["dugme"] = anahtar, dugme
        dugme.config(text="Tuşa bas…")
        kok.focus_force()

    def tus_geldi(e):
        a = bekleyen["anahtar"]
        if not a:
            return
        if e.keysym == "Escape":
            bekleyen["dugme"].config(text="Değiştir")
        else:
            v[a].set(tus_adi(e.keysym))
            bekleyen["dugme"].config(text="Değiştir")
        bekleyen["anahtar"] = None

    kok.bind("<Key>", tus_geldi)

    for i, (k, etiket) in enumerate(_TUSLAR, start=4):
        ttk.Label(f, text=etiket).grid(row=i, column=0, sticky="w", pady=2)
        ttk.Entry(f, textvariable=v[k], width=20, state="readonly").grid(
            row=i, column=1, sticky="w", padx=4)
        d = ttk.Button(f, text="Değiştir")
        d.config(command=lambda k=k, d=d: tus_bekle(k, d))
        d.grid(row=i, column=2)

    ttk.Checkbutton(f, text="Windows ile başlat", variable=bas).grid(
        row=7, column=0, columnspan=3, sticky="w", pady=6)

    def kaydet():
        yeni = dict(ayar)
        for k, sv in v.items():
            yeni[k] = sv.get().strip()
        try:
            yeni["jpg_kalite"] = max(1, min(100, int(yeni["jpg_kalite"])))
        except ValueError:
            yeni["jpg_kalite"] = 90
        yeni["baslangic"] = bas.get()
        hata = ayarlar.dogrula(yeni)
        if hata:
            messagebox.showerror("Ayarlar", hata, parent=kok)
            return
        try:
            baslangic.ayarla(yeni["baslangic"])
        except OSError as ex:
            messagebox.showwarning("Ayarlar", f"Başlangıç ayarı yazılamadı: {ex}", parent=kok)
        ayarlar.kaydet(yeni)
        ayar.update(yeni)
        sonuc["kaydedildi"] = True
        kok.destroy()

    alt = ttk.Frame(f)
    alt.grid(row=8, column=0, columnspan=3, sticky="e")
    ttk.Button(alt, text="Kaydet", command=kaydet).pack(side="left", padx=4)
    ttk.Button(alt, text="İptal", command=kok.destroy).pack(side="left")

    kok.mainloop()
    return sonuc["kaydedildi"]
