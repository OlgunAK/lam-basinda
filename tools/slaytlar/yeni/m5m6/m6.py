# -*- coding: utf-8 -*-
# ESKİ/İLK KAYNAK: M5 ve M6 artık canli/dersler/kaynak/ JSON dosyalarından üretilir; bu betikler yalnız ilk sürümü yazdı.
"""M6 · Hematolojik ve Lenfoid Hastalıkların Ağız ve Çevre Dokularına Etkileri
(1 Aralık 2026, blok dersin ikincisi). Sıra fakültenin ders notunu izler; rakamlar Neville 5'ten.
Langerhans hücreli histiyositoz ders notunda yok; Neville'den eklendi."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ders import *

I = lambda f: "img/M6/" + f
S, Q = [], []

S.append({"tip": "kapak", "baslik": "Hematolojik ve Lenfoid Hastalıkların Ağız ve Çevre Dokularına Etkileri",
          "alt": "Anemiler, kanama bozuklukları, lösemi ve lenfomalar; sistemik ve nöromüsküler hastalıklar",
          "tarih": "1 Aralık 2026  ·  Uzm. Dr. M. Olgun Ak", "ust": "4. Sınıf Patoloji · Diş Hekimliği",
          "vaka": "17 yaşında erkek, üç haftadır diş etleri şiş ve kanıyor.",
          "gorsel": {"foto": I("n13-39.jpg")}, "kaynak": NEV, "sure": 60, "katilim": True, "numarasiz": True,
          "not": "Sağdaki görüntü bugünün tümörlerinden birinin mikroskobu; adını dersin ortasında söyleyeceğim. İlk dersten gelenler telefondaki 'Sıradaki derse geç' düğmesine dokunur; tekrar kod okutmak gerekmez. Herkes girince L ile kapatıp başlıyoruz."})
S.append({"tip": "bulut", "baslik": "Geçen dersin çıkış bileti", "bulut": {"q": "W6", "from": "prev"}, "sure": 20,
          "not": "Az önceki dersin sonunda en çok kafa karıştıran konuyu sormuştum; en büyük kelime bu. (Bir cümleyle cevapla.) Şimdi kan."})

S.append({"tip": "kutular", "baslik": "Bugün akılda kalacak 8 madde", "yazi": 46,
          "kutular": [
              {"ton": "koyu", "numara": 1, "maddeler": ["Kırmızı, düzleşmiş, yanan dil ve ağız köşesi çatlağı demir ya da B12 eksikliğini düşündürür.", "Talasemide büyüyen kemik iliği çeneleri genişletir ve sincap yüzü oluşturur.",
                                                          "Plakla açıklanmayan şiş, kanayan diş eti ve halsizlik akut lösemiyi düşündürür.", "Nedensiz peteşi ve kan bülü trombositopeninin ağızdaki işaretidir."]},
              {"ton": "mor", "numara": 5, "maddeler": ["Hemofilide çekimden sonra kanama durmaz; işlem hematologla planlanır.", "Damakta ağrısız, yumuşak, mor şişlik lenfoma olabilir; izlenmez, biyopsi alınır.",
                                                         "Çocukta hızla büyüyen çene ve sallanan dişler Burkitt lenfomayı düşündürür.", "Multipl miyelom çenede zımba deliği yapar; hastalar bisfosfonat alır."]}],
          "adimlar": [{"sure": 12, "not": "Bugün aklınızda kalması gereken sekiz madde. İlk dördü kırmızı kan hücreleri, beyaz kan hücreleri ve trombosit: ağız kanın aynası."},
                      {"sure": 12, "not": "Son dördü kanama bozukluğu ve üç tümör: lenfoma, Burkitt ve multipl miyelom. Her maddeden sonra telefondan iki soru."}]})

# 1 anemi
ana(S, Q, 1, "Demir ve B12 eksikliği: kırmızı, düz, yanan dil", "Demir ve B12 eksikliği", [
    M("Demir eksikliği: ağız köşesinde çatlak, dil papillalarında atrofi, yanma", "Beslenmeye bağlı en sık anemi demir eksikliği. Ağızda: ağız köşesinde çatlak, yani angular keilit, dil sırtında papilla kaybı ve yanma. Kandida da kolay yerleşir.",
      ust="Demir", g=F(I("l27-2.jpg"), "Ağız köşesinde çatlak")),
    M("Plummer-Vinson: demir eksikliği + yutma güçlüğü + kaşık tırnak; ağız ve yemek borusu kanseri riski", "Demir eksikliğine yutma güçlüğü ve kaşık tırnak eşlik ederse Plummer-Vinson sendromu; ağız, farenks ve yemek borusunda skuamöz hücreli karsinom riski artar.",
      g=F(I("n17-16.jpg"), "Dil sırtında yaygın papilla atrofisi")),
    M("B12 eksikliği: kırmızı, parlak, yanan dil; elde ayakta uyuşma", "B12 eksikliğinde, en sık pernisiyöz anemide, dil kırmızı, parlak ve yanar; hastaların yarısından fazlasında dil tutulur. Elde ayakta uyuşma, karıncalanma eşlik edebilir.",
      ust="B12", g=F(I("n17-18.jpg"), "Pernisiyöz anemide kırmızı, atrofik dil")),
    M("Mikroskopta atrofik epitel ve iri çekirdek: displazi sanılabilir", "Biyopside epitel incelir, çekirdekler büyür ve çekirdekçik belirginleşir; patolog bunu displazi sanabilir. İstek formuna aneminizi yazın.",
      g=F(I("n17-19.jpg"), "Atrofik epitel, iri çekirdekler")),
    M("Yanan, kırmızı, düz dil ve ağız köşesi çatlağında önce hemogram, ferritin, B12", "Akılda kalsın: yanan, kırmızı, düzleşmiş dil ve ağız köşesi çatlağı gördüğünüzde önce tam kan sayımı, ferritin ve B12 isteyin; kandidayı da düşünün. Biyopsi ilk adım değil.",
      ust="Akılda kalsın"),
], MCQ("A1", "Ana madde 1: demir ve B12 eksikliği", "Ağzında yanma yakınması olan 55 yaşında kadın. Dil sırtı kırmızı, parlak, papillaları silinmiş; ayaklarında karıncalanma var. İlk istenecek tetkik?",
       ["Dil sırtından biyopsi", "Tam kan sayımı ve B12 düzeyi", "Mantar kültürü", "Yama testi", "Panoramik grafi"], 1,
       "Kırmızı, atrofik, yanan dil ve uyuşma B12 eksikliğini düşündürür; önce tam kan sayımı ve B12 bakılır. Biyopsi ilk adım değildir; alınırsa atrofik epitel displazi sanılabilir."))

# 2 talasemi
ana(S, Q, 2, "Talasemi: kemik iliği büyür, çene genişler", "Talasemi ve orak hücre", [
    M("Talasemi majör (Akdeniz anemisi): ilk yılda ağır anemi; kemik iliği 30 kata kadar hızlanır", "Talasemide hemoglobin zinciri az yapılır; eritrositler birkaç günde parçalanır. Talasemi majörde ağır anemi ilk yılda ortaya çıkar ve kemik iliği normalin otuz katına kadar hızlı çalışır. Akdeniz anemisi bizde iyi bilinen bir hastalık.",
      ust="Talasemi", g=F(I("l27-6.jpg"), "Solukluk, diş dizisinde bozukluk")),
    M("Büyüyen ilik çeneleri genişletir: 'sincap yüzü', malokluzyon; grafide seyrek, ince trabekül", "Genişleyen kemik iliği çeneleri ağrısız büyütür: yanaklar dolgun, üst çene öne çıkar; buna sincap yüzü deniyor. Grafide çenede seyrek, ince trabeküller; dişler gecikmeli çıkar, malokluzyon olur.",
      g=F(I("n13-9.jpg"), "Panoramik ve tomografide genişlemiş çene", sigdir=True)),
    M("Kafatası grafisinde 'diken diken saç' görünümü", "Kafatası grafisinde kemik iliği dışa doğru büyür ve diken diken saç görünümü oluşur.",
      g=F(I("n13-10.jpg"), "Kafatasında diken diken saç", sigdir=True)),
    M("Orak hücre anemisi: çenede trabekül azalır; osteomiyelit, kemik infarktı, nedensiz pulpa nekrozu", "Orak hücre anemisinde ağız bulguları özgül değil: çenede trabekül azalır, kafatasında daha hafif bir diken diken görünüm olur; alt çenede osteomiyelit, kemik infarktı, uzun süren uyuşma ve nedensiz pulpa nekrozu görülebilir.",
      ust="Orak hücre", g=F(I("n13-8.jpg"), "Orak hücre: kafatasında trabekül değişikliği", sigdir=True)),
    M("Genişlemiş çene ve malokluzyonda talasemiyi sor; demir şelatörü alan hasta mukormikoz riski taşır", "Akılda kalsın: genişlemiş çene ve malokluzyonu olan çocukta talasemiyi sorun. Bu hastalar sık kan alır ve demir şelatörü kullanır; ilk dersten hatırlayın, demir şelatörü mukormikoz riskini artırır.",
      ust="Akılda kalsın"),
], MCQ("A2", "Ana madde 2: talasemi", "Hangisi çenelerde genişleme ve 'sincap yüzü' görünümüne yol açar?",
       ["Siklik nötropeni", "Hemofili A", "Hemofili B", "Polisitemi vera", "Talasemi majör"], 4,
       "Talasemi majörde aşırı çalışan kemik iliği çeneleri genişletir; yanaklar dolgunlaşır, üst çene öne çıkar. Kafatası grafisinde diken diken saç görünümü olur."))

# 3 lösemi
ana(S, Q, 3, "Lösemi: şiş, kanayan diş eti", "Lösemi", [
    M("Lösemik hücre diş etini doldurur: yaygın, süngerimsi, kanayan büyüme; en sık miyelomonositik tipte", "Lösemik hücreler diş etini doldurabilir: yaygın, süngerimsi, ağrısız, kolay kanayan bir büyüme. En sık akut miyeloid lösemilerin miyelomonositik ve monositik tiplerinde.",
      g=F(I("n13-17.jpg"), "Yaygın diş eti büyümesi")),
    M("Normal hücreler azalır: halsizlik, peteşi ve kendiliğinden diş eti kanaması, derin ülser ve enfeksiyon", "Kemik iliğini lösemik hücreler doldurunca normal hücreler azalır. Eritrosit azalır: halsizlik, solukluk. Trombosit azalır: damakta peteşi, kendiliğinden diş eti kanaması; özellikle 10 ila 20 binin altında. Nötrofil azalır: derin, gri tabanlı ülserler; kandida ve herpes.",
      g=F(I("l40-4.jpg"), "Monositik lösemide diş eti büyümesi")),
    M("Çocukta en sık akut lenfoblastik, yaşlıda en sık kronik lenfositik lösemi", "Hangi yaşta hangisi: çocukta en sık akut lenfoblastik lösemi, yaşlıda en sık kronik lenfositik lösemi. Kronik miyeloid lösemide Philadelphia kromozomu, yani BCR-ABL füzyonu var.",
      g={"kutu": "**Çocukta** en sık akut lenfoblastik lösemi; **yaşlıda** en sık kronik lenfositik lösemi.", "ton": "mor"}),
    M("Şiş, kanayan diş eti + halsizlik ya da ateş: biyopsi değil, aynı gün tam kan sayımı", "Akılda kalsın: diş eti büyümesi ve kanamaya halsizlik, ateş ya da peteşi eşlik ediyorsa biyopsi ya da diş eti tedavisi değil, aynı gün tam kan sayımı. Lösemiyi ilk fark eden diş hekimi olabilir.",
      ust="Akılda kalsın"),
], MCQ("A3", "Ana madde 3: lösemi", "Lösemili hastada sık görülen bulgu hangisidir?",
       ["Hematokrit yüksekliği", "Hemoglobin yüksekliği", "Polisitemi", "Trombositopeni", "Hepsi"], 3,
       "Lösemik hücreler kemik iliğini doldurur; megakaryositler azalır, trombositopeni gelişir. Anemi de sıktır; hematokrit ve hemoglobin düşer."))

# 4 trombositopeni
ana(S, Q, 4, "Trombositopeni: peteşi ve kan bülü", "Trombositopeni", [
    M("Normal trombosit 200.000–400.000/mm³; bulgular genellikle 100.000'in altında başlar", "Normal trombosit sayısı milimetreküpte 200 ila 400 bin. Bulgular genellikle 100 binin altında başlar. Neden üç: az yapım, çok yıkım ya da dalakta tutulma.",
      g={"rakam": "100.000", "aciklama": "trombosit/mm³ altında bulgular başlar"}),
    M("Çiğneme travması kanatır: peteşi, ekimoz, hematom, kan bülü; kendiliğinden diş eti kanaması", "Çiğnerken mukozada oluşan küçük hasarlar normalde mikroskobik pıhtılarla kapanır. Trombosit azsa kan sızar: toplu iğne başı peteşiler, ekimoz, hematom ve kan bülü; kendiliğinden diş eti kanaması.",
      g=F(I("n13-16.jpg"), "Damakta hematom")),
    M("İmmün trombositopeni (İTP): çocukta virüs enfeksiyonundan sonra, çoğu kendiliğinden geçer; erişkin kadında kronik", "İmmün trombositopenide trombositlere karşı antikor gelişir. Çocukta virüs enfeksiyonundan sonra ani başlar, çoğu 4 ila 6 haftada kendiliğinden geçer. Erişkinde, en çok 20 ila 40 yaş kadında kronikleşir; dalak çıkarılabilir.",
      ust="İTP", g=F(I("l27-22.jpg"), "Diş etinde peteşiler")),
    M("Nedensiz peteşi ya da kan bülünde trombosit say; 10.000 altında iç kanama öldürücü olabilir", "Akılda kalsın: açıklanamayan peteşi ya da kan bülü görürseniz trombosit sayısına bakın. On binin altında beyin ve iç organ kanaması öldürücü olabilir. Lösemi de ilk bu bulguyla gelebilir.",
      ust="Akılda kalsın"),
], MCQ("A4", "Ana madde 4: trombositopeni", "Deri ya da mukozada toplu iğne başı büyüklüğündeki kanama odaklarına ne ad verilir?",
       ["Ekimoz", "Hematom", "Peteşi", "Purpura", "Vezikül"], 2,
       "Toplu iğne başı kanamalar peteşi, daha büyükleri ekimoz, kitle yapan kan birikimi hematomdur. Nedensiz peteşide trombosit sayısına bakılır."))

# 5 hemofili
ana(S, Q, 5, "Hemofili: çekimden sonra durmayan kanama", "Hemofili ve von Willebrand", [
    M("Hemofili A: faktör VIII eksik, X'e bağlı çekinik; hasta erkek, taşıyıcı kadın", "Hemofili A'da faktör VIII eksik. X kromozomuyla geçer: hastalar erkek, kadınlar taşıyıcı. Faktör eksikliğine bağlı kanama bozukluklarının yüzde 80 ila 85'i hemofili A.",
      ust="Hemofili A", g=F(I("n13-5.jpg"), "Periodontal küretajdan sonra kanama")),
    M("Hemofili B (Christmas hastalığı): faktör IX; tablo aynı, daha nadir", "Hemofili B'de faktör IX eksik; tablo aynı, daha nadir. Ağırlık kalan faktör düzeyine bağlı: yüzde beşin altında küçük travmayla bile morarma.",
      ust="Hemofili B"),
    M("Eklemlere ve kaslara kanama; ağızda dudak ve dil yaralanmalarında uzun kanama", "Kanama derin dokulara olur: diz eklemi, kaslar. Ağızda bebeklikte düşmelerle dudak ve dil yaralanmaları uzun kanar; çekim, küretaj ve kesi sonrası kanama durmaz ya da saatler sonra başlar.",
      g=F(I("n13-4.jpg"), "Eklem içi kanama: dizde şişlik")),
    M("von Willebrand hastalığı: en sık kalıtsal kanama bozukluğu; trombosit sayısı normal, işlevi bozuk", "von Willebrand hastalığı en sık kalıtsal kanama bozukluğu; yaklaşık 800 ila 1000 kişide bir. Trombosit sayısı normal ama yapışma bozuk; çoğu hafif seyirli.",
      ust="von Willebrand"),
    M("Kanama öyküsünde işlemden önce hematoloğa danış; dikiş, lokal hemostaz, antifibrinolitik; aspirin verme", "Akılda kalsın: uzamış kanama öyküsü olan hastada cerrahiden önce hematoloğa danışın; gerekirse faktör verilir. İşlem atravmatik yapılır, yara dikilir, fibrin yapıştırıcı ve antifibrinolitik kullanılır. Aspirin verilmez.",
      ust="Akılda kalsın"),
], MCQ("A5", "Ana madde 5: hemofili ve von Willebrand", "Hangisi en sık kalıtsal kanama bozukluğudur?",
       ["von Willebrand hastalığı", "Hemofili A", "Hemofili B", "İmmün trombositopeni", "Faktör XIII eksikliği"], 0,
       "von Willebrand hastalığı en sık kalıtsal kanama bozukluğudur; çoğu hafiftir. Hemofili A ise faktör eksikliğine bağlı ağır kanamaların en sık nedenidir. İTP kalıtsal değildir."))

# 6 lenfoma
ana(S, Q, 6, "Lenfoma: damakta ağrısız, yumuşak şişlik", "Lenfoma", [
    M("Ağızda lenfoma çoğu non-Hodgkin ve lenf nodu dışında çıkar; Hodgkin ağızda nadir", "Ağızda gördüğümüz lenfomaların çoğu non-Hodgkin lenfoma ve lenf nodu dışında, yani ekstranodal çıkar. Hodgkin lenfoma neredeyse her zaman lenf nodunda başlar; ağızda nadir.",
      g=F(I("n13-29.jpg"), "Sert damağın arkasında ağrısız şişlik")),
    M("En sık sert damağın arkası, vestibül, diş eti: ağrısız, süngerimsi, mor; 'protez sıkmaya başladı'", "Ağızda en sık sert damağın arka kısmında, vestibülde ve diş etinde: ağrısız, süngerimsi, kırmızı-mor bir şişlik; ülserli olabilir. Protez kullanan hasta 'protezim sıkmaya başladı' der.",
      g=F(I("n13-30.jpg"), "Üst çenede ülserli kitle")),
    M("Kemikte: diş ağrısı gibi ağrı, çenede uyuşma; grafide sınırları belirsiz radyolüsens", "Çene kemiğinde lenfoma diş ağrısı gibi belirsiz bir ağrı yapar; alt çenede uyuşma, yani uyuşuk çene. Grafide sınırları belirsiz, düzensiz bir radyolüsens.",
      g=F(I("r_dbbhl_grafi.jpg"), "Alt çenede diffüz büyük B hücreli lenfoma", sigdir=True)),
    M("Sjögren'de MALT lenfoma, HIV'de plazmablastik lenfoma; damakta ağrısız kitle: biyopsi", "Akılda kalsın: damakta ağrısız, yumuşak kitleyi izlemeyin, biyopsi alın. Sjögren zemininde tükürük bezinde MALT lenfoma, HIV'li hastada ağızda plazmablastik lenfoma beklenir. Tanıyı immünohistokimya koyar.",
      ust="Akılda kalsın", g=F(I("n13-32.jpg"), "Atipik lenfoid hücreler")),
], MCQ("A6", "Ana madde 6: lenfoma", "Ağız lenfomalarının en sık yeri neresidir?",
       ["Yanak mukozası", "Damak", "Ağız tabanı", "Alt dudak", "Üst dudak"], 1,
       "Ağız lenfomaları en sık sert damağın arka kısmında, vestibülde ve diş etinde görülür: ağrısız, süngerimsi, mor şişlik. Damakta kitle tükürük bezi tümörü de olabilir; ikisinde de biyopsi gerekir."))

# 7 Burkitt
ana(S, Q, 7, "Burkitt lenfoma: çocukta hızla büyüyen çene", "Burkitt lenfoma", [
    M("Yüksek dereceli B hücreli lenfoma; endemik tipte EBV, Orta Afrika, 7 yaş civarı; %50–70'i çenede", "Burkitt lenfoma çok hızlı büyüyen, yüksek dereceli bir B hücreli lenfoma. Endemik tipi Orta Afrika'da, yedi yaş civarındaki çocuklarda görülür ve EBV ile ilişkilidir; yüzde 50 ila 70'i çenede başlar. Bizde görülen sporadik tip daha çok karında.",
      g=F(I("l40-14.jpg"), "Çenede genişleme")),
    M("Arka çene; üst çene alttan 2 kat sık; dişler sallanır, süt dişleri erken düşer", "Çenenin arka bölgeleri tutulur, üst çene alttan iki kat sık. Yüz şişer, dişler sallanır, süt dişleri erken düşer. Erken bulgu lamina duranın yer yer kaybolması.",
      g=F(I("n13-38.jpg"), "Dört bölgede kemik yıkımı, sallanan dişler")),
    M("Mikroskopta 'yıldızlı gökyüzü'; Ki-67 ile hücrelerin neredeyse tamamı bölünüyor", "Kapaktaki görüntü buydu: mor tümör hücreleri gökyüzü, aralarındaki açık renkli makrofajlar yıldız; yıldızlı gökyüzü görünümü. Ki-67 boyası hücrelerin neredeyse yüzde yüzünün bölündüğünü gösterir; MYC gen değişikliği tanıyı doğrular.",
      g=F(I("n13-39.jpg"), "Yıldızlı gökyüzü")),
    M("Çocukta günler içinde büyüyen çene şişliği ve sallanan dişler: periodontit sanma, hemen biyopsi", "Akılda kalsın: çocukta günler, haftalar içinde büyüyen çene şişliği ve sallanan dişler periodontit ya da diş apsesi değildir; hemen biyopsi. Burkitt kemoterapiye iyi yanıt verir; zaman kaybı hastaya pahalıya patlar.",
      ust="Akılda kalsın"),
], MCQ("A7", "Ana madde 7: Burkitt lenfoma", "Endemik Burkitt lenfoma hangisiyle ilişkilidir?",
       ["İleri yaş", "Kimyasal maruziyet", "Epstein-Barr virüsü", "HPV 16 ve 18", "PUVA tedavisi"], 2,
       "Endemik (Afrika) Burkitt lenfoma EBV ile ilişkilidir; çocuklarda çenede başlar. Mikroskopta yıldızlı gökyüzü görünümü, Ki-67 ile neredeyse yüzde yüz bölünme."))

# 8 miyelom
ana(S, Q, 8, "Multipl miyelom: zımba deliği ve bisfosfonat", "Multipl miyelom", [
    M("Plazma hücresi tümörü; 60–70 yaş; kemik ağrısı, patolojik kırık, böbrek yetmezliği, anemi", "Multipl miyelom plazma hücresi tümörü. Tanı yaşı 60 ile 70 arası. Bel ağrısı başta olmak üzere kemik ağrısı, patolojik kırık, anemi ve böbrek yetmezliği.",
      g=F(I("n13-44.jpg"), "Tabaka hâlinde tümöral plazma hücreleri")),
    M("Çene tutulumu %30'a kadar: zımba deliği gibi radyolüsensler; idrarda Bence Jones proteini", "Çeneler hastaların yüzde otuzuna kadarında tutulur: grafide zımba deliği gibi keskin sınırlı radyolüsensler. İdrarda hafif zincirler görülür: Bence Jones proteini. Tümör hücreleri tek tip hafif zincir taşır, ya kappa ya lambda.",
      g=F(I("n13-43.jpg"), "Alt çenede zımba deliği radyolüsensler", sigdir=True)),
    M("Hastaların %10–15'inde amiloid birikir: dil büyür, sertleşir", "Hafif zincirler dokuda amiloid olarak birikebilir; hastaların yüzde 10 ila 15'inde. Ağızda en sık dil: büyür, sertleşir, nodüler olur. Amiloidoz miyelomun ilk bulgusu olabilir.",
      g=F(I("n17-8.jpg"), "Amiloidozda büyümüş dil")),
    M("Bu hastalar bisfosfonat alır: çekimden önce ilaçlarını sor, osteonekroz riski", "Akılda kalsın: miyelom hastaları kemik için damardan bisfosfonat alır; ilaca bağlı çene osteonekrozu olgularının yüzde 43'ü miyelom hastası. Çekimden önce ilaçlarını sorun; mümkünse dişleri tedaviden önce elden geçirin.",
      ust="Akılda kalsın"),
], MCQ("A8", "Ana madde 8: multipl miyelom", "68 yaşında erkek; bel ağrısı ve alt dudakta uyuşma. Panoramikte çenede çok sayıda keskin sınırlı, zımba deliği gibi radyolüsens. Tanıya en çok hangi tetkik yardım eder?",
       ["Ziehl-Neelsen boyası", "Tükürük akış hızı", "Diş eti biyopsisi", "PT ve aPTT", "Serum ve idrar protein elektroforezi"], 4,
       "Yaşlıda kemik ağrısı ve zımba deliği radyolüsensler multipl miyelomu düşündürür. Serum ve idrar protein elektroforezi monoklonal proteini ve Bence Jones proteinini gösterir; tanı kemik iliği ya da lezyon biyopsisiyle konur."))

S.append({"tip": "ozet", "baslik": "8 maddede bugünkü ders", "sure": 40,
          "not": "Toparlayalım: sekiz madde, her birinin akılda kalacak cümlesi. Fotoğrafını çekmek isteyen çeksin. Şimdi karar sizin: devam mı, tamam mı?",
          "maddeler": [
              {"ust": "Demir ve B12", "metin": "Kırmızı, düz, yanan dil ve ağız köşesi çatlağı: önce hemogram, ferritin, B12"},
              {"ust": "Talasemi", "metin": "Büyüyen ilik çeneyi genişletir: sincap yüzü; demir şelatörü mukormikoz riski"},
              {"ust": "Lösemi", "metin": "Şiş, kanayan diş eti + halsizlik ya da ateş: aynı gün tam kan sayımı"},
              {"ust": "Trombositopeni", "metin": "Nedensiz peteşi ve kan bülünde trombosit say"},
              {"ust": "Hemofili", "metin": "Kanama öyküsünde işlemden önce hematoloğa danış; aspirin verme"},
              {"ust": "Lenfoma", "metin": "Damakta ağrısız, yumuşak, mor kitle: izleme, biyopsi"},
              {"ust": "Burkitt", "metin": "Çocukta hızla büyüyen çene ve sallanan dişler: yıldızlı gökyüzü, hemen biyopsi"},
              {"ust": "Multipl miyelom", "metin": "Zımba deliği radyolüsensler; bisfosfonat alır, çekimden önce sor"}]})
Q.append({"id": "K1", "type": "POLL", "label": "Tamam mı, devam mı?", "q": "8 ana maddeyi bitirdik. Ne yapalım?", "scored": False,
          "opts": ["Tamam: bugünlük bu kadar", "Devam: ayrıntılara geçelim"], "t": 30})
S.append({"tip": "soru", "baslik": "Tamam mı, devam mı?", "soru": "K1", "sure": 40, "alan": True, "yazi": 84,
          "aciklama": "Tamam çıkarsa çıkış biletine geçiyoruz; devam çıkarsa açılış vakasıyla ayrıntılara giriyoruz.",
          "not": "Ana maddeler bitti. Sonucu gösteriyorum. TAMAM çıkarsa kumandada Slaytlar menüsünden 'Çıkış bileti'ne atla. DEVAM çıkarsa → ile açılış vakasından sürdür."})

VAKA = ["Plağa bağlı gingivit", "İlaca bağlı diş eti büyümesi", "Akut lösemi", "İmmün trombositopeni", "Primer herpetik gingivostomatit"]
Q.append({"id": "W1", "type": "POLL", "label": "Günün vakası: tahminin ne?", "q": "Bu hastada en olası tanı ne?", "scored": False,
          "img": I("n13-17.jpg"), "opts": VAKA, "hide": True, "t": 45})
S.append(ADIM("Günün vakası: şiş, kanayan diş eti", [
    M("17 yaşında erkek; düzenli ilaç kullanmıyor", "Hastamız 17 yaşında bir erkek; düzenli kullandığı ilaç yok.",
      g=[F(I("n13-17.jpg"), "Diş etleri"), {"soruIsareti": "Devamı 8 maddenin sonunda"}, {"kutu": "Tahmininizi telefondan girin; cevap sekiz maddenin sonunda açıklanacak.", "ton": "vurgu"}]),
    M("Üç haftadır diş etleri şişiyor; fırçalarken kanıyor", "Üç haftadır diş etleri şişiyor ve fırçalarken kanıyor."),
    M("Diş eti yaygın büyümüş, mor-kırmızı, süngerimsi; plak az", "Diş eti yaygın büyümüş, mor-kırmızı ve süngerimsi; ama plak az, büyümeyi açıklamıyor."),
    M("Yumuşak damakta peteşiler", "Yumuşak damakta peteşiler var."),
    M("Son bir haftadır halsiz; iki kez ateşlenmiş", "Son bir haftadır halsiz, iki kez ateşlenmiş. Tahmininizi telefondan girin; cevabı sekiz maddenin sonunda açacağım."),
], soruAc="W1"))
S.append(SORU("Günün vakası: tahminin ne?", "W1", "Dağılımı gösteriyorum, yorum yok. Sekiz maddenin sonunda tetkik sonucu gelecek.", sure=35, devam=True, gorsel=[F(I("n13-17.jpg"))]))

S.append({"tip": "kutular", "baslik": "Dersin planı: dört grup",
          "kutular": [
              {"baslik": "1 · Kırmızı seri", "ton": "koyu", "maddeler": ["Kan yapımı ve kemik iliği", "Hemolitik anemiler: talasemi, orak hücre", "Aplastik anemi", "Demir, B12 ve folat eksikliği"]},
              {"baslik": "2 · Trombosit ve pıhtılaşma", "ton": "mor", "maddeler": ["Miyeloproliferatif hastalıklar", "Trombositopeni, İTP, TTP", "Hemofili, von Willebrand"]},
              {"baslik": "3 · Beyaz seri ve lenfoid doku", "ton": "pembe", "maddeler": ["Nötropeni", "Lenfoid hiperplazi", "Hodgkin ve non-Hodgkin lenfoma", "Lösemi, Langerhans hücreli histiyositoz", "Plazmasitom, multipl miyelom"]},
              {"baslik": "4 · Sistemik ve nöromüsküler", "ton": "mor", "maddeler": ["Diyabet, hipotiroidi, vitaminler", "Piyostomatit vejetans, üremik stomatit", "Bell paralizisi, trigeminal nevralji"]},
              {"baslik": None, "ton": "vurgu", "maddeler": ["Her hastalıkta aynı üç soru: **ağızda ne görürsün**, **hangi tetkik**, **işlemden önce ne yaparsın**."]}],
          "adimlar": [{"sure": 9, "not": "Birinci grup kırmızı seri: anemiler."},
                      {"sure": 8, "not": "İkinci grup trombosit ve pıhtılaşma: kanayan hasta."},
                      {"sure": 9, "not": "Üçüncü grup beyaz seri ve lenfoid doku: nötropeni, lenfoma, lösemi, miyelom."},
                      {"sure": 8, "not": "Dördüncü grup ders notunun son kısmı: sistemik ve nöromüsküler hastalıklar."},
                      {"sure": 8, "not": "Her hastalıkta üç soru: ağızda ne görürüz, hangi tetkiki isteriz, işlemden önce ne yaparız."}]})
SER = {"ad": "Dört grup", "gruplar": ["1 Kırmızı seri", "2 Kanama", "3 Beyaz seri ve lenfoid", "4 Sistemik"]}

S.append(ADIM("Kan yapımı ve kemik iliği", [
    M("Embriyoda karaciğerde, 4. aydan sonra kemik iliğinde; erişkinde omurga, sternum, kafatası, pelvis", "Kısa hatırlatma. Kan embriyoda önce karaciğerde, dördüncü aydan sonra kemik iliğinde yapılır. Erişkinde kan yapımı omurga, sternum, kafatası, kaburga ve pelviste sürer.",
      g=F(I("r_kemik_iligi.jpg"), "Kemik iliği: yağ hücreleri arasında kan yapıcı hücreler")),
    M("İlikte dört öğe: kan hücreleri ve öncülleri, kök hücre, sinüzoidler, destek dokusu", "Kemik iliğinde kan hücreleri ve öncülleri, kendini yenileyen kök hücre, olgun hücrelerin kana geçtiği sinüzoidler ve destek dokusu bulunur; granülositler iliğin yaklaşık yüzde 60'ı."),
    M("Kan ihtiyacı artınca ilik genişler, gerekirse karaciğer ve dalakta kan yapılır", "Kan ihtiyacı artınca, örneğin talasemide, ilik genişler; yetmezse karaciğer ve dalakta da kan yapılır: ekstramedüller hematopoez. Çenedeki genişlemenin nedeni bu."),
], serit=[1], opsiyonel=True))

S.append(ADIM("Aplastik anemi ve nötropeni: enfeksiyon ve ülser", [
    M("Aplastik anemi: ilik boşalır; kanama, peteşi, ülser, kandida ve herpes", "Aplastik anemide kemik iliği boşalır; üç seri birden azalır. Ağızda kendiliğinden diş eti kanaması, peteşi, purpura, ülserler; kandida ve herpes kolay yerleşir. Çekimde kanama ve enfeksiyon riski var; profilaktik antibiyotik gerekir.",
      ust="Aplastik anemi", g=F(I("l27-20.jpg"), "Üst dudakta kanamalı ülser")),
    M("Nötropeni: derin, zımbalanmış, gri tabanlı ülser; en çok diş eti", "Nötrofil azalınca ağız florasına karşı savunma kalmaz: derin, zımbalanmış gibi, gri-beyaz nekrotik tabanlı ülserler; en çok diş etinde. Ülserin çevresinde kızarıklık az olabilir.",
      ust="Nötropeni", g=F(I("n13-12.jpg"), "Damakta nötropenik ülser")),
    M("Siklik nötropeni: yaklaşık 21 günde bir ateş ve ülser; çocukta erken periodontal yıkım", "Siklik nötropenide nötrofiller yaklaşık 21 günde bir düşer: her seferinde ateş, ülser ve diş eti iltihabı. Çocukta erken ve ağır periodontal kemik kaybı yapar.",
      ust="Siklik nötropeni", g=F(I("n13-14.jpg"), "Süt azıları arasında kemik kaybı", sigdir=True)),
], serit=[1, 3]))

S.append(ADIM("Miyeloproliferatif hastalıklar", [
    M("Kronik miyeloid lösemi: Philadelphia kromozomu (BCR-ABL); akut lösemiye dönüşebilir", "Kronik miyeloproliferatif hastalıklar iliğin bir hücre serisinin kontrolsüz çoğalması. Kronik miyeloid lösemide Philadelphia kromozomu, yani 9 ve 22. kromozomlar arasında yer değiştirme ve BCR-ABL füzyonu var; sinsi seyreder, akut lösemiye dönüşebilir.", ust="KML"),
    M("Polisitemi vera: eritrosit artar (hematokrit yüksek); JAK2; dil kırmızı-mor, diş eti kanar", "Polisitemi verada eritrosit kütlesi artar; hematokrit yükselir. Hastaların yüzde 95'inden fazlasında JAK2 mutasyonu var. Yüz kırmızı, banyodan sonra kaşıntı; ağızda kırmızı-mor dil ve diş eti kanaması. Yüzde 2 ila 10'unda akut lösemi gelişir.", ust="Polisitemi vera"),
    M("Esansiyel trombositemi: trombosit çok ama işlevsiz; hem kanama hem tromboz", "Esansiyel trombositemide trombosit sayısı artar ama işlevleri bozuk; hasta hem kanar hem pıhtı atar.", ust="Esansiyel trombositemi"),
    M("Primer miyelofibroz: ilik fibrozlaşır; dalakta ve nadiren çenede kitle yapan kan yapımı", "Primer miyelofibrozda ilik fibrozlaşır, kan yapımı ilik dışına taşar: dalak büyür; nadiren alt ve üst çenenin yumuşak dokusunda kitle yapan kan yapım odakları görülür.", ust="Miyelofibroz"),
], serit=[2], dus=True))

S.append(ADIM("Kanayan hasta koltukta", [
    M("Öyküyü sor: çekimden ya da kesiden sonra uzun kanama, morarma, ailede kanama", "Her cerrahi işlemden önce öykü: daha önceki çekimde ya da kesilerde kanama uzun sürdü mü, kolay morarma var mı, ailede kanama hastalığı var mı?",
      g=F(I("n13-5.jpg"), "Küretajdan sonra durmayan kanama")),
    M("İlaçları sor: antikoagülan, antiagregan, kemoterapi, bisfosfonat", "İlaçları sorun: varfarin ve yeni antikoagülanlar, aspirin ve diğer antiagreganlar, kemoterapi, bisfosfonat."),
    M("Tetkik: tam kan sayımı, PT/INR, aPTT; hemofilide aPTT uzar, trombosit normal", "Tetkik: tam kan sayımı, PT ve INR, aPTT. Hemofili A ve B'de aPTT uzar, trombosit sayısı normaldir; von Willebrand'da trombosit işlev testi de bozuktur. Trombositopenide sayı düşük.",
      g={"kutu": "**Hemofili:** aPTT uzun, trombosit normal. **Trombositopeni:** sayı düşük. **von Willebrand:** trombosit işlevi bozuk.", "ton": "mor"}),
    M("Hematolojiyle birlikte planla; atravmatik cerrahi, dikiş, lokal hemostatik, antifibrinolitik", "Akılda kalsın: kanama bozukluğu olan hastada işlemi hematologla birlikte planlayın. Atravmatik çalışın, yarayı dikin, lokal hemostatik ajan ve antifibrinolitik ağız gargarası kullanın; ağrı için aspirin vermeyin.",
      ust="Akılda kalsın"),
], serit=[2]))

S.append(ADIM("Her şişlik lenfoma değil: lenfoid hiperplazi", [
    M("Ağızda lenfoid doku bol: tonsil, dil kökü, yumuşak damak, ağız tabanı", "Ağızda ve orofarenkste lenfoid doku boldur: tonsiller, dil kökü, dil kenarının arkası, yumuşak damak ve ağız tabanı. Buralarda iltihaba yanıt olarak lenfoid hiperplazi görülür; çocuk ve gençlerde daha belirgin.",
      g=F(I("n13-2.jpg"), "Dil kenarının arkasında düz yüzeyli papül")),
    M("Akut enfeksiyonda lenf nodu ağrılı, hareketli; kronik enfeksiyonda büyük, sert olabilir", "Akut enfeksiyonda lenf nodları büyük, gergin, ağrılı ve hareketli. Kronik enfeksiyonda büyük ve sert olabilir; lenfomayla karışır."),
    M("Kuşku: ağrısız, giderek büyüyen, yapışık, iki taraf arasında belirgin farklı", "Kuşkulanın: ağrısız, haftalardır büyüyen, çevreye yapışık nod; ya da iki tonsil arasında belirgin fark. Bu durumda lenfoma dışlanmalı.",
      g=F(I("n13-1.jpg"), "Büyük tonsil: iki taraf farklıysa araştır")),
    M("Mikroskopta belirgin germinal merkezli foliküller, artık yutmuş makrofajlar", "Reaktif hiperplazide mikroskopta belirgin germinal merkezli foliküller ve hücre artıklarını yutmuş makrofajlar görülür; düzen korunmuştur. Lenfomada düzen bozulur."),
], serit=[3]))

S.append(ADIM("Hodgkin lenfoma: Reed-Sternberg hücresi", [
    M("Neredeyse her zaman lenf nodunda başlar; %70–75 boyun ve köprücük üstü", "Hodgkin lenfoma neredeyse her zaman lenf nodunda başlar; yüzde 70 ila 75'i boyunda ve köprücük kemiğinin üstünde ağrısız, giderek büyüyen nodlarla. Ağızda primer Hodgkin çok nadir.",
      g=F(I("n13-25.jpg"), "Boyun ve köprücük üstünde kitleler")),
    M("İki yaş tepesi: 15–35 ve 50 üstü; ateş, gece terlemesi, kilo kaybı (B belirtileri)", "İki yaş tepesi var: 15 ila 35 yaş ve 50 yaş üstü. Hastaların üçte birinde ateş, gece terlemesi, kilo kaybı ve kaşıntı olur; bunlar B belirtileri ve evrelemede kullanılır."),
    M("Tümör hücresi az: Reed-Sternberg hücresi (baykuş gözü), CD15 ve CD30 pozitif", "Tümör hücresi dokunun yalnız yüzde 0,1 ila 2'si; geri kalanı iltihap hücresi. Tanıyı Reed-Sternberg hücresi koyar: iki çekirdekli, baykuş gözü gibi, iri çekirdekçikli. CD15 ve CD30 ile boyanır; EBV ile ilişkili olabilir.",
      g=F(I("n13-26.jpg"), "Reed-Sternberg hücresi")),
    M("Klasik tipler: nodüler sklerozan en sık (genç kadın), mikst selüler ikinci; lenfositten fakir en kötü", "Klasik Hodgkin'in tipleri: nodüler sklerozan en sık, genç kadında; mikst selüler ikinci sıklıkta, erkekte; lenfositten zengin tipin seyri en iyi, lenfositten fakir tipin en kötü. Nodüler lenfosit predominant Hodgkin lenfoma ayrı bir hastalık; 2022'de yayımlanan Uluslararası Uzlaşı Sınıflaması (ICC) ona nodüler lenfosit predominant B hücreli lenfoma adını verdi, WHO 2022 eski adı korudu.",
      g=F(I("r_hodgkin_ihk.jpg"), "Hodgkin: immünohistokimya paneli", sigdir=True)),
], serit=[3], dus=True))

S.append(ADIM("Non-Hodgkin lenfomanın ağızdaki tipleri", [
    M("%85'i B hücreli; düşük ve yüksek dereceli; bağışıklık bozukluğu ve otoimmün hastalıkta sık", "Non-Hodgkin lenfomaların yaklaşık yüzde 85'i B hücreli. Düşük dereceli olanlar yavaş, yüksek dereceli olanlar hızlı büyür. Doğuştan bağışıklık yetmezliği, AIDS, organ nakli ve Sjögren, lupus gibi otoimmün hastalıklarda sıklığı artar."),
    M("MALT lenfoma: Sjögren zemininde tükürük bezinde; düşük dereceli", "MALT lenfoma, yani mukoza ilişkili lenfoid doku lenfoması, düşük dereceli: Sjögren hastasının parotisinde en sık; damakta küçük tükürük bezlerinde de görülür. Küçük hücreler bez kanallarını işgal eder.",
      ust="MALT", g=F(I("r_malt.jpg"), "MALT lenfoma: bez epitelini işgal eden hücreler")),
    M("En sık yüksek dereceli tip; normal lenfositin 5 katı büyük hücreler", "Diffüz büyük B hücreli lenfoma en sık yüksek dereceli tip; normal lenfositin yaklaşık beş katı büyüklükte, belirgin çekirdekçikli hücrelerden oluşur. Damakta, diş etinde, çenede kitle.",
      ust="Diffüz büyük B hücreli", g=F(I("r_dbbhl.jpg"), "Büyük atipik lenfoid hücreler")),
    M("Plazmablastik lenfoma: HIV ve EBV, ağız içinde; NK/T hücreli lenfoma: burun ve damakta orta hat yıkımı", "HIV'li ve EBV pozitif hastada ağızda plazmablastik lenfoma sık. Ekstranodal NK/T hücreli lenfoma, burun tipi, EBV ile ilişkili ve kötü seyirli; burunda ve damakta orta hatta yıkıcı ülser yapar, damak delinebilir.",
      g=F(I("n13-41.jpg"), "NK/T hücreli lenfoma: damakta yıkım", sigdir=True)),
    M("Mikozis fungoides: deride T hücreli lenfoma; ağız tutulumu nadir", "Mikozis fungoides deride başlayan T hücreli bir lenfoma; ağız tutulumu nadir ama DUS T hücreli olanı sorar."),
], serit=[3], dus=True))

S.append(ADIM("Patoloğun notu: lenfoma şüphesinde biyopsi", [
    M("Yeterli doku al: küçük, ezilmiş biyopside lenfoma tanısı konamaz", "Lenfoma şüphesinde biyopsinin kalitesi tanıyı belirler. Küçük ve ezilmiş parçada lenfoid hücreler ezilme artefaktıyla bozulur; patolog tip veremez.",
      g=[F(I("n13-31.jpg"), "Epitel altında yaygın lenfoid infiltrasyon"), {"not": {"baslik": "lenfomada taze doku", "metin": "Bir parça **taze** (serum fizyolojikle ıslatılmış gazlı bezde, hemen) akım sitometri ve moleküler test için; kalanı **formaline**. Pensle ezme, koterle yakma."}}]),
    M("Pensle sıkma, koterle yakma; insizyonel biyopsi yeterince derin ve büyük olsun", "Dokuyu pensle sıkmayın, koterle yakmayın. İnsizyonel biyopsi yeterince büyük ve derin olsun."),
    M("Bir parça taze kalsın: akım sitometri ve moleküler test için; kalanı formalin", "Bir parça taze kalmalı: serum fizyolojikle ıslatılmış gazlı bezde hemen laboratuvara; akım sitometri ve moleküler testler için. Kalanı formaline. Laboratuvarı önceden arayın."),
    M("İstek formuna: ne zamandır, ne hızla büyüyor, B belirtileri, HIV, Sjögren, nakil", "Akılda kalsın: istek formuna kitlenin ne zamandır olduğunu, ne hızla büyüdüğünü, ateş, gece terlemesi, kilo kaybı olup olmadığını ve HIV, Sjögren, organ nakli gibi zeminleri yazın. Patolog bu bilgilerle panel seçer.", ust="Akılda kalsın"),
], serit=[3]))

S.append(ADIM("Langerhans hücreli histiyositoz: havada asılı dişler", [
    M("Çoğu 15 yaş altında; çeneler %10–20'sinde tutulur; en sık alt çenenin arkası", "Bu hastalık ders notunda yok, Neville'den ekledim; çünkü çocukta periodontitis sanılan bir tümör. Hastaların yarısından fazlası 15 yaşından küçük; çeneler yüzde 10 ila 20'sinde tutulur, en sık alt çenenin arka bölgesi.",
      g=F(I("n13-20.jpg"), "Azı bölgelerinde ağır kemik kaybı", sigdir=True)),
    M("Alveol kemiği kepçeyle oyulmuş gibi: dişler kemiksiz kalır, sallanır; ağır periodontit sanılır", "Alveol kemiği kepçeyle oyulmuş gibi yıkılır; dişler kemikte asılı kalır ve sallanır. Klinik olarak ağır periodontiti taklit eder; çocukta açıklanamayan periodontal kemik kaybında bu hastalığı düşünün.",
      g=F(I("n13-21.jpg"), "Kökleri çevreleyen kemik kaybı", sigdir=True)),
    M("Mikroskopta soluk Langerhans hücreleri ve eozinofiller; CD1a, S100, langerin; elektron mikroskobunda Birbeck granülü", "Mikroskopta çekirdeği kahve çekirdeği gibi çentikli, soluk Langerhans hücreleri ve bol eozinofil; bu yüzden eski adı eozinofilik granülom. CD1a, S100 ve langerin ile boyanır; elektron mikroskobunda raket biçimli Birbeck granülleri. BRAF mutasyonu sık.",
      g=F(I("n13-23.jpg"), "Soluk Langerhans hücreleri, eozinofiller")),
], serit=[3], dus=True))

Q.append(MCQ("W2", "DUS Molası 1/2", "Birçok dişin kökleri çevresinde, agresif periodontiti andıran açıklanamayan ağır kemik kaybı olan çocukta hangisi düşünülmelidir?",
             ["El-ayak-ağız hastalığı", "İmpetigo", "Primer herpetik gingivostomatit", "Langerhans hücreli histiyositoz", "Miyosferüloz"], 3,
             "Langerhans hücreli histiyositoz alveol kemiğini oyar, dişler havada asılı kalır; ağır periodontiti taklit eder. Biyopside Langerhans hücreleri ve eozinofiller; CD1a ve langerin pozitif."))
Q.append(MCQ("W3", "DUS Molası 2/2", "Hangi hastada hematokrit yükselir?",
             ["Kronik lenfositik lösemi", "Polisitemi vera", "Siklik nötropeni", "Pernisiyöz anemi", "Miyeloid lösemi"], 1,
             "Polisitemi verada eritrosit kütlesi artar, hematokrit yükselir; JAK2 mutasyonu sıktır. Lösemide ve anemilerde hematokrit düşer."))
S.append(SORU("DUS Molası 1/2", "W2", "Neville'in kitap sonundaki örnek sınav sorularından. 30 saniye. (Sonuç.) Langerhans hücreli histiyositoz."))
S.append(SORU("DUS Molası 2/2", "W3", "(Sonuç.) Polisitemi vera."))
S.append({"tip": "liderlik", "baslik": "Ara liderlik: ilk 5", "sure": 15, "not": "On saniye: ilk beş. (→ ile devam.)", "ilk": 5})

S.append(ADIM("Plazmasitom: tek odaklı plazma hücresi tümörü", [
    M("Tek kemikte ya da yumuşak dokuda tek odak; erişkin erkek, ortalama 55 yaş", "Plazmasitom tek odaklı, monoklonal bir plazma hücresi tümörü; çoğu tek bir kemikte, en sık omurgada. Ortalama 55 yaşında, erkekte iki kat sık.",
      g=F(I("r_plazmasitom.jpg"), "Diş etinde plazmasitom")),
    M("Yumuşak doku plazmasitomunun %25'i baş-boyunda: tonsil, nazofarenks, sinüs, burun, parotis", "Kemik dışı, yani ekstramedüller plazmasitomların yaklaşık dörtte biri baş-boyunda: tonsil, nazofarenks, paranazal sinüsler, burun ve parotis. Ağızda iyi sınırlı, ağrısız bir kitle."),
    M("Mikroskopta tek tip hafif zincir (kappa ya da lambda): tümör; karışıksa reaktif", "Patolog tümörü reaktif plazma hücresi iltihabından hafif zincirle ayırır: tümörde hücrelerin hepsi ya kappa ya lambda taşır; reaktif iltihapta ikisi karışıktır.",
      g=F(I("n13-44.jpg"), "Plazma hücreleri")),
    M("Multipl miyeloma dönüşebilir: hasta yıllarca izlenir", "Akılda kalsın: plazmasitom zamanla multipl miyeloma dönüşebilir; ışın tedavisinden sonra hasta yıllarca izlenir.", ust="Akılda kalsın"),
], serit=[3]))

S.append(ADIM("Diyabet, hipotiroidi ve vitaminler", [
    M("Diyabet: periodontit, ağız kuruluğu, kandida, geç iyileşme; kontrolsüzse mukormikoz", "Diyabette ağız bulguları özellikle kontrolsüz hastada: periodontit ve diş eti büyümesi, ağız kuruluğu, eritematöz kandida, cerrahiden sonra geç iyileşme. Ketoasidozdaki hastada ilk dersin mukormikozunu unutmayın.",
      ust="Diyabet", g=F(I("n17-36.jpg"), "Kontrolsüz diyabette diş eti büyümesi")),
    M("Hipotiroidi: kalın dudak, büyük dil, ay yüzü; çocukta diş çıkışı gecikir", "Hipotiroidide dokularda ödem birikir: kalın dudaklar, büyük dil, yuvarlak yüz; çocukta diş çıkışı gecikir.",
      ust="Hipotiroidi", g=F(I("n17-24.jpg"), "Ödeme bağlı büyük dil")),
    M("B vitamini eksikliği: ağız köşesinde keilit, glossit, yanma, sık aft", "B grubu vitamin eksikliğinde ağız köşesinde çatlak, glossit, mukozada kızarıklık ve yanma, sık tekrarlayan aftlar.",
      ust="B vitaminleri"),
], serit=[4]))

S.append(ADIM("Barsak ve böbrek ağızda iz bırakır", [
    M("Piyostomatit vejetans: ülseratif kolit ya da Crohn'da sarı püstüller, 'salyangoz izi'", "Piyostomatit vejetans iltihabi barsak hastalığında, en çok ülseratif kolitte görülür: kırmızı zemin üzerinde sarı, kıvrımlı, hafif kabarık püstüller; salyangoz izine benzer. Barsak alevlenince artar, barsak tedavisiyle geriler.",
      ust="Piyostomatit vejetans", g=F(I("n17-46.jpg"), "Yumuşak damakta salyangoz izi lezyonlar")),
    M("Mikroskopta epitel içinde ve altında eozinofilden zengin apseler", "Biyopside epitel içinde ve altında eozinofilden zengin mikroapseler; pemfigusa benzeyen ayrışma olabilir. Crohn hastalığında ise nekrozsuz granülomlar görülür."),
    M("Üremik stomatit: böbrek yetmezliğinde beyaz plaklar, amonyak kokusu; diyalizle düzelir", "Üremik stomatit böbrek yetmezliğinde, tükürükteki üreden açığa çıkan amonyağın mukozayı yakmasıyla olur: yanak, dil ve ağız tabanında ağrılı beyaz plaklar, nefeste amonyak ya da idrar kokusu. Kıllı lökoplakiyi ve kandidayı taklit eder; diyalizle günler içinde düzelir.",
      ust="Üremik stomatit", g=F(I("n17-48.jpg"), "Dil altı ve ağız tabanında beyaz plaklar")),
], serit=[4], opsiyonel=True))

S.append(ADIM("Yüz felci ve yüz ağrıları", [
    M("Bell paralizisi: ani, tek taraflı yüz felci; 72 saatte tam; göz kapanmaz, ağız köşesi düşer", "Bell paralizisi ani, tek taraflı yüz felci: hasta sabah uyanınca gülemiyor, gözünü kapatamıyor, ağız köşesi düşmüş, ağzından su kaçırıyor. 72 saatte en ağır hâline ulaşır. Tedavide steroid; göz korunur.",
      ust="Bell paralizisi", g=F(I("n18-1.jpg"), "Sol yüz yarısında felç")),
    M("İki taraflıysa ya da başka sinirler de tutulduysa Bell değil: Guillain-Barré, sarkoidoz, tümör", "İki taraflı yüz felci ya da başka kafa çiftlerinin tutulması Bell değildir: Guillain-Barré, sarkoidoz, kafa tabanı tümörü düşünülür. Kulakta vezikül varsa zona, yani Ramsay Hunt sendromu."),
    M("Trigeminal nevralji: 50 yaş üstü kadın, V2–V3; tetik bölgeden çakan saniyelik ağrı", "Trigeminal nevralji 50 yaş üstünde, kadında üç kat sık: çoğunlukla üst ya da alt çene dalında, bir tetik bölgeye dokununca elektrik çarpar gibi saniyelik, şiddetli ağrı. 40 yaşından genç hastada multipl skleroz araştırılır.",
      ust="Trigeminal nevralji"),
    M("Diş ağrısı sanılır: sağlam dişe kanal ya da çekim yapma", "Akılda kalsın: trigeminal nevralji ve zona öncesi ağrı diş ağrısı sanılır; sağlam dişlere kanal tedavisi ve çekim yapılabilir. Dişte neden bulamıyorsanız durun ve nörolojiye yönlendirin. Zonadan sonra süren ağrı postherpetik nevralji.",
      ust="Akılda kalsın"),
], serit=[4], dus=True))

Q.append({"id": "W4", "type": "MATCH", "label": "Patolog gibi düşün", "scored": True, "q": "Her hastalığı mikroskopta göreceğin bulguyla eşleştir.",
          "left": ["Burkitt lenfoma", "Hodgkin lenfoma", "Langerhans hücreli histiyositoz", "Multipl miyelom"],
          "right": ["Tek tip hafif zincir taşıyan plazma hücreleri", "Yıldızlı gökyüzü", "CD1a pozitif hücreler ve eozinofiller", "Reed-Sternberg hücresi"],
          "key": ["Yıldızlı gökyüzü", "Reed-Sternberg hücresi", "CD1a pozitif hücreler ve eozinofiller", "Tek tip hafif zincir taşıyan plazma hücreleri"],
          "exp": "Burkitt: makrofajların yıldız gibi durduğu yıldızlı gökyüzü. Hodgkin: baykuş gözü Reed-Sternberg hücresi (CD15, CD30). Langerhans hücreli histiyositoz: CD1a ve langerin pozitif hücreler, eozinofiller. Miyelom: hepsi kappa ya da hepsi lambda taşıyan plazma hücreleri.", "t": 60})
S.append(SORU("Patolog gibi düşün", "W4", "Bugünkü dört tümörün mikroskobu. Eşleştirin. (Sonuç.) Burkitt yıldızlı gökyüzü, Hodgkin Reed-Sternberg, Langerhans CD1a ve eozinofil, miyelom tek tip hafif zincir.", sure=55))

S.append(ADIM("Günün vakası: tetkik geldi", [
    M("Tam kan sayımı: lökosit 86.000/mm³, yaymada blastların çoğu monositik görünümde", "Günün vakasındaki 17 yaşındaki hastaya döndük. Diş eti tedavisi yerine aynı gün tam kan sayımı istendi. Lökosit milimetreküpte 86 bin; yaymada hücrelerin çoğu blast, monosit benzeri.",
      g=F(I("n13-17.jpg"), "Yaygın diş eti büyümesi")),
    M("Hemoglobin 8 g/dL; trombosit 18.000/mm³", "Hemoglobin 8, trombosit 18 bin: anemi ve trombositopeni de var."),
    M("Hasta aynı gün hematolojiye gönderildi", "Hasta aynı gün hematolojiye gönderildi."),
]))
Q.append({"id": "W5", "type": "POLL", "label": "Vakaya dönüş: şimdi ne diyorsun?", "q": "Kan sayımı sonucundan sonra en olası tanı?", "scored": False,
          "img": I("n13-17.jpg"), "opts": VAKA, "a": 2, "compare": "W1", "t": 45})
S.append(SORU("Vakaya dönüş: şimdi ne diyorsun?", "W5", "Aynı soru, aynı şıklar. Ders başındaki tahmininizle şimdiki dağılımı karşılaştırıyorum.", sure=35, gorsel=[F(I("l40-3.jpg"))]))
S.append(ADIM("Tanı: akut miyeloid lösemi (miyelomonositik)", [
    M("Diş eti: plakla açıklanmayan, yaygın, süngerimsi, mor büyüme: lösemik infiltrasyon", "Kanıtları sırayla koyalım. Diş eti büyümesi plakla açıklanmıyor; yaygın, süngerimsi, mor: lösemik hücrelerin diş etini doldurması. En sık miyelomonositik ve monositik tiplerde.", ust="Diş eti", g=F(I("l40-3.jpg"), "Miyelomonositik lösemide kanamalı diş eti")),
    M("Peteşi ve kanama: trombositopeni; halsizlik: anemi; ateş: nötropeni", "Peteşi ve kanama trombositopeni, halsizlik anemi, ateş nötropeni demek: kemik iliği lösemik hücrelerle dolmuş.", ust="Kan"),
    M("Tanıyı kemik iliği koyar; diş eti biyopsisi gerekmez, kanama riskli", "Tanıyı kan yayması ve kemik iliği biyopsisi koyar; diş etinden biyopsi gerekmez ve trombosit 18 binken kanama riskli.", ust="Tanı"),
    M("Diş hekimi: işlem yok; yumuşak fırça, klorheksidin, kandida ve herpesi izle; kemoterapiden önce ağız taraması", "Diş hekiminin işi: kan değerleri düzelene kadar cerrahi işlem yok. Yumuşak fırça, ağız hijyeni, kandida ve herpesi erken yakalamak. Kemoterapi başlamadan önce ağız taranır; enfeksiyon odakları hematologla birlikte planlanarak giderilir.", ust="Yönetim"),
]))

Q.append({"id": "W6", "type": "WORDCLOUD", "label": "Çıkış bileti", "q": "Bugün en çok kafanı karıştıran konu hangisiydi? (Tek kelime ya da kısa ifade)", "scored": False, "t": 45})
S.append(SORU("Çıkış bileti", "W6", "Son kelime bulutu. Hangi konu kafanızı karıştırdı? Cevabını quizde ve indirme sayfasındaki notlarda bulacaksınız.",
              aciklama="Tek kelime ya da kısa ifade."))
S.append({"tip": "liderlik", "baslik": "Liderlik tablosu", "sure": 20, "not": "Liderlik tablosu. İlk üçü alkışlayalım. Eşit puanda hızlı olan önde."})
S.append({"tip": "kaynaklar", "baslik": "Kaynaklar ve evde tekrar", "sure": 10,
          "maddeler": ["Neville BW, Damm DD, Allen CM, Chi AC. *Oral and Maxillofacial Pathology.* 5. baskı. Elsevier; 2024. Bölüm 13 (hematolojik hastalıklar), 17 ve 18.",
                       "Laskaris G. *Color Atlas of Oral Diseases.* 4. baskı. Thieme; 2017. (Klinik fotoğraflar)",
                       "Kahyaoğlu Akkaya Z. Hematolojik ve lenfoid hastalıkların ağız ve çevre dokularına etkileri; sistemik ve nöromüsküler hastalıklar. Fakülte ders notu (sıra ve bazı görseller)."],
          "quizMetni": "Neville'in bölüm 13 örnek sınav soruları, Türkçe, cevap açıklamalı.", "quizAdres": "olgunak.github.io/lam-basinda/quiz",
          "cagri": "Sınava kadar isteyen quizi çözsün; altı dersin slaytları indirme sayfasında.",
          "not": "Kaynaklar burada. Evde tekrar için quiz; altı dersin PowerPoint'leri indirme sayfasında. Teşekkürler."})

D = {"id": "M6", "baslik": "Hematolojik ve Lenfoid Hastalıkların Ağız ve Çevre Dokularına Etkileri", "kisa": "Hematolojik ve Lenfoid Hastalıklar",
     "tarih": "1 Aralık 2026", "surum": "1", "cerceve": "Dört grup: kırmızı seri, kanama, beyaz seri ve lenfoid doku, sistemik hastalıklar", "serit": SER,
     "cta": "Sınava kadar isteyen Neville'in örnek sorularını Türkçe quiz olarak çözsün: olgunak.github.io/lam-basinda/quiz.",
     "quiz": "../quiz/#hl", "sorular": Q, "slaytlar": S}
B = {
 1: ("Anemide biyopsi", MCQ("B1", "Ana madde 1: anemide biyopsi", "Pernisiyöz anemili hastanın dil biyopsisinde ne görülebilir ve neden önemlidir?",
     ["Kazeöz granülom; TB araştırılır", "Atrofik epitel ve iri çekirdekler; displazi sanılabilir, istek formuna anemi yazılır", "Bölmesiz hifalar", "Amiloid birikimi", "Reed-Sternberg hücreleri"], 1,
     "B12 eksikliğinde epitel incelir, çekirdekler büyür; patolog displazi sanabilir. Klinik bilgi forma yazılır; tedavi B12 yerine koymaktır.")),
 2: ("Talasemide risk", MCQ("B2", "Ana madde 2: talasemide risk", "Demir şelatörü (deferoksamin) kullanan talasemi hastasında hangi enfeksiyonun riski artar?",
     ["Kızamık", "Herpes simpleks", "Mukormikoz", "Sifiliz", "Aktinomikoz"], 2,
     "Mukor mantarları demirle çoğalır; deferoksamin mantarın demir almasını kolaylaştırır. Ketoasidozdaki diyabetik de aynı nedenle risk altındadır.")),
 3: ("Lösemide ilk adım", MCQ("B3", "Ana madde 3: lösemide ilk adım", "Diş eti büyümesi, kendiliğinden kanama ve ateşi olan 17 yaşında hastada diş hekiminin ilk yapacağı?",
     ["Aynı gün tam kan sayımı ve hekime yönlendirme", "Diş eti eksizyonu", "Detertraj ve küretaj", "Antibiyotik verip 2 hafta sonra kontrol", "Klorheksidinle izlem"], 0,
     "Lösemiden şüphelenince ilk adım tam kan sayımıdır; cerrahi işlem trombositopeni nedeniyle tehlikelidir. Tanıyı kemik iliği koyar.")),
 4: ("İTP", MCQ("B4", "Ana madde 4: İTP", "İmmün trombositopeni (İTP) için hangisi doğrudur?",
     ["Kalıtsaldır", "Pıhtılaşma faktörü eksiktir", "Çocukta çoğu virüs enfeksiyonundan sonra başlar ve kendiliğinden geçer", "Trombosit sayısı normaldir", "Yalnız erkekleri etkiler"], 2,
     "İTP'de trombositlere karşı antikor gelişir. Çocukta virüs enfeksiyonundan sonra ani başlar, çoğu 4–6 haftada geçer; erişkin kadında kronikleşir.")),
 5: ("Hemofilide ağrı kesici", MCQ("B5", "Ana madde 5: hemofilide ağrı kesici", "Hemofili A'lı hastada çekimden sonra hangisi verilmez?",
     ["Parasetamol", "Traneksamik asit gargarası", "Soğuk uygulama", "Aspirin", "Dikiş ve lokal hemostatik"], 3,
     "Aspirin trombosit işlevini bozar ve kanamayı artırır. Ağrıda parasetamol; yarada dikiş, lokal hemostatik ve antifibrinolitik kullanılır.")),
 6: ("Lenfomada biyopsi", MCQ("B6", "Ana madde 6: lenfomada biyopsi", "Damakta lenfoma şüphesiyle biyopsi alınırken hangisi YANLIŞTIR?",
     ["Yeterince büyük parça alınır", "Bir parça taze gönderilir", "İstek formuna B belirtileri yazılır", "Dokuyu pensle sıkıştırmak sorun değildir", "Kalan doku formaline konur"], 3,
     "Ezilme artefaktı lenfoid hücreleri bozar ve tanıyı engeller. Bir parça taze doku akım sitometri için hemen laboratuvara gönderilir.")),
 7: ("Burkitt'te mikroskop", MCQ("B7", "Ana madde 7: Burkitt'te mikroskop", "Burkitt lenfomadaki 'yıldızlı gökyüzü' görünümünde yıldızlar hangi hücrelerdir?",
     ["Tümör hücreleri", "Plazma hücreleri", "Eozinofiller", "Reed-Sternberg hücreleri", "Hücre artıklarını yutmuş makrofajlar"], 4,
     "Mor tümör hücreleri gökyüzü, aralarındaki açık renkli makrofajlar yıldızdır. Hücreler çok hızlı bölünür; Ki-67 neredeyse %100.")),
 8: ("Miyelomda idrar", MCQ("B8", "Ana madde 8: miyelomda idrar", "Multipl miyelomda idrarda görülen hafif zincirlere ne ad verilir?",
     ["Russell cisimciği", "Bence Jones proteini", "Birbeck granülü", "Amiloid P", "Ferritin"], 1,
     "Tümöral plazma hücreleri tek tip hafif zincir (kappa ya da lambda) üretir; idrarda Bence Jones proteini olarak görülür. Russell cisimciği plazma hücresi içindeki immünglobulin birikimidir.")),
}
yeni_akis(D, "Ağız kanın aynasıdır: açıklanamayan kanama, solukluk, ülser ya da şişlik kan hastalığının ilk işareti olabilir; önce kan sayımı, kitlede biyopsi.",
          "Her hastalıkta üç soru soracağız: ağızda ne görülür, hangi tetkik istenir ve işlemden önce ne yapılır?",
          "Ağızda kan hastalığı düşündüren bulguda önce tam kan sayımı; kitlede biyopsi; cerrahiden önce kanama öyküsü ve ilaçlar sorulur.", B)
yaz(D)
