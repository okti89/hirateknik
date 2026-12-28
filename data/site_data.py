"""Site-wide structured data for Hira Teknik Servis."""

SITE = {
    "brand": "Hira Teknik Servis",
    "brand_line1": "HİRA",
    "brand_line2": "TEKNİK SERVİS",
    "tagline": "Klima, Kombi & Beyaz Eşya Teknik Servis",
    "domain": "https://hirateknikservis.com",
    "city": "İzmir",
    "phone_display": "0549 212 19 14",
    "phone_href": "tel:+905492121914",
    "phone_e164": "+905492121914",
    "whatsapp_href": (
        "https://wa.me/905492121914"
        "?text=Merhaba%2C%20Hira%20Teknik%20Servis%20i%C3%A7in%20ar%C4%B1za%2Fbak%C4%B1m%20bilgisi%20almak%20istiyorum."
    ),
    "hours_display": "Her Gün 08:00 – 22:00",
    "hours_schema": "Mo-Su 08:00-22:00",
    "title": "Hira Teknik Servis | İzmir Klima, Kombi & Beyaz Eşya Tamiri",
    "description": (
        "İzmir klima servisi, kombi tamiri, beyaz eşya tamircisi, petek temizliği ve "
        "iklimlendirme servisi. Aynı gün garantili müdahale: 0549 212 19 14."
    ),
    "keywords": (
        "hira teknik servis, izmir teknik servis, hira iklimlendirme, hira soğutma, hira beyaz eşya, "
        "izmir kombi servisi, izmir kombi tamiri, izmir klima servisi, izmir klima tamiri, "
        "izmir beyaz eşya servisi, izmir beyaz eşya tamiri, izmir petek temizliği, izmir klima gaz dolumu"
    ),
}

TRUST_BADGES = [
    {"title": "Güvenilir Servis", "icon": "shield"},
    {"title": "Hızlı Müdahale", "icon": "clock_fast"},
    {"title": "Garantili İşçilik", "icon": "badge"},
    {"title": "Uygun Fiyat", "icon": "coins"},
]

FEATURED_SERVICES = [
    {
        "title_line1": "Klima",
        "title_line2": "Servisi",
        "alt": "İzmir klima bakım, montaj ve gaz dolumu servisi",
        "image": "service_klima.jpg",
        "href": "hizmetler/klima-servisi/",
    },
    {
        "title_line1": "Kombi",
        "title_line2": "Servisi",
        "alt": "İzmir kombi bakım ve onarım servisi",
        "image": "service_kombi.jpg",
        "href": "hizmetler/kombi-servisi/",
    },
    {
        "title_line1": "Beyaz Eşya",
        "title_line2": "Servisi",
        "alt": "İzmir beyaz eşya tamir ve bakım servisi",
        "image": "service_beyaz_esya.jpg",
        "href": "hizmetler/beyaz-esya-servisi/",
    },
    {
        "title_line1": "Petek",
        "title_line2": "Temizliği",
        "alt": "İzmir makineli petek temizliği ve klima gaz dolumu servisi",
        "image": "service_petek.jpg",
        "href": "hizmetler/petek-temizligi/",
    },
]

SERVICES = [
    {
        "slug": "klima-servisi",
        "title": "Klima Servisi",
        "variants": "klima tamiri, klima bakımı, klima montajı, klima tamircisi",
        "image": "service_klima.jpg",
        "seo_title": "İzmir Klima Servisi & Tamiri | Bakım, Montaj – Hira Teknik",
        "short": "Her marka split ve inverter klima bakım, montaj, söküm ve arıza onarımı.",
        "intro": (
            "İzmir'in sıcak yaz aylarında ve kış ısıtma dönemlerinde klimanızın yüksek verimle "
            "çalışması için her marka split ve inverter klimaya bakım, montaj, söküm-takım ve "
            "yerinde arıza onarım hizmeti sunuyoruz."
        ),
        "issues": [
            "Soğutmama veya ısıtmama sorunları",
            "İç üniteden su akıtma ve drenaj tıkanıklığı",
            "Kötü koku, filtre ve serpantin temizliği",
            "Kart, sensör, fan motoru ve kumanda arızaları",
            "Klima montajı, yer değişimi ve söküm işlemleri",
        ],
    },
    {
        "slug": "kombi-servisi",
        "title": "Kombi Servisi",
        "variants": "kombi tamiri, kombi bakımı, kombi tamircisi, kombi arıza onarımı",
        "image": "service_kombi.jpg",
        "seo_title": "İzmir Kombi Servisi & Tamiri | Yıllık Bakım – Hira Teknik",
        "short": "Her marka kombi yıllık bakım, arıza tespiti ve garantili onarım hizmeti.",
        "intro": (
            "Kombinizin güvenli, sessiz ve düşük doğalgaz tüketimiyle çalışması için İzmir "
            "genelinde her marka kombiye periyodik bakım, arıza tespiti ve garantili parça "
            "değişim hizmeti veriyoruz."
        ),
        "issues": [
            "Ateşleme yapmama ve sık sık arızaya geçme",
            "Sıcak su dalgalanması veya hiç ısınmaması",
            "Su basıncı düşmesi ve genleşme tankı sorunları",
            "Üç yollu vana, pompa ve eşanjör arızaları",
            "Yıllık kış öncesi verimlilik ve güvenlik bakımı",
        ],
    },
    {
        "slug": "beyaz-esya-servisi",
        "title": "Beyaz Eşya Servisi",
        "variants": "beyaz eşya tamiri, beyaz eşya tamircisi, beyaz eşya bakımı",
        "image": "service_beyaz_esya.jpg",
        "seo_title": "İzmir Beyaz Eşya Servisi & Tamiri | Hira Teknik",
        "short": "Ev ve iş yeri beyaz eşyalarınız için aynı gün yerinde teknik servis.",
        "intro": (
            "Günlük yaşamı aksatan beyaz eşya arızalarına beklemeden çözüm üretiyoruz. İzmir ve "
            "tüm ilçelerinde her marka çamaşır, bulaşık, kurutma makinesi, buzdolabı ve ankastre "
            "cihazlarda yerinde arıza tespiti yapıyoruz."
        ),
        "issues": [
            "Çalışmama, sigorta attırma ve elektronik kart arızaları",
            "Su alma, boşaltma ve sızıntı problemleri",
            "Isıtmama, soğutmama ve performans kaybı",
            "Aşırı titreşim, rulman ve motor sesi",
            "Kapak kilidi, conta ve sensör değişimleri",
        ],
    },
    {
        "slug": "petek-temizligi",
        "title": "Petek Temizliği",
        "variants": "petek yıkama, kalorifer petek temizliği, makineli petek temizleme",
        "image": "service_petek.jpg",
        "seo_title": "İzmir Petek Temizliği & Yıkama | Makineli – Hira Teknik",
        "short": "Yüksek ısınma verimi ve tasarruf için makineli ilaçlı petek yıkama.",
        "intro": (
            "Zamanla tesisat ve radyatör içinde biriken çamur, kireç ve tortular ısınma verimini "
            "düşürür ve doğalgaz faturanızı artırır. Evi kirletmeden profesyonel makineli ve "
            "koruyucu ilaçlı petek temizliği yapıyoruz."
        ),
        "issues": [
            "Peteklerin alt kısmının soğuk, üstünün sıcak kalması",
            "Kombinin yüksek derecede çalışmasına rağmen evin ısınmaması",
            "Uzak odalardaki radyatörlere sıcak su gitmemesi",
            "Tesisat içi çamur, kireç ve tortu birikimi",
            "Hava alma, vana kontrolü ve regülasyon ayarı",
        ],
    },
    {
        "slug": "camasir-makinesi-servisi",
        "title": "Çamaşır Makinesi Servisi",
        "variants": "çamaşır makinesi tamiri, çamaşır makinesi tamircisi, çamaşır makinesi bakımı",
        "image": "service_camasir.jpg",
        "seo_title": "İzmir Çamaşır Makinesi Servisi & Tamiri | Hira Teknik",
        "short": "Sıkma, su boşaltma, kart ve rulman arızalarına hızlı ve garantili çözüm.",
        "intro": (
            "Her marka önden ve üstten yüklemeli çamaşır makinesinde oluşan mekanik ve "
            "elektronik arızalara İzmir genelinde aynı gün yerinde müdahale ederek cihazınızı "
            "test edilmiş ve garantili şekilde teslim ediyoruz."
        ),
        "issues": [
            "Sıkma yapmama veya programda takılı kalma",
            "Su boşaltmama ve tahliye pompası tıkanıklığı",
            "Kazan rulmanı ve amortisör kaynaklı yüksek ses",
            "Kapı kilidi arızası ve su sızıntısı",
            "Rezistans, motor kömürü ve anakart onarımı",
        ],
    },
    {
        "slug": "bulasik-makinesi-servisi",
        "title": "Bulaşık Makinesi Servisi",
        "variants": "bulaşık makinesi tamiri, bulaşık makinesi tamircisi, bulaşık makinesi bakımı",
        "image": "service_bulasik.jpg",
        "seo_title": "İzmir Bulaşık Makinesi Servisi & Tamiri | Hira Teknik",
        "short": "Yıkama performansı, ısıtma ve su sızıntısı sorunlarında yerinde onarım.",
        "intro": (
            "Bulaşıklarınız temiz veya kuru çıkmıyorsa ya da makineniz su almıyorsa profesyonel "
            "destekle arızayı kalıcı olarak gideriyoruz. İzmir'de tüm ilçelerde hızlı bulaşık "
            "makinesi teknik servisi sağlıyoruz."
        ),
        "issues": [
            "Temiz yıkamama ve deterjan kapağı açılmaması",
            "Suyu ısıtmama ve kurutma yapmama",
            "Su almama veya alt kısımdan su kaçırma",
            "Pervane kolu, pompa ve su sayacı arızaları",
            "Program kartı ve sensör hataları",
        ],
    },
    {
        "slug": "buzdolabi-servisi",
        "title": "Buzdolabı Servisi",
        "variants": "buzdolabı tamiri, buzdolabı tamircisi, buzdolabı gaz dolumu, soğutma servisi",
        "image": "service_buzdolabi.jpg",
        "seo_title": "İzmir Buzdolabı Servisi & Tamiri | Soğutma – Hira Teknik",
        "short": "Soğutmama, karlanma, motor ve gaz kaçağında uzman soğutma servisi.",
        "intro": (
            "Buzdolabındaki soğutma sorunları gıdaların bozulmasına yol açmadan hızlı müdahale "
            "gerektirir. No-Frost ve statik her marka buzdolabı ve derin dondurucuda uzman "
            "soğutma servisi sunuyoruz."
        ),
        "issues": [
            "Alt veya üst bölmenin yeterince soğutmaması",
            "Aşırı karlanma, buzlanma ve drenaj tıkanması",
            "Kompresör (motor), röle ve termik arızaları",
            "Gaz kaçağı tespiti ve gaz dolumu",
            "Kapı contası, fan motoru ve kart onarımı",
        ],
    },
    {
        "slug": "kurutma-makinesi-servisi",
        "title": "Kurutma Makinesi Servisi",
        "variants": "kurutma makinesi tamiri, kurutma makinesi bakımı, kurutma makinesi temizliği",
        "image": "service_kurutma.jpg",
        "seo_title": "İzmir Kurutma Makinesi Servisi & Tamiri | Hira Teknik",
        "short": "Isıtmama, sensör, kayış ve ses arızalarında teknik bakım ve tamir.",
        "intro": (
            "Isı pompalı ve kondenserli her marka kurutma makinesinde ısı kaybı, kurutmama, "
            "nem sensörü ve tambur arızalarını hızlıca tespit ediyor, iç kondenser ve hava "
            "kanalı temizliğiyle performansı ilk günkü seviyesine getiriyoruz."
        ),
        "issues": [
            "Çamaşırları nemli bırakma veya hiç ısıtmama",
            "Su haznesi dolu uyarısı ve pompa arızası",
            "Tambur dönmemesi ve kayış kopması",
            "Kondenser, filtre ve iç kanal temizliği",
            "Aşırı ses, koku ve elektronik kart hataları",
        ],
    },
    {
        "slug": "firin-servisi",
        "title": "Fırın Servisi",
        "variants": "fırın tamiri, ankastre fırın tamiri, fırın rezistans değişimi, fırın tamircisi",
        "image": "service_firin.jpg",
        "seo_title": "İzmir Fırın Servisi & Tamiri | Ankastre & Solo – Hira Teknik",
        "short": "Ankastre ve solo fırınlarda rezistans, termostat ve kapak onarımı.",
        "intro": (
            "Yemekleri eşit pişirmeyen, ısınmayan veya sigorta attıran ankastre ve solo "
            "fırınlar için İzmir genelinde güvenli ve garantili onarım hizmeti sunuyoruz."
        ),
        "issues": [
            "Alt veya üst rezistansın ısıtmaması",
            "Turbo fan motoru arızası ve eşit pişirmeme",
            "Termostat, ısı sensörü ve şalter sorunları",
            "Fırın kapak camı, menteşe ve conta değişimi",
            "Zamanlayıcı ve dokunmatik panel onarımı",
        ],
    },
    {
        "slug": "ocak-servisi",
        "title": "Ocak Servisi",
        "variants": "ocak tamiri, ankastre ocak tamiri, doğalgaz ocak dönüşümü, ocak tamircisi",
        "image": "service_ocak.jpg",
        "seo_title": "İzmir Ocak Servisi & Tamiri | Gazlı & Elektrikli – Hira Teknik",
        "short": "Gazlı ve elektrikli ocaklarda ateşleme, brülör ve emniyet ventili tamiri.",
        "intro": (
            "Set üstü ve ankastre gazlı, cam veya elektrikli ocaklarda güvenlik en önceliğimizdir. "
            "Ateşleme yapmayan, alevi sönen veya gaz kokusu şüphesi oluşturan ocaklara hızlı "
            "müdahale ediyoruz."
        ),
        "issues": [
            "Çakmak ateşleme yapmama ve buji arızası",
            "Gazı bırakınca alevin sönmesi (termokupl sorunu)",
            "Düzensiz yanma, is yapma ve brülör temizliği",
            "Düğme, musluk ve emniyet ventili değişimi",
            "Doğalgaz – LPG dönüşümü ve meme ayarı",
        ],
    },
    {
        "slug": "davlumbaz-servisi",
        "title": "Davlumbaz Servisi",
        "variants": "davlumbaz tamiri, aspiratör tamiri, davlumbaz motor değişimi",
        "image": "service_davlumbaz.jpg",
        "seo_title": "İzmir Davlumbaz Servisi & Tamiri | Motor – Hira Teknik",
        "short": "Çekiş düşüklüğü, motor, aydınlatma ve tuş takımı arıza onarımı.",
        "intro": (
            "Mutfakta koku ve buharı yeterince çekmeyen, sesli çalışan ya da tuş takımı "
            "arızalanan her marka davlumbaz ve aspiratörde yerinde bakım ve onarım hizmeti veriyoruz."
        ),
        "issues": [
            "Çekiş düşüklüğü ve baca bağlantı sorunları",
            "Motor arızası, uğultu ve titreşim",
            "Tuş takımı, dokunmatik panel ve kart tamiri",
            "Aydınlatma ampul ve LED trafosu değişimi",
            "Metal ve karbon filtre yenileme desteği",
        ],
    },
    {
        "slug": "klima-gaz-dolumu",
        "title": "Klima Gaz Dolumu",
        "variants": "klima gaz basma, R32 klima gaz dolumu, R410A gaz dolumu, klima kaçak tespiti",
        "image": "service_klima_gaz.jpg",
        "seo_title": "İzmir Klima Gaz Dolumu & Basma | R32 & R410A – Hira Teknik",
        "short": "Kaçak kontrolü, vakumlama ve R32 / R410A profesyonel gaz dolum hizmeti.",
        "intro": (
            "Soğutma gücü azalan klimalarda yalnızca gaz basmak yeterli değildir; önce kaçak "
            "kontrolü ve vakumlama yapılarak cihazınızın fabrika değerlerine uygun R32 veya "
            "R410A gaz dolumu gerçekleştirilir."
        ),
        "issues": [
            "Eksik gaz nedeniyle soğutma ve ısıtma kaybı",
            "Basınç testi ve azotla kaçak kontrolü",
            "Boru rekoru ve vana bağlantılarında sızıntı",
            "Profesyonel vakumlama sonrası net gramajlı dolum",
            "R32 ve R410A klima gaz dolum hizmeti",
        ],
    },
]

VALUES = [
    {
        "num": "01",
        "title": "Güvenilir Servis",
        "desc": "Şeffaf fiyatlandırma ve deneyimli uzman teknisyen kadrosu.",
    },
    {
        "num": "02",
        "title": "Hızlı Müdahale",
        "desc": "İzmir genelinde aynı gün yerinde arıza tespiti ve çözüm.",
    },
    {
        "num": "03",
        "title": "Garantili İşçilik",
        "desc": "Yapılan tüm onarım ve değişen parçalarda servis garantisi.",
    },
    {
        "num": "04",
        "title": "Uygun Fiyat",
        "desc": "Onayınız olmadan ekstra işlem yapılmaz; sürpriz ücret yok.",
    },
]

DISTRICTS = [
    "Bornova",
    "Karşıyaka",
    "Buca",
    "Konak",
    "Bayraklı",
    "Karabağlar",
    "Çiğli",
    "Gaziemir",
    "Balçova",
    "Narlıdere",
    "Güzelbahçe",
    "Menemen",
    "Torbalı",
    "Kemalpaşa",
    "Urla",
    "Menderes",
    "Seferihisar",
    "Aliağa",
]

FAQS = [
    {
        "q": "İzmir'in hangi ilçelerine servis hizmeti veriyorsunuz?",
        "a": (
            "Başta Bornova, Karşıyaka, Buca, Konak, Bayraklı, Karabağlar, Çiğli ve Gaziemir "
            "olmak üzere İzmir'in merkez ve çevre ilçelerinin tamamına klima, kombi, iklimlendirme, "
            "soğutma ve beyaz eşya teknik servis hizmeti veriyoruz."
        ),
    },
    {
        "q": "Aynı gün servis kaydı oluşturabilir miyim?",
        "a": (
            "Evet. Gün içinde 0549 212 19 14 numaramızdan veya WhatsApp hattımızdan ulaştığınızda "
            "bölgenize en yakın teknik ekibimizi aynı gün adresinize yönlendirmeye çalışıyoruz."
        ),
    },
    {
        "q": "Yapılan tamir ve bakım işlemleri garantili mi?",
        "a": (
            "Evet. Hira Teknik Servis olarak gerçekleştirdiğimiz tüm işçilikler ve değişen "
            "parçalar servis garantimiz altındadır."
        ),
    },
    {
        "q": "Hangi marka cihazlara bakım ve tamir yapıyorsunuz?",
        "a": (
            "Her marka klima, kombi, buzdolabı, çamaşır, kurutma, bulaşık makinesi, fırın, "
            "ocak ve davlumbaz için bağımsız özel teknik servis olarak hizmet sunuyoruz."
        ),
    },
    {
        "q": "Klima gaz dolumu ve petek temizliği ne kadar sürer?",
        "a": (
            "Klima gaz dolumu ve kaçak kontrolü ortalama 45–60 dakika, makineli petek temizliği "
            "ise daire büyüklüğüne göre yaklaşık 1–1,5 saat sürer."
        ),
    },
]
