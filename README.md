# ShotBox

Lightshot benzeri, hafif bir Windows ekran görüntüsü aracı.

## Kurulum
1. Depoyu indir (Code → Download ZIP) ve aç.
2. `dist\ShotBox.exe` dosyasını çalıştır. Python kurulu olması gerekmez.
3. `ShotBox.exe`, yanındaki `runtime` klasörüyle birlikte durmalıdır.

## Kullanım
| Tuş | İşlev |
|---|---|
| `PrintScreen` | Ekran görüntüsü al (seçim ekranını aç) |
| Mouse | Alan seç |
| `Enter` | Kaydet (`Ekran-Alıntısı-1`, `-2`, ...) |
| `S`, ad yaz, `Enter` | Verdiğin adla kaydet |
| `N` | Yeniden seç |
| `Esc` | Çık |

Tuşlar, kayıt klasörü, resim biçimi (png/jpg/bmp/webp/gif) ve "Windows ile başlat", gizli simgeler alanındaki ShotBox simgesinin sağ tık menüsünden **Ayarlar** penceresinde değiştirilir.

## Geliştirme
- Kaynaktan çalıştırma: `pip install -r requirements.txt` ve `python main.py` (`--simdi`: bir kez hemen yakala).
- Test: `python -m pytest test_kaydet.py`
- Paket üretme (Linux): `paket/paketle.sh` komutu `dist/` klasörünü yeniden oluşturur.
