# Lam Başında

Diş hekimliği 4. sınıf patoloji dersleri için hazırlanan, tarayıcıda çalışan sunum ve canlı etkileşim sayfaları.

Tüm sayfalar GitHub Pages üzerinden yayınlanır. Aşağıdaki bağlantılar çalışan sayfalara gider (`github.com/.../blob/...` adresleri sayfayı değil kaynak kodunu gösterir).

## Bağlantılar

| Sayfa | Adres | Kimin için |
|---|---|---|
| Ana sayfa (Lam Başında) | https://olgunak.github.io/lam-basinda/ | Ders slaytları (PowerPoint) ve quizler; canlı derse bağlantı |
| Canlı oturum, öğrenci ekranı | https://olgunak.github.io/lam-basinda/canli/ | Öğrenciler (telefondan) |
| Perde | https://olgunak.github.io/lam-basinda/canli/perde.html | Projeksiyon / duvardaki ekran |
| Kumanda | https://olgunak.github.io/lam-basinda/canli/kumanda.html | Dersi yöneten hoca |
| Quiz (evde tekrar) | https://olgunak.github.io/lam-basinda/quiz/ | Öğrenciler (isteğe bağlı) |
| Dersler (PowerPoint, internetsiz) | https://olgunak.github.io/lam-basinda/indir/ | Öğrenciler, hoca |
| Düzenleyici | https://olgunak.github.io/lam-basinda/duzenle/ | Hoca: slaytların yazısı, görseli, sorusu ve notu tarayıcıdan düzenlenir, tek tuşla yayınlanır |
| Ders günü flaş paketi | https://olgunak.github.io/lam-basinda/indir/flas.zip | Hoca: kısayollar (perde, kumanda, öğrenci), BASLAT.html (kumanda karekodu, kontrol listesi) ve son ders gününün PowerPoint'leri (GitHub'ın 100 MB sınırı yüzünden; hepsi indir/ sayfasında); `tools/slaytlar/yeni/flas_yap.py` ile üretilir (pptx_yap.py'den sonra) |

### Nasıl kullanılır

- **Kumanda**: Hoca bu sayfadan oturumu ve soruları yönetir.
- **Perde**: Duvardaki ekranda açık kalır, gelen cevapları ve katılımcı sayısını canlı gösterir. Yeni oturum başladığında onu takip eder. Üst çubukta öğrencilerin gördüğü ad "Lam Başında" ve "Soru 7/12" sayacıdır; iç kodlar (W7) görünmez. Alt kontrol çubuğu slayt gösterilirken 2,5 saniye sonra kendiliğinden gizlenir (fare oynayınca geri gelir); katılım ekranındaki "başlamak için →" notu artık yalnız bu çubukta, öğrenciye görünmez.
  - **Açık uçlu cevaplar** aynı metinler tek kartta toplanır (×6 rozeti), sayfa başına 18 kart; sayfa kumandadaki **Cevapları yönet** düğmeleriyle ya da perdede `[` `]` tuşlarıyla çevrilir.
  - **Kelime bulutu** "aft / afta / aftlar" gibi kök + 3 harfe kadar uzantıları tek kelimede birleştirir; boyut sayıyla doğrusal büyür (en çok söylenen en büyük).
  - **Moderasyon** paylaşımlıdır: kumandadan ya da perdede çift tıklayarak gizlenen cevap/kelime oturum belgesine yazılır (`hidden.*`, `hiddenWords`), her perdede aynı anda kalkar.
  - **Vakaya dönüş** anketinde doğru şıkkın ders başındaki ve şimdiki yüzdesi büyük rakamla ve farkla gösterilir; **senaryo uyum testinde** (SCT) uzman cevabının bir yanındaki şık yarım puan alır.
  - Dersin sonunda perdede ve son slaytta **çağrı** (`cta` alanı: ödev, son tarih, ödül) görünür.

Katılım ekranı, ders başlığı slaytını karekod ve oturum koduyla yan yana gösterir; öğrenciler daha ilk slaytta okutur. L tuşu (kumandada Katılım) kaplamayı kapatıp yalnız slaytı gösterir, tekrar basınca geri gelir.

Oturumu iki yoldan başlatabilirsin:

1. **Perdeden** (girişli perde: **perde hesabı** ya da hocanın Google hesabı): derste **Kumandayla başlat** ya da **Kumandasız başlat** seçilir. Kumandayla seçilince perde 4 haneli kodu gösterip bekler; telefondaki kumandada aynı dersin kartında anında **Perde kumanda bekliyor · Katıl** düğmesi belirir. Dokununca iki ekran da yeşil yanar ve kumanda açılır. Kumandasız başlatılan oturuma da kumanda sonradan **Perdedeki oturuma katıl** ile bağlanabilir.
2. **Kumandadan**: **Yeni oturum başlat** iki kod üretir (oturum ve bağlantı kodu); bu kodlar girişsiz perdeye yazılır. Perde bağlanınca telefon titrer ve iki ekran yeşil onay verir.
   Kodlar bir kez yazılır: eşleşen perde güven kaydını kendisi yazar ve 12 saat boyunca hocanın **güvenilir ekranı** olur (`guven/{hoca}/ekran/{perde}`), sonraki oturumlara kod gerekmeden kendiliğinden bağlanır. Oturum bitince bekler, hoca yeni oturum açınca (kumanda yenilenmiş olsa bile) yarım saniye içinde geçer; perde sayfası yenilense de kaldığı yerden devam eder. Yalnız mevcut oturumdan daha yeni oturumlara geçer, eski açık kalmış oturumlara atlamaz.

Kumandadaki ders listesi açık oturumu canlı izler; perdede açılan oturum bir saniye içinde görünür.

**Perde hesabı (önerilen):** Sınıf bilgisayarı Google yerine sabit bir e-posta/şifre hesabıyla girer: perde sayfasındaki **Perde hesabıyla gir** kutusuna şifre yazılır, e-posta `canli/config.js` içindeki `PERDE_EPOSTA` (`perde@lam-basinda.app`) ile sabittir. Bir kez girince tarayıcı girişi saklar; kod eşleşmesi, güven kaydı ya da süre sınırı yoktur. Bu perde hocanın açtığı her oturumu (kumandadan ya da başka perdeden, son 12 saat içinde açılmış ve bitmemiş) kendiliğinden izler, ders bitince sıradakine geçer, sayfa yenilense ya da bilgisayar uyuyup uyansa kaldığı oturuma döner; eşleşme ekranına bir daha düşmez. Kurulum (bir kez):

1. Firebase konsolu → **Authentication → Sign-in method** → **Email/Password** sağlayıcısını aç.
2. **Authentication → Users → Add user**: e-posta `perde@lam-basinda.app`, istediğin şifre.
3. `firestore.rules` dosyasını yeniden yayımla (`perdeListesi()` içinde aynı e-posta yazılı olmalı).
4. Sınıf bilgisayarında `canli/perde.html` aç, şifreyi yaz, **Gir**.

Hesabın e-postasını değiştirmek için `canli/config.js` içindeki `PERDE_EPOSTA` ve kurallardaki `perdeListesi()` birlikte güncellenir.

**Soru aralığı (`qopen`):** Bir slayta `"qopen": "W3"` yazılırsa soru o slayta gelince telefonlarda açılır ama perde slaytı göstermeye devam eder (açılış vakası: vaka metni ve fotoğraf perdede, şıklar telefonda). Oylama, sorunun kendi slaytına (`"q": "W3"`, dağılım) kadar ve geri gidişlerde açık kalır; ancak o slaytta → ile kapanır.

**Kumandadaki araçlar:** Üst sırada Aç/Kapat (oylama), Sonuçlar, Cevap, Süre (sorunun kendi süresi), Katılım (karekod ekranı), Liderlik, Slaytlar (slayta git) ve **Daha ⋯**. Notların üstünde açık sorunun canlı dağılımı görünür (seçenek başına çubuk ve sayı, doğru şık ✓, katılım yüzdesi). Daha ⋯ menüsü:

- **Hızlı anket:** slaytta olmayan bir soruyu anında sor; A–E, A–D, Evet/Hayır, Doğru/Yanlış, 1–5 ya da kelime bulutu. Perde slaytı gizleyip dağılımı gösterir, telefonlarda şıklar açılır; puanlanmaz. İleri tuşu anketi kapatır, bir daha basınca slayta döner (oturum belgesinde `adhoc`).
- **Süre seç:** 15–120 sn geri sayım (`timer` komutu `s` ile), süre bitince oylama kapanır; **Süreyi durdur** (`tstop`).
- **Duyuru:** perdede 12 sn büyük yazı (`msg`), telefonlarda bildirim (`notice`); hazır metinler (10 dk ara…).
- **Karartma:** perde simsiyah olur (`black`; perdede `.` tuşu); tekrar dokununca slayt geri gelir.
- **Katılım rozeti:** slaytın köşesinde karekod + kişi sayısı.
- **Kişiler:** katılımcı listesi; **Çıkar** kişinin kaydını ve ad kaydını siler, ad serbest kalır, telefon "Hoca seni dersten çıkardı" görür; aynı ad ve PIN ile yeniden katılabilir.
- **Soruyu sıfırla:** açık sorunun cevaplarını siler ve soruyu yeniden açar (iki dokunuşla onay).
- **Yoklama / sonuçları indir:** CSV (noktalı virgül, Excel uyumlu): ad, kimlik, katılım saati, her sorunun cevabı, doğru ve cevap sayısı. Telefonda paylaşım penceresi, bilgisayarda indirme.
- **Öğrenci bağlantısını paylaş:** katılım bağlantısını paylaşır ya da panoya kopyalar.
- **Cevapları yönet:** açık sorunun serbest metin cevaplarını (gruplanmış, yazan adıyla) ve bulut kelimelerini listeler; Gizle/Göster perdeye anında yansır. Açık uçlu soruda perdenin sayfasını çevirir.

**Tempo göstergesi:** Kumandanın üstündeki şerit, slayt notlarındaki plan damgalarını (`[12:30–13:15]`) gerçek süreyle karşılaştırır. Yeşil "Planda", kırmızı "Hızlan · 2:31 geride", sarı "Yavaşla · 1:10 ileride"; başlık çubuğu da aynı renge boyanır. Saat ikinci slayta geçince başlar; şeride dokununca plan o anki slayta eşitlenir.

**Blok ders (arka arkaya iki ders):** Birinci ders bitince kumandadan ya da perdeden ikinci dersin oturumu açılır. Öğrencilerin telefonunda "Sıradaki ders: … · Sıradaki derse geç" kartı belirir; tek dokunuşla aynı takma adla yeni oturuma geçerler, tekrar karekod okutmaları gerekmez. Eski karekod bağlantısı da kendiliğinden yeni oturuma yönlendirir. Girişli perde yeni oturumu kendiliğinden izler ve kumandaya yeşil onay verir.
- **Öğrenci ekranı**: Karekodu okutan öğrenci formsuz, anında içeri girer (anonim). Telefon perdedeki slaytı aynalar; üstteki **Perde: açık/kapalı** düğmesi aynayı kapatır (tercih telefonda saklanır, kapalıyken eski "Perdeye bak" ekranı ve soru kartları) (`dersler/<ders>.json` yüklenir, `slide` alanı izlenir; slayta dokununca yatay tam ekran). Soru açılınca şıklar gelir; vaka slaytı gibi `qopen` slaytlarında slaytın küçüğü şıkların üstünde durur. İşaretleyince telefon slayta döner, altta "Cevabın: B · Değiştir" şeridi kalır; Değiştir ile oylama kapanana kadar güncellenir. Dağılım slaytlarında (`q`) soru ekranı ve durum yazısı kalır; liderlik ve bitiş ekranları eskisi gibi. Üstteki **Ad ekle** ile sonradan takma ad + PIN alınır: o ana kadarki cevaplar adına taşınır, anonim katılımcı kaydı `gone` ile işaretlenir (perde ve kumanda saymaz). Elle kod yazanlar için eski form duruyor. Tek sütun, telefon öncelikli tasarlanmıştır.
  Takma ad yazan öğrenci 4 haneli bir PIN de belirler: ad o derste ona ait olur, aynı adı ikinci kişi alamaz. Kayıt bir kez açıldıktan sonra PIN eşleşmeden kimse (adın şu anki telefonu bile) o adla giremez ya da PIN'i değiştiremez; yanlış PIN "ad başkasında" uyarısı alır. Blok derste yeni oturum bir öncekini hatırlar (`prev`): birinci derste PIN ile alınmış ad ikinci derste de yalnız aynı PIN ile alınabilir, önce gelen biri başka PIN ile o adı kapamaz. Kimlik ad üzerinden yürür: aynı ad + PIN ile başka cihazdan girince kayıt (cevaplar, puan) oradan devam eder, eski cihaz "Başka cihazdan giriş yapıldı" ekranı görür ve cevap yazamaz; liderlik tablosunda kişi tek satırdır. Üstteki sarı **Skor** düğmesi (ya da oturum kodu) puan durumunu açar: ad, cevaplanan ve doğru sayısı, sıra ve ilk 10; her cevap açıklamasında perde puan durumunu yeniler. Yeni soru açılınca bu pencere kendiliğinden kapanır. Blok geçişinde ad ve PIN telefonda saklı kaldığı için yeni oturumda da aynı ad kendiliğinden alınır.

## Düzenleyici

`duzenle/` (https://olgunak.github.io/lam-basinda/duzenle/) bilgisayarda tarayıcıda açılır; kurulum gerekmez.

- **Kaynaklı dersler (M3, M4 ve düzenleyicide açılan yeni dersler):** slayt ekle, sil, taşı, çoğalt; başlık, maddeler, görseller (dersteki görsellerden seç ya da bilgisayardan yükle; en çok 1800 px'e küçültülür), soru bağlantısı, DUS ve "zaman kalırsa" etiketleri, alt şerit, süre ve konuşma notu. Önizleme yayındaki slaytın aynısıdır.
- **Hazır dersler (M1, M2):** slayt resimleri sabittir; resim değiştirilebilir (16:9 JPG/PNG), başlık, konuşma notu ve sorular düzenlenir.
- **Sorular** sekmesi: tür, metin, şıklar, doğru cevap, açıklama, görsel, süre; eşleştirme soruları; öteki türler için JSON alanı.
- **Kaydet ve yayınla:** değişen slaytlar tarayıcıda yeniden çizilir ve bütün dosyalar tek commit ile `main` dalına yazılır; site 1–2 dakikada güncellenir. Ardından `.github/workflows/pptx.yml` değişen derslerin PowerPoint'ini, indirme sayfasını ve flaş paketini yeniden üretir.
- Bunun için bir kez **Ayarlar**'a GitHub anahtarı girilir: github.com/settings/personal-access-tokens/new → yalnız `lam-basinda` deposu → *Contents: Read and write*. Anahtar yalnız o tarayıcıda saklanır.
- Anahtar yoksa **Bilgisayara indir** değişen dosyaları zip olarak verir (GitHub'da *Add file → Upload files* ile aynı yollara yüklenir).
- Değişiklikler yayınlanana kadar o bilgisayarda taslak olarak saklanır; sayfa yeniden açılınca taslak sorulur. **Geri al** (Ctrl+Z) son değişiklikleri geri alır.

## Tasarım

Görsel kurallar `DESIGN.md` içinde, token'lar `ortak/tasarim.css` içinde (H&E dünyası: hematoksilen moru ana eylem, eozin pembesi "şu an", kehribar yalnız DUS ve tempo uyarısı; Literata başlıklar, Figtree arayüz; fontlar `ortak/fontlar/` altında, internetten çekilmez). Bütün sayfalar ve M3/M4 slaytları bu sistemi kullanır. Canlı oturumun JS paketleri (`canli/*.js`) derlenmiş olduğu için sayfalar yalnız CSS ile yeniden düzenlendi; paketlerin içine gömülü birkaç renk (kelime bulutu, eşleştirme ızgarası) eski paletle kalır.

## Güvenlik ve Firestore kuralları

- `canli/config.js` içindeki Firebase web anahtarı gizli değildir; tarayıcıya gitmek için tasarlanmıştır ve sitede zaten herkes görür. GitHub'ın `AIza…` uyarısı bu yüzden "False positive" olarak kapatılabilir. Yine de Google Cloud Console → APIs & Services → Credentials altında anahtara **Website restrictions** (`olgunak.github.io/*`, `lam-basinda.firebaseapp.com/*`) ve **API restrictions** (Identity Toolkit, Cloud Firestore, Firebase Installations) ekleyin.
- Asıl koruma Firestore kurallarıdır. Repo kökündeki `firestore.rules` dosyası canlı oturumun tüm koleksiyonlarını kapsar:
  - `aktif/{ders}`: herkes okur, yalnız hoca yazar.
  - `sessions/{kod}`: herkes okur; yalnız hoca oluşturur; hoca ya da bağlantı koduyla eşleşmiş perde günceller (yeni `remote`, `remoteSeen`, `src`, `wantRemote` alanları dahil).
  - `gizli/pin`: yalnız hoca.
  - `ekran/{uid}`: perde kendi belgesini ancak doğru bağlantı koduyla yazabilir.
  - `participants/{pid}` ve `answers/{soru_pid}`: kişi kimliği (pid) takma adın anahtarı ya da anonim uid; bir adın altında yalnız adın güncel sahibi yazabilir. Hoca ve eşleşmiş perde okur.
  - `guven/{hoca}/ekran/{perde}`: kumandanın yazdığı güvenilir ekran kaydı (12 saat); perde bununla kod girmeden sonraki oturumlara eşleşir.
  - `sessions/{kod}/nicks/{ad}`: ad kaydı `{uid, ph, nick, t}`; `ph` PIN özeti. Kayıt varsa yazmak için `ph` eşleşmeli; oturum belgesinde `prev` varsa (blokta önceki oturum, 3 saat içinde açılmışsa yazılır) önceki dersin aynı ad kaydıyla da eşleşmeli.
  - Perde hesabı (`perdeListesi()`): oturum açıp yönetebilir, bağlantı kodunu okuyup kendi ekran kaydını yazar; cevap ve katılımcı listelerini okur. Öğrenci verisini silemez, `guven` kayıtlarına dokunamaz.
  - `nicks/{ad}`: takma ad kaydı (herkes okur). PIN düz metin saklanmaz, SHA-256 özeti (`ph`) tutulur. İlk alan sahip olur; aynı adı başkası alamaz ("bu derste başkasında" uyarısı). Ad sahibi başka bir cihazdan aynı PIN ile adını geri alır. Kayıt kurallar yüzünden reddedilirse telefon bunu ayrı bir mesajla söyler ("Sunucu kuralları güncel olmayabilir").
- Kurallar main'e her gidişinde GitHub Actions (`.github/workflows/firestore-rules.yml`) tarafından Firebase'e kendiliğinden yayınlanır. Bunun için repo ayarlarında (Settings → Secrets and variables → Actions) iki gizli anahtar olmalı:
  - `HOCA_EPOSTA` (isteğe bağlı): hoca e-postalarını dosyadaki listenin yerine koymak için; virgülle birden fazla yazılabilir.
  - `FIREBASE_SERVICE_ACCOUNT`: Firebase Console → Proje ayarları (dişli) → Service accounts → **Generate new private key** ile inen JSON dosyasının tamamı.
  - İş akışı Actions sekmesinden elle de çalıştırılabilir (**Run workflow**).
- Elle yayınlamak istersen: dosyanın tamamını Firebase Console → Firestore Database → Rules sekmesine yapıştır ve **Publish** de.

## Ders içerikleri

Canlı oturumlardaki sorular `canli/dersler/` altında JSON olarak durur, slaytlar `canli/slaytlar/` altındadır. İki dersin çerçevesi adlandırıldı: M1 **3D** (Dağılım, Düzey, Desen), M2 **3G** (Gazlı bezle gider mi, gerince geçer mi, gerekçesi var mı); slayt alt şeridi ve soru etiketleri bu adları taşır (`frame` alanı).

İki ders de **hızlı mod**da: çekirdek (vaka, fotoğraflar, sorular, DUS molası, dönüş) M1'de 24, M2'de 25 dakika; diş hekimi pratikleri, mekanizmalar, mikroskop, EM/SJS, herpes tedavisi, mukozit gibi derin slaytlar "Zaman kalırsa" bloğunda, beş cümleden hemen önce (`tools/slaytlar/build2.py` içinde `M1_CORE`/`M2_CORE` ve `fastify`). Sınıf yorgunsa Slaytlar menüsünden beş cümleye atlanır.

Ders JSON'undaki özel slayt alanları: `lobby` (katılım ekranı), `qopen` (soru açılır, slayt kalır), `q` (soru/dağılım), `board` + `top: 5` (ara liderlik, ilk 5), `cloud: {"q":"W11","from":"prev"}` (bir önceki oturumun kelime bulutu; M2 böyle açılır ve M1'in çıkış biletini cevaplar), `cta` (bitiş çağrısı). Soru bölgesi türleri: `rect`, `ellipse`, `ring` (halka: biyopsiyi lezyonun kenarından alma sorusu).

Slaytlar `tools/slaytlar/build.py` + `build2.py` ile orijinal görsellerden yeniden üretilir (PIL; Lora ve Lato fontları; orijinal slaytlar ilk sürümden: `git show 2d6da82:canli/slaytlar/M1/01.jpg`). M1'de diş hekimi için yedi pratik slayt var (pemfigus hastası koltukta, pemfigoid tedavisi, SJS/TEN–karbamazepin, herpes tedavisi, herpes bulaşı, Behçet, mukozit önleme; `tools/slaytlar/build2.py` içinde `M1_PRACTICAL`). M2'de on ek slayt: beyaz/kırmızı mekanizmaları, kıllı lökoplaki–HIV sorusu, nikotinik stomatit ve ters sigara, dumansız tütün keratozu ve Maraş otu, Freud'un damağı ve alan kanserizasyonu (fotoğraf `canli/img/freud_protez.jpg`), Peutz-Jeghers, peteşi, nötropeni ve metamizol, yazarken üç uyarı (`M2_PRACTICAL`). Eskiden yer tutucu olan altı çerçeve (zona, herpetik dolama, Peutz-Jeghers, damakta peteşi, normal epitel ve ağır displazi) Neville 5 ve Laskaris fotoğraflarıyla dolduruldu (`tools/slaytlar/yeni/yer_tutucu.py`); aynı fotoğraflar `canli/img/` altında build2.py'nin beklediği adlarla duruyor.

**M1 ve M2'ye ders sunumundaki eksik başlıklar eklendi ("Zaman kalırsa" bloğu, beş cümleden önce):** M1'e dokuz slayt: elementer lezyonlar, muayene bulguları (Nikolsky, paterji, Koebner, yama testi, bastırınca solma, silinme), enfeksiyon ipuçları (Koplik, kızıl, sifiliz, difteri, noma), granülomatöz hastalıklar, ilaç ve temas reaksiyonları, liken planus mikroskopisi, büllöz hastalıklar tablosu, pemfigus/pemfigoid akrabaları, deriden ağza (psoriazis, lupus, skleroderma, GVHD). M2'ye beş slayt: kalıtsal beyaz lezyonlar, Darier ve siğilli diskeratom, sendromlar (iki slayt), fissürlü dil, amiloidoz ve kıllı dil. Bilgiler Neville 5'e göre; ders sunumundan farklı olan yerler konuşma notlarında belirtildi. Eklemeler `tools/slaytlar/yeni/ek.py` ile yapılır (`ek_m1.py`, `ek_m2.py`); eklenen slaytlar JSON'da `"ek": true` taşır, betik yeniden çalışınca önceki eklemeleri kaldırıp sayfa numaralarını ve zaman damgalarını yeniden yazar.

**M3 ve M4 (17 Kasım 2026, blok ders):** Yumuşak doku hastalıkları ve tükürük bezi hastalıkları, her biri 25 dakika. Akış mukozal derslerle aynı: açılış vakası, çerçeve, bloklar, DUS molası (Neville 5. baskının kitap sonundaki örnek sınav sorularından), vakaya dönüş, çıkış bileti; her derste bir "Patoloğun notu" kutusu (M3: granüler hücreli tümörde yüzeysel biyopsi tuzağı, M4: nekrotizan sialometaplazide istek formu). M3 fakültenin ders notunun sırasını izler: neoplastik olmayan kitleler, iyi huylu tümörler, sarkomlar (açılış vakası dil sırtında granüler hücreli tümör; Neville'de olmayan juvenil hiyalen fibromatozis, fibromatozis colli, keloid ders notundan, nodüler fasiitis WHO 2022'den; ders notuyla Neville'in ayrıldığı yerler slaytta ve notlarda belirtilir). M3'ün bütün içerik slaytları adım adım açılır (`seq`): her madde tek cümle, ayrı bir kare olarak gelir, soldaki görsel o maddenin görseli; kumandadaki not o adımın cümlesidir, başlıkta `· 2/5` sayacı görünür. PowerPoint'e her slaytın yalnız son (tam) hâli girer. Neville'de fotoğrafı olmayan juvenil hiyalen fibromatozis, fibromatozis colli ve nodüler fasiitis görselleri ders notundan (`tools/slaytlar/yeni/resmi/`). M4 de ders notunun sırasını izler (genel bilgi, tümör dışı hastalıklar, iyi huylu, kötü huylu tümörler); bütün içerik slaytları adım adım açılır; Neville'de görseli olmayan konuların görselleri ders notundan. Adım adım slayt yardımcıları (`seq_slide`, `stat`) `deck.py` içinde. M4 açılışta M3'ün çıkış biletini gösterir. Ders sonunda öğrenciler `quiz/` sayfasına yönlendirilir: Neville'in örnek sınav soruları Türkçe, cevap açıklamalı. Dört set var: M1 (24 soru; bölüm 7, 9, 16), M2 (28 soru; bölüm 6, 7, 9, 10, 16), M3 (bölüm 12, 24 soru), M4 (bölüm 11, 20 soru). Sorular `quiz/sorular_mukoza.js` ve `quiz/sorular.js` içinde; puan yalnız öğrencinin tarayıcısında tutulur. PowerPoint sürümleri `python3 tools/slaytlar/yeni/pptx_yap.py` ile üretilir: her slayt tam sayfa görsel, konuşma notları (canlı yönergeler çıkarılarak) ve soruların doğru cevabı not bölümünde; liderlik ve kelime bulutu slaytları dosyada yok. Slaytlar değişince betik yeniden çalıştırılmalı. Ders JSON'undaki `quiz` alanı (ör. `"../quiz/#m1"`) varsa ders bitince öğrencinin telefonunda **Quiz: kendini sına** düğmesi çıkar ve perdenin bitiş karekodu quize gider; `#m1`, `#m2`, `#yd`, `#tb` ilgili seti doğrudan açar. Rakamlar ve adlar Neville 5. baskı (2024) ve WHO 2022'den; klinik fotoğraflar Neville 5 ve Laskaris 4. baskıdan.

**M3 ve M4 artık veri dosyasından üretilir.** Her dersin bütün içeriği (slayt türü, başlık, adım adım maddeler, görseller, notlar, süreler, sorular) `canli/dersler/kaynak/<ID>.json` içindedir; görseller `canli/img/<ID>/` altında (kitap fotoğrafları eski slaytlardan kesilip repoya alındı, kitap PDF'leri artık gerekmez). Slaytları `ortak/slayt.js` çizer: aynı kod hem düzenleyicide önizleme ve JPG üretimi yapar hem de canlı oturumun okuduğu `canli/dersler/<ID>.json` dosyasını (zaman damgaları, CANLI satırları, adım başlıkları) eskisiyle birebir aynı biçimde yazar. Toplu yeniden çizim: `node tools/slaytlar/ciz.mjs M3 M4` (yalnız bazı slaytlar: `M3:05,06`). Eski `m3.py`/`m4.py` yalnız içeriğin ilk kaynağı olarak duruyor; çalıştırılmamalı.

**Ders akışı (M3, M4):** kapak → "Bugünün ana fikri" (tek cümle) → "Günün vakası" (tahmin anketi W1) → "Bugün akılda kalacak 8 madde" → (M3: iki kavram slaytı, hamartom-koristom-tümör ve normal skar-hipertrofik skar-keloid, her birine soru C1–C2) → 8 ana madde; her madde klinik, tanı (histoloji), tedavi ve uygun olanlarda "Tarihten" adımıyla, ardından telefondan iki soru (A: klinik tanı, B: tanı ya da tedavi) → vakaya dönüş ve tanı → sentez (`ozet`) → "Ana fikre dönüş" → "Tamam mı, devam mı?" anketi (K1; Tamam çıkarsa kumandadan Çıkış biletine atlanır) → kısaltılmış ayrıntı (ana maddeleri tekrar eden slaytlar çıkarıldı; nadir konular "Zaman kalırsa") → çıkış bileti, liderlik, kaynaklar. Ana bölüm ~10 dk, ayrıntı "zaman kalırsa" hariç 12–14 dk. Bütün slaytlar açık zeminde (aydınlık amfi). Ürün bilgisi `PRODUCT.md`, görsel ve dil kuralları `DESIGN.md` içinde.

**M5 ve M6 (1 Aralık 2026, blok ders):** Enfeksiyonlar ve çevresel yaralanmalar; hematolojik ve lenfoid hastalıklar. Akış M3/M4 ile aynı (ana fikir, günün vakası, 8 ana madde + iki soru A/B, vakaya dönüş ve tanı, sentez, ana fikre dönüş, K1, dört gruplu ayrıntı, DUS molası, patolog gibi düşün eşleştirmesi, çıkış bileti). M5 açılış vakası dilde tüberküloz ülseri, patoloğun notu granülomlu biyopsiyi ikiye bölmek (taze parça kültüre). M6 geçen dersin kelime bulutuyla açılır; açılış vakası diş etinde akut miyeloid lösemi, patoloğun notu lenfoma şüphesinde taze doku. Langerhans hücreli histiyositoz ders notunda yok, Neville'den eklendi. Rakamlar Neville 5'ten; görseller Neville 5, Laskaris 4 ve fakülte ders notundan (`r_*.jpg`). Kaynak: `canli/dersler/kaynak/M5.json`, `M6.json`; ilk sürümü üreten betikler `tools/slaytlar/yeni/m5m6/` (yalnız ilk kaynak; çalıştırılırsa düzenleyicide yapılan değişikliklerin üstüne yazar). Quiz setleri `#ey` (Neville bölüm 5–8, 30 soru) ve `#hl` (bölüm 13, 15 soru). M5 ve M6 PowerPoint'leri de `pptx_perde.py` ile perdedeki akışla üretilir.

Slayt türleri: `kapak` (katılım ekranı), `ozet` (iki sütunlu numaralı sentez), `adim` (maddeler sırayla açılır, her maddenin solda görseli olabilir: fotoğraf, büyük rakam, kutu, patoloğun notu, çubuk grafik), `soru`, `kutular` (plan), `tablo`, `kaynaklar`, `liderlik`, `bulut`. Metinlerde `**kalın**`, `*italik*` ve `->` (ok) yazılabilir.


| Kod | Ders | Tarih |
|---|---|---|
| M1 | Mukozal Hastalıklar 1 | 27 Ekim 2026 |
| M2 | Mukozal Hastalıklar 2 ve Dil Hastalıkları | 27 Ekim 2026 |
| M3 | Yumuşak Doku Hastalıkları | 17 Kasım 2026 |
| M4 | Tükürük Bezi Hastalıkları ve Tümörleri | 17 Kasım 2026 |
| M5 | Ağız ve Çevre Dokularını Etkileyen Enfeksiyonlar ve Çevresel Yaralanmalar | 24 Kasım 2026 |
| M6 | Hematolojik ve Lenfoid Hastalıkların Ağız ve Çevre Dokularına Etkileri | 24 Kasım 2026 |

## Klasör yapısı

```
ortak/              Ortak tasarım (tasarim.css, fontlar, işaret) ve slayt motoru (slayt.js)
duzenle/            Düzenleyici (tarayıcıda; GitHub'a kaydeder)
DESIGN.md           Tasarım kuralları
index.html          Ana sayfa: derslerin PowerPoint sürümleri ve quizler (pptx_yap.py üretir)
indir/              Derslerin PowerPoint sürümleri ve indirme sayfası (tools/slaytlar/yeni/pptx_yap.py üretir)
quiz/               Evde tekrar quizi (index.html, sorular_mukoza.js, sorular.js)
firestore.rules     Firestore güvenlik kuralları (Actions ile yayınlanır)
firebase.json       Firebase CLI ayarı (kural dosyasının yeri)
.github/workflows/  Kuralları Firebase'e yayınlayan iş akışı
tools/slaytlar/     Slayt üreticileri (ciz.mjs: kaynak JSON'dan çizim; build.py/build2.py: M1–M2; yeni/: PowerPoint, flaş paketi, eski M3–M4 betikleri)
canli/
  index.html        Öğrenci ekranı
  perde.html        Perde
  kumanda.html      Kumanda
  dersler/          Ders ve soru tanımları (M1–M4.json, index.json; kaynak/: M3, M4 düzenlenebilir kaynak)
  slaytlar/         Ders slaytları (M1–M4)
  img/              Soru görselleri
```
