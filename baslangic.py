"""Windows ile başlat (HKCU Run kaydı)."""
import os
import sys

_ANAHTAR = r"Software\Microsoft\Windows\CurrentVersion\Run"
_AD = "ShotBox"


def _komut():
    exe = os.environ.get("SHOTBOX_EXE")  # ShotBox.exe başlatıcısı ayarlar
    if exe:
        return f'"{exe}" --tray'
    if getattr(sys, "frozen", False):
        return f'"{sys.executable}" --tray'
    py = sys.executable.replace("python.exe", "pythonw.exe")
    return f'"{py}" "{os.path.abspath(sys.argv[0])}" --tray'


def ayarla(acik):
    try:
        import winreg
    except ImportError:
        return False  # Windows değil
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _ANAHTAR, 0, winreg.KEY_SET_VALUE) as k:
        if acik:
            winreg.SetValueEx(k, _AD, 0, winreg.REG_SZ, _komut())
        else:
            try:
                winreg.DeleteValue(k, _AD)
            except FileNotFoundError:
                pass
    return True
