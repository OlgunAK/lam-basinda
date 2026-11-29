# -*- coding: utf-8 -*-
# ESKİ/İLK KAYNAK: M5 ve M6 artık canli/dersler/kaynak/ JSON dosyalarından üretilir; bu betikler yalnız ilk sürümü yazdı.
"""M5 · Ağız ve Çevre Dokularını Etkileyen Enfeksiyon Hastalıkları ve Çevresel Yaralanmalar
(1 Aralık 2026, blok dersin birincisi). Sıra fakültenin ders notunu izler; rakamlar Neville 5'ten."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ders import *

I = lambda f: "img/M5/" + f
S, Q = [], []

# ---------------- kapak ----------------
S.append({"tip": "kapak", "baslik": "Ağız ve Çevre Dokularını Etkileyen Enfeksiyonlar ve Çevresel Yaralanmalar",
          "alt": "Bakteri, mantar, virüs; fiziksel ve kimyasal yaralanmalar",
          "tarih": "1 Aralık 2026  ·  Uzm. Dr. M. Olgun Ak", "ust": "4. Sınıf Patoloji · Diş Hekimliği",
          "vaka": "52 yaşında erkek, dilin altında altı haftadır iyileşmeyen ağrılı ülser.",
          "gorsel": {"foto": I("n5-25.jpg")}, "kaynak": NEV, "sure": 60, "katilim": True, "numarasiz": True,
          "not": "Sağdaki görüntü bugünün hastalıklarından birinin mikroskobu; adını sekiz maddenin içinde söyleyeceğim. Katılım ekranı açık: karekodu okutun, takma adınızı yazın. Herkes girince L ile kapatıp başlıyoruz."})

# ---------------- 8 madde ----------------
S.append({"tip": "kutular", "baslik": "Bugün akılda kalacak 8 madde", "yazi": 46,
          "kutular": [
              {"ton": "koyu", "numara": 1, "maddeler": ["Herpesin ilk enfeksiyonu çocukta diş etinde, tekrarı ağız içinde damakta ve yapışık diş etinde çıkar.", "Gazlı bezle silinen beyaz plak kandidadır; silinmeyen plak antifungalden sonra geçmezse biyopsi alınır.",
                                                          "Kontrolsüz diyabetik hastada damakta siyah nekroz mukormikozdur ve acildir.", "Aktinomikoz mantar değil bakteridir: çene açısında fistül ve sarı granül yapar."]},
              {"ton": "mor", "numara": 5, "maddeler": ["Tüberküloz dilde kanser gibi iyileşmeyen ülser yapar; biyopside kazeöz granülom görülür.", "Sifilizde şankr ağrısızdır, ikincil evredeki müköz plaklar çok bulaştırıcıdır.",
                                                         "Açıklanamayan kandida, kıllı lökoplaki ya da Kaposi sarkomu HIV'in ilk bulgusu olabilir.", "Işın ve antirezorptif ilaç çene kemiğini öldürür; kötü diş tedaviden önce çekilir."]}],
          "adimlar": [{"sure": 12, "not": "Bugün aklınızda kalması gereken sekiz madde. İlk dördü virüs, mantar ve bakteri: her gün göreceğiniz ya da kaçırmamanız gereken enfeksiyonlar."},
                      {"sure": 12, "not": "Son dördü: kanseri taklit eden iki eski hastalık, HIV ve diş hekiminin elindeki kemik. Her maddeden sonra telefondan iki soru: biri tanıya, biri tedaviye ya da mikroskoba."}]})

# 1 Herpes
ana(S, Q, 1, "Herpes simpleks: ilki diş etinde, tekrarı damakta", "Herpes", [
    M("İlk enfeksiyon 6 ay–5 yaş arasında: ateş, yaygın ülser; diş eti şiş, kırmızı, ağrılı",
      "Herpes simpleks virüsüyle ilk karşılaşma çoğunlukla 6 ay ile 5 yaş arasında, en sık iki üç yaşında. Çocuk ateşli, huzursuz; ağızda çok sayıda küçük ülser var ve diş eti şiş, kırmızı, çok ağrılı. Bu primer herpetik gingivostomatit.",
      ust="Primer herpetik gingivostomatit", g=F(I("n7-4.jpg"), "Diş eti şiş, kırmızı; serbest kenarda erozyon")),
    M("Virüs ganglionda saklanır; tekrarı en sık dudakta (uçuk)",
      "Virüs iyileşince gitmez; trigeminal ganglionda saklanır. Güneş, ateş, stres ya da travmayla yeniden çıkar; en sık dudakta: uçuk, yani herpes labialis.",
      ust="Tekrarlayan herpes"),
    M("Ağız içinde yalnız kemiğe yapışık keratinize mukozada: sert damak, yapışık diş eti",
      "Bağışıklığı sağlam kişide ağız içindeki tekrar neredeyse her zaman kemiğe yapışık keratinize mukozada çıkar: sert damak ve yapışık diş eti. Çoğu zaman bir çekim ya da anesteziden birkaç gün sonra.",
      g=F(I("n7-8.jpg"), "Sert damakta küme hâlinde ülserler")),
    M("Damakta küme hâlinde küçük ülser: aft değil, herpes; mikroskopta balonlaşma ve çok çekirdekli hücre",
      "Akılda kalsın: damakta ya da yapışık diş etinde küme hâlinde küçük ülserler aft değil, tekrarlayan herpestir; aft bu mukozada nadirdir. Mikroskopta epitel hücreleri balon gibi şişer, çekirdekleri birleşip çok çekirdekli hücreler oluşturur.",
      ust="Akılda kalsın", g=F(I("n7-13.jpg"), "Balonlaşma, çok çekirdekli epitel hücresi")),
], MCQ("A1", "Ana madde 1: herpes", "Yirmi beş yaşında hasta. Diş çekiminden 3 gün sonra sert damakta, küme hâlinde, 1–2 mm'lik çok sayıda ağrılı ülser. En olası tanı?",
       ["Minör aft", "Tekrarlayan herpes enfeksiyonu", "Primer herpetik gingivostomatit", "Nekrotizan sialometaplazi", "Psödomembranöz kandidiyazis"], 1,
       "Bağışıklığı sağlam kişide ağız içi tekrarlayan herpes kemiğe yapışık keratinize mukozada (sert damak, yapışık diş eti) çıkar; çekim ya da anestezi tetikleyebilir. Aft bu mukozada nadirdir. Primer enfeksiyon çocukta, ateşle ve yaygın diş eti tutulumuyla olur."))

# 2 Kandida
ana(S, Q, 2, "Kandidiyazis: silinen beyaz plak", "Kandidiyazis", [
    M("Ağzın en sık mantar enfeksiyonu; sağlıklı kişilerin %30–50'sinin ağzında belirti vermeden yaşar",
      "Ağzın en sık mantar enfeksiyonu kandidiyazis. Candida albicans sağlıklı insanların yüzde 30 ila 50'sinin ağzında hiçbir belirti vermeden yaşar; hastalık konak zayıflayınca ortaya çıkar.",
      g=F(I("n6-2.jpg"), "Psödomembranöz: plak silinince altı kırmızı", sigdir=True)),
    M("Tetikleyen: geniş spektrumlu antibiyotik, inhaler ya da topikal steroid, protez, diyabet, HIV",
      "Tetikleyenler: geniş spektrumlu antibiyotik, inhaler ya da topikal steroid, protez, kontrolsüz diyabet ve HIV. İnhaler kullanan hastaya kullandıktan sonra ağzını çalkalamasını söyleyin."),
    M("Kırmızı biçimleri: protez altında stomatit, dil sırtında orta romboid glossit, ağız köşesinde keilit",
      "Kandida her zaman beyaz değil. Protez altında kırmızılık, dil sırtının ortasında papillasız kırmızı alan, yani orta romboid glossit, ve ağız köşesinde çatlak: bunlar da kandida.",
      g=F(I("n6-4.jpg"), "Orta romboid glossit")),
    M("Gazlı bezle silinen beyaz plak: kandida. Silinmeyen beyaz plak antifungalden sonra geçmezse biyopsi",
      "Akılda kalsın: gazlı bezle silinen beyaz plak kandidadır. Silinmeyen beyaz plak kandidayla ilişkili olabilir ama antifungal tedaviden sonra geçmiyorsa biyopsi alın; altında lökoplaki ya da displazi olabilir. Mikroskopta hifaları PAS boyası gösterir.",
      ust="Akılda kalsın", g=F(I("n6-17.jpg"), "PAS: keratin içinde hifalar")),
], MCQ("A2", "Ana madde 2: kandidiyazis", "Astım için inhaler steroid kullanan 35 yaşında kadın. Yumuşak damak ve yanakta gazlı bezle silinen, altı kırmızı beyaz plaklar. En olası tanı ve yaklaşım?",
       ["Lökoplaki; biyopsi", "Liken planus; topikal steroid", "Kıllı lökoplaki; HIV testi", "Psödomembranöz kandidiyazis; antifungal, inhalerden sonra ağzı çalkalama", "Kimyasal yanık; gözlem"], 3,
       "Silinen, altı kırmızı beyaz plak psödomembranöz kandidiyazistir; inhaler steroid sık bir nedendir. Antifungal verilir; inhalerden sonra ağız çalkalanır. Kıllı lökoplaki ve lökoplaki silinmez."))

# 3 Mukormikoz
ana(S, Q, 3, "Mukormikoz: diyabetik hastada siyah damak", "Mukormikoz", [
    M("Kontrolsüz diyabet (ketoasidoz) ya da ağır bağışıklık baskılanması; maksiller sinüsten başlar",
      "Mukormikoz fırsatçı ve çok hızlı ilerleyen bir mantar enfeksiyonu. Klasik hasta kontrolsüz, ketoasidozdaki diyabetik; nakil hastası, uzun süre steroid alan ve demir şelatörü kullanan talasemi hastası da risk altında. Mantar burun ve maksiller sinüsten başlar.",
      g=F(I("n6-33.jpg"), "Sert damakta siyah nekroz; kontrolsüz tip 1 diyabet")),
    M("Mantar damar duvarına girer, damarı tıkar: doku ölür, damak siyahlaşır",
      "Mantar küçük damarların duvarına girer ve damarı tıkar. Arkasındaki doku ölür: damakta siyah, nekrotik bir alan, yüzde şişlik, burundan kanlı akıntı. Tedavi edilmezse beyne ilerler.",
      g=F(I("n6-35.jpg"), "Geniş, bölmesiz hifalar; dik açıyla dallanır")),
    M("Tanıyı biyopsi koyar, kültür beklenmez; geniş debridman + amfoterisin B; hastaların %40–50'si ölür",
      "Akılda kalsın: diyabetik hastada damakta siyah nekroz acildir. Tanıyı biyopsi koyar; kültürü beklemeden tedaviye başlanır: geniş cerrahi debridman ve yüksek doz amfoterisin B. Tedaviye rağmen hastaların yüzde 40 ila 50'si ölür.",
      ust="Akılda kalsın", g={"kutu": "Aspergillus ise **ince, bölmeli** hifa; **dar açıyla** dallanır.", "ton": "mor"}),
], MCQ("A3", "Ana madde 3: mukormikoz", "Kontrolsüz tip 1 diyabetli 50 yaşında hasta. Burun tıkanıklığı, yüzde şişlik ve sert damakta siyah, nekrotik ülser. Biyopside damar duvarını işgal eden geniş, bölmesiz, dik açıyla dallanan hifalar. Tanı?",
       ["Aspergilloz", "Kandidiyazis", "Histoplazmoz", "Aktinomikoz", "Mukormikoz"], 4,
       "Ketoasidozdaki diyabetik, sinüsten damağa ilerleyen siyah nekroz ve geniş, bölmesiz, dik açılı hifalar mukormikozdur. Aspergillus hifaları ince, bölmeli ve dar açıyla dallanır."))

# 4 Aktinomikoz
ana(S, Q, 4, "Aktinomikoz: adı mantar, kendisi bakteri", "Aktinomikoz", [
    M("Ağız florasında yaşayan, dallanan, gram pozitif anaerob bakteri; çekim yeri, cansız diş, travmadan girer",
      "Adı mantar gibi ama aktinomikoz bir bakteri enfeksiyonu. Actinomyces ağız florasında, diş plağında, tonsil kriptlerinde yaşar. Çekim yeri, cansız diş, periodontal cep ya da yaralanmadan dokuya girer.",
      g=F(I("n5-34.jpg"), "Submandibuler bölgede deriye açılan fistül")),
    M("Çene açısında tahta gibi sert şişlik, deriye açılan fistül; lenf yoluyla değil, dokuyu delerek yayılır",
      "En sık çene açısının üstünde: tahta gibi sert bir şişlik, ortasında yumuşayan apse ve deriye açılan fistül. Ağrı az. Fasya planlarını ve lenf yolunu dinlemez, dokuyu delerek ilerler; bu yüzden lenf nodu genellikle büyümez."),
    M("Akıntıda sarı 'sülfür granülleri'; mikroskopta nötrofillerle çevrili ışınsal koloni",
      "Akıntıda sarı, kum gibi taneler görülür: sülfür granülleri, yani bakteri kolonileri. Mikroskopta ortası mor, kenarı pembe, ışınsal bir koloni ve çevresinde nötrofil denizi.",
      g=F(I("n5-36.jpg"), "Işınsal koloni, kenarında nötrofiller")),
    M("Tedavi: haftalarca yüksek doz penisilin + drenaj ve fistülün çıkarılması",
      "Akılda kalsın: aktinomikoz bakteridir, antifungal değil antibiyotik verilir. Haftalarca yüksek doz penisilin, apsenin boşaltılması ve fistülün çıkarılması. Kültür yarıdan azında üretir; tanıyı çoğu zaman biyopsideki koloni koyar.",
      ust="Akılda kalsın"),
], MCQ("A4", "Ana madde 4: aktinomikoz", "Aşağıdakilerden hangisi mantar enfeksiyonu DEĞİLDİR?",
       ["Aktinomikoz", "Blastomikoz", "Kandidiyazis", "Histoplazmoz", "Mukormikoz"], 0,
       "Actinomyces dallanan, gram pozitif, anaerob bir bakteridir. Diğerleri mantar enfeksiyonudur. Tedavide uzun süreli penisilin kullanılır."))

# 5 Tüberküloz
ana(S, Q, 5, "Tüberküloz: iyileşmeyen ülserde granülom", "Tüberküloz", [
    M("Ağız lezyonu nadir (%0,5–5) ve çoğu akciğerdeki hastalıktan ikincil",
      "Tüberküloz akciğer hastalığı; ağızda lezyon nadir, hastaların yüzde yarım ila beşinde. Ağız lezyonlarının çoğu akciğerdeki hastalıktan ikincil; bu yüzden ağızda TB görürseniz akciğere bakılır.",
      g=F(I("n5-21.jpg"), "Dilin alt yüzünde kronik ülser")),
    M("En sık dilde kronik, ağrılı ülser; boyunda lenf nodu eşlik edebilir: kanseri taklit eder",
      "En sık görünüm dilde kronik, ağrılı ülser; sonra çenede şişlik, diş eti ve dudak. Boyunda lenf nodu da varsa tablo en çok skuamöz hücreli karsinomu düşündürür; ama özellikle genç hastada ve TB'nin sık olduğu yerlerde tüberküloz da düşünülmeli.",
      g=F(I("l17-37.jpg"), "Dil kenarında tüberküloz ülseri")),
    M("Biyopside kazeöz nekrozlu granülom ve Langhans dev hücresi",
      "Biyopside epiteloid histiyositlerden oluşan granülomlar, ortalarında peynirimsi, yani kazeöz nekroz ve çekirdekleri at nalı gibi dizilmiş Langhans dev hücreleri.",
      g=F(I("n5-25.jpg"), "Kazeöz nekrozlu granülom")),
    M("Ziehl-Neelsen basili ancak %27–60'ında gösterir: boya negatifse TB dışlanmaz",
      "Akılda kalsın: Ziehl-Neelsen boyası basili olguların ancak yüzde 27 ila 60'ında gösterir. Boya negatifse tüberküloz dışlanmaz; kültür ve moleküler test gerekir.",
      ust="Akılda kalsın", g=F(I("n5-26.jpg"), "Ziehl-Neelsen: kırmızı basiller")),
], MCQ("A5", "Ana madde 5: tüberküloz", "Tüberküloz granülomunda klasik olarak hangi nekroz görülür?",
       ["Koagülasyon nekrozu", "Likefaksiyon nekrozu", "Kazeöz nekroz", "Yağ nekrozu", "Fibrinoid nekroz"], 2,
       "Tüberkülozda granülomların ortasında peynirimsi kazeöz nekroz görülür. Basiller Ziehl-Neelsen ile gösterilir; negatif boya TB'yi dışlamaz."))

# 6 Sifiliz
ana(S, Q, 6, "Sifiliz: ağrısız ülser, bulaştırıcı plak", "Sifiliz", [
    M("Birincil: giriş yerinde ağrısız, temiz tabanlı ülser (şankr); ağızda en sık dudakta; 3–8 haftada kapanır",
      "Birincil sifiliz: mikrobun girdiği yerde ağrısız, tabanı temiz bir ülser, yani şankr. Ağızda en sık dudakta, sonra dilde ve yanakta. Bölgesel lenf nodu büyür. Tedavi edilmese de 3 ila 8 haftada kapanır; hasta iyileştiğini sanır.",
      ust="Birincil", g=F(I("n5-7.jpg"), "Şankr: yanakta ülserli kitle")),
    M("İkincil: beyaz, hafif kabarık 'müköz plaklar', deride döküntü; en bulaştırıcı dönem",
      "İkincil sifilizde hastalık yayılmıştır: ateş, lenf nodları, avuç içine kadar inen döküntü. Ağızda beyaz, hafif kabarık, hassas müköz plaklar; ağız köşesinde ortasından yarılmış papül. En bulaştırıcı dönem bu; eldivensiz dokunmayın.",
      ust="İkincil", g=F(I("n5-10.jpg"), "Yumuşak damakta müköz plak")),
    M("Üçüncül: damakta gom, damak delinebilir. Doğuştan: Hutchinson kesicileri, dut azılar",
      "Hastaların yaklaşık üçte birinde yıllar sonra üçüncül evre gelir: damakta gom denen yıkıcı granülom, damak burna açılabilir. Doğuştan sifilizde Hutchinson kesicileri ve dut azılar görülür.",
      ust="Üçüncül ve doğuştan", g=F(I("n5-14.jpg"), "Hutchinson kesicileri")),
    M("Biyopside yoğun plazma hücresi ve damar çevresinde iltihap: spiroketi immünohistokimya gösterir",
      "Akılda kalsın: mikroskobu silik bir hastalık. Ülserin altında yoğun plazma hücresi ve damar çevresinde iltihap varsa patolog sifilizi düşünür, spiroketi immünohistokimyayla gösterir ve seroloji önerir. Serolojik tarama testi ilk altı haftada negatif olabilir.",
      ust="Akılda kalsın", g=F(I("n5-17.jpg"), "Damar çevresinde plazma hücreleri")),
], MCQ("A6", "Ana madde 6: sifiliz", "28 yaşında erkek. Dil kenarında ve yumuşak damakta birkaç haftadır beyaz, hafif kabarık, hassas plaklar; avuç içinde bakır renkli döküntü. Biyopside yoğun plazma hücresi. En olası tanı?",
       ["Kıllı lökoplaki", "Liken planus", "Lökoplaki", "Kandidiyazis", "İkincil sifiliz (müköz plak)"], 4,
       "Avuç içine inen döküntüyle birlikte ağızda beyaz, kabarık plaklar ikincil sifilizin müköz plaklarıdır; en bulaştırıcı evredir. Plazma hücresinden zengin iltihap patoloğa sifilizi düşündürür; spiroket immünohistokimyayla gösterilir, seroloji istenir."))

# 7 HIV
ana(S, Q, 7, "HIV: ilk bulgu ağızda olabilir", "HIV", [
    M("En sık ağız bulgusu kandidiyazis; çoğu zaman tanıya götüren ilk bulgu",
      "HIV'in en sık ağız bulgusu kandidiyazis ve çoğu zaman hastayı tanıya götüren ilk bulgu. Tedavi almayan HIV'li hastada ağız kandidası iki yıl içinde AIDS'e ilerlemeyi öngörür.",
      g=F(I("n7-33.jpg"), "Yanakta silinen beyaz plaklar")),
    M("Kıllı lökoplaki: dil kenarında silinmeyen, dikey çizgili beyaz plak; etkeni EBV",
      "Kıllı lökoplaki dilin kenarında, dikey çizgili, silinmeyen beyaz bir plak. Etkeni Epstein-Barr virüsü. Görürseniz bağışıklık baskılanmasını araştırın.",
      g=F(I("n7-35.jpg"), "Dil kenarında dikey çizgili plak")),
    M("Kaposi sarkomu: HHV-8; en sık sert damak, diş eti, dil; bastırınca solmayan mor leke",
      "Kaposi sarkomu HHV-8'in yaptığı bir damar tümörü. Ağızda en sık sert damakta, diş etinde ve dilde; mor, kahverengi, bastırınca solmayan leke ya da nodül. Hastaların yüzde 22'sinde ilk yer ağız.",
      g=F(I("n7-42.jpg"), "Sert damakta mor nodüler büyüme")),
    M("Açıklanamayan kandida, kıllı lökoplaki, Kaposi ya da ağır periodontit: HIV'i düşün, test öner",
      "Akılda kalsın: genç ve sağlıklı görünen birinde açıklanamayan kandida, kıllı lökoplaki, Kaposi sarkomu ya da hızlı ilerleyen nekrotizan periodontit görürseniz HIV'i düşünün ve test önerin. Tanıyı ilk koyan diş hekimi olabilir.",
      ust="Akılda kalsın"),
], MCQ("A7", "Ana madde 7: HIV", "Kıllı lökoplakinin etkeni hangisidir?",
       ["Candida albicans", "Sitomegalovirüs", "HHV-8", "Epstein-Barr virüsü", "HPV"], 3,
       "Kıllı lökoplaki EBV ile ilişkilidir; dil kenarında silinmeyen, dikey çizgili beyaz plaktır ve bağışıklık baskılanmasına işaret eder. HHV-8 Kaposi sarkomunun etkenidir."))

# 8 Osteonekroz
ana(S, Q, 8, "Işın ve ilaç çene kemiğini öldürür", "Osteonekroz", [
    M("Osteoradyonekroz: ışın almış, 3 aydan uzun açıkta kalan ölü kemik; çoğu 60 Gy üstünde",
      "Baş-boyun kanseri için ışın almış kemik kanlanmasını kaybeder. Üç aydan uzun açıkta kalan ölü kemiğe osteoradyonekroz denir. Çoğu 60 Gy üstü dozda ve çoğunlukla bir çekimden sonra; risk ömür boyu sürer.",
      ust="Işın", g=F(I("n8-25.jpg"), "Alt çenede açıkta kemik ve sekestr")),
    M("Alt çene üst çeneden 24 kat sık; dişli hastada 3 kat sık",
      "Alt çene üst çeneden 24 kat daha sık tutulur; dişli hastada risk üç kat. Bu yüzden ışından önce kötü dişler çekilir."),
    M("İlaca bağlı osteonekroz: bisfosfonat, denosumab; 8 haftadan uzun açık kemik, ışın öyküsü yok",
      "İkinci tablo ilaca bağlı çene osteonekrozu. Bisfosfonat ya da denosumab gibi kemik yıkımını durduran ilaçlar alan hastada, ışın öyküsü olmadan, sekiz haftadan uzun açıkta kalan kemik. Olguların üçte ikisi çekimden sonra başlar.",
      ust="İlaç", g=F(I("n8-29.jpg"), "Zoledronik asit alan hastada açık kemik")),
    M("Kanser için damardan bisfosfonat alanda risk, osteoporoz tedavisindekinden yaklaşık 100 kat yüksek",
      "Risk ilacın nedenine göre çok değişir: kanser için damardan bisfosfonat alanda osteoporoz için alana göre yaklaşık yüz kat yüksek. En çok multipl miyelom, meme ve prostat kanseri hastaları.",
      g=[F(I("n8-30.jpg"), "Kanser hastasında üst çenede açık kemik"), {"rakam": "%67", "aciklama": "diş çekiminden sonra başlıyor"}]),
    M("Işından ya da ilaçtan önce ağzı temizle: kötü dişi önce çek, sonra tedavi başlasın",
      "Akılda kalsın: ışın ya da antirezorptif ilaç başlamadan önce ağız temizlenir; kurtarılamayacak dişler önce çekilir. Tedavi başladıktan sonra her çekim kemiği riske atar; hastaya ilaçlarını sormadan çekim yapmayın.",
      ust="Akılda kalsın"),
], MCQ("A8", "Ana madde 8: osteonekroz", "Meme kanserinin kemik metastazı için 2 yıldır damardan zoledronik asit alan hasta. Çekim yerinde 10 haftadır açıkta kemik; baş-boyuna ışın almamış. En olası tanı?",
       ["Osteoradyonekroz", "İlaca bağlı çene osteonekrozu", "Kuru soket (alveolit)", "Aktinomikoz", "Ağrısız periapikal apse"], 1,
       "Antirezorptif ilaç öyküsü, sekiz haftadan uzun açık kemik ve ışın öyküsünün olmaması ilaca bağlı çene osteonekrozudur. Çenede metastaz da dışlanmalıdır; şüphede biyopsi."))

# ---------------- sentez ve karar ----------------
S.append({"tip": "ozet", "baslik": "8 maddede bugünkü ders", "sure": 40,
          "not": "Toparlayalım: sekiz madde, her birinin akılda kalacak cümlesi. Fotoğrafını çekmek isteyen çeksin; PowerPoint'te de var. Şimdi karar sizin: devam mı, tamam mı?",
          "maddeler": [
              {"ust": "Herpes", "metin": "Damakta, yapışık diş etinde küme hâlinde küçük ülser aft değil, tekrarlayan herpes"},
              {"ust": "Kandidiyazis", "metin": "Silinen beyaz plak kandida; silinmeyen plak antifungalden sonra geçmezse biyopsi"},
              {"ust": "Mukormikoz", "metin": "Diyabetikte siyah damak acil: biyopsi, debridman, amfoterisin B"},
              {"ust": "Aktinomikoz", "metin": "Bakteri: çene açısında fistül, sülfür granülü; uzun süre penisilin"},
              {"ust": "Tüberküloz", "metin": "İyileşmeyen ülserde kazeöz granülom; Ziehl-Neelsen negatif olsa da dışlanmaz"},
              {"ust": "Sifiliz", "metin": "Şankr ağrısız, müköz plak çok bulaştırıcı; plazma hücresi görürsen sifilizi düşün"},
              {"ust": "HIV", "metin": "Açıklanamayan kandida, kıllı lökoplaki, Kaposi: HIV testi öner"},
              {"ust": "Osteonekroz", "metin": "Işından ve antirezorptif ilaçtan önce kötü dişi çek; sonra her çekim risk"}]})
Q.append({"id": "K1", "type": "POLL", "label": "Tamam mı, devam mı?", "q": "8 ana maddeyi bitirdik. Ne yapalım?", "scored": False,
          "opts": ["Tamam: bugünlük bu kadar", "Devam: ayrıntılara geçelim"], "t": 30})
S.append({"tip": "soru", "baslik": "Tamam mı, devam mı?", "soru": "K1", "sure": 40, "alan": True, "yazi": 84,
          "aciklama": "Tamam çıkarsa çıkış biletine geçiyoruz; devam çıkarsa açılış vakasıyla ayrıntılara giriyoruz.",
          "not": "Ana maddeler bitti. Sonucu gösteriyorum. TAMAM çıkarsa kumandada Slaytlar menüsünden 'Çıkış bileti'ne atla (sonra liderlik ve kaynaklar). DEVAM çıkarsa → ile açılış vakasından sürdür."})

# ---------------- açılış vakası ----------------
VAKA = ["Skuamöz hücreli karsinom", "Tüberküloz", "Travmatik ülser", "Birincil sifiliz (şankr)", "Majör aft"]
Q.append({"id": "W1", "type": "POLL", "label": "Günün vakası: tahminin ne?", "q": "Bu hastada en olası tanı ne?", "scored": False,
          "img": I("n5-21.jpg"), "opts": VAKA, "hide": True, "t": 45})
S.append(ADIM("Günün vakası: dilin altında ülser", [
    M("52 yaşında erkek; 20 paket-yıl sigara", "Hastamız 52 yaşında bir erkek; yirmi paket-yıl sigara içmiş.",
      g=[F(I("n5-21.jpg"), "Dilin alt yüzü"), {"soruIsareti": "Devamı 8 maddenin sonunda"}, {"kutu": "Tahmininizi telefondan girin; cevap sekiz maddenin sonunda açıklanacak.", "ton": "vurgu"}]),
    M("Dilin alt yüzünde 6 haftadır iyileşmeyen ülser", "Dilin alt yüzünde altı haftadır iyileşmeyen bir ülser var."),
    M("Ağrılı; kenarları düzensiz, hafif kabarık", "Ülser ağrılı; kenarları düzensiz ve hafif kabarık."),
    M("Aynı tarafta boyunda 1,5 cm lenf nodu", "Aynı tarafta boyunda bir buçuk santimetrelik, ele gelen bir lenf nodu var."),
    M("Protez yok, keskin diş yok; ağzını ısırmıyor", "Protezi yok, ülserin yanında keskin bir diş yok, ağzını ısırmıyor. Tahmininizi telefondan girin; cevabı sekiz maddenin sonunda açacağım."),
], soruAc="W1"))
S.append(SORU("Günün vakası: tahminin ne?", "W1", "Dağılımı gösteriyorum, yorum yok. Sekiz maddenin sonunda hastanın söylemediği bir şeyi ve biyopsi sonucunu öğreneceğiz.", sure=35, devam=True,
              gorsel=[F(I("n5-21.jpg"))]))

S.append({"tip": "kutular", "baslik": "Dersin planı: dört grup",
          "kutular": [
              {"baslik": "1 · Bakteriler", "ton": "koyu", "maddeler": ["İmpetigo, erizipel, kızıl, difteri", "Noma, kedi tırmığı", "Tüberküloz, sifiliz", "Aktinomikoz"]},
              {"baslik": "2 · Mantar ve parazitler", "ton": "mor", "maddeler": ["Kandidiyazisin biçimleri", "Mukormikoz, aspergilloz", "Leishmaniasis, toksoplazmoz"]},
              {"baslik": "3 · Virüsler", "ton": "pembe", "maddeler": ["Herpes, su çiçeği, zona", "EBV, CMV, kızamık, kızamıkçık", "Herpanjina, el-ayak-ağız", "HIV ve AIDS"]},
              {"baslik": "4 · Fiziksel ve kimyasal yaralanmalar", "ton": "mor", "maddeler": ["Isırma, sürtünme, travmatik ülser", "Yanıklar, kimyasallar", "Kanser tedavisi", "Amalgam ve ilaç pigmentleri"]},
              {"baslik": None, "ton": "vurgu", "maddeler": ["Her hastalıkta aynı üç soru: **ağızda nerede**, **kimde**, **mikroskopta ne görülür**."]}],
          "adimlar": [{"sure": 9, "not": "Birinci grup bakteriler: deri ve boğaz enfeksiyonlarından tüberküloz ve sifilize."},
                      {"sure": 8, "not": "İkinci grup mantarlar ve iki parazit."},
                      {"sure": 8, "not": "Üçüncü grup virüsler; herpes ailesi ve HIV."},
                      {"sure": 8, "not": "Dördüncü grup yaralanmalar: ısırmadan kimyasal yanığa, ışından amalgama."},
                      {"sure": 8, "not": "Her hastalıkta üç soru soracağız: ağızda nerede, kimde, mikroskopta ne var."}]})

SER = {"ad": "Dört grup", "gruplar": ["1 Bakteri", "2 Mantar ve parazit", "3 Virüs", "4 Yaralanma"]}

# ---------------- grup 1 ----------------
S.append(ADIM("Deri ve boğaz enfeksiyonları", [
    M("Ağız ve burun çevresinde bal renkli kabuklar; S. aureus ve streptokok", "İmpetigo çocukta ağız ve burun çevresinde bal renkli, kabuklu, sızıntılı lezyonlar yapar; etken Staphylococcus aureus ve A grubu streptokok. Uçukla karışır.", ust="İmpetigo", g=F(I("n5-1.jpg"), "Dudak ve deride bal renkli kabuk")),
    M("Yüzde sınırları belirgin, sıcak, kırmızı şişlik; diş kaynaklı selülitle karışır", "Erizipel streptokokun yaptığı yüzeysel bir deri enfeksiyonu: sınırları belirgin, sıcak, kırmızı, ağrılı şişlik. Diş kaynaklı selülitle karışır.", ust="Erizipel", g=F(I("n5-3.jpg"), "Yanakta kırmızı, şiş alan")),
    M("Tonsillit, döküntü; dil önce beyaz, sonra kırmızı: çilek dil", "Kızıl A grubu beta hemolitik streptokokun toksiniyle olur: boğaz enfeksiyonu, kıvrımlarda yoğun döküntü. Dil önce beyaz kaplı, sonra papillaları kızarıp şişer: çilek dil. DUS sorar.", ust="Kızıl", g=F(I("n5-5.jpg"), "Çilek dil")),
    M("Tonsil ve farenkste zor kalkan gri-beyaz zar; kaldırınca kanar; toksin felç yapabilir", "Difteride tonsil ve farenkste gri-beyaz, zor kalkan bir zar oluşur; kaldırınca kanar. Toksin kalp kasını ve sinirleri etkileyebilir. Aşıyla nadirleşti.", ust="Difteri", g=F(I("r_difteri.jpg"), "Tonsilde zar")),
], serit=[1], dus=True))

S.append(ADIM("Noma ve kedi tırmığı hastalığı", [
    M("Yetersiz beslenen, bağışıklığı zayıf çocukta yüzü yıkan hızlı nekroz", "Noma, yetersiz beslenen ve bağışıklığı zayıf çocukta ağız florasının yaptığı, hızla yüze yayılan bir nekroz. Çoğu nekrotizan ülseratif gingivitle başlar.", ust="Noma", g=F(I("n5-33.jpg"), "Yanakta siyah nekroz")),
    M("Çoğu nekrotizan ülseratif gingivitle başlar; beslenme düzeltilir, penisilin verilir", "Tedavi beslenmenin ve genel durumun düzeltilmesi, penisilin ve ölü dokunun temizlenmesi. Neville'in örnek sorusu: noma çoğu zaman hangi enfeksiyonun ilerlemesidir? Nekrotizan ülseratif gingivit."),
    M("Kedi tırmığından birkaç hafta sonra bölgesel lenf nodu büyür; Bartonella", "Kedi tırmığı hastalığında tırmık yerinde papül, birkaç hafta sonra bölgesel lenf nodu büyür. Yüz tırmalanmışsa submandibuler nod büyür ve ayırıcı tanıya pek çok hastalık girer. Etken Bartonella.", ust="Kedi tırmığı", g=F(I("n5-38.jpg"), "Submandibuler lenf nodu")),
    M("Lenf nodunda ortası apseli granülom; gümüş boyası bakteriyi gösterir", "Lenf nodu biyopsisinde ortası apseli, çevresi epiteloid histiyositli granülom; Warthin-Starry gibi gümüş boyaları bakteriyi gösterir."),
], serit=[1], opsiyonel=True))

S.append(ADIM("Patoloğun notu: granülom görürsen", [
    M("İyileşmeyen ülser ya da kitlede biyopsi: kanser yoksa granülom aranır", "İki haftada iyileşmeyen ülser ya da açıklanamayan kitlede biyopsi alırız. Kanser çıkmazsa patolog granülom arar; granülom bir tanı değil, bir tepki biçimi.",
      g=[F(I("n5-25.jpg"), "Granülom"), {"not": {"baslik": "biyopsiyi ikiye böl", "metin": "Enfeksiyon düşünüyorsan bir parça **taze**, serum fizyolojikle ıslatılmış gazlı bezde mikrobiyolojiye (kültür); kalanı **formaline**. Formaline giren doku kültüre gidemez."}}]),
    M("Granülomun nedeni: tüberküloz, derin mantar, sifiliz, kedi tırmığı, sarkoidoz, yabancı cisim, Crohn", "Granülomun nedenleri: tüberküloz, derin mantar, üçüncül sifiliz, kedi tırmığı, sarkoidoz, yabancı cisim ve Crohn hastalığı. Hepsi mikroskopta birbirine benzer."),
    M("Patolog özel boya ister: Ziehl-Neelsen, PAS, gümüş; ama kültür olmadan tür belli olmaz", "Patolog özel boyalar ister: basil için Ziehl-Neelsen, mantar için PAS ve gümüş boyası. Ama türü ve ilaç duyarlılığını kültür söyler; kültür ancak taze dokudan yapılır."),
    M("Enfeksiyon düşünüyorsan biyopsiyi ikiye böl: taze parça kültüre, kalanı formaline", "Akılda kalsın: enfeksiyon düşünüyorsanız biyopsiyi ikiye bölün. Bir parça taze, serum fizyolojikle ıslatılmış gazlı bezde mikrobiyolojiye; kalanı formalinde patolojiye. İstek formuna öyküyü yazın: öksürük, ateş, kilo kaybı, bağışıklık durumu.", ust="Akılda kalsın"),
], serit=[1]))

# ---------------- grup 2 ----------------
S.append(ADIM("Kandidiyazisin biçimleri", [
    M("Psödomembranöz: silinen beyaz plak; altı kırmızı, kanamaz", "Psödomembranöz kandidiyazis en bilinen biçim: süt kesiği gibi, silinen beyaz plaklar; altı kırmızı ama kanamaz. Kanıyorsa altta başka bir hastalık vardır. Yenidoğanda pamukçuk.", ust="Psödomembranöz", g=F(I("n6-2.jpg"), "Silinen plak, kırmızı zemin", sigdir=True)),
    M("Eritematöz: antibiyotikten sonra yanan, kırmızı dil; dil sırtında orta romboid glossit", "Eritematöz kandidiyazis beyazdan daha sık ama gözden kaçar: geniş spektrumlu antibiyotikten sonra yanan, kırmızı, papillaları silinmiş dil. Dil sırtının ortasındaki eşkenar dörtgen kırmızı alan, orta romboid glossit, de kandida.", ust="Eritematöz", g=F(I("n6-4.jpg"), "Orta romboid glossit")),
    M("Protez stomatiti ve ağız köşesinde keilit", "Protez altında kırmızılık, yani protez stomatiti, ve ağız köşesindeki çatlak, angular keilit. Protez gece çıkarılır ve temizlenir.", ust="Protez ve köşe", g=[F(I("n6-9.jpg"), "Protez stomatiti"), F(I("n6-7.jpg"), "Angular keilit")]),
    M("Kronik hiperplastik: silinmeyen beyaz plak, ön yanakta; antifungalden sonra kalırsa biyopsi", "Kronik hiperplastik kandidiyazis silinmez ve lökoplakiden ayırt edilemez; genellikle yanağın önünde, ağız köşesinin hemen arkasında. Antifungalden sonra tamamen geçerse tanı doğrulanır; kalırsa biyopsi.", ust="Hiperplastik", g=F(I("n6-12.jpg"), "Ön yanakta silinmeyen plak")),
    M("Mikroskopta hifalar parakeratin içinde; PAS ve GMS ile görünür", "Biyopside hifalar yüzeydeki parakeratin içine gömülüdür; altında nötrofil kümeleri olabilir. PAS'ta pembe-mor, GMS gümüş boyasında siyah görünürler.", ust="Mikroskop", g=F(I("n6-17.jpg"), "PAS: hifalar")),
], serit=[2], dus=True))

S.append(ADIM("Mukormikoz, aspergilloz ve derin mantarlar", [
    M("Mukormikoz: geniş, bölmesiz, dik açılı hifa; damar invazyonu, nekroz", "Tekrar edelim: mukormikozda hifalar geniş, bölmesiz ve dik açıyla dallanır; damarı tıkar, doku ölür. Bilgisayarlı tomografide sinüs dolu ve kemik duvarlar silik; kanserle karışabilir.", ust="Mukormikoz", g=[F(I("n6-34.jpg"), "Sinüste dolgunluk, silik duvar"), F(I("n6-35.jpg"), "Bölmesiz hifa")]),
    M("Aspergilloz: kandidadan sonra en sık fırsatçı mantar; ince, bölmeli, dar açılı hifa", "Aspergilloz kandidadan sonra en sık fırsatçı mantar enfeksiyonu. Hifalar ince, bölmeli ve dar açıyla dallanır; o da damara girebilir.", ust="Aspergilloz", g=F(I("n6-39.jpg"), "Bölmeli hifalar")),
    M("Sağlıklı kişide sinüste mantar topu ya da alerji; üst arka dişte kanal tedavisi ya da çekimden sonra sinüs enfeksiyonu", "Sağlıklı kişide aspergillus sinüste mantar topu ya da alerjik sinüzit yapar. Üst arka bölgede kanal tedavisi ya da çekimden sonra sinüs enfeksiyonu şeklinde de karşınıza çıkabilir. Bağışıklığı zayıf hastada diş etinde ağrılı, mor şişlik ve nekroz.", g=F(I("n6-36.jpg"), "Sağ maksiller sinüste mantar topu")),
    M("Histoplazmoz: AIDS'te en sık derin mantar; ağızda sert kenarlı, kronik ülser", "Histoplazmoz akciğerden yayılan endemik bir mantar; AIDS'te en sık görülen derin mantar enfeksiyonu. Ağızda sert, kabarık kenarlı, kronik bir ülser yapar: yine kanser taklitçisi.", ust="Histoplazmoz"),
], serit=[2]))

S.append(ADIM("Parazitler: leishmaniasis ve toksoplazmoz", [
    M("Leishmaniasis (şark çıbanı): tatarcık sineğiyle bulaşır; bizde doğu ve güneydoğuda sık", "Leishmaniasis tatarcık sineğinin ısırığıyla bulaşan bir protozoon hastalığı; ülkemizde doğu ve güneydoğuda sık. Deride kabuklu, ortası ülserli yara; dudak tutulabilir.", ust="Leishmaniasis", g=F(I("n6-42.jpg"), "Damakta ülser ve granülomatöz büyüme")),
    M("Parazit makrofaj içinde: Leishman-Donovan cisimcikleri; Giemsa ile daha belirgin", "Biyopside makrofajların içinde küçük, noktalı parazitler görülür: Leishman-Donovan cisimcikleri. Giemsa boyası belirginleştirir."),
    M("Toksoplazmoz: kedi ve çiğ et; boyunda lenf nodu; gebelikte bebeğe geçer", "Toksoplazmozun ana konağı kedi; çiğ et yemek de bulaştırır. Sağlıklı erişkinde çoğu zaman boyunda lenf nodu büyümesi; gebelikte bebeğe geçerse körlük ve zekâ geriliği yapabilir.", ust="Toksoplazmoz"),
], serit=[2], opsiyonel=True))

Q.append(MCQ("W2", "DUS Molası 1/2", "Hutchinson kesicileri hangisiyle ilişkilidir?",
             ["Difteri", "Gebelikte gonore", "Doğuştan sifiliz", "Lepra", "Kedi tırmığı hastalığı"], 2,
             "Hutchinson kesicileri, dut azılar, interstisyel keratit ve sekizinci sinir sağırlığı doğuştan sifilizin bulgularıdır."))
Q.append(MCQ("W3", "DUS Molası 2/2", "Rinoserebral mukormikoz klasik olarak hangisiyle ilişkilidir?",
             ["Kokain kullanımı", "Aynı taraflı zona", "Kanal tedavisinde taşkın dolgu", "Kontrolsüz diyabet", "Hiçbiri"], 3,
             "Ketoasidozdaki kontrolsüz diyabet serumdaki serbest demiri artırır; mukor mantarları demirle çoğalır. Demir şelatörü alan talasemi hastası da risk altındadır."))
S.append(SORU("DUS Molası 1/2", "W2", "Neville'in kitap sonundaki örnek sınav sorularından. 30 saniye. (Sonuç.) Doğuştan sifiliz."))
S.append(SORU("DUS Molası 2/2", "W3", "(Sonuç.) Kontrolsüz diyabet. Ketoasidoz demiri serbest bırakır; mantar demirle beslenir."))
S.append({"tip": "liderlik", "baslik": "Ara liderlik: ilk 5", "sure": 15, "not": "On saniye: ilk beş. (→ ile devam.)", "ilk": 5})

# ---------------- grup 3 ----------------
S.append(ADIM("Su çiçeği ve zona: aynı virüs", [
    M("İlk enfeksiyon su çiçeği; virüs duyu ganglionunda saklanır, yıllar sonra zona olarak çıkar", "Varisella zoster virüsü çocukta su çiçeği yapar, sonra duyu ganglionunda saklanır. Yıllar sonra, yaşlıda ya da bağışıklığı zayıflayınca zona olarak geri gelir.", g=F(I("n7-18.jpg"), "Zona: yüzün bir yarısında veziküller")),
    M("Zona tek taraflı, bir dermatom boyunca; orta hatta durur", "Zona tek taraflıdır ve bir sinirin alanını izler; orta hatta keskin biçimde durur. Tek taraflı deri döküntüsü DUS'ta zonayı sorar."),
    M("Önce ağrı gelir: diş ağrısı sanılabilir; sonra ağız içinde aynı tarafta veziküller", "Döküntüden günler önce o bölgede ağrı başlar; trigeminal dallarda bu diş ağrısı sanılabilir ve yanlış diş tedavisi yapılabilir. Sonra aynı tarafta yanak ve damakta veziküller.", g=F(I("n7-20.jpg"), "Sağ damakta veziküller, orta hatta duruyor")),
    M("İyileşince ağrı sürebilir: postherpetik nevralji. Bağışıklığı zayıfta kemik nekrozu, diş kaybı", "Lezyonlar iyileşse de ağrı aylarca sürebilir: postherpetik nevralji. Bağışıklığı zayıf hastada çene kemiğinde nekroz ve diş kaybı bile görülebilir. Antiviral erken başlanmalı.", ust="Akılda kalsın"),
], serit=[3], dus=True))

S.append(ADIM("Damağa ve yanağa bak: virüslerin ipuçları", [
    M("Enfeksiyöz mononükleoz (EBV): tonsillit, boyunda lenf nodları, yumuşak damakta peteşi", "Enfeksiyöz mononükleozun etkeni EBV; öpüşme hastalığı. Genç erişkinde ateş, tonsillit, boyunda zincir gibi lenf nodları; erken bulgu yumuşak damakta peteşiler.", ust="EBV", g=F(I("n7-22.jpg"), "Yumuşak damakta peteşi")),
    M("Kızamık: döküntüden önce yanakta kırmızı zeminde beyaz noktalar (Koplik)", "Kızamıkta döküntüden bir iki gün önce yanak mukozasında kırmızı zeminde küçük beyaz noktalar görülür: Koplik lekeleri. Tanıyı ağızdan siz koyabilirsiniz.", ust="Kızamık", g=F(I("n7-29.jpg"), "Koplik lekeleri")),
    M("Kızamıkçık: damakta küçük kırmızı papüller (Forchheimer); gebelikte bebeğe zarar", "Kızamıkçık hafif seyirli ama gebelikte bebekte sağırlık, katarakt ve kalp kusuru yapar. Damakta küçük koyu kırmızı papüller: Forchheimer bulgusu.", ust="Kızamıkçık"),
    M("Herpanjina: yalnız arka ağızda; el-ayak-ağız: ön ağızda ülser + el ve ayakta vezikül", "Koksaki virüsleri iki tablo yapar. Herpanjina yalnız ağzın arkasında, yumuşak damak ve tonsil çevresinde küçük ülserler. El-ayak-ağız hastalığında ağzın önünde ülserler ve elde, ayakta veziküller.", ust="Koksaki", g=F(I("n7-24.jpg"), "Herpanjina: yumuşak damakta ülserler")),
    M("CMV: bağışıklığı zayıfta kronik ülser; mikroskopta 'baykuş gözü' hücreler", "Sitomegalovirüs bağışıklığı zayıf hastada iyileşmeyen ülser yapar, çoğu zaman herpesle birlikte. Mikroskopta damar ve kanal hücrelerinde iri, baykuş gözü gibi içe kapanımlar. Kabakulak ise iki taraflı parotis şişliği.", ust="CMV"),
], serit=[3], dus=True))

S.append(ADIM("HIV: diş eti, lenf nodu ve tümörler", [
    M("Diş eti kenarında kırmızı bant (lineer diş eti eritemi); hızlı ilerleyen nekrotizan periodontit", "HIV'li hastada diş eti kenarında plakla açıklanamayan kırmızı bir bant görülebilir: lineer diş eti eritemi. Kontrolsüz hastada nekrotizan periodontit hızla kemik kaybettirir.", g=[F(I("n7-46.jpg"), "Diş eti kenarında kırmızı bant"), F(I("n7-49.jpg"), "Nekrotizan periodontit")]),
    M("Kalıcı lenf nodu büyümesi; tükürük bezinde kistler, ağız kuruluğu", "Üç aydan uzun süren yaygın lenf nodu büyümesi, tükürük bezlerinde lenfoepitelyal kistler ve ağız kuruluğu da HIV'in baş-boyun bulguları."),
    M("Lenfoma riski artar: ağızda kırmızı, ülserli kitle", "Kaposi sarkomundan sonra riski en çok artan tümör lenfoma. Ağızda hızla büyüyen kırmızı, ülserli bir kitle olarak görülür; ayrıntısı ikinci derste.", g=F(I("n7-45.jpg"), "HIV ile ilişkili lenfoma")),
    M("Bir aydan uzun süren herpes, HPV siğilleri, büyük aftlar: hepsi biyopsiye değer", "Bir aydan uzun süren herpes ülseri AIDS tanımlayan bir bulgu. Çok sayıda HPV siğili, olağandışı büyük aftlar da görülür; tedaviye yanıt vermeyen ülserde biyopsi alın, altından CMV ya da derin mantar çıkabilir."),
], serit=[3], opsiyonel=True))

# ---------------- grup 4 ----------------
S.append(ADIM("Isırma, sürtünme ve travmatik ülser", [
    M("Linea alba: yanakta dişlerin kapanış hizasında beyaz çizgi; zararsız", "Linea alba yanakta, dişlerin kapanış hizasında uzanan beyaz bir çizgi; sürtünmeye bağlı keratoz, zararsız.", ust="Linea alba", g=F(I("n8-1.jpg"), "Kapanış hizasında beyaz çizgi")),
    M("Yanak ısırma (morsicatio): iki taraflı, pütürlü, parçalı beyaz alan", "Kronik yanak ve dudak ısırması iki taraflı, pütürlü, yer yer kırmızı alanlı beyaz değişiklik yapar. Mikroskopta kalın, parçalı keratin ve yüzeyde bakteriler.", ust="Morsicatio", g=F(I("n8-2.jpg"), "Yanakta parçalı beyaz alan")),
    M("Travmatik ülser: nedeni kaldır, 2 hafta izle; iyileşmezse biyopsi", "Travmatik ülserde neden bulunur ve kaldırılır: keskin diş, protez, ısırma. İki haftada iyileşmezse biyopsi alınır; açılıştaki hastamız da travmatik ülser sanılabilirdi.", ust="Travmatik ülser", g=F(I("n8-5.jpg"), "Yanakta iyi sınırlı ülser")),
    M("Travmatik granülom (eozinofilli): en sık dilde, kabarık, haftalarca süren ülser", "Travmatik ülseratif granülom, stromada eozinofillerle giden derin bir ülser; en sık dilde, kabarık kenarlı ve haftalarca sürer. Klinik olarak kansere benzer; biyopsiden sonra çoğu iyileşir.", g=F(I("n8-7.jpg"), "Dilde kabarık ülser")),
], serit=[4], dus=True))

S.append(ADIM("Yanıklar ve kimyasallar: diş hekiminin elindekiler", [
    M("Dişin yanına konan aspirin: silinen beyaz nekroz; kandida ve lökoplakiyle karışır", "Diş ağrısına aspirini dişin yanına koyan hasta: mukozada silinebilen beyaz nekroz, altı kırmızı. Kandida ya da lökoplaki sanılabilir; öykü tanıyı koyar.", ust="Aspirin", g=F(I("n8-15.jpg"), "Yanakta aspirin yanığı")),
    M("Fenol, hipoklorit, formokrezol, hidrojen peroksit, beyazlatma bantları: nekroz", "Diş hekimliği malzemeleri de yakar: fenol, sodyum hipoklorit, formokrezol, yüzde üçün üstündeki hidrojen peroksit ve beyazlatma bantları. Hipoklorit kökün ucundan taşırsa yumuşak dokuda yaygın nekroz ve şişlik olur.", g=F(I("n8-17.jpg"), "Fenol yanığı")),
    M("Gümüş nitrat afti dağlar, ağrıyı keser ama yarayı büyütür: kullanılmaz", "Gümüş nitrat aftte sinir uçlarını yaktığı için ağrıyı hemen keser ama doku hasarını büyütür; kullanılmamalı."),
    M("Elektrik yanığı: %90'ı 4 yaş altında, ağız köşesinde; 4. günden sonra dudak arteri kanayabilir", "Elektrik yanığı çocuklarda en sık ağızda; yüzde 90'ı dört yaşından önce, kablo ısırılınca. Ağız köşesinde ağrısız, kömürleşmiş sarı alan. Dördüncü günden itibaren ölü doku ayrılırken dudak arteri kanayabilir; aileyi uyarın.", ust="Elektrik", g=F(I("n8-11.jpg"), "Ağız köşesinde elektrik yanığı")),
], serit=[4]))

S.append(ADIM("Anestezik nekrozu ve kanser tedavisinin izleri", [
    M("Damağa hızlı, bol anestezik: birkaç gün sonra sınırlı, derin, yavaş iyileşen ülser", "Kemiğe sıkı yapışık damak mukozasına hızlı ve bol anestezik verilirse, özellikle adrenalinliyse, birkaç gün sonra sınırlı, derin bir ülser çıkar ve yavaş iyileşir. Tükürük bezi dersindeki nekrotizan sialometaplaziyi hatırlayın.", ust="Anestezik", g=F(I("r_anestezik.jpg"), "Damakta enjeksiyon yerinde ülser")),
    M("Kemoterapi ve ışın: mukozit, kanama, tat kaybı, kandida ve herpes", "Kemoterapi ve ışın tümörle birlikte ağız mukozasını da yaralar: mukozit, kanama, tat kaybı; kandida ve herpes kolay yerleşir.", ust="Kanser tedavisi", g=F(I("n8-22.jpg"), "Işın mukoziti", sigdir=True)),
    M("Işın tükürük bezini kurutur: diş boyunlarında hızlı çürük; flor ve sıkı takip", "Işın tükürük bezlerini kurutur; kuruluk diş boyunlarında hızlı, yaygın çürük yapar. Bu çürüğün nedeni ışının dişe değil, tükürüğe etkisi. Flor ve sık kontrol.", g=F(I("n8-24.jpg"), "Işın sonrası boyun çürükleri")),
    M("Çiğneme kaslarında fibroz: ağız açılamaz (trismus)", "Çiğneme kaslarında fibroz gelişirse ağız açılmaz; trismus. Egzersiz erken başlanır."),
], serit=[4], opsiyonel=True))

S.append(ADIM("Ağızda gri-mavi leke: amalgam dövmesi ve ilaçlar", [
    M("En sık dışarıdan gelen pigment: diş eti, alveol, ağız tabanında gri-mavi makül; yanında dolgu", "Ağızda dışarıdan gelen en sık pigment amalgam dövmesi: diş eti, alveol mukozası ya da ağız tabanında gri-mavi, düz bir leke; yanında ya da eskiden orada amalgam dolgu var.", ust="Amalgam", g=F(I("n8-53.jpg"), "Alveolde gri-mavi leke", sigdir=True)),
    M("Grafide parçacık görünürse yeter; görünmüyorsa biyopsi: melanomu dışla", "Grafide radyoopak parçacık görünüyorsa tanı için yeter. Görünmüyorsa biyopsi alın; ağızdaki melanom da gri-mavi ya da siyah bir leke olarak başlayabilir.", g=F(I("n8-56.jpg"), "Bağ dokusunda siyah parçacıklar")),
    M("Minosiklin kemiği ve diş etini gri-mavi boyar; klorokin damağı", "İlaçlar da boyar: minosiklin alveol kemiğini boyar, diş eti gri-mavi görünür; klorokin ve hidroksiklorokin damakta gri pigment yapar. DUS ikisini de sorar.", ust="İlaç", g=F(I("n8-67.jpg"), "Minosiklin: alveolde gri-mavi renk")),
    M("Sigara melanozu: ön alt diş etinde kahverengi pigment; sigara bırakılınca solar", "Sigara içenlerde ön alt diş etinde kahverengi melanin pigmenti artar; sigara bırakılınca yavaş yavaş solar.", ust="Sigara", g=F(I("n8-66.jpg"), "Ön diş etinde kahverengi pigment")),
], serit=[4], dus=True))

Q.append({"id": "W4", "type": "MATCH", "label": "Patolog gibi düşün", "scored": True, "q": "Her hastalığı mikroskopta göreceğin bulguyla eşleştir.",
          "left": ["Herpes simpleks", "Tüberküloz", "Mukormikoz", "Aktinomikoz"],
          "right": ["Nötrofille çevrili ışınsal koloni", "Balonlaşma, çok çekirdekli epitel hücresi", "Geniş, bölmesiz hifa; damar invazyonu", "Kazeöz nekrozlu granülom"],
          "key": ["Balonlaşma, çok çekirdekli epitel hücresi", "Kazeöz nekrozlu granülom", "Geniş, bölmesiz hifa; damar invazyonu", "Nötrofille çevrili ışınsal koloni"],
          "exp": "Herpes epitel hücrelerini balonlaştırır ve birleştirir; tüberküloz kazeöz granülom yapar; mukor geniş, bölmesiz hifalarla damara girer; aktinomikoz nötrofillerle çevrili ışınsal koloniler oluşturur.", "t": 60})
S.append(SORU("Patolog gibi düşün", "W4", "Bugünkü dört hastalığın mikroskobu. Eşleştirin. (Sonuç.) Herpes balonlaşma, tüberküloz kazeöz granülom, mukor bölmesiz hifa, aktinomikoz ışınsal koloni.", sure=55))

# ---------------- vakaya dönüş ----------------
S.append(ADIM("Günün vakası: hastanın söylemediği", [
    M("İki aydır öksürüyor; geceleri terliyor, 5 kg vermiş", "Günün vakasına döndük. Sorunca anlattı: iki aydır öksürüyor, geceleri terliyor ve beş kilo vermiş.", g=F(I("n5-21.jpg"), "Dilin alt yüzünde ülser")),
    M("Ülserden insizyonel biyopsi: kazeöz nekrozlu granülomlar, Langhans dev hücreleri", "Ülserin kenarından insizyonel biyopsi alındı. Rapor: kazeöz nekrozlu granülomlar ve Langhans dev hücreleri; displazi ve karsinom yok.", g=F(I("n5-25.jpg"), "Biyopsi: kazeöz granülom")),
    M("Ziehl-Neelsen boyasında tek tük kırmızı basil", "Ziehl-Neelsen boyasında tek tük kırmızı basil görüldü.", g=F(I("n5-26.jpg"), "Ziehl-Neelsen")),
], ))
Q.append({"id": "W5", "type": "POLL", "label": "Vakaya dönüş: şimdi ne diyorsun?", "q": "Öksürük, gece terlemesi ve biyopsi sonucundan sonra en olası tanı?", "scored": False,
          "img": I("n5-21.jpg"), "opts": VAKA, "a": 1, "compare": "W1", "t": 45})
S.append(SORU("Vakaya dönüş: şimdi ne diyorsun?", "W5", "Aynı soru, aynı şıklar. Ders başındaki tahmininizle şimdiki dağılımı karşılaştırıyorum.", sure=35, gorsel=[F(I("n5-25.jpg"))]))
S.append(ADIM("Tanı: tüberküloz", [
    M("Yer ve görünüm: dilde kronik, ağrılı ülser + lenf nodu: kanseri taklit eder", "Kanıtları sırayla koyalım. Dilde kronik, ağrılı ülser ve lenf nodu: ilk akla gelen karsinomdu ve biyopsi bunun için alındı.", ust="Klinik", g=F(I("l17-37.jpg"), "Dilde tüberküloz ülseri")),
    M("Öykü: öksürük, gece terlemesi, kilo kaybı: akciğer tüberkülozu", "Öykü akciğeri gösteriyor: öksürük, gece terlemesi, kilo kaybı. Ağız lezyonu akciğerdeki hastalıktan ikincil.", ust="Öykü"),
    M("Biyopsi: kazeöz granülom, Ziehl-Neelsen pozitif", "Biyopsi kazeöz granülom gösterdi, Ziehl-Neelsen basili yakaladı.", ust="Biyopsi"),
    M("Yönetim: akciğer grafisi, balgam, göğüs hastalıkları; maske; dört ilaçla tedavi", "Hasta göğüs hastalıklarına yönlendirilir: akciğer grafisi, balgam incelemesi ve kültür. Aktif hastalık bulaşıcıdır; tedavi bitene kadar ertelenebilecek diş işlemleri ertelenir, zorunlu işlemde maske. Ağızdaki ülser ilaçlarla iyileşir.", ust="Yönetim"),
]))

# ---------------- kapanış ----------------
Q.append({"id": "W6", "type": "WORDCLOUD", "label": "Çıkış bileti", "q": "Bu derste en çok kafanı karıştıran konu hangisiydi? (Tek kelime ya da kısa ifade)", "scored": False, "t": 45})
S.append(SORU("Çıkış bileti", "W6", "Kelime bulutu. Hangi konu kafanızı karıştırdı? İkinci dersin başında en büyük kelimeye bir cümleyle cevap vereceğim.",
              aciklama="Tek kelime ya da kısa ifade. İkinci dersin başında en büyük kelimeye cevap veriyorum."))
S.append({"tip": "liderlik", "baslik": "Liderlik tablosu", "sure": 20, "not": "Liderlik tablosu. İlk üçü alkışlayalım. Eşit puanda hızlı olan önde."})
S.append({"tip": "kaynaklar", "baslik": "Kaynaklar ve evde tekrar", "sure": 10,
          "maddeler": ["Neville BW, Damm DD, Allen CM, Chi AC. *Oral and Maxillofacial Pathology.* 5. baskı. Elsevier; 2024. Bölüm 5–8: bakteri, mantar ve protozoon, virüs enfeksiyonları; fiziksel ve kimyasal yaralanmalar.",
                       "Laskaris G. *Color Atlas of Oral Diseases.* 4. baskı. Thieme; 2017. (Klinik fotoğraflar)",
                       "Kahyaoğlu Akkaya Z. Ağız ve çevre dokularını etkileyen enfeksiyon hastalıkları ve çevresel yaralanmalar. Fakülte ders notu (sıra ve bazı görseller)."],
          "quizMetni": "Neville'in bölüm 5–8 örnek sınav soruları, Türkçe, cevap açıklamalı.", "quizAdres": "olgunak.github.io/lam-basinda/quiz",
          "cagri": "Sınava kadar isteyen quizi çözsün; slaytlar indirme sayfasında.",
          "not": "Kaynaklar burada. Evde tekrar için quiz: Neville'in örnek sınav soruları Türkçe, cevap açıklamalı. Şimdi kısa ara; ikinci ders hematolojik hastalıklar. İkinci derse geçince telefondaki 'Sıradaki derse geç' düğmesine dokunun."})

D = {"id": "M5", "baslik": "Ağız ve Çevre Dokularını Etkileyen Enfeksiyonlar ve Çevresel Yaralanmalar", "kisa": "Enfeksiyonlar ve Yaralanmalar",
     "tarih": "1 Aralık 2026", "surum": "1", "cerceve": "Dört grup: bakteri, mantar ve parazit, virüs, yaralanma", "serit": SER,
     "cta": "Sınava kadar isteyen Neville'in örnek sorularını Türkçe quiz olarak çözsün: olgunak.github.io/lam-basinda/quiz.",
     "quiz": "../quiz/#ey", "sorular": Q, "slaytlar": S}
B = {
 1: ("Herpeste tedavi", MCQ("B1", "Ana madde 1: herpeste tedavi", "Ateşli, diş etleri şiş ve ağızda yaygın ülserleri olan 3 yaşında çocuk; belirtiler 2 gün önce başlamış. En uygun yaklaşım?",
     ["Geniş spektrumlu antibiyotik", "Topikal steroid", "İlk 3 günde başlandığı için asiklovir; sıvı ve ağrı kontrolü", "Diş eti biyopsisi", "Ülserleri gümüş nitratla dağlamak"], 2,
     "Primer herpetik gingivostomatitte asiklovir ilk 3 günde başlanırsa süreyi ve virüs saçılımını kısaltır; asıl tedavi sıvı ve ağrı kontrolüdür. Steroid virüsü yayar, antibiyotik etkisizdir.")),
 2: ("Kandidada sonraki adım", MCQ("B2", "Ana madde 2: kandidada sonraki adım", "Yanakta silinmeyen beyaz plak, 2 haftalık antifungal tedaviden sonra tamamen geçmedi. Sonraki adım?",
     ["Antifungali 6 ay sürdürmek", "Klorheksidinle izlem", "Biyopsi", "Lazerle biyopsisiz buharlaştırmak", "Bir yıl sonra kontrol"], 2,
     "Antifungalle geçmeyen silinmeyen beyaz plak lökoplaki ya da displazi olabilir; biyopsi alınır. Mikroskopta hifalar PAS ile görülür.")),
 3: ("Mukormikozda tedavi", MCQ("B3", "Ana madde 3: mukormikozda tedavi", "Biyopsiyle mukormikoz tanısı konan diyabetik hastada tedavi?",
     ["Oral flukonazol", "Uzun süreli penisilin", "Kültür sonucunu bekleyip izlem", "Geniş cerrahi debridman, yüksek doz amfoterisin B ve diyabetin düzeltilmesi", "Yalnız hiperbarik oksijen"], 3,
     "Mukormikoz acildir: ölü doku geniş debridmanla çıkarılır, amfoterisin B verilir ve ketoasidoz düzeltilir. Tedaviye rağmen hastaların %40–50'si ölür.")),
 4: ("Aktinomikozda mikroskop", MCQ("B4", "Ana madde 4: aktinomikozda mikroskop", "Çene açısındaki fistülden gelen akıntıda sarı granüller var. Biyopside ne beklenir?",
     ["Kazeöz nekrozlu granülom", "Nötrofillerle çevrili, ışınsal dallanan bakteri kolonisi", "Geniş, bölmesiz hifalar", "Çok çekirdekli epitel hücreleri", "Plazma hücresinden zengin iltihap"], 1,
     "Sülfür granülleri Actinomyces kolonileridir: ortası mor, kenarı ışınsal; çevresinde nötrofiller. Tedavi uzun süreli penisilin ve drenajdır.")),
 5: ("Tüberkülozda biyopsi", MCQ("B5", "Ana madde 5: tüberkülozda biyopsi", "Dil ülserinin biyopsisinde kazeöz granülom var, Ziehl-Neelsen boyasında basil görülmedi. Doğru yorum?",
     ["Tüberküloz dışlanır", "Tanı skuamöz hücreli karsinomdur", "Hasta yalnız izlenir", "Sarkoidoz kesinleşir", "Basil görülmemesi TB'yi dışlamaz; kültür, moleküler test ve akciğer grafisi istenir"], 4,
     "Ziehl-Neelsen basili olguların ancak %27–60'ında gösterir. Kazeöz granülomda TB araştırması sürer; kültür için taze doku gerekir.")),
 6: ("Sifiliste hasta yönetimi", MCQ("B6", "Ana madde 6: sifiliste hasta yönetimi", "İkincil sifilizin ağızdaki müköz plakları için doğru olan hangisidir?",
     ["Bulaştırıcı değildir", "En bulaştırıcı evredir; eldivensiz dokunulmaz, hasta seroloji ve penisilin tedavisi için yönlendirilir", "Antifungalle geçer", "Cerrahi olarak çıkarılır", "Kalıcıdır, kendiliğinden geçmez"], 1,
     "Müköz plaklarda spiroket boldur; hasta bu evrede en bulaştırıcıdır. Tanı serolojiyle konur, tedavi penisilindir.")),
 7: ("HIV düşündüren bulgu", MCQ("B7", "Ana madde 7: HIV düşündüren bulgu", "Sağlıklı görünen 24 yaşında hastada dil kenarında silinmeyen, dikey çizgili beyaz plak var. En doğru yaklaşım?",
     ["Antifungal verip izlemek", "Lazerle çıkarmak", "Normal varyasyon sayıp bırakmak", "Bağışıklık baskılanmasını düşünüp HIV testi önermek", "Biyopsiyi 6 ay ertelemek"], 3,
     "Dil kenarında silinmeyen, dikey çizgili plak kıllı lökoplakidir (EBV) ve bağışıklık baskılanmasına işaret eder; HIV testi önerilir.")),
 8: ("Osteonekrozdan korunma", MCQ("B8", "Ana madde 8: osteonekrozdan korunma", "Kemik metastazı için damardan zoledronik asit başlanacak meme kanseri hastası diş hekimine geliyor. En doğru plan?",
     ["Kurtarılamayacak dişleri ilaç başlamadan çekmek, ağzı tedaviye hazırlamak", "İlaç başladıktan sonra gereken çekimleri yapmak", "Bütün dişleri çekmek", "Antibiyotik vererek her çekimi güvenle yapmak", "Diş muayenesine gerek görmemek"], 0,
     "Antirezorptif ilaçtan ve ışından önce ağız temizlenir; sorunlu dişler önce çekilir. Tedavi başladıktan sonra her çekim osteonekroz riski taşır.")),
}
yeni_akis(D, "Ağızdaki enfeksiyon ve yaralanmaların çoğu yerinden ve öyküsünden tanınır; iki haftada iyileşmeyen lezyonu biyopsi kanserden ve granülomdan ayırır.",
          "Her hastalıkta üç soru soracağız: ağızda nerede, kimde ve mikroskopta ne görülür?",
          "Önce yer ve öykü: hasta kim, ne kullanıyor, nerede çıkmış? İyileşmeyen lezyonda biyopsi; enfeksiyon düşünüyorsan bir parça taze kültüre.", B)
yaz(D)
