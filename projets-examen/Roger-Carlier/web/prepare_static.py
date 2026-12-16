"""
Fabrique static/cuves.jpg pour le volet OSINT :
  - métadonnées EXIF (TP1 mission 2) : coordonnées GPS de la brasserie + auteur ;
  - fichier caché (TP1 mission 3, stégano) : une archive ZIP concaténée après
    le JPEG, trouvable avec `file` / `binwalk` puis extractible avec `unzip`.
"""
import os
import io
import zipfile
from PIL import Image, ImageDraw
import piexif

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(HERE, "static")
OUT = os.path.join(STATIC, "cuves.jpg")

# Brasserie « Le Houblon Fugitif » (fictive) — Louvain-la-Neuve
LAT = 50.6686
LON = 4.6118


def deg_to_dms_rational(dd):
    d = int(dd)
    m = int((dd - d) * 60)
    s = round((dd - d - m / 60) * 3600, 4)
    return ((d, 1), (m, 1), (int(s * 100), 100))


def main():
    os.makedirs(STATIC, exist_ok=True)

    # 1) une image lisible (pas de vraie photo de personne)
    img = Image.new("RGB", (640, 400), (244, 232, 200))
    d = ImageDraw.Draw(img)
    d.rectangle([20, 20, 620, 380], outline=(184, 134, 11), width=4)
    d.text((40, 40), "Le Houblon Fugitif", fill=(138, 90, 0))
    d.text((40, 80), "La salle des cuves", fill=(60, 40, 10))
    d.text((40, 120), "(image de labo, aucune personne reelle)", fill=(120, 90, 40))

    # 2) EXIF : auteur + GPS
    zeroth = {
        piexif.ImageIFD.Make: b"Brewer Phone X",
        piexif.ImageIFD.Software: b"BrewCam 2.1",
        piexif.ImageIFD.Artist: b"t.vranckx",
        piexif.ImageIFD.ImageDescription: b"Cuves - Le Houblon Fugitif - ne pas diffuser",
    }
    gps = {
        piexif.GPSIFD.GPSLatitudeRef: b"N",
        piexif.GPSIFD.GPSLatitude: deg_to_dms_rational(LAT),
        piexif.GPSIFD.GPSLongitudeRef: b"E",
        piexif.GPSIFD.GPSLongitude: deg_to_dms_rational(LON),
    }
    exif_bytes = piexif.dump({"0th": zeroth, "GPS": gps, "Exif": {}, "1st": {}, "thumbnail": None})
    img.save(OUT, "jpeg", exif=exif_bytes, quality=85)

    # 3) stégano : on concatène une archive ZIP après le JPEG
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("note-interne.txt",
                   "NOTE INTERNE — Le Houblon Fugitif\n"
                   "Flag stego : HOUBLON{zip_cache_dans_le_jpeg}\n"
                   "Les commandes et les tarifs sont gérés par Thomas Vranckx "
                   "(t.vranckx@houblon-fugitif.be).\n"
                   "Son accès à l'espace pro est encore actif.\n")
    with open(OUT, "ab") as f:
        f.write(buf.getvalue())

    print("cuves.jpg créé (EXIF GPS + zip caché) :", OUT)


if __name__ == "__main__":
    main()
