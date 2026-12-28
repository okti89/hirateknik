"""Unique local SEO data for all 18 Izmir districts served by Hira Teknik Servis."""

DISTRICT_DETAILS: list[dict] = [
    {
        "name": "Bornova",
        "slug": "bornova-teknik-servis",
        "neighborhoods": ["Özkanlar", "Kazımdirik", "Evka 3", "Evka 4", "Erzene", "Atatürk", "Mevlana", "Bornova Merkez"],
        "local_note": (
            "Bornova'nın yoğun apartman ve site yerleşimlerinde özellikle Özkanlar, Kazımdirik ve "
            "Evka 3 çevresinde klima, kombi ve beyaz eşya arızalarına hızlı ulaşım sağlıyoruz. "
            "Öğrenci evlerinden geniş aile konutlarına kadar her marka cihazda aynı gün yerinde arıza tespiti yapıyoruz."
        ),
        "focus": "Yoğun klima kullanımı, kış öncesi kombi bakımı ve çamaşır/buzdolabı acil onarımları.",
    },
    {
        "name": "Karşıyaka",
        "slug": "karsiyaka-teknik-servis",
        "neighborhoods": ["Bostanlı", "Mavişehir", "Alaybey", "Aksoy", "Bahçelievler", "Nergiz", "Şemikler", "Donanmacı"],
        "local_note": (
            "Karşıyaka ve sahil hattındaki Bostanlı ile Mavişehir'de deniz nemi, klimaların dış ünite "
            "performansını ve beyaz eşya elektronik kartlarını doğrudan etkiler. Bölgeye hakim ekibimizle "
            "periyodik klima bakımı, kombi onarımı ve beyaz eşya servisinde aynı gün çözüm sunuyoruz."
        ),
        "focus": "Nem kaynaklı klima bakımı, gaz dolumu, ankastre mutfak ve sessiz buzdolabı/çamaşır onarımı.",
    },
    {
        "name": "Buca",
        "slug": "buca-teknik-servis",
        "neighborhoods": ["Şirinyer", "Tınaztepe", "Kozağaç", "Evka 1", "Buca Koop", "Gediz", "Yaylacık", "Kuruçeşme"],
        "local_note": (
            "İzmir'in en kalabalık ilçelerinden Buca'da Şirinyer, Tınaztepe ve Buca Koop başta olmak üzere "
            "tüm mahallelere planlı ve hızlı teknik servis ekibi yönlendiriyoruz. Kombi bakımı, makineli petek "
            "temizliği ve beyaz eşya tamirinde şeffaf fiyatlı hizmet veriyoruz."
        ),
        "focus": "Kış aylarında kombi ve petek temizliği, yazın split klima bakım ve gaz dolumu.",
    },
    {
        "name": "Konak",
        "slug": "konak-teknik-servis",
        "neighborhoods": ["Alsancak", "Göztepe", "Hatay", "Güzelyalı", "Üçyol", "Basmane", "Kahramanlar", "Mithatpaşa"],
        "local_note": (
            "Alsancak, Hatay, Göztepe ve Güzelyalı gibi merkezi Konak mahallelerinde hem konutlara hem "
            "ofis ve iş yerlerine hızlı teknik servis desteği veriyoruz. Klima bakım-montajından ankastre "
            "fırın, ocak, davlumbaz ve buzdolabı tamirine kadar tek noktadan çözüm sunuyoruz."
        ),
        "focus": "Konut ve ofis klima servisi, merkezi lokasyonda hızlı beyaz eşya ve kombi tamiri.",
    },
    {
        "name": "Bayraklı",
        "slug": "bayrakli-teknik-servis",
        "neighborhoods": ["Mansuroğlu", "Manavkuyu", "Osmangazi", "Adalet", "Çay", "Postacılar", "Soğukkuyu", "Alpaslan"],
        "local_note": (
            "Bayraklı'nın Mansuroğlu, Manavkuyu ve Adalet mahallelerindeki modern rezidans, ofis ve "
            "apartmanlarda inverter klima, yoğuşmalı kombi ve yeni nesil beyaz eşya arızalarına uzman "
            "ekibimizle aynı gün müdahale ediyoruz."
        ),
        "focus": "Rezidans ve ofis iklimlendirme bakımı, yoğuşmalı kombi ve ankastre cihaz servisi.",
    },
    {
        "name": "Karabağlar",
        "slug": "karabaglar-teknik-servis",
        "neighborhoods": ["Üçyol", "Esenyurt", "Yeşilyurt", "Poligon", "Basın Sitesi", "Bozyaka", "Bahçelievler", "Limontepe"],
        "local_note": (
            "Karabağlar'da Basın Sitesi, Poligon, Yeşilyurt ve Bozyaka genelinde geniş servis rotamızla "
            "aynı gün içinde adresinize ulaşıyoruz. Çamaşır, bulaşık, buzdolabı, kombi ve klima "
            "arızalarında onaylı fiyat ve garantili işçilik sunuyoruz."
        ),
        "focus": "Aile konutlarında ekonomik beyaz eşya tamiri, kombi bakımı ve petek yıkama.",
    },
    {
        "name": "Çiğli",
        "slug": "cigli-teknik-servis",
        "neighborhoods": ["Ataşehir", "Egekent", "Evka 2", "Evka 5", "Balatçık", "Sasalı", "Harmandalı", "Küçük Çiğli"],
        "local_note": (
            "Çiğli'de Ataşehir, Egekent, Balatçık ve Evka sitelerinde hızla büyüyen konut projelerine "
            "klima montaj, bakım, kombi onarım ve her marka beyaz eşya teknik servisi sağlıyoruz. "
            "Rüzgarlı ve nemli iklim koşullarına uygun periyodik bakımlarla cihaz ömrünü uzatıyoruz."
        ),
        "focus": "Yeni site klima montajı, kurutma makinesi, kombi ve tüm beyaz eşya arızaları.",
    },
    {
        "name": "Gaziemir",
        "slug": "gaziemir-teknik-servis",
        "neighborhoods": ["Atıfbey", "Dokuz Eylül", "Irmak", "Sevgi", "Aktepe", "Beyazevler", "Sarnıç", "Gazi"],
        "local_note": (
            "Gaziemir merkez, Beyazevler ve Sarnıç mahallelerinde ev ve iş yerlerine hızlı, güvenilir "
            "klima, kombi ve beyaz eşya teknik servis hizmeti veriyoruz. Doğalgaz verimliliği için "
            "makineli petek temizliği ve yıllık kombi bakımında aynı gün randevu oluşturabilirsiniz."
        ),
        "focus": "Kombi bakımı, makineli petek temizliği, klima gaz dolumu ve beyaz eşya tamiri.",
    },
    {
        "name": "Balçova",
        "slug": "balcova-teknik-servis",
        "neighborhoods": ["Korutürk", "Onur", "Eğitim", "Fevzi Çakmak", "Teleferik", "Çetin Emeç", "İnciraltı", "Bahçelerarası"],
        "local_note": (
            "Balçova'nın İnciraltı, Korutürk, Onur ve Teleferik mahallelerinde hem yazlık sıcaklarda "
            "klima performansı hem de ev içi beyaz eşya ve ankastre cihazların kesintisiz çalışması için "
            "aynı gün yerinde teknik servis sunuyoruz."
        ),
        "focus": "İklimlendirme ve klima servisi, ankastre fırın/ocak/davlumbaz ve beyaz eşya onarımı.",
    },
    {
        "name": "Narlıdere",
        "slug": "narlidere-teknik-servis",
        "neighborhoods": ["Sahilevleri", "Huzur", "Ilıca", "Narlı", "Çamtepe", "Yenikale", "2. İnönü", "Altıevler"],
        "local_note": (
            "Narlıdere ve Sahilevleri hattında müstakil konutlar, siteler ve apartmanlarda inverter klima "
            "bakımı, kombi servisi, buzdolabı ve çamaşır/kurutma makinesi onarımlarında temiz ve "
            "garantili işçilikle yanınızdayız."
        ),
        "focus": "Sahil hattı klima bakımı ve gaz dolumu, kombi ve üst segment beyaz eşya servisi.",
    },
    {
        "name": "Güzelbahçe",
        "slug": "guzelbahce-teknik-servis",
        "neighborhoods": ["Yalı", "Maltepe", "Kahramandere", "Yelki", "Siteler", "Çelebi", "Atatürk", "Mustafa Kemal Paşa"],
        "local_note": (
            "Güzelbahçe'de Yalı, Kahramandere, Maltepe ve Yelki çevresindeki villa ve sitelerde klima "
            "montaj-bakım, kombi ve petek temizliği ile tüm beyaz eşya tamir ihtiyaçlarınıza planlı ve "
            "zamanında teknik destek sağlıyoruz."
        ),
        "focus": "Villa ve müstakil evlerde çoklu klima bakımı, kombi, petek temizliği ve beyaz eşya.",
    },
    {
        "name": "Menemen",
        "slug": "menemen-teknik-servis",
        "neighborhoods": ["Ulukent", "Koyundere", "Asarlık", "Uğur Mumcu", "İsmet İnönü", "Mermerli", "Esatpaşa", "Seyrek"],
        "local_note": (
            "Menemen merkez, Ulukent, Koyundere ve Seyrek bölgelerinde hızla artan yeni yerleşimlerde "
            "klima montajı, kombi yıllık bakımı, petek yıkama ve her marka beyaz eşya arızasında "
            "güvenilir teknik servis sunuyoruz."
        ),
        "focus": "Ulukent ve Menemen genelinde yeni klima kurulumu, kombi bakımı ve beyaz eşya tamiri.",
    },
    {
        "name": "Torbalı",
        "slug": "torbali-teknik-servis",
        "neighborhoods": ["Ayrancılar", "Yazıbaşı", "Tepeköy", "Ertuğrul", "Muratbey", "Alpkent", "Atatürk", "Pancar"],
        "local_note": (
            "Torbalı merkez, Ayrancılar ve Yazıbaşı mahallelerinde kışın yüksek ısınma ihtiyacı ve "
            "yazın yoğun sıcaklara karşı kombi bakım-onarım, petek temizliği, klima ve beyaz eşya "
            "servisinde garantili çözümler üretiyoruz."
        ),
        "focus": "Ayrancılar ve Torbalı merkezde kombi, petek temizliği, klima ve buzdolabı servisi.",
    },
    {
        "name": "Kemalpaşa",
        "slug": "kemalpasa-teknik-servis",
        "neighborhoods": ["Sekiz Eylül", "Soğukpınar", "Mehmet Akif Ersoy", "Ulucak", "Armutlu", "Ören", "Bağyurdu", "Çınar"],
        "local_note": (
            "Kemalpaşa merkez, Ulucak ve Armutlu çevresinde kış aylarının daha serin geçmesi nedeniyle "
            "kombi ve petek verimliliği büyük önem taşır. Her marka kombi, klima ve beyaz eşya için "
            "yerinde ve garantili teknik servis veriyoruz."
        ),
        "focus": "Kombi bakımı ve onarımı, makineli petek temizliği, klima ve beyaz eşya servisi.",
    },
    {
        "name": "Urla",
        "slug": "urla-teknik-servis",
        "neighborhoods": ["İskele", "Kalabak", "Çeşmealtı", "Zeytinalanı", "Atatürk", "Yeni", "Sıra", "Torasan"],
        "local_note": (
            "Urla merkez, İskele, Kalabak, Zeytinalanı ve Çeşmealtı'ndaki dört mevsim kullanılan evler "
            "ve yazlıklarda sezon öncesi klima bakımı, gaz dolumu, kombi ve buzdolabı/çamaşır makinesi "
            "tamiri için randevulu hızlı servis sunuyoruz."
        ),
        "focus": "Sezonluk ve kalıcı konutlarda klima bakım/gaz dolumu, soğutma ve beyaz eşya tamiri.",
    },
    {
        "name": "Menderes",
        "slug": "menderes-teknik-servis",
        "neighborhoods": ["Cüneytbey", "Kasımpaşa", "Kemalpaşa", "Gümüldür", "Özdere", "Görece", "Oğlananası", "Develi"],
        "local_note": (
            "Menderes merkez, Görece, Gümüldür ve Özdere hattında hem ilçe içi konutlara hem sahil "
            "bölgelerine klima bakım-montaj, kombi tamiri ve beyaz eşya onarım hizmeti sağlıyoruz."
        ),
        "focus": "Görece ve Menderes merkezde kombi/beyaz eşya, sahil hattında klima ve soğutma servisi.",
    },
    {
        "name": "Seferihisar",
        "slug": "seferihisar-teknik-servis",
        "neighborhoods": ["Sığacık", "Akarca", "Camikebir", "Çolak İbrahim Bey", "Hıdırlık", "Ürkmez", "Bengiler", "Turabiye"],
        "local_note": (
            "Seferihisar, Sığacık, Akarca ve Ürkmez bölgelerinde deniz ikliminin yarattığı nem ve kirece "
            "karşı klima bakım-onarım, buzdolabı soğutma servisi, çamaşır/bulaşık makinesi ve kombi "
            "tamirinde güvenilir teknik destek sunuyoruz."
        ),
        "focus": "Klima bakım ve gaz dolumu, buzdolabı soğutma arızaları ve tüm beyaz eşya servisi.",
    },
    {
        "name": "Aliağa",
        "slug": "aliaga-teknik-servis",
        "neighborhoods": ["Siteler", "Kurtuluş", "Kültür", "Yeni", "Atatürk", "Kazım Dirik", "Yalı", "Yeni Şakran"],
        "local_note": (
            "Aliağa merkez, Siteler ve Yeni Şakran genelinde ev ve iş yerlerindeki klima, kombi, "
            "petek temizliği ve beyaz eşya arızalarına şeffaf fiyat ve garantili işçilik anlayışıyla "
            "planlı teknik servis desteği veriyoruz."
        ),
        "focus": "Kombi bakımı, klima servisi, petek temizliği ve her marka beyaz eşya tamiri.",
    },
]
