"""Eagle köprüsü tek kaynağını (`eagle_kopru.py`) dört uygulamaya kopyalar ya da kopyaların aynı olduğunu denetler.

    python kopru\\esitle.py            # kopyala (değişen kopyaları yazar)
    python kopru\\esitle.py --denetle  # yalnızca denetle; fark varsa çıkış kodu 1

Uygulama depoları eagle-office ile aynı klasörde (Masaüstü) varsayılır.
"""
from __future__ import annotations

import sys
from pathlib import Path

KAYNAK = Path(__file__).resolve().parent / "eagle_kopru.py"
MASAUSTU = Path(__file__).resolve().parents[2]
HEDEFLER = {
    "Sözcük": MASAUSTU / "sozcuk" / "sozcuk" / "eagle_kopru.py",
    "Tabcel": MASAUSTU / "tabcel" / "tabcel" / "ui" / "eagle_kopru.py",
    "EaglePDF": MASAUSTU / "EaglePDF" / "eaglepdf" / "ui" / "eagle_kopru.py",
    "EagleViewer": MASAUSTU / "EagleViewer" / "eagleviewer" / "ui" / "eagle_kopru.py",
}


def main(argv: list[str]) -> int:
    kaynak = KAYNAK.read_bytes()
    denetle = "--denetle" in argv
    fark = 0
    for ad, hedef in HEDEFLER.items():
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
    return 1 if fark else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
