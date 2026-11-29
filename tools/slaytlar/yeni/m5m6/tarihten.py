# -*- coding: utf-8 -*-
"""M5 ve M6'ya "Tarihten" adımları (ünlüler, komik/ilginç hikâyeler).

Görseller Wikimedia Commons'tan, kamu malı ya da açık lisanslı; lisans ve
yazar bilgisi her görselin yazısında. Bu modül idempotenttir: önce kendi
eklediklerini siler, sonra yeniden ekler. ders.yaz() kaydetmeden önce çağırır;
tek başına da çalışır:  python3 tarihten.py
"""
import json, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
ETIKET = "Tarihten"


KAPLA = ("w_hiv_tem", "w_reed_sternberg", "w_miyelom_yayma", "w_balto_heykel", "w_dil_sankr_cdc", "w_fosfor_cene", "w_kafka_hungerkunstler", "w_togo_takim")


def F(yol, yazi):
    d = {"foto": yol, "yazi": yazi}
    if not any(k in yol for k in KAPLA):
        d["sigdir"] = True   # tamamı görünsün (kırpılmasın)
    if "w_togo" in yol:
        d["konum"] = "0% 50%"  # en soldaki Togo kadrajda kalsın
    return d


def K(yazi, ton="pembe"):
    return {"kutu": yazi, "ton": ton}


def T(metin, not_, g, sure=20):
    return {"metin": metin, "sure": sure, "not": not_, "ust": ETIKET, "gorsel": g}


# (ders, slayt başlığının başı) -> eklenecek maddeler
EKLER = {
    ("M5", "Tüberküloz"): [T(
        "Kafka'yı tüberküloz öldürdü: hastalık gırtlağa yayılınca yutamadı, açlıktan öldü. Son düzelttiği kitap: 'Açlık Sanatçısı'",
        "Tarihten bir not. Franz Kafka 1917'de akciğer tüberkülozuna yakalandı; 1924 baharında hastalık gırtlağına yayıldı. "
        "Gırtlak o kadar şişti ki yiyip içemedi, susuzluk çekti; konuşamadığı için kâğıda yazarak anlaştı. Viyana yakınındaki "
        "Kierling sanatoryumunda, 3 Haziran 1924'te, 40 yaşında öldü. Acı tesadüf şu: son haftalarında düzelttiği kitabın adı "
        "'Açlık Sanatçısı'ydı, aç kalarak gösteri yapan bir adamın öyküsü. Kitap o öldükten sonra çıktı. Ağızda ve gırtlakta "
        "tüberküloz ağrılı ülser yapar; yutmayı neden bu kadar zorlaştırdığını hatırlatan bir hikâye.",
        [F("img/M5/w_kafka_hungerkunstler.jpg", "Ein Hungerkünstler, ilk baskı 1924 · Foto: H.-P. Haack, CC BY 3.0"),
         K("Gırtlak tüberkülozu: yutmak dayanılmaz acı verir")], sure=24)],

    ("M5", "Sifiliz"): [T(
        "Herkes başkasını suçladı: İtalyan'a göre Fransız hastalığı, Fransız'a göre İtalyan, Rus'a göre Polonya, Japon'a göre Portekiz. Bizdeki adı 'frengi': Frenk'ten gelen",
        "Tarihten, biraz da komik bir not. Sifiliz 1490'ların sonunda Avrupa'ya yayıldığında her ülke onu komşusuna yıktı. "
        "İtalyanlar Fransız hastalığı dedi, Fransızlar İtalyan ya da Napoli hastalığı, Ruslar Polonya hastalığı, Hintliler ve "
        "Japonlar Portekiz hastalığı. Bizdeki 'frengi' de aynı mantıktan: Frenk, yani Avrupalı demek; Osmanlıca metinlerde "
        "'frengi illeti' diye geçer. Yani kimse 'bizim hastalığımız' demedi. Bu resim 1496 tarihli, sifilizin bilinen ilk "
        "tasvirlerinden biri, Dürer'e atfedilir: deride yaygın döküntülü bir adam. İkincil sifilizin döküntüsünü hatırlayın.",
        [F("img/M5/w_durer_1496.jpg", "1496 tarihli gravür, Dürer'e atfedilir: sifilizin bilinen ilk tasvirlerinden · Kamu malı"),
         F("img/M5/w_sifiliz_afis.jpg", "ABD halk sağlığı afişi, 1930'lar: 'Sifiliz… on kişiden altısı iyileşti' · Kamu malı")], sure=24)],

    ("M5", "HIV: ilk bulgu"): [T(
        "1990, Florida: diş hekimi David Acer'ın 6 hastasında onunkine çok yakın HIV. Sağlık çalışanından hastaya bulaşın belgelenen ilk olgusu sayılır; yol hâlâ bilinmiyor",
        "Tarihten, doğrudan mesleğimizden bir hikâye. David Acer Florida'da diş hekimiydi; 1987 sonbaharında HIV tanısı aldı ve "
        "çalışmaya devam etti. Aralık 1987'de Kimberly Bergalis adlı genç bir kadının iki azı dişini çekti. Bergalis'te 1990'da "
        "AIDS çıktı; başka risk etkeni bulunamadı. CDC, Acer'ın hastalarından bini aşkın kişiyi taradı; sonunda altı hastanın "
        "virüsü genetik olarak Acer'ınkine çok yakın çıktı. Dava, sağlık çalışanından hastaya HIV bulaşmasının belgelenen ilk "
        "olgusu sayılır. Ama dikkat: nasıl bulaştığı hiç anlaşılamadı ve sonuç sonradan tartışıldı. Bu dava, eldiven, maske ve "
        "alet sterilizasyonu kurallarının sıkılaşmasında etkili oldu. Ders: her hastaya aynı standart önlem.",
        [F("img/M5/w_hiv_tem.jpg", "Lenfositten tomurcuklanan HIV (yeşil), elektron mikroskobu · CDC, kamu malı"),
         K("Kanıt: virüs dizileri benzer · Bulaş yolu: hâlâ bilinmiyor")], sure=26)],

    ("M5", "Işın ve ilaç"): [T(
        "1800'ler: kibrit fabrikasında beyaz fosfor buharı çeneyi öldürdü, adı 'fosfor çenesi'. 1888'de Londra'da kibritçi kızlar greve çıktı",
        "Tarihten. 19. yüzyılda kibrit başı beyaz fosforla yapılıyordu. Fabrikada fosfor buharını soluyan işçilerde, özellikle "
        "dişi çürük olanlarda, çene kemiği ölüyor, açığa çıkıyor, irin akıtıyordu; halk 'phossy jaw', fosfor çenesi dedi. "
        "Temmuz 1888'de Londra'daki Bryant & May fabrikasının kadın ve genç kız işçileri, yani kibritçi kızlar, greve çıktı. "
        "Şu reklama bakın: aynı şirket kibritlerinin 'üreten işçiye zararsız' olduğunu yazıyor. İşin bize bakan yanı: 2008'de "
        "Robert Marx, fosfor buharının vücutta bisfosfonata benzeyen bileşikler oluşturduğunu öne sürdü. Yüz yıl arayla aynı "
        "hastalık: bir zamanlar kibrit işçisinde, bugün bisfosfonat alan hastada.",
        [F("img/M5/w_fosfor_cene.jpg", "19. yüzyıl tıp kitabından fosfor nekrozu çizimi · Kamu malı"),
         F("img/M5/w_bryant_may.jpg", "Bryant & May reklamı, 1897: 'üreten işçiye zararsız' · Kamu malı")], sure=26)],

    ("M5", "Deri ve boğaz"): [T(
        "1925, Alaska: Nome'da difteri salgını. Antitoksin 20 sürücü ve yaklaşık 150 köpekle 1.085 km taşındı. Heykeli Balto'ya diktiler, en uzun etabı Togo koştu",
        "Tarihten. Ocak 1925'te Alaska'nın Nome kasabasında difteri salgını başladı; elde antitoksin yoktu, kasaba kışın dünyadan "
        "kopuktu. Antitoksin trenle en yakın istasyona geldi, oradan 20 köpek sürücüsü ve yaklaşık 150 kızak köpeği bayrak yarışı "
        "gibi 1.085 kilometre taşıdı. Son etabı koşan Balto ünlü oldu; New York'ta Central Park'a heykeli dikildi. Ama en uzun ve "
        "en tehlikeli etabı, donmuş denizin üstünden, Leonhard Seppala'nın lider köpeği Togo koştu; yaklaşık 400 kilometre. "
        "Hikâye 2019'da 'Togo' adlı filme de konu oldu. Difteri bugün aşıyla nadir; ama boğazda gri zar görürseniz aklınıza "
        "bu kızaklar gelsin.",
        [F("img/M5/w_togo_takim.jpg", "Seppala'nın köpekleri, 1924–25; en soldaki Togo · Carrie McLain Müzesi, CC0"),
         F("img/M5/w_balto_heykel.jpg", "Central Park'taki Balto heykeli · Kamu malı")], sure=24)],

    ("M5", "Parazitler"): [T(
        "Toksoplazma fareyi kediye âşık eder: kedi kokusu, korku yerine cinsel uyarılma bölgelerini çalıştırır. Üstelik enfekte erkek fare dişilere daha çekici gelir",
        "Tarihten değil, bilimden komik bir not. Toksoplazma çoğalmak için kedinin bağırsağına ulaşmak zorunda. Bunun için fareyi "
        "kullanıyor: enfekte fare kedi idrarından kaçmıyor, tersine o kokuya yaklaşıyor. 2011'de Stanford'dan Sapolsky'nin "
        "ekibi baktı: enfekte farede kedi kokusu, beyinde korku devresinin yanında dişi fare kokusunun çalıştırdığı cinsel "
        "uyarılma bölgelerini de çalıştırıyor. Yani korkunun yerine bir tür çekim geliyor. Aynı yıl başka bir çalışma: enfekte "
        "erkek fareler dişilere daha çekici geliyor; dişiler enfekte erkeğin yanında belirgin daha uzun kalıyor. Parazit fareler "
        "arasında cinsel yolla da geçiyor. İnsan tarafında da merak uyandıran bulgular var: Danimarka'da 16 binden fazla kadında "
        "enfeksiyon, kendi işini kurma olasılığının biraz yüksek olmasıyla ilişkili bulundu. İlişki, neden değil; ama kedinizi "
        "sevmeye devam edin, gebeler kum kabını temizlemesin.",
        [F("img/M5/w_toxo_dongu.jpg", "Toxoplasma yaşam döngüsü: kedi son konak · CDC, kamu malı"),
         K("Fare beyninde kedi kokusu = korku yerine çekim")], sure=28)],

    ("M6", "Miyeloproliferatif"): [T(
        "Lu Yong, KML hastası: imatinibi alamayınca Hindistan'dan ucuz jenerik getirdi, binden fazla hastaya ulaştırdı. Hikâyesi 'Dying to Survive' (2018) filmi oldu",
        "Tarihten. Philadelphia kromozomu BCR-ABL adlı bozuk bir enzim yapar; imatinib bu enzimi kilitleyen ilk akıllı ilaçtır ve "
        "KML'yi ölümcül hastalıktan kronik hastalığa çevirdi. Ama pahalıydı. Çinli tekstilci Lu Yong KML hastasıydı; ilacın "
        "parasını ödeyemeyince 2004'te Hindistan'dan kat kat ucuz jenerik imatinib getirmeye başladı ve binden fazla hastaya "
        "ulaştırdı. Kaçakçılıkla yargılandı, hastalar onun için dilekçe yazdı, dava düştü. Hikâyesi 2018'de 'Dying to Survive' "
        "filmi oldu, Çin'de çok büyük gişe yaptı ve tartışma ilaç fiyatı yasalarının değişmesine katkıda bulundu.",
        [F("img/M6/w_philadelphia.jpg", "t(9;22): Philadelphia kromozomu, KML · AFIP, kamu malı"),
         F("img/M6/w_imatinib.jpg", "İmatinib molekülü: BCR-ABL'yi kilitler · CC0")], sure=24)],

    ("M6", "Multipl miyelom"): [T(
        "Colin Powell 2021'de aşılı olduğu hâlde COVID'den öldü; miyelom tedavisi görüyordu. Miyelom antikor yapan hücreyi bozar: aşı yanıtı zayıf kalır",
        "Tarihten, yakın tarihten. ABD'nin eski dışişleri bakanı Colin Powell Ekim 2021'de COVID komplikasyonlarından öldü; aşının "
        "tüm dozlarını olmuştu. Haberlerde 'aşı işe yaramadı' tartışması çıktı; ama Powell multipl miyelom tedavisi görüyordu. "
        "Miyelomda kemik iliğini tek bir bozuk plazma hücresi klonu doldurur; sağlam plazma hücreleri, yani işe yarar antikor "
        "yapan hücreler azalır. Hem hastalık hem tedavisi bağışıklığı baskılar; aşıya yanıt zayıf kalır, enfeksiyon ağır geçer. "
        "Koltukta miyelom hastası gördüğünüzde iki şeyi düşünün: bisfosfonat ve enfeksiyon riski.",
        [F("img/M6/w_miyelom_yayma.jpg", "Kemik iliği yayması: plazma hücreleri · CC BY-SA 3.0"),
         K("Tek klon çok, işe yarar antikor az: enfeksiyon ağır geçer")], sure=22)],

    ("M6", "Hodgkin lenfoma"): [T(
        "Hodgkin 1832'de hastalığı çıplak gözle tanımladı. 1926'da Fox saklanan üç olgunun dokusunu mikroskopla inceledi: ikisi Hodgkin, biri non-Hodgkin lenfomaydı",
        "Tarihten, patolog gözüyle komik bir not. Thomas Hodgkin 1832'de, lenf nodları ve dalağı büyüyen yedi hastayı otopside "
        "çıplak gözle gördüklerine göre tanımladı. Hastalığa adını 1865'te Samuel Wilks verdi. 1926'da Herbert Fox, Guy's "
        "Hastanesi müzesinde saklanan üç olgunun dokusundan kesit alıp mikroskopla baktı: ikisi gerçekten Hodgkin lenfomaydı, "
        "biri ise bugünkü adıyla non-Hodgkin lenfoma. Yani Hodgkin hastalığının ilk olgularından biri Hodgkin değildi. Yanlış tanı "
        "mı? Tam değil: o gün mikroskop tanı aracı değildi, Reed-Sternberg hücresi ancak 1898 ile 1902 arasında tanımlandı. 2000'lerde "
        "bir ekip aynı kesitleri yeniden boyadı; Hodgkin olan iki olguda Reed-Sternberg hücreleri EBV pozitif çıktı. "
        "Ders: çıplak göz benzer görür, tanıyı mikroskop koyar.",
        [F("img/M6/w_reed_sternberg.jpg", "Reed-Sternberg hücresi · Ed Uthman, CC BY-SA 2.0"),
         K("1832: çıplak göz · 1926: mikroskop · 2000'ler: EBV")], sure=26)],
}

# Var olan maddeye eklenen ek görseller: (ders, başlık başı, madde 'ust') -> görsel
EK_GORSEL = {
    ("M5", "Sifiliz", "Birincil"): F("img/M5/w_dil_sankr_cdc.jpg", "Dilde birincil şankr · CDC, kamu malı"),
}

KAYNAK_SATIRI = {
    "M5": "Tarihten görselleri Wikimedia Commons'tan, kamu malı ya da açık lisanslı (CC0, CC BY 3.0/4.0); her görselin altında yazar ve lisans.",
    "M6": "Tarihten görselleri Wikimedia Commons'tan, kamu malı ya da açık lisanslı (CC0, CC BY-SA 2.0/3.0); her görselin altında yazar ve lisans.",
}


def ekle(D):
    ders = D["id"]
    for s in D["slaytlar"]:
        if s.get("tip") == "adim":
            s["maddeler"] = [m for m in s["maddeler"] if not (isinstance(m, dict) and m.get("ust") == ETIKET)]
            for (d, bas), yeni in EKLER.items():
                if d == ders and s["baslik"].startswith(bas):
                    s["maddeler"] += [dict(m) for m in yeni]
            for (d, bas, ust), g in EK_GORSEL.items():
                if d == ders and s["baslik"].startswith(bas):
                    for m in s["maddeler"]:
                        if m.get("ust") == ust and all(x.get("foto") != g["foto"] for x in m.get("gorsel", [])):
                            m.setdefault("gorsel", []).append(dict(g))
        if s.get("tip") == "kaynaklar" and ders in KAYNAK_SATIRI:
            s["maddeler"] = [m for m in s["maddeler"] if not m.startswith("Tarihten görselleri")] + [KAYNAK_SATIRI[ders]]
    return D


if __name__ == "__main__":
    for ders in sys.argv[1:] or ["M5", "M6"]:
        p = os.path.join(REPO, "canli", "dersler", "kaynak", ders + ".json")
        D = json.load(open(p, encoding="utf-8"))
        ekle(D)
        json.dump(D, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        n = sum(1 for s in D["slaytlar"] if s.get("tip") == "adim" for m in s["maddeler"] if m.get("ust") == ETIKET)
        print(ders, n, "Tarihten adımı")
