"""Ortak tek kaynakları uygulamalara kopyalar ya da kopyaların aynı olduğunu denetler:
`eagle_kopru.py` (Eagle köprüsü, dört uygulama), `harf_kurallari.py` (büyük/küçük harf düzeni; Sözcük, Tabcel,
EaglePDF), `baski_onizleme.py` (Türkçe baskı önizleme; Tabcel, EaglePDF) `sayfa_duzeni_cubugu.py` (önizlemedeki
Sayfa Yapısı çubuğu; Sözcük, Tabcel, EaglePDF) ve `son_belgeler.py` (son kullanılan belgeler; dört uygulama).

    python kopru\\esitle.py            # kopyala (değişen kopyaları yazar)
    python kopru\\esitle.py --denetle  # yalnızca denetle; fark varsa çıkış kodu 1

Uygulama depoları eagle-office ile aynı klasörde (Masaüstü) varsayılır.
"""
from __future__ import annotations

import sys
from pathlib import Path

KOPRU = Path(__file__).resolve().parent
KAYNAK = KOPRU / "eagle_kopru.py"
MASAUSTU = Path(__file__).resolve().parents[2]
HEDEFLER = {
    "Sözcük": MASAUSTU / "sozcuk" / "sozcuk" / "eagle_kopru.py",
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "ui" / "eagle_kopru.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "ui" / "eagle_kopru.py",
    "EagleViewer": MASAUSTU / "EagleViewer" / "eagleviewer" / "ui" / "eagle_kopru.py",
}
HARF_KAYNAK = KOPRU / "harf_kurallari.py"
HARF_HEDEFLER = {
    "Sözcük": MASAUSTU / "sozcuk" / "sozcuk" / "harf_kurallari.py",
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "harf_kurallari.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "core" / "harf_kurallari.py",
}
ONIZLEME_KAYNAK = KOPRU / "baski_onizleme.py"
ONIZLEME_HEDEFLER = {
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "ui" / "baski_onizleme.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "ui" / "baski_onizleme.py",
}
DUZEN_KAYNAK = KOPRU / "sayfa_duzeni_cubugu.py"
DUZEN_HEDEFLER = {
    "Sözcük": MASAUSTU / "sozcuk" / "sozcuk" / "sayfa_duzeni_cubugu.py",
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "ui" / "sayfa_duzeni_cubugu.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "ui" / "sayfa_duzeni_cubugu.py",
}
SON_KAYNAK = KOPRU / "son_belgeler.py"
SON_HEDEFLER = {
    "Sözcük": MASAUSTU / "sozcuk" / "sozcuk" / "son_belgeler.py",
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "ui" / "son_belgeler.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "ui" / "son_belgeler.py",
    "EagleViewer": MASAUSTU / "EagleViewer" / "eagleviewer" / "ui" / "son_belgeler.py",
}
TUMU = [(KAYNAK, HEDEFLER), (HARF_KAYNAK, HARF_HEDEFLER), (ONIZLEME_KAYNAK, ONIZLEME_HEDEFLER),
        (DUZEN_KAYNAK, DUZEN_HEDEFLER), (SON_KAYNAK, SON_HEDEFLER)]


def main(argv: list[str]) -> int:
    denetle = "--denetle" in argv
    fark = 0
    for kaynak_yolu, hedefler in TUMU:
        print(f"-- {kaynak_yolu.name}")
        fark += _esitle(kaynak_yolu.read_bytes(), hedefler, denetle)
    return 1 if fark else 0


def _esitle(kaynak: bytes, hedefler: dict, denetle: bool) -> int:
    fark = 0
    for ad, hedef in hedefler.items():
        if not hedef.parent.is_dir():
            print(f"{ad}: klasör yok ({hedef.parent}) — atlandı")
            continue
        ayni = hedef.is_file() and hedef.read_bytes() == kaynak
        if ayni:
            print(f"{ad}: aynı")
        elif denetle:
            print(f"{ad}: FARKLI ({hedef})")
            fark += 1
        else:
            hedef.write_bytes(kaynak)
            print(f"{ad}: yazıldı")
    return fark


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
