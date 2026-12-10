# ShotBox - Proje Durumu

## Mevcut aşama
- Aşama 4: dist/ShotBox.exe paketi üretildi (Windows'ta deneme bekliyor).

## Tamamlananlar
- Kaydetme mantığı: Ekran-Alıntısı-N, özel ad, çakışma, biçimler (png/jpg/bmp/webp/gif), ayarlar.json (testli).
- Seçim katmanı (yakala.py): mouse seçimi, onay/ad/yeniden/Esc tuşları ayarlardan okunur.
- Düzeltme: mouse seçim alanında kayboluyordu; seçim ekranında kendi imlecimiz imlec.cur (ince siyah artı + beyaz kenar, paket/imlec_uret.py); yüklenemezse normal ok (Windows testi bekliyor).
- ayarlar_pencere.py: klasör, biçim, JPG kalitesi, tuşlar, başlangıç; ayarlar.dogrula (testli).
- paket/paketle.sh: Linux'ta dist/ShotBox.exe (mingw başlatıcı) + dist/runtime (gömülü Python 3.12, tkinter, Pillow, pystray, keyboard).
- main.py: pystray menüsü (Yakala/Ayarlar/Klasörü aç/Çıkış), kısayol yeniden kaydı, baslangic.py (HKCU Run).

## Son doğrulama
- pytest 6 geçti; ShotBox.exe PE32+ GUI doğrulandı; app dosyaları Python 3.12 ile derlendi. Windows'ta çalıştırılmadı.

## Bilinen sorunlar
- tkinter/pystray/keyboard/winreg bu ortamda çalıştırılamadı; Windows'ta manuel doğrulama bekliyor.
- Çoklu monitör yok. ShotBox.exe tek başına taşınamaz, runtime klasörü yanında olmalı. Hatalar runtime/app/hata.log'a yazılır.

## Sonraki onaylı aşama
- Henüz onaylanmadı (öneri: Windows'ta exe testi).

## Son güncelleme
- 2026-12-10: Seçim ekranına kullanıcının seçtiği artı imleci eklendi.
