"""Tailored, brand-accurate SEO data for 15 major appliance & HVAC brands in Izmir."""

BRAND_DETAILS: list[dict] = [
    {
        "name": "Arçelik",
        "slug": "arcelik-servisi",
        "group": "Beyaz Eşya, Klima ve Kombi",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "kombi-servisi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "İzmir'de en yaygın kullanılan markaların başında gelen Arçelik buzdolabı, çamaşır, "
            "bulaşık, kurutma makinesi, ankastre mutfak cihazları, klima ve kombiler için "
            "aynı gün bakım ve onarım hizmeti veriyoruz."
        ),
        "issues": [
            ("Arçelik Buzdolabı Soğutma & Defrost", "No-Frost hava kanalı donması, fan motoru, sensör ve kompresör arızaları yerinde çözülür."),
            ("Arçelik Çamaşır & Kurutma Makinesi", "Sıkma yapmama, tahliye pompası, rulman sesi ve ısı pompası bakım/tamiri yapılır."),
            ("Arçelik Bulaşık Makinesi", "Isıtmama, temiz yıkamama, su sızıntısı ve program kartı arızaları giderilir."),
            ("Arçelik Klima & Kombi Bakımı", "Split/inverter klima gaz dolumu, bakım-montaj ve kombi yıllık bakımı uygulanır."),
        ],
    },
    {
        "name": "Beko",
        "slug": "beko-servisi",
        "group": "Beyaz Eşya, Klima ve Kombi",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "kombi-servisi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Beko marka buzdolabı, çamaşır makinesi, bulaşık makinesi, kurutma makinesi, fırın, "
            "ocak, davlumbaz, klima ve kombilerinizde İzmir genelinde bağımsız özel teknik servis "
            "olarak hızlı arıza tespiti ve garantili onarım sağlıyoruz."
        ),
        "issues": [
            ("Beko Buzdolabı & Derin Dondurucu", "Alt bölme soğutmama, karlanma, kapı contası ve gaz kaçağı onarımları yapılır."),
            ("Beko Çamaşır & Bulaşık Makinesi", "Su alma/boşaltma, rezistans, amortisör ve elektronik kart arızaları çözülür."),
            ("Beko Kurutma Makinesi", "Isıtmama, kondenser tıkanıklığı, kayış ve su pompası arızaları giderilir."),
            ("Beko Klima & Kombi Servisi", "Sezonluk klima bakımı, gaz dolumu ve kombi arıza onarımı sunulur."),
        ],
    },
    {
        "name": "Vestel",
        "slug": "vestel-servisi",
        "group": "Beyaz Eşya ve Klima",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "klima-gaz-dolumu",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Vestel buzdolabı, çamaşır, bulaşık, kurutma makinesi, ankastre fırın/ocak/davlumbaz "
            "ve inverter klimalar için İzmir ve tüm ilçelerinde "
            "yerinde ölçüm, şeffaf fiyat ve garantili tamir hizmeti veriyoruz."
        ),
        "issues": [
            ("Vestel Klima Bakım & Gaz Dolumu", "Soğutmama, iç ünite su damlatma, sensör hatası ve R32/R410A gaz dolumu yapılır."),
            ("Vestel Buzdolabı Soğutma Arızaları", "Defrost arızası, kart, fan ve motor problemleri hızlıca tespit edilip onarılır."),
            ("Vestel Çamaşır & Bulaşık Makinesi", "Programda takılma, sıkma yapmama, pompa ve ısıtma sorunları çözülür."),
            ("Vestel Ankastre Mutfak Servisi", "Fırın rezistansı, ocak ateşleme/termokupl ve davlumbaz motor tamiri yapılır."),
        ],
    },
    {
        "name": "Viessmann",
        "slug": "viessmann-servisi",
        "group": "Kombi, Klima ve Isıtma Sistemleri",
        "service_slugs": [
            "kombi-servisi",
            "petek-temizligi",
            "klima-servisi",
            "klima-gaz-dolumu",
        ],
        "intro": (
            "Yüksek verimli yoğuşmalı kombileri ve iklimlendirme sistemleriyle bilinen Viessmann "
            "cihazlarınızda İzmir genelinde yıllık bakım, hata "
            "kodu tespiti, kombi onarımı ve makineli petek temizliği hizmeti sunuyoruz."
        ),
        "issues": [
            ("Viessmann Yoğuşmalı Kombi Bakımı", "Yanma odası, yoğuşma sifonu, brülör ve genleşme tankı kapsamlı bakımdan geçirilir."),
            ("Viessmann Arıza Kodu & Ateşleme", "F2, F4, F5 gibi ateşleme, sensör ve fan hataları ölçümle tespit edilip giderilir."),
            ("Sıcak Su & Basınç Sorunları", "Plaka eşanjör, üç yollu vana, pompa ve basınç düşmesi arızaları kalıcı çözülür."),
            ("Petek Temizliği & Klima Servisi", "Kombi verimini artıran makineli petek yıkama ve Viessmann klima bakımı yapılır."),
        ],
    },
    {
        "name": "Vaillant",
        "slug": "vaillant-servisi",
        "group": "Kombi, Klima ve Isıtma Sistemleri",
        "service_slugs": [
            "kombi-servisi",
            "petek-temizligi",
            "klima-servisi",
            "klima-gaz-dolumu",
        ],
        "intro": (
            "Vaillant kombi ve klima sistemlerinin uzun ömürlü ve ekonomik çalışması için düzenli "
            "bakım ve uzman müdahale gerekir. İzmir ve tüm ilçelerinde bağımsız özel teknik servis "
            "olarak Vaillant kombi tamiri, yıllık bakım ve petek temizliği sağlıyoruz."
        ),
        "issues": [
            ("Vaillant Kombi Arıza Onarımı", "F22, F28, F29 gibi basınç ve ateşleme arızalarında doğru teşhis ve onarım yapılır."),
            ("Sirkülasyon & Üç Yollu Vana", "Peteklerin ısınmaması veya sıcak su dalgalanmasında vana ve eşanjör kontrol edilir."),
            ("Yıllık Verimlilik Bakımı", "Gaz emniyeti, genleşme tankı basıncı, fan ve dönüş filtresi bakımı eksiksiz yapılır."),
            ("Vaillant Klima & Petek Temizliği", "Klima bakım/gaz dolumu ve tesisat içi tortuları temizleyen makineli petek yıkama sunulur."),
        ],
    },
    {
        "name": "Profilo",
        "slug": "profilo-servisi",
        "group": "Beyaz Eşya ve Mutfak Cihazları",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Dayanıklı ev aletleriyle tercih edilen Profilo marka buzdolabı, çamaşır makinesi, "
            "bulaşık makinesi, kurutma makinesi, fırın, ocak ve davlumbazlarınız için İzmir'de "
            "aynı gün yerinde onarım sunuyoruz."
        ),
        "issues": [
            ("Profilo Buzdolabı Servisi", "Soğutmama, alarm uyarısı, fan motoru ve defrost arızaları yerinde onarılır."),
            ("Profilo Çamaşır & Kurutma", "Rulman sesi, amortisör, kapı kilidi, kayış ve ısıtma sorunları çözülür."),
            ("Profilo Bulaşık Makinesi", "Isı pompası, su giriş ventili, su sızıntısı ve kurutma arızaları giderilir."),
            ("Profilo Ankastre Fırın & Ocak", "Rezistans, termostat, ateşleme bujisi ve davlumbaz motor tamiri yapılır."),
        ],
    },
    {
        "name": "Bosch",
        "slug": "bosch-servisi",
        "group": "Beyaz Eşya, Klima ve Kombi",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "kombi-servisi",
            "klima-servisi",
            "petek-temizligi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Bosch marka beyaz eşya, ankastre set, klima ve kombiler hassas sensör ve elektronik "
            "yapılara sahiptir. İzmir genelinde tüm Bosch cihazlarda "
            "doğru ölçüm, kaliteli parça ve garantili işçilikle hizmet veriyoruz."
        ),
        "issues": [
            ("Bosch Çamaşır & Kurutma Makinesi", "E18 tahliye hatası, motor/rulman sesi, ısı pompası ve kondenser temizliği yapılır."),
            ("Bosch Bulaşık Makinesi", "E15 su kaçağı, E09 ısıtma pompası ve sirkülasyon motoru arızaları çözülür."),
            ("Bosch Buzdolabı Servisi", "No-Frost buzlanma, sensör, fan ve kompresör sorunlarına hızlı müdahale edilir."),
            ("Bosch Kombi & Klima Bakımı", "Yoğuşmalı kombi yıllık bakımı, petek temizliği ve klima bakım/gaz dolumu yapılır."),
        ],
    },
    {
        "name": "Siemens",
        "slug": "siemens-servisi",
        "group": "Beyaz Eşya, Ankastre ve Klima",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Siemens buzdolabı, çamaşır, bulaşık, kurutma makinesi, ankastre fırın/ocak/davlumbaz "
            "ve klimalarınız için İzmir ve tüm ilçelerinde teknik servis desteği "
            "sunuyoruz. Arızayı yerinde ölçerek şeffaf fiyatla kalıcı onarım yapıyoruz."
        ),
        "issues": [
            ("Siemens Buzdolabı & No-Frost", "Soğutma dengesizliği, sensör, defrost ve elektronik kart arızaları giderilir."),
            ("Siemens Çamaşır & Kurutma", "Tahliye pompası, kapak kilidi, ısı pompası temizliği ve tambur bakımı yapılır."),
            ("Siemens Bulaşık Makinesi", "Isı pompası, su sayacı, aquastop ve sızıntı problemleri yerinde onarılır."),
            ("Siemens Ankastre & Klima", "Fırın rezistansı, ocak emniyet ventili, davlumbaz ve klima bakımı sağlanır."),
        ],
    },
    {
        "name": "Altus",
        "slug": "altus-servisi",
        "group": "Beyaz Eşya ve Klima",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "firin-servisi",
            "ocak-servisi",
        ],
        "intro": (
            "Ekonomik ve yaygın kullanımıyla bilinen Altus marka buzdolabı, çamaşır makinesi, "
            "bulaşık makinesi, kurutma makinesi, fırın, ocak ve klimalar için İzmir genelinde "
            "uygun fiyatlı ve garantili tamir sunuyoruz."
        ),
        "issues": [
            ("Altus Buzdolabı Servisi", "Soğutmama, karlanma, termostat, fan ve gaz dolumu işlemleri yapılır."),
            ("Altus Çamaşır & Bulaşık Makinesi", "Sıkma, su boşaltma, rezistans ve kart arızalarına aynı gün müdahale edilir."),
            ("Altus Kurutma Makinesi", "Isıtmama, kayış, sensör ve iç tüy/kondenser temizliği gerçekleştirilir."),
            ("Altus Klima & Mutfak Cihazları", "Klima bakım/montaj, gaz dolumu, fırın ve ocak tamiri sağlanır."),
        ],
    },
    {
        "name": "Baymak",
        "slug": "baymak-servisi",
        "group": "Kombi, Klima ve Isıtma Sistemleri",
        "service_slugs": [
            "kombi-servisi",
            "petek-temizligi",
            "klima-servisi",
            "klima-gaz-dolumu",
        ],
        "intro": (
            "Baymak yoğuşmalı/konvansiyonel kombiler ve inverter klimalar için İzmir'in tüm "
            "ilçelerinde periyodik bakım, arıza onarımı, "
            "klima gaz dolumu ve makineli petek temizliği hizmeti veriyoruz."
        ),
        "issues": [
            ("Baymak Kombi Hata Kodları", "E01 ateşleme, E03 baca/prosestat, E10 düşük su basıncı arızaları yerinde çözülür."),
            ("Baymak Kombi Yıllık Bakım", "Brülör, eşanjör, genleşme tankı ve dönüş filtresi bakımıyla yakıt verimi artırılır."),
            ("Baymak Klima Servisi", "Montaj, söküm, detaylı serpantin temizliği ve R32/R410A gaz dolumu yapılır."),
            ("Makineli Petek Temizliği", "Baymak kombinizin daha düşük derecede verimli ısıtması için tesisat yıkanır."),
        ],
    },
    {
        "name": "Demirdöküm",
        "slug": "demirdokum-servisi",
        "group": "Kombi, Klima ve Isıtma Sistemleri",
        "service_slugs": [
            "kombi-servisi",
            "petek-temizligi",
            "klima-servisi",
            "klima-gaz-dolumu",
        ],
        "intro": (
            "Türkiye'nin en köklü ısıtma markalarından Demirdöküm kombi ve klimalarınızda İzmir "
            "genelinde aynı gün arıza tespiti, yıllık kombi "
            "bakımı, klima bakımı ve petek temizliği hizmeti sunuyoruz."
        ),
        "issues": [
            ("Demirdöküm Kombi Tamiri", "F1, F4, F5, F10 gibi yaygın arıza kodlarında sensör, kart ve gaz valfi onarılır."),
            ("Sıcak Su & Üç Yollu Vana", "Sıcak su gelmemesi veya peteklerle karışma sorunlarında vana ve eşanjör yenilenir."),
            ("Demirdöküm Klima Servisi", "Yaz öncesi bakım, drenaj temizliği, kart tamiri ve klima gaz dolumu yapılır."),
            ("Tesisat & Petek Temizliği", "Altı ısınmayan peteklerde makineli ilaçlı temizlik ve reglaj ayarı uygulanır."),
        ],
    },
    {
        "name": "ECA",
        "slug": "eca-servisi",
        "group": "Kombi, Klima ve Isıtma Sistemleri",
        "service_slugs": [
            "kombi-servisi",
            "petek-temizligi",
            "klima-servisi",
            "klima-gaz-dolumu",
        ],
        "intro": (
            "ECA Proteus, Confeo ve yoğuşmalı kombi modelleri ile ECA klimalarınız için İzmir'in "
            "tüm ilçelerinde bakım, arıza onarımı ve makineli "
            "petek temizliği hizmeti sağlıyoruz."
        ),
        "issues": [
            ("ECA Kombi Arıza Onarımı", "Ateşleme, iyonizasyon, akış türbini, pompa ve elektronik kart arızaları çözülür."),
            ("ECA Yıllık Kombi Bakımı", "Yanma verimi, genleşme tankı basıncı, fan ve filtre temizliği eksiksiz yapılır."),
            ("ECA Klima Bakım & Gaz Dolumu", "Soğutma performans kaybı, su damlatma ve kaçak kontrollü gaz dolumu sağlanır."),
            ("Petek Temizliği & Reglaj", "Kombi yükünü azaltan ve ısınmayı dengeleyen makineli petek temizliği yapılır."),
        ],
    },
    {
        "name": "LG",
        "slug": "lg-servisi",
        "group": "Beyaz Eşya ve İnverter Klima",
        "service_slugs": [
            "klima-servisi",
            "klima-gaz-dolumu",
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
        ],
        "intro": (
            "Direct Drive çamaşır makineleri, inverter buzdolapları ve Dual Inverter klimalarıyla "
            "öne çıkan LG cihazlarınızda İzmir genelinde uzman "
            "arıza tespiti ve garantili onarım sunuyoruz."
        ),
        "issues": [
            ("LG İnverter Klima Servisi", "CH hata kodları, kart onarımı, iç-dış ünite bakımı, montaj ve gaz dolumu yapılır."),
            ("LG Çamaşır & Kurutma Makinesi", "OE tahliye, LE/UE motor-denge hataları, pompa ve ısı pompası bakımı çözülür."),
            ("LG Buzdolabı Soğutma Servisi", "İnverter kompresör, fan, defrost ve soğutma kaybı arızaları giderilir."),
            ("LG Bulaşık Makinesi", "Su alma, ısıtma, motor ve sensör kaynaklı hata kodları yerinde onarılır."),
        ],
    },
    {
        "name": "Samsung",
        "slug": "samsung-servisi",
        "group": "Beyaz Eşya ve Klima",
        "service_slugs": [
            "buzdolabi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "kurutma-makinesi-servisi",
            "klima-servisi",
            "klima-gaz-dolumu",
            "firin-servisi",
        ],
        "intro": (
            "Digital Inverter teknolojili Samsung buzdolabı, EcoBubble çamaşır makinesi, kurutma, "
            "bulaşık makinesi, fırın ve WindFree/split klimalar için İzmir genelinde bağımsız özel "
            "teknik servis olarak aynı gün bakım ve tamir hizmeti veriyoruz."
        ),
        "issues": [
            ("Samsung Buzdolabı Servisi", "Alt bölme soğutmama, fan buzlanması, sensör ve inverter kart arızaları çözülür."),
            ("Samsung Çamaşır & Kurutma", "5E/4E su hataları, kapı kilidi, amortisör ve ısı pompası bakımı yapılır."),
            ("Samsung Klima Bakım & Gaz Dolumu", "İç ünite temizliği, sensör/kart onarımı ve R32/R410A gaz dolumu uygulanır."),
            ("Samsung Bulaşık & Fırın Servisi", "Isıtmama, sızıntı, rezistans ve elektronik kontrol sorunları giderilir."),
        ],
    },
    {
        "name": "Hoover",
        "slug": "hoover-servisi",
        "group": "Beyaz Eşya ve Kurutma Makinesi",
        "service_slugs": [
            "kurutma-makinesi-servisi",
            "camasir-makinesi-servisi",
            "bulasik-makinesi-servisi",
            "buzdolabi-servisi",
            "firin-servisi",
            "ocak-servisi",
            "davlumbaz-servisi",
        ],
        "intro": (
            "Özellikle kurutma ve çamaşır makineleriyle yaygın tercih edilen Hoover marka beyaz "
            "eşya ve ankastre cihazlarınız için İzmir'in tüm ilçelerinde bağımsız özel teknik servis "
            "olarak hızlı ve garantili bakım-onarım sunuyoruz."
        ),
        "issues": [
            ("Hoover Kurutma Makinesi Servisi", "Su haznesi dolu uyarısı, ısıtmama, kayış, pompa ve iç kondenser temizliği yapılır."),
            ("Hoover Çamaşır Makinesi", "Sıkma yapmama, tahliye pompası, kapı kilidi ve rulman sesi giderilir."),
            ("Hoover Bulaşık & Buzdolabı", "Isıtma, yıkama performansı, soğutma kaybı ve sensör arızaları çözülür."),
            ("Hoover Ankastre Mutfak", "Fırın rezistansı, ocak ateşleme ve davlumbaz motor/tuş tamiri sağlanır."),
        ],
    },
]
