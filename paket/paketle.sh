#!/bin/sh
# Linux'ta Windows paketi uretir: dist/ShotBox.exe + dist/runtime (gomulu Python 3.12).
# Gerekli: x86_64-w64-mingw32-gcc, msiextract, curl, pip, python3 (Pillow).
set -e
V=3.12.8
KOK=$(cd "$(dirname "$0")/.." && pwd)
IS=${IS:-$KOK/paket/.indir}
DIST=$KOK/dist
RT=$DIST/runtime
mkdir -p "$IS"
cd "$IS"
[ -f embed.zip ] || curl -sfL -o embed.zip https://www.python.org/ftp/python/$V/python-$V-embed-amd64.zip
[ -f tcltk.msi ] || curl -sfL -o tcltk.msi https://www.python.org/ftp/python/$V/amd64/tcltk.msi
rm -rf tk && mkdir tk && (cd tk && msiextract ../tcltk.msi >/dev/null)
rm -rf whl && pip download -q --only-binary=:all: --platform win_amd64 --python-version 3.12 \
    --implementation cp --no-deps -d whl pillow pystray keyboard six

rm -rf "$DIST" && mkdir -p "$RT/Lib/site-packages" "$RT/app"
python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" embed.zip "$RT"
cp tk/DLLs/* "$RT/"
cp -r tk/Lib/tkinter "$RT/Lib/"
mkdir -p "$RT/tcl" && cp -r tk/tcl/tcl8 tk/tcl/tcl8.6 tk/tcl/tk8.6 "$RT/tcl/"
for w in whl/*.whl; do python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$w" "$RT/Lib/site-packages"; done
printf 'python312.zip\r\n.\r\nLib\r\nLib\\site-packages\r\napp\r\n' > "$RT/python312._pth"
cp "$KOK"/main.py "$KOK"/yakala.py "$KOK"/kaydet.py "$KOK"/ayarlar.py "$KOK"/ayarlar_pencere.py "$KOK"/baslangic.py "$KOK"/imlec.cur "$RT/app/"

# Simge + baslatici
python3 -c "
from PIL import Image, ImageDraw
r = Image.new('RGBA', (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
d.rounded_rectangle((16, 16, 240, 240), 32, fill=(0, 120, 215, 255))
d.rectangle((72, 72, 184, 184), outline=(255, 255, 255, 255), width=16)
r.save('$IS/shotbox.ico', sizes=[(16,16),(32,32),(48,48),(256,256)])"
echo '1 ICON "shotbox.ico"' > simge.rc
x86_64-w64-mingw32-windres simge.rc -O coff -o simge.o
x86_64-w64-mingw32-gcc -O2 -municode -mwindows -o "$DIST/ShotBox.exe" "$KOK/paket/baslatici.c" simge.o
x86_64-w64-mingw32-strip "$DIST/ShotBox.exe"
echo "Tamam: $DIST/ShotBox.exe"
