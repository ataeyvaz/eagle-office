"""Eagle köprüsü (kopru/eagle_kopru.py): bulma, mesajlaşma (gerçek yerel kanal), kapalı uygulamayı başlatıp bekleme,
geçici dosyalar, dosya izleme, komut çubuğu, kopyaların tek kaynakla aynılığı.

Çalıştırma (PySide6 olan bir ortamla):  ..\\EagleViewer\\.venv\\Scripts\\python -m pytest tests\\test_kopru.py -q
"""
import os
import subprocess
import sys
import time
import uuid
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

PySide6 = pytest.importorskip("PySide6")
from PySide6.QtCore import QEventLoop, QTimer  # noqa: E402
from PySide6.QtGui import QAction  # noqa: E402
from PySide6.QtWidgets import QApplication, QMainWindow  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "kopru"))
import eagle_kopru as k  # noqa: E402
import esitle  # noqa: E402


@pytest.fixture(scope="session")
def app():
    return QApplication.instance() or QApplication([])


def bekle(kosul, sure=10.0):
    son = time.monotonic() + sure
    while time.monotonic() < son:
        QApplication.processEvents(QEventLoop.AllEvents, 50)
        if kosul():
            return True
        time.sleep(0.02)
    return False


def kanal():
    return f"EagleKopruTest-{uuid.uuid4().hex[:8]}"


def test_kopyalar_tek_kaynakla_ayni():
    assert esitle.main(["--denetle"]) == 0, "kopru\\esitle.py çalıştırın"


def test_bulma(monkeypatch, tmp_path):
    exe = tmp_path / "Tabcel.exe"
    exe.write_bytes(b"")
    monkeypatch.setenv("EAGLE_TABCEL", str(exe))
    assert k.uygulama_komutu(k.TABCEL) == [str(exe)] and k.kurulu_mu(k.TABCEL)
    monkeypatch.setenv("EAGLE_SOZCUK", '"C:\\a b\\python.exe" "C:\\c d\\main.py"')
    assert k.uygulama_komutu(k.SOZCUK) == ["C:\\a b\\python.exe", "C:\\c d\\main.py"]
    for d, e in (("EaglePDF", "EaglePDF.exe"), ("EagleViewer", "EagleViewer.exe")):
        (tmp_path / d).mkdir()
        (tmp_path / d / e).write_bytes(b"")
    monkeypatch.delenv("EAGLE_EAGLEVIEWER", raising=False)
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "EaglePDF" / "EaglePDF.exe"))
    assert k.uygulama_komutu(k.EAGLEVIEWER) == [str(tmp_path / "EagleViewer" / "EagleViewer.exe")]


def test_mesaj_dogrulama(tmp_path):
    f = tmp_path / "a.png"
    f.write_bytes(b"x")
    assert k.mesaj_dogrula({"komut": "ekle", "tur": "resim", "dosya": str(f)}) == {"komut": "ekle", "tur": "resim",
                                                                                     "dosya": str(f)}
    assert k.mesaj_dogrula({"komut": "sil", "dosya": str(f)}) is None
    assert k.mesaj_dogrula({"komut": "ekle", "dosya": "a.png"}) is None             # göreli
    assert k.mesaj_dogrula({"komut": "ac", "dosya": str(tmp_path / "yok.png")}) is None
    assert k.mesaj_dogrula(["ac"]) is None
    assert k.mesaj_dogrula({"komut": "durum"}) == {"komut": "durum"}


def test_kanal_adi_kullaniciya_ozel():
    ad = k.sunucu_adi(k.SOZCUK)
    assert ad.startswith("EagleKopru-Sozcuk-") and all(c.isascii() for c in ad)


def test_gidis_donus(app, tmp_path):
    gelen = []
    ad = kanal()
    s = k.KopruSunucu("Deneme", lambda m: (gelen.append(m), (True, "eklendi"))[1], kanal=ad)
    assert s.baslat()
    try:
        assert not k.KopruSunucu("Deneme", lambda m: (True, ""), kanal=ad).baslat()   # ikinci örnek dinlemez
        f = tmp_path / "r.png"
        f.write_bytes(b"png")
        sonuc = []
        k.istek_gonder("Deneme", {"komut": "ekle", "tur": "resim", "dosya": str(f)}, sonuc.append, kanal=ad)
        assert bekle(lambda: sonuc)
        assert sonuc[0] == {"tamam": True, "ileti": "eklendi"} and gelen[0]["dosya"] == str(f)
        sonuc.clear()
        k.istek_gonder("Deneme", {"komut": "ekle", "dosya": "göreli"}, sonuc.append, kanal=ad)
        assert bekle(lambda: sonuc) and sonuc[0]["tamam"] is False and "Geçersiz" in sonuc[0]["ileti"]
        sonuc.clear()
        k.istek_gonder("Deneme", {"komut": "durum"}, sonuc.append, kanal=ad)
        assert bekle(lambda: sonuc) and sonuc[0] == {"tamam": True, "ileti": "Deneme"}
    finally:
        s.durdur()


def test_isleyici_hatasi_kanali_dusurmez(app, tmp_path):
    ad = kanal()
    s = k.KopruSunucu("Deneme", lambda m: 1 / 0, kanal=ad)
    assert s.baslat()
    try:
        f = tmp_path / "r.png"
        f.write_bytes(b"png")
        sonuc = []
        k.istek_gonder("Deneme", {"komut": "ac", "dosya": str(f)}, sonuc.append, kanal=ad)
        assert bekle(lambda: sonuc) and not sonuc[0]["tamam"] and "ZeroDivisionError" in sonuc[0]["ileti"]
    finally:
        s.durdur()


def test_acik_degilse_baslatmadan(app):
    sonuc = []
    k.istek_gonder("Deneme", {"komut": "durum"}, sonuc.append, baslatsin=False, kanal=kanal())
    assert bekle(lambda: sonuc) and sonuc[0] == {"tamam": False, "ileti": "Deneme açık değil."}


def test_kurulu_degilse(app, monkeypatch):
    monkeypatch.setattr(k, "uygulama_komutu", lambda ad: None)
    sonuc = []
    k.istek_gonder(k.TABCEL, {"komut": "durum"}, sonuc.append, kanal=kanal())
    assert bekle(lambda: sonuc) and "bulunamadı" in sonuc[0]["ileti"]


SAHTE_UYGULAMA = r'''
import os, sys
sys.path.insert(0, sys.argv[1])
from PySide6.QtCore import QTimer
from PySide6.QtCore import QCoreApplication
import eagle_kopru as k
app = QCoreApplication([])
def isle(m):
    open(os.environ["ISARET"], "w", encoding="utf-8").write(m["dosya"])
    QTimer.singleShot(300, app.quit)
    return True, "tamam"
s = k.KopruSunucu("Sahte", isle, kanal=os.environ["KANAL"])
QTimer.singleShot(1500, s.baslat)          # yavaş açılan uygulama
QTimer.singleShot(30000, app.quit)
app.exec()
'''


def test_kapali_uygulamayi_baslatip_bekler(app, tmp_path, monkeypatch):
    betik = tmp_path / "sahte.py"
    betik.write_text(SAHTE_UYGULAMA, encoding="utf-8")
    ad = kanal()
    monkeypatch.setenv("EAGLE_TABCEL", f'"{sys.executable}" "{betik}" "{KOK / "kopru"}"')
    monkeypatch.setenv("KANAL", ad)
    monkeypatch.setenv("ISARET", str(tmp_path / "isaret.txt"))
    f = tmp_path / "icerik.png"
    f.write_bytes(b"png")
    sonuc = []
    k.istek_gonder(k.TABCEL, {"komut": "ekle", "tur": "resim", "dosya": str(f)}, sonuc.append, kanal=ad)
    assert bekle(lambda: sonuc, 40)
    assert sonuc[0] == {"tamam": True, "ileti": "tamam"}
    assert (tmp_path / "isaret.txt").read_text(encoding="utf-8") == str(f)


def test_gecici_dosyalar(tmp_path, monkeypatch):
    monkeypatch.setattr(k, "gecici_kok", lambda: tmp_path / "EagleKopru")
    a = k.gecici_dosya('Kroki: "1"/2.png')
    b = k.gecici_dosya("Kroki.png")
    assert a.parent != b.parent and a.parent.is_dir() and a.name == "Kroki_ _1__2.png"
    assert k.kopru_dosyasi_mi(a) and not k.kopru_dosyasi_mi(tmp_path / "x.png")
    eski = a.parent
    os.utime(eski, (time.time() - 3 * 86400,) * 2)
    assert k.eski_gecicileri_temizle() == 1 and not eski.exists() and b.parent.exists()


def test_dosya_izleyici(app, tmp_path):
    f = tmp_path / "a.png"
    f.write_bytes(b"1")
    iz = k.DosyaIzleyici(f, aralik_ms=50)
    olaylar = []
    iz.degisti.connect(olaylar.append)
    assert not bekle(lambda: olaylar, 0.4)            # değişmeden haber yok
    time.sleep(0.05)
    f.write_bytes(b"22")
    assert bekle(lambda: olaylar, 3) and olaylar == [str(f)]
    tmp = tmp_path / "a.tmp"
    tmp.write_bytes(b"333")
    os.replace(tmp, f)                                # geçici dosya → yerine koy
    assert bekle(lambda: len(olaylar) == 2, 3)
    iz.durdur()


def test_arama_turkce():
    assert k.eslesir("pdf", "Dosya › PDF Olarak Dışa Aktar…")
    assert k.eslesir("dışa pdf", "PDF Olarak Dışa Aktar")
    assert k.eslesir("İŞLEM", "işlemler") and k.eslesir("ırmak", "IRMAK")
    assert not k.eslesir("kaydet", "Aç")


def test_komut_cubugu(app):
    p = QMainWindow()
    m = p.menuBar().addMenu("&Dosya")
    calisan = []
    a = m.addAction("PDF Olarak Dışa &Aktar…", lambda: calisan.append("pdf"))
    m.addAction("Kaydet", lambda: calisan.append("kaydet"))
    kapali = m.addAction("Yazdır")
    kapali.setEnabled(False)
    eylem = k.komut_cubugu_kisayolu(p, lambda: [("Tabcel'e Gönder", lambda: calisan.append("tabcel"))])
    assert eylem.shortcut().toString() == "Ctrl+Shift+P"
    d = k.komut_cubugu_ac(p, [("Tabcel'e Gönder", lambda: calisan.append("tabcel"))])
    metinler = [d.liste.item(i).text() for i in range(d.liste.count())]
    assert "Eagle Office › Tabcel'e Gönder" in metinler and "Dosya › Kaydet" in metinler
    assert not any("Yazdır" in t for t in metinler)                       # devre dışı komut listelenmez
    d.kutu.setText("dışa")
    assert d.liste.count() == 1 and "PDF Olarak Dışa Aktar" in d.liste.item(0).text()
    d.calistir()
    assert bekle(lambda: calisan == ["pdf"], 2)
    d2 = k.komut_cubugu_ac(p, [("Tabcel'e Gönder", lambda: calisan.append("tabcel"))])
    d2.kutu.setText("tabcel")
    d2.calistir()
    assert bekle(lambda: calisan == ["pdf", "tabcel"], 2)
    assert a.text()
