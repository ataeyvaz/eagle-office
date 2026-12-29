# Eagle Office (kurulum paketi) — süreç ve durum (2026-11-21)

Bu depo dört uygulamayı tek kurulumda toplar: **Sözcük** (kelime işlemci), **Tabcel** (hesap tablosu), **EaglePDF**,
**EagleViewer** (resim görüntüleyici). Uygulamalar alt modül (`sozcuk/`, `tabcel/`, `eaglepdf/`, `eagleviewer/`);
her birinin kendi `surec.md`'si vardır. Bu dosya: paket durumu ve **uygulamalar arası** işler.

## 1. Neredeyiz
| Sürüm | İçerik | Durum |
|---|---|---|
| **1.8** (2026-12-29) | Sözcük 1.8 (madde işareti kitaplığı, onay kutusu, şekiller/kenarlıklar, üst/alt bilgi… + yatay baskı) · Tabcel 0.4.2 · EaglePDF 0.4.2 (yatay baskı düzeltmeleri) · EagleViewer 0.4 | ✅ derlendi (ISCC 9,2 dk), kuruldu (290 sn); GitHub Release v1.8 |
| 1.7.1 (2026-12-25) | **Önizlemeden sayfa yapısı** (yön, kâğıt, kenar, Tabcel'de ölçekleme + taşma uyarısı): Sözcük 1.7.1 · Tabcel 0.4.1 · EaglePDF 0.4.1 · EagleViewer 0.4 | ✅ derlendi (ISCC 15,6 dk), kuruldu (231 sn, çıkış 0), kurulu üç program açıldı; GitHub Release v1.7.1 |
| 1.7 (2026-12-24) | **Baskı önizleme + büyük/küçük harf düzeni**: Sözcük 1.7 · Tabcel 0.4 · EaglePDF 0.4 · EagleViewer 0.4 (ortak `harf_kurallari.py`, `baski_onizleme.py`) | ✅ derlendi (ISCC 11,7 dk) ve kuruldu (sessiz, `/COMPONENTS=` ile, 217 sn, çıkış 0); kurulu üç program açıldı; yeni özellikler gerçek ekranda elle denenmedi |
| 1.6 (2026-11-24) | **Eagle köprüsü K1–K5** + K0 (Office/LibreOffice yok): Sözcük 1.6 · Tabcel 0.3 · EaglePDF 0.3 · EagleViewer 0.4 | ✅ derlendi ve kuruldu; kurulu programlarda uçtan uca denendi (aşağıda) |
| 1.5.3 (2026-11-24) | EagleViewer **0.3.3**: dev resimde yakınlaşınca tam çözünürlük, parçayı tam çözünürlükte kaydet, A4 sayfa görünümü (dikey/yatay, PDF/TIFF kaydı) | ✅ derlendi ve kuruldu; kurulu programda denendi |
| 1.5.2 (2026-11-21) | Sözcük 1.5 · Tabcel 0.2.1 · EaglePDF 0.2 · EagleViewer **0.3.2** (libtiff ile dev TIFF: tek şeritli G4 arşiv taramaları açılır) | yerini 1.5.3 aldı |
| 1.5.1 | Tabcel 0.2.1 | kullanıcı arkadaşına test için gönderecek |
| 1.5 | Tabcel 0.2 (şekiller/belirtme çizgileri, kamera resmi, resim yapıştır/değiştir, dikey yazı, zengin metin, üst bilgi, Excel ölçüleri) | yerini 1.5.1 aldı |
| 1.4.1 | EagleViewer 0.3.1 (dev TIFF önizlemesi) | |
| 1.4 | EagleViewer 0.3 (GIF stüdyosu) | |

Kurulum dosyası: `dist\EagleOffice-1.8-kurulum.exe` (en güncel; 1.7.1 ve 1.7 dosyası da duruyor — silinmesi kullanıcı onayıyla; 587 MB; 1.6 ve 1.5.3 kurulum dosyaları 2026-12-24'te kullanıcı onayıyla silindi, ~1,1 GB). Eski kurulum dosyaları (1.2–1.5.2) 2026-11-24'te kullanıcı onayıyla silindi (~4,3 GB); gerekirse commit'lerinden yeniden derlenir. Son commit: `7ed23c6`.

## 2. Sıradaki işler
1. **Arkadaş testi (1.5.1):** gelen geri bildirim. Özellikle Tabcel ile GABİM rapor taslağı akışı (kroki değiştir, E:1… kutuları
   taşı/yazı değiştir, %'li hücrelere giriş, kamera tablosu), Excel'de açınca fark var mı.
2. **K0 ✅ + Eagle köprüsü K1–K5 ✅ (2026-11-24), 1.6 kuruldu** (§8.5). Kalan: (a) kullanıcının elle denemesi — özellikle K1 (Tabcel resim → EagleViewer'da Düzenle → Kaydet → Tabcel'de güncellenir; otomatik testte var, kurulu programda elle denenmedi); (b) Tabcel tam paketinin 4–6. parçaları (bellek yetmedi, sistem durdurdu; 1–3. parçalar: 3744 test, köprü kaynaklı 2 hata bulunup düzeltildi); (c) bir sonraki derlemede köprü iletisi düzeltmesi ("kaynak: X", commit'li, 1.6 paketinde yok). (kullanıcı kararı 2026-11-24: "hepsini arka arkaya yap ve test et"). Plan §8. Her aşama: test + yerel commit (push yok), sonunda kurulum derle + kur + kurulu programda dene. Ek iş (öneri, §8.4): EaglePDF'in ofis→PDF dönüşümü MS Office yoksa Sözcük/Tabcel'i kullansın.
3. Tabcel: tam test paketi (≈5300) makine boşken (`araclar\test_parcali.py`); bellek yüzünden hiç koşturulamadı.

## 3. Çalışma sistemi
1. Uygulamada değişiklik → kendi deposunda test + commit (kullanıcı onaylı işlerde her adımda yerel commit; push kullanıcı onayıyla, seyrek —
   GitHub hesabı 2026-12-07'de yeniden açıldı, bekleyen her şey o gün gönderildi).
2. Uygulamanın `__version__`'ı yükseltilir (akıllı kurulum yalnız sürümü eski olanı günceller).
3. Uygulama PyInstaller ile derlenir (Tabcel: `.venv\Scripts\python -m PyInstaller tabcel.spec --noconfirm`).
4. Alt modül yerel depodan güncellenir: `cd tabcel && git fetch <yerel depo> main && git checkout FETCH_HEAD`.
5. `kurulum\derle.py` (`--suite-surum` varsayılanı + `eagle-office.iss` `SuiteVersion` yükseltilir; gerekirse `--tabcel-dist`).
6. Sessiz kurulum: `EagleOffice-x-kurulum.exe /SILENT /SUPPRESSMSGBOXES /NORESTART /LOG=...`; kurulu exe ile duman testi.

## 4. Kararlar (tarihli)
- 2026-11-21: Tabcel 0.2 → 0.2.1 ve paket 1.5.1 (Excel otomatik yüzde girişi, canlı kamera resmi).
- 2026-11-21: Uygulamalar arası çağırma ("Eagle köprüsü") yapılacak; ayrıntı §8; başlangıç daha sonra.
- 2026-11-24: Eagle köprüsü K1–K5 arka arkaya yapılacak (kullanıcı). Eski kurulum dosyaları silindi, yalnız 1.5.3 kaldı.
- 2026-11-24: **Microsoft Office bağımlılığı kesinlikle istenmiyor** (kullanıcı). EaglePDF `core/ofis.py` MS Word/Excel yolu kaldırılacak → köprüden önce **K0** olarak yapılır. (Şu an zorunlu bağımlılık değil: Office yoksa yerleşik dönüştürücüye düşüyor; ama Office varsa onu kullanıyor.) LibreOffice yolunun kalıp kalmayacağı kullanıcıya sorulacak.
- 2026-11-24: **LibreOffice de kaldırıldı** (kullanıcı: "libreoffice de kalksın usta, hepsi bizim uygulamalarla olsun"). **K0 yapıldı:** EaglePDF 0.2.1 Word → PDF'i **Sözcük**, Excel → PDF'i **Tabcel** ile yapar (`<exe> --pdf-yap <kaynak> <hedef>`, pencere açmadan; Sözcük 1.5.1 / Tabcel 0.2.2'ye eklendi); yoksa yerleşik dönüştürücü. Bulma: paket düzeni (`{app}\Sözcük\Sozcuk.exe`, `{app}\Tabcel\Tabcel.exe`) → kayıt defteri "Birlikte aç" komutu; kurulum betiği değişmedi. Testler: EaglePDF tam paket 540 ✅, Sözcük/Tabcel yeni testler ✅. **Üç depoda değişiklikler commit'lenmedi** (otomatik kip commit'i reddetti; kullanıcı onayı bekleniyor). Paket henüz yeniden derlenmedi.
- 2026-11-24: Sözcük'ün kendi Word/LibreOffice yolu (`converters.py`: .doc/.wps/.wpd açma, .doc/.rtf kaydetme) **şimdilik kalıyor** (kullanıcı).

## 5. Açık sorular / bekleyenler
- Sözcük'ün kayıt defterinde sürüm satırı yok (eski bağımsız kurulumdan) → akıllı kurulum "durum 3 = bilinmiyor" sayıp
  sessiz kipte seçmiyor. Sözcük güncellenecekse `/COMPONENTS="sozcuk"` ile kurulmalı (bir kez kurulunca kayıt yazılır).

## 6. Araçlar ve komutlar
| Ne | Komut / yer |
|---|---|
| Kurulum derle | `..\EagleViewer\.venv\Scripts\python.exe kurulum\derle.py [--tabcel-dist ..\tabcel\dist\Tabcel]` |
| Yalnız bir bileşeni kur | `EagleOffice-x-kurulum.exe /SILENT /COMPONENTS="tabcel"` |
| Kurulu sürümler | `HKLM\Software\Eagle Office\Surumler` |

## 7. Bilinen sorunlar ve tuzaklar
- Akıllı kurulum, hiçbir bileşen "kurulu değil/eski" değilse sessiz kipte "yapılacak bir şey yok" diye çıkar (çıkış 1);
  `/COMPONENTS=` verilirse bu denetim atlanır.
- Kurulum imzasız: başka bilgisayarda Windows SmartScreen "Windows bilgisayarınızı korudu" diyebilir → **Ek bilgi → Yine de çalıştır**.

## 8. Öneri: Eagle köprüsü — uygulamalar arası içerik aktarma, taşıma, düzenleme (2026-11-21)
Kullanıcı isteği: "Eagle Office içinde içerik aktarma, taşıma ve düzenleme gibi birçok özellik için çağırma özelliği".
Amaç: dört uygulama ayrı programlar değil, birbirini çağıran bir paket gibi çalışsın (Office'teki "Gönder", "Birlikte aç",
gömülü nesneyi kaynak programında düzenleme). **Her şey yerel; ağ/bulut yok** (Tabcel kural 6 korunur).

### 8.1 Kullanım senaryoları (kullanıcının rapor işi üzerinden)
| Nerede | Komut | Sonuç |
|---|---|---|
| Tabcel, resme sağ tık | **EagleViewer'da Düzenle** | Resim EagleViewer'da açılır (kırp, döndür, yazı ekle); kaydedince Tabcel'deki resim kendiliğinden güncellenir, z sırası korunur (belirtme çizgileri üstte), tek geri al adımı |
| Tabcel, seçili aralık | **Sözcük'e Gönder** | Tablo biçimiyle Sözcük belgesine eklenir |
| Tabcel / Sözcük | **PDF olarak EaglePDF'te aç** | Çıktı doğrudan EaglePDF'te (birleştir, imzala, sayfa ekle) |
| EagleViewer, fotoğraf | **Tabcel'e Gönder** | Açık kitabın etkin hücresine resim olarak (Gayrimenkul Resimleri sayfası gibi) |
| EagleViewer, fotoğraf | **Sözcük'e Gönder** | Belgeye resim olarak |
| EaglePDF, sayfa | **Sayfayı resim olarak Tabcel'e / Sözcük'e gönder** | Taranmış tapu/belge ekran alıntısız aktarılır |
| Her uygulama | **Ctrl+Shift+P komut çubuğu** | "kroki", "pdf", "tabloyu gönder" yazınca paketteki ilgili komutlar |

### 8.2 Mimari önerisi
1. **Ortak `eagle_kopru` modülü** (tek kaynak, her uygulamaya kopyalanır/alt modül; sürümü tutulur): her uygulama açıkken
   yerel bir kanal dinler (`QLocalServer`; EagleViewer'ın "tek örnek" özelliği aynı yolu kullanıyor — temel hazır).
   Uygulama kapalıysa köprü onu başlatır ve mesajı iletir.
2. **Mesajlar** (JSON): `ac` (dosya aç), `ekle` (içerik ekle), `duzenle` (düzenle ve geri ver), `durum` (açık mı, hangi belge).
   İçerik geçici dosyayla taşınır: resim PNG, tablo HTML/.xlsx, belge PDF. Geçici dosyalar iş bitince silinir.
3. **"Düzenle ve geri getir":** çağıran içeriği geçici dosyaya yazar → hedef uygulamada açar → hedef kaydedince (dosya
   izleme ya da `kaydedildi` mesajı) çağıran içeriği yerinde değiştirir, tek geri al adımı. Tabcel'deki "Resmi Değiştir"in
   otomatik hali.
4. **Bulma:** kurulum uygulama yollarını `HKLM\Software\Eagle Office` altına yazar; köprü buradan okur. Uygulama kurulu
   değilse ilgili menü görünmez (kurulum isteğe bağlı bileşenli).
5. **Kurallar:** ağ yok; Qt'siz çekirdek kuralları korunur (köprü yalnız arayüz katmanında); kullanıcı belgesi onaysız
   değiştirilmez (geri getirilen içerik tek geri al adımı).

### 8.3 Önerilen sıra
| Aşama | İçerik | Neden |
|---|---|---|
| K1 | Köprü altyapısı + **Tabcel → EagleViewer'da Düzenle** (kroki) | En sık iş; altyapıyı gerçek işle sınar |
| K2 | EagleViewer → Tabcel'e / Sözcük'e Gönder | Gayrimenkul fotoğrafları |
| K3 | PDF'i EaglePDF'te aç (Tabcel, Sözcük) | Rapor çıktısı |
| K4 | Tablo → Sözcük'e Gönder | Biçim dönüşümü en çok iş |
| K5 | Ortak komut çubuğu (Ctrl+Shift+P) | Her şey hazır olunca tek yerden çağırma |

Dikkat: dört ayrı depo → köprü modülünün **tek kaynağı** olmalı (sürüm ayrışmasın); her aşama kurulumun yeniden derlenmesi demek.

### 8.4 Ek öneri: ofis → PDF'te Microsoft Office bağımlılığı
EaglePDF `core/ofis.py` Word/Excel belgesini PDF'e çevirirken PowerShell ile **WINWORD.EXE / EXCEL.EXE** kullanıyor; MS Office
olmayan bilgisayarda (ör. kullanıcının arkadaşı) çalışmaz. Köprü hazır olunca: Office yoksa Sözcük/Tabcel'in "PDF olarak dışa aktar"ı
köprüyle çağrılsın.

### 8.5 Yapılan (2026-11-24) — Eagle köprüsü K1–K5
- **Tek kaynak:** `kopru/eagle_kopru.py` (sürüm `KOPRU_SURUMU = "1.0"`); kopyalar `sozcuk/sozcuk/`, `tabcel/tabcel/ui/`, `EaglePDF/eaglepdf/ui/`, `EagleViewer/eagleviewer/ui/` altında `eagle_kopru.py`. Değişiklik yalnızca kaynakta → `python kopru\esitle.py` (yazar) / `--denetle` (fark → çıkış 1). Test: `tests/test_kopru.py` (13; gerçek yerel kanal, kapalı uygulamayı başlatıp bekleme dahil) — `..\EagleViewer\.venv\Scripts\python -m pytest tests	est_kopru.py`.
- **Bulma:** `EAGLE_<AD>` ortam değişkeni → paket düzeni (`{app}\<Uygulama>\<exe>`, kardeş klasör) → kayıt defteri "Birlikte aç" (`Software\Classes\Applications\<exe>`). Kurulum betiği değişmedi.
- **Kanal:** `EagleKopru-<Uygulama>-<kullanıcı>` (QLocalServer, UserAccessOption, QLockFile ile tek dinleyici). Mesaj tek satır JSON `{komut: ac|ekle|durum, tur, dosya, kaynak, dosya_adi}` → yanıt `{tamam, ileti}`. Yol mutlak + var + ≤200 MB olmalı. Kapalı uygulama `DETACHED_PROCESS` ile başlatılır, kanal 45 sn beklenir (arayüz donmaz, QTimer).
- **Geçici dosyalar:** `%TEMP%\EagleKopru\<12 hex>\<ad>`; 2 günden eskiler açılışta silinir.
- K1 Tabcel resim → EagleViewer'da Düzenle (yoklamalı dosya izleme, TEK geri al) · K2 EagleViewer → Tabcel/Sözcük'e Gönder (+ EaglePDF sayfayı resim olarak gönder) · K3 Tabcel/Sözcük → PDF Olarak EaglePDF'te Aç · K4 Tabcel seçimi → Sözcük (HTML tablo) · K5 Ctrl+Shift+P komut çubuğu (dört uygulamada; pencerenin tüm QAction'ları + "Eagle Office ›" komutları, Türkçe harf duyarsız arama).
- Sürümler: Sözcük 1.6, Tabcel 0.3, EaglePDF 0.3, EagleViewer 0.4. **Paketleme tuzağı:** Sözcük/Tabcel `.spec` QtNetwork'ü dışlıyordu → çıkarıldı (köprü yerel kanalı için şart).
- EaglePDF'te köprü sunucusu yok ("PDF'i aç" komut satırı + tek pencere düzeniyle); Sözcük'te görsel → EagleViewer'da düzenleme yok (istenirse sonraki iş).
- **Kurulu 1.6 ile uçtan uca (2026-11-24):** kurulu EaglePDF öz sınama 17/17 ("Word/Excel → PDF: Sözcük, Tabcel" paket düzeninden bulundu); Word → PDF kurulu Sözcük ile 3,7 sn, Excel → PDF kurulu Tabcel ile 4,1 sn (formül değeri doğru); köprü: kapalı Tabcel'e resim 2,5 sn, kapalı Sözcük'e tablo 2,7 sn (başlatıp bekledi), açık Sözcük'e resim 0,1 sn — ekran görüntüsüyle doğrulandı.
- Derleme: EagleViewer öz sınama 13/13 (289 MB), EaglePDF 17/17 (344 MB); Sözcük/Tabcel `.spec`'te QtNetwork artık dışlanmıyor (Qt6Network.dll pakette).

## [2026-12-24] — Ortak modüller: harf_kurallari.py, baski_onizleme.py (Eagle Office 1.7 için)
- `kopru/harf_kurallari.py` (saf Python): büyük/küçük harf kipleri (Cümle düzeni, küçük, BÜYÜK, Her Sözcük, bÜYÜK/kÜÇÜK değiştir), Türkçe i/İ ı/I, uzunluk korur; cümle başı algılama (kısaltma listesi, sıra sayısı, üç nokta "belirsiz"). Hedefler: Sözcük `sozcuk/`, Tabcel `tabcel/`, EaglePDF `eaglepdf/core/`.
- `kopru/baski_onizleme.py` (Qt): Türkçe baskı önizleme (QPrintPreviewWidget üstünde; Qt'nin hazır penceresinin çevirisi yok). Hedefler: Tabcel `tabcel/ui/`, EaglePDF `eaglepdf/ui/`. Sözcük'ün kendi önizlemesi var (`sozcuk/baski_onizleme.py`, sayfa çizimi `Editor.page_renderer`).
- `kopru/esitle.py` artık üç kaynağı eşitler/denetler (`TUMU`).
- Sürümler: Sözcük 1.7, Tabcel 0.4, EaglePDF 0.4, EagleViewer 0.4 (değişmedi) → paket **1.7**.

## [2026-12-25] — Ortak sayfa_duzeni_cubugu.py (önizlemeden sayfa yapısı)
- Ortak tek kaynak `eagle-office/kopru/sayfa_duzeni_cubugu.py` (SayfaDuzeniCubugu; düzen nesnesi: secenekler, durum(), uygula(ad, anahtar), isteğe bağlı pencere_ac(), tasma()); **kopyada değişiklik yapma**, `esitle.py` ile eşitle. Hedefler: Sözcük `sozcuk/`, Tabcel `tabcel/ui/`, EaglePDF `eaglepdf/ui/`. `baski_onizleme.py` `duzen=` parametresi aldı.
- 1.7.1 olarak derlendi, kuruldu, push'landı ve GitHub Release v1.7.1 açıldı (2026-12-25, kullanıcı onayıyla).

## [2026-12-25] — Ortak son_belgeler.py (son kullanılan belgeler, dört uygulama)
- Ortak tek kaynak `eagle-office/kopru/son_belgeler.py` (SonBelgeler + AyarDeposu/JsonDeposu, `menu_kur`, SonBelgelerPenceresi); **kopyada değişiklik yapma**, `esitle.py` ile eşitle. Liste 25 (menüde 10), ★ sabitlenenler ayrı anahtarda (`sabit_dosyalar`), listeden düşmez. Menü yalnız açılırken dolar (şerit/katalog taraması geçici öğeleri görmesin). Hedefler: Sözcük `sozcuk/`, Tabcel/EaglePDF/EagleViewer `ui/`. Test: `tests/test_son_belgeler.py` (4).
- 2026-12-25: dört depo GitHub'a gönderildi (EagleViewer'ın uzak deposu yok, yalnız yerel). Derleme bekletiliyor: sonraki sürümde (1.8) birkaç özellik toplanacak.

## [2026-12-25] — Plan: Sesli komut (Sözcük'ten başlıyor)
- **Karar (kullanıcı):** önce Sözcük'te; başarılı olursa komut eşleme katmanı `kopru/` altına ortak modül olarak taşınıp Tabcel ve EaglePDF'e yayılacak. Ayrıntılı plan: `sozcuk/surec.md` → "Plan: Sesli komut".

## [2026-12-29] — Eagle Office 1.8 (yatay baskı düzeltmeleri)
- Kullanıcı: bağımsız Sözcük 1.8 kurulumu (`C:\Program Files\Sözcük`) yapıldı ama Başlat menüsündeki **Eagle Office › Sözcük** paketteki 1.7.1'i açıyordu (bilgisayarda iki Sözcük; masaüstü kısayolu ve .docx ilişkisi bağımsız 1.8'i gösteriyor). Karar (kullanıcı): Eagle Office üzerinden derleyip kuralım; Tabcel ve EaglePDF'te baskı önizleme/çıktı sorunları da denetlensin.
- İçerik: Sözcük **1.8** (madde işareti kitaplığı, onay kutusu, şekiller/kenarlıklar…, yatay baskı düzeltmesi), Tabcel **0.4.2** (dar kenarda yatay baskı), EaglePDF **0.4.2** (önizlemesiz yazdırmada yön), EagleViewer 0.4. Uygulamalar `--*-dist` ile kendi `dist` klasörlerinden alındı. Sonra (kullanıcı: "relase sürüm olarak github a atalım") üç depo commit + push (sozcuk 9cec5f7, tabcel a53ab6d, eaglepdf 602bc8f), alt modüller bu commit'lere alındı, GitHub Release v1.8.
- Derleme: `derle.py --*-dist <MUTLAK yol>` (göreli yol ISCC'de `kurulum\..` altında aranıyor, ilk deneme bu yüzden düştü) → `dist\EagleOffice-1.8-kurulum.exe` (588 MB, ISCC 9,2 dk). Sessiz kurulum `/COMPONENTS="sozcuk,tabcel,eaglepdf,eagleviewer"` 290 sn, çıkış 0; kayıt: Sozcuk 1.8, Tabcel 0.4.2, EaglePDF 0.4.2, EagleViewer 0.4. Kurulu üç program açıldı (pencere başlığı geldi). Yatay baskı kurulu programlarda kâğıda basılarak denenmedi (kullanıcı kaynaktan Sözcük'te denedi: tamam).
- Açık: bağımsız Sözcük 1.8 (`C:\Program Files\Sözcük`) hâlâ kurulu; masaüstü kısayolu ve .docx ilişkisi onu açıyor. Kaldırılıp kaldırılmayacağı kullanıcıya soruldu.
