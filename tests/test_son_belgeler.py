"""Son kullanılan belgeler (kopru/son_belgeler.py): sıra, yineleme, sınır, sabitleme, menü ve pencere.

Çalıştırma:  ..\\EagleViewer\\.venv\\Scripts\\python -m pytest tests\\test_son_belgeler.py -q
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QMenu  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kopru"))
import son_belgeler as sb  # noqa: E402


@pytest.fixture
def app():
    return QApplication.instance() or QApplication([])


def _dosyalar(tmp_path, n):
    yollar = []
    for i in range(n):
        p = tmp_path / f"belge{i}.docx"
        p.write_text("x", encoding="utf-8")
        yollar.append(str(p))
    return yollar


def test_sira_yineleme_sinir(tmp_path):
    son = sb.SonBelgeler(sb.JsonDeposu(tmp_path / "veri"), sinir=5)
    a, b, c = _dosyalar(tmp_path, 3)
    for y in (a, b, a.upper(), c):                       # büyük/küçük harf farkı aynı dosya (Windows)
        son.ekle(y)
    assert [os.path.basename(y).lower() for y in son.liste()] == ["belge2.docx", "belge0.docx", "belge1.docx"]
    for i in range(10):
        son.ekle(str(tmp_path / f"x{i}.txt"))
    assert len(son.liste()) == 5


def test_sabitlenen_ustte_kalir_ve_dusmez(tmp_path):
    son = sb.SonBelgeler(sb.JsonDeposu(tmp_path / "veri"), sinir=3)
    a, b = _dosyalar(tmp_path, 2)
    son.ekle(a)
    son.ekle(b)
    son.sabitle(a)
    assert son.liste()[0] == a and son.sabit_mi(a)
    for i in range(6):
        son.ekle(str(tmp_path / f"x{i}.txt"))
    assert son.liste()[0] == a and len(son.liste()) == 4  # 1 sabit + 3
    son.temizle()
    assert son.liste() == [a]
    son.sabitle(a, False)
    assert son.liste() == [a] and not son.sabit_mi(a)
    son.sil(a)
    assert son.liste() == []


def test_bozuk_ve_ayar_deposu(tmp_path, app):
    from PySide6.QtCore import QSettings
    (tmp_path / "son_dosyalar.json").write_text("{bozuk", encoding="utf-8")
    assert sb.SonBelgeler(sb.JsonDeposu(tmp_path)).liste() == []
    ayar = QSettings(str(tmp_path / "a.ini"), QSettings.IniFormat)
    ayar.setValue("son_dosyalar", str(tmp_path / "tek.pdf"))     # eski tek değer
    son = sb.SonBelgeler(sb.AyarDeposu(ayar))
    assert son.liste() == [str(tmp_path / "tek.pdf")]


def test_menu_ve_pencere(tmp_path, app):
    son = sb.SonBelgeler(sb.JsonDeposu(tmp_path / "veri"))
    a, b = _dosyalar(tmp_path, 2)
    yok = str(tmp_path / "silinmis.docx")
    for y in (yok, a, b):
        son.ekle(y)
    son.sabitle(b)
    acilan = []
    menu = sb.menu_kur(QMenu(), son, acilan.append)
    assert menu.actions() == []                          # önceden doldurulmaz
    menu.aboutToShow.emit()
    metinler = [x.text() for x in menu.actions() if not x.isSeparator()]
    assert metinler[0].startswith("&1  ★ belge1.docx\t")
    assert metinler[1].startswith("&2  belge0.docx\t")
    assert "(bulunamadı)" in metinler[2]
    assert metinler[-2:] == ["Tümünü Göster ve Düzenle…", "Listeyi Temizle (sabitlenenler kalır)"]
    menu.actions()[2].trigger()                          # &2 belge0
    assert acilan == [a]

    d = sb.SonBelgelerPenceresi(son, acilan.append)
    assert d.agac.topLevelItemCount() == 3
    assert d.agac.topLevelItem(0).text(0) == "★ belge1.docx"
    assert d.agac.topLevelItem(2).text(2) == "bulunamadı"
    d.arama.setText("belge0")
    assert d.agac.topLevelItemCount() == 1 and d.secili() == a
    assert d.d_sabit.text() == "Sabitle"
    d.sabit_degistir()
    assert son.sabit_mi(a) and d.d_sabit.text() == "Sabitlemeyi Kaldır"
    d.arama.clear()
    d.agac.setCurrentItem(d.agac.topLevelItem(2))
    d.kaldir()
    assert yok not in son.liste()
    d.ac()
    assert acilan[-1] == d.secili() or acilan[-1] in son.liste()
